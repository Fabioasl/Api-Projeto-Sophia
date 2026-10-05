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

class ArtefatoCreateSerializer(serializers.Serializer):
    
    tipo = serializers.ChoiceField(choices=ArtefatoRequisito.Tipo.choices)

    conteudo = serializers.DictField()

    
    exibe_dado_pessoal = serializers.BooleanField(default=False)
    dados_pessoais_exibidos = serializers.CharField(allow_blank=True, default="")
    exibe_dado_sensivel = serializers.BooleanField(default=False)
    dados_sensiveis_exibidos = serializers.CharField(allow_blank=True, default="")

    
    # requisitos_seguranca = serializers.PrimaryKeyRelatedField(
    #     queryset=Requisitos.objects.filter(categoria=Requisitos.Categoria.SEGURANCA),
    #     many=True,
    #     required=False,
    # )

    def validate(self, attrs):
        # Escolhe o serializer do conteúdo conforme o tipo
        serializer_conteudo = {
            ArtefatoRequisito.Tipo.HU: HistoriaUsuarioSerializer,
            ArtefatoRequisito.Tipo.CDU: CduSerializer,
        }[attrs["tipo"]]

        s = serializer_conteudo(data=attrs["conteudo"])
        if not s.is_valid():
            raise serializers.ValidationError({"conteudo": s.errors})
        attrs["conteudo"] = s.validated_data

        # Regra: "Sim" exige descrição
        if attrs["exibe_dado_pessoal"] and not attrs["dados_pessoais_exibidos"].strip():
            raise serializers.ValidationError(
                {"dados_pessoais_exibidos": "Informe quais dados pessoais são exibidos."}
            )
        if attrs["exibe_dado_sensivel"] and not attrs["dados_sensiveis_exibidos"].strip():
            raise serializers.ValidationError(
                {"dados_sensiveis_exibidos": "Informe quais dados sensíveis são exibidos."}
            )

        return attrs

