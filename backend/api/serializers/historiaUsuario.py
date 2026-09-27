from rest_framework import serializers
from ..models.historiaUsuario import HistoriaUsuario


class HistoriaUsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = HistoriaUsuario
        fields = "__all__"