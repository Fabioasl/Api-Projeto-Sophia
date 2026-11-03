from rest_framework import serializers
from ..models.dados import Dados


class DadosSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dados
        fields = "__all__"

    def validate(self, attrs):
        dado = attrs.get("dado", getattr(self.instance, "Existe dado pessoal/sensível", None))
        descricao = attrs.get("descricao", getattr(self.instance, "Descrição", None))

        if (self.instance is None) and (not dado) and descricao:
            raise serializers.ValidationError(
                "Descrição enviada, porém não existe dado pessoa ou sensível"
            )

        return attrs