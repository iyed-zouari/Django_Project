from datetime import date
from django.test import TestCase
from rest_framework.test import APIClient
from EntrepriseApp.models import Entreprise, Utilisateur
from ExpeditionApp.models import Expedition
from VehiculeApp.models import Vehicule


class ApiTests(TestCase):
    def setUp(self):
        self.client_api = APIClient()
        self.chargeur = Utilisateur.objects.create_user(
            username='chargeur', email='chargeur@gmail.com', password='secret123', role='chargeur'
        )
        self.transporteur = Utilisateur.objects.create_user(
            username='transporteur', email='transporteur@gmail.com', password='secret123', role='transporteur'
        )
        self.autre = Utilisateur.objects.create_user(
            username='autre', email='autre@gmail.com', password='secret123', role='chargeur'
        )
        self.entreprise = Entreprise.objects.create(
            raison_sociale='Client',
            matricule_fiscal='1234567AAM001',
            adresse='Une adresse suffisamment longue',
            type_entreprise='chargeur',
            gerant=self.chargeur,
        )
        self.transport = Entreprise.objects.create(
            raison_sociale='Transport',
            matricule_fiscal='1234567AAM002',
            adresse='Une adresse suffisamment longue',
            type_entreprise='transporteur',
            gerant=self.transporteur,
        )
        Entreprise.objects.create(
            raison_sociale='Autre',
            matricule_fiscal='1234567AAM003',
            adresse='Une adresse suffisamment longue',
            type_entreprise='chargeur',
            gerant=self.autre,
        )
        self.expedition = Expedition.objects.create(
            ville_depart='Tunis',
            ville_arrivee='Sousse',
            poids_kg=100,
            date_souhaitee=date(2027, 1, 1),
            description='Colis',
            entreprise=self.entreprise,
        )
        self.vehicule = Vehicule.objects.create(
            immatriculation='123 TU 45',
            type_vehicule='camionnette',
            capacite_kg=1000,
            entreprise=self.transport,
        )

    def test_authentication_and_jwt(self):
        self.assertEqual(self.client_api.get('/api/expeditions/').status_code, 401)
        response = self.client_api.post('/api/auth/jwt/', {'username': 'chargeur', 'password': 'secret123'})
        self.assertEqual(response.status_code, 200)
        self.client_api.credentials(HTTP_AUTHORIZATION='Bearer ' + response.data['access'])
        self.assertEqual(self.client_api.get('/api/expeditions/').status_code, 200)
        self.assertEqual(
            self.client_api.post('/api/auth/jwt/refresh/', {'refresh': response.data['refresh']}).status_code,
            200,
        )

    def test_expedition_roles_and_ownership(self):
        data = {
            'ville_depart': 'Tunis',
            'ville_arrivee': 'Nabeul',
            'poids_kg': '50',
            'date_souhaitee': '2027-01-01',
            'description': 'Colis',
            'entreprise': 999,
        }
        self.client_api.force_authenticate(self.transporteur)
        self.assertEqual(self.client_api.post('/api/expeditions/', data).status_code, 403)
        self.client_api.force_authenticate(self.chargeur)
        response = self.client_api.post('/api/expeditions/', data)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['entreprise'], self.entreprise.pk)
        self.client_api.force_authenticate(self.autre)
        self.assertEqual(
            self.client_api.patch(f'/api/expeditions/{self.expedition.pk}/', {'ville_depart': 'Sfax'}).status_code,
            403,
        )

    def test_vehicle_and_offer_validation(self):
        self.client_api.force_authenticate(self.chargeur)
        self.assertEqual(
            self.client_api.post(
                '/api/vehicules/',
                {'immatriculation': '111 TU 22', 'type_vehicule': 'camionnette', 'capacite_kg': 500},
            ).status_code,
            403,
        )
        self.client_api.force_authenticate(self.transporteur)
        response = self.client_api.post(
            '/api/offres/',
            {'expedition': self.expedition.pk, 'vehicule': self.vehicule.pk, 'prix': '100', 'delai_jours': 2},
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['transporteur'], self.transport.pk)
        response = self.client_api.post(
            '/api/offres/',
            {'expedition': self.expedition.pk, 'vehicule': self.vehicule.pk, 'prix': '100', 'delai_jours': 2},
        )
        self.assertEqual(response.status_code, 400)
