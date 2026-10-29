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

