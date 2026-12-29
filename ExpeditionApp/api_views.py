from rest_framework import viewsets
from config.api import user_entreprise
from config.permissions import IsOwnerEntrepriseOrAdmin
from ExpeditionApp.models import Expedition
from ExpeditionApp.serializers import ExpeditionSerializer


class ExpeditionViewSet(viewsets.ModelViewSet):
    queryset = Expedition.objects.all().order_by('-created_at')
    serializer_class = ExpeditionSerializer
    owner_field = 'entreprise'

    def get_permissions(self):
        permissions = super().get_permissions()
        if self.action in ('update', 'partial_update', 'destroy'):
            permissions.append(IsOwnerEntrepriseOrAdmin())
        return permissions

    def perform_create(self, serializer):
        serializer.save(entreprise=user_entreprise(self.request.user, 'chargeur'))
