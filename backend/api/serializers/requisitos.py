from rest_framework import serializers

from api.models.requisitos import Requisitos


class RequisitosSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    nome = serializers.CharField()
    descricao = serializers.CharField()

    def create(self, validated_data):
        return Requisitos.objects.create(**validated_data)