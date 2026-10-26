from django.db.migrations import serializer
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from ..models.dados import Dados
from ..serializers.dados import DadosSerializer


class DadosViewSet(viewsets.ModelViewSet):
    queryset = Dados.objects.all()
    serializer_class = DadosSerializer