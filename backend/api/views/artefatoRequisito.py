from django.db import transaction
from django.db.migrations import serializer
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from ..models.artefatoRequisito import ArtefatoRequisito
from ..models.historiaUsuario import HistoriaUsuario
from ..models.cdu import Cdu  
from ..serializers.artefatoRequisito import ArtefatoRequisitoSerializer




class ArtefatoRequisitoViewSet(viewsets.ModelViewSet):
    queryset = ArtefatoRequisito.objects.all()
    serializer_class = ArtefatoRequisitoSerializer

    @action(detail=True, methods=["post"])
    @transaction.atomic
    def criar_artefato(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        dados = serializer.validated_data

        if dados["tipo"] == Artefato.Tipo.HU:
            conteudo = {
                "historia_usuario": HistoriaUsuario.objects.create(**dados["conteudo"])
            }
        else:
            conteudo = {"caso_de_uso": Cdu.objects.create(**dados["conteudo"])}

        artefato = Artefato.objects.create(
            tipo=dados["tipo"],
            exibe_dado_pessoal=dados["exibe_dado_pessoal"],
            dados_pessoais_exibidos=dados["dados_pessoais_exibidos"],
            exibe_dado_sensivel=dados["exibe_dado_sensivel"],
            dados_sensiveis_exibidos=dados["dados_sensiveis_exibidos"],
            **conteudo,
        )
        #artefato.requisitos_seguranca.set(dados.get("requisitos_seguranca", []))

        return Response({"id": artefato.id}, status=status.HTTP_201_CREATED)

