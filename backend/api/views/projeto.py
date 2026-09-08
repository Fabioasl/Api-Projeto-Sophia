from django.db.migrations import serializer
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from ..models.projeto import Projeto
from ..serializers.projeto import ProjetoSerializer




class ProjetoViewSet(viewsets.ModelViewSet):
    queryset = Projeto.objects.all()
    serializer_class = ProjetoSerializer



