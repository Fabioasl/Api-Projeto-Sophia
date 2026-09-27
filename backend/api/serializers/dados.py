from rest_framework import serializers
from ..models.dados import DadoPessoal


class DadoPessoalSerializer(serializers.ModelSerializer):
    class Meta:
        model = DadoPessoal
        fields = "__all__"