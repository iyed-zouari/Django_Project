from rest_framework.permissions import BasePermission


class IsOwnerEntrepriseOrAdmin(BasePermission):
    message = "Vous n'êtes pas propriétaire de cette ressource."

    def has_object_permission(self, request, view, obj):
        if request.user.is_staff or request.user.is_superuser:
            return True
        entreprise = getattr(request.user, 'entreprise', None)
        return entreprise is not None and getattr(obj, view.owner_field) == entreprise
