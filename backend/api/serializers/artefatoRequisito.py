from rest_framework import serializers
from ..models.artefatoRequisito import ArtefatoRequisito


class ArtefatoRequisitoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ArtefatoRequisito
        fields = "__all__"

    def validate(self, attrs):
        hu = attrs.get("historia_usuario", getattr(self.instance, "historia_usuario", None))
        cdu = attrs.get("caso_de_uso", getattr(self.instance, "caso_de_uso", None))
        exibe_dado_pessoal = attrs.get("exibe_dado_pessoal", getattr(self.instance, "exibe_dado_pessoal", False))
        dados_pessoais_exibidos = attrs.get("dados_pessoais_exibidos", getattr(self.instance, "dados_pessoais_exibidos", ""))
        exibe_dado_sensivel = attrs.get("exibe_dado_sensivel", getattr(self.instance, "exibe_dado_sensivel", False))
        dados_sensiveis_exibidos = attrs.get("dados_sensiveis_exibidos", getattr(self.instance, "dados_sensiveis_exibidos", ""))
        if hu and cdu:
            raise serializers.ValidationError(
                "Escolha apenas uma história de usuário OU um caso de uso, não os dois."
            )
        if not hu and not cdu:
            raise serializers.ValidationError(
                "Escolha uma história de usuário ou um caso de uso."
            )
        if exibe_dado_pessoal and not dados_pessoais_exibidos:
            raise serializers.ValidationError(
                {"dados_pessoais_exibidos": "Dado pessoal selecionado, informe ao menos um dado."}
            )
        if exibe_dado_sensivel and not dados_sensiveis_exibidos:
            raise serializers.ValidationError(
                {"dados_sensiveis_exibidos": "Dado sensível selecionado, informe ao menos um dado."}
            )
        if not exibe_dado_pessoal and dados_pessoais_exibidos:
            raise serializers.ValidationError(
                {"dados_pessoais_exibidos": "Dado pessoal não selecionado, não informe nenhum dado."}
            )
        if not exibe_dado_sensivel and dados_sensiveis_exibidos:
            raise serializers.ValidationError(
                {"dados_sensiveis_exibidos": "Dado sensível não selecionado, não informe nenhum dado."}
            )

        return attrs