from rest_framework import serializers
from ..models.artefatoRequisito import ArtefatoRequisito
from ..models.historiaUsuario import HistoriaUsuario
from ..models.cdu import Cdu
from ..models.requisitos import Requisitos
from ..serializers.historiaUsuario import HistoriaUsuarioSerializer
from ..serializers.cdu import CduSerializer


class ArtefatoRequisitoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ArtefatoRequisito
        fields = "__all__"

    def validate(self, attrs):
        if attrs.get("historia_usuario") and attrs.get("caso_de_uso"):
            raise serializers.ValidationError(
                "Escolha apenas uma história de usuário OU um caso de uso, não os dois."
            )
        return attrs