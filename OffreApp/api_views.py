from rest_framework import viewsets
from config.api import user_entreprise
from config.permissions import IsOwnerEntrepriseOrAdmin
from OffreApp.models import Offre
from OffreApp.serializers import OffreSerializer


class OffreViewSet(viewsets.ModelViewSet):
    queryset = Offre.objects.all().order_by('-created_at')
    serializer_class = OffreSerializer
    owner_field = 'transporteur'

    def get_queryset(self):
        user = self.request.user
        queryset = super().get_queryset()
        if user.is_staff or user.is_superuser:
            return queryset
        entreprise = getattr(user, 'entreprise', None)
        if entreprise is None:
            return queryset.none()
        if user.role == 'transporteur':
            return queryset.filter(transporteur=entreprise)
        if user.role == 'chargeur':
            return queryset.filter(expedition__entreprise=entreprise)
        return queryset.none()

    def get_permissions(self):
        permissions = super().get_permissions()
        if self.action in ('update', 'partial_update', 'destroy'):
            permissions.append(IsOwnerEntrepriseOrAdmin())
        return permissions

    def perform_create(self, serializer):
        serializer.save(transporteur=user_entreprise(self.request.user, 'transporteur'))
