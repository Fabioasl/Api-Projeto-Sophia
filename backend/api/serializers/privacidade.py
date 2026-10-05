from rest_framework import serializers
from ..models.privacidade import Privacidade

class PrivacidadeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Privacidade
        fields = "__all__"