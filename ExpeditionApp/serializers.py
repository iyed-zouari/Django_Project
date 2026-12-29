from config.api import ModelValidationSerializer
from ExpeditionApp.models import Expedition


class ExpeditionSerializer(ModelValidationSerializer):
    class Meta:
        model = Expedition
        fields = '__all__'
        read_only_fields = ('reference', 'entreprise', 'created_at', 'updated_at')
