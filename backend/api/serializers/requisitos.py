from rest_framework import serializers
from ..models.requisitos import Requisitos

class RequisitosSerializer(serializers.ModelSerializer):
    class Meta:
        model = Requisitos
        fields = "__all__"