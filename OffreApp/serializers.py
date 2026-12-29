from config.api import ModelValidationSerializer
from OffreApp.models import Offre


class OffreSerializer(ModelValidationSerializer):
    class Meta:
        model = Offre
        fields = '__all__'
        read_only_fields = ('transporteur', 'date_proposition', 'created_at', 'updated_at')
