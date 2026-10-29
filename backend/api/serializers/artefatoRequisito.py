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
        hu = attrs.get("historia_usuario", getattr(self.instance, "historia_usuario", None))
        cdu = attrs.get("caso_de_uso", getattr(self.instance, "caso_de_uso", None))

        if hu and cdu:
            raise serializers.ValidationError(
                "Escolha apenas uma história de usuário OU um caso de uso, não os dois."
            )
        if not hu and not cdu:
            raise serializers.ValidationError(
                "Escola uma história de usuário ou um caso de uso."
            )
        return attrs