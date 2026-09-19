from rest_framework import serializers
from ..models.cdu import Cdu


class CduSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cdu
        fields = "__all__"



