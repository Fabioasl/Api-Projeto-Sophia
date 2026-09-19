from rest_framework import serializers
from ..models.artefatoRequisito import ArtefatoRequisito


class ArtefatoRequisitoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ArtefatoRequisito
        fields = "__all__"



