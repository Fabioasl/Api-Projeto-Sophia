from django.db.migrations import serializer
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from ..models.dadoPessoal import DadoPessoal
from ..serializers.dadoPessoal import DadoPessoalSerializer




class DadoPessoalViewSet(viewsets.ModelViewSet):
    queryset = DadoPessoal.objects.all()
    serializer_class = DadoPessoalSerializer



