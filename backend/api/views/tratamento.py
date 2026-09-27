from django.db.migrations import serializer
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from ..models.tratamento import Tratamento
from ..serializers.tratamento import TratamentoSerializer




class TratamentoViewSet(viewsets.ModelViewSet):
    queryset = Tratamento.objects.all()
    serializer_class = TratamentoSerializer



