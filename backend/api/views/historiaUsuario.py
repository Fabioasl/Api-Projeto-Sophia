from django.db.migrations import serializer
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from ..models.historiaUsuario import HistoriaUsuario
from ..serializers.historiaUsuario import HistoriaUsuarioSerializer


class HistoriaUsuarioViewSet(viewsets.ModelViewSet):
    queryset = HistoriaUsuario.objects.all()
    serializer_class = HistoriaUsuarioSerializer