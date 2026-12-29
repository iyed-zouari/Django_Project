from config.api import ModelValidationSerializer
from VehiculeApp.models import Vehicule


class VehiculeSerializer(ModelValidationSerializer):
    class Meta:
        model = Vehicule
        fields = '__all__'
        read_only_fields = ('entreprise', 'created_at', 'updated_at')
