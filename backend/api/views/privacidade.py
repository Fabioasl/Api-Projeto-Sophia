from django.db.migrations import serializer
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from ..models.privacidade import Privacidade
from ..serializers.privacidade import PrivacidadeSerializer




class PrivacidadeViewSet(viewsets.ModelViewSet):
    queryset = Privacidade.objects.all()
    serializer_class = PrivacidadeSerializer



