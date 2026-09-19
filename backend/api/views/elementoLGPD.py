from django.db.migrations import serializer
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from ..models.elementoLGPD import ElementoLGPD
from ..serializers.elementoLGPD import ElementoLGPDSerializer




class ElementoLGPDViewSet(viewsets.ModelViewSet):
    queryset = ElementoLGPD.objects.all()
    serializer_class = ElementoLGPDSerializer



