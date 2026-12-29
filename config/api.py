from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers
from rest_framework.exceptions import PermissionDenied


class ModelValidationSerializer(serializers.ModelSerializer):
    """Return model validation errors as API responses."""

    def save(self, **kwargs):
        try:
            return super().save(**kwargs)
        except DjangoValidationError as exc:
            raise serializers.ValidationError(getattr(exc, 'message_dict', exc.messages))


def user_entreprise(user, role):
    entreprise = getattr(user, 'entreprise', None)
    if user.role != role or entreprise is None or entreprise.type_entreprise != role:
        raise PermissionDenied("Votre compte doit être associé à une entreprise du rôle requis.")
    return entreprise
