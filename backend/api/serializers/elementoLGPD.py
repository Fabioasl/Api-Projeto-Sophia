from rest_framework import serializers
from ..models.elementoLGPD import ElementoLGPD


class ElementoLGPDSerializer(serializers.ModelSerializer):
    class Meta:
        model = ElementoLGPD
        fields = "__all__"



