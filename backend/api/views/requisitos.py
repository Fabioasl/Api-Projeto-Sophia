from rest_framework.response import Response
from rest_framework import viewsets
from api.serializers.requisitos import RequisitosSerializer
from api.models.requisitos import Requisitos


class RequisitosViewSet(viewsets.ModelViewSet):
    queryset = Requisitos.objects.all()
    serializer_class = RequisitosSerializer