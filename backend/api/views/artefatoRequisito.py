from django.db import transaction
from django.db.migrations import serializer
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from ..models.artefatoRequisito import ArtefatoRequisito
from ..models.historiaUsuario import HistoriaUsuario
from ..models.cdu import Cdu  
from ..serializers.artefatoRequisito import ArtefatoRequisitoSerializer




class ArtefatoRequisitoViewSet(viewsets.ModelViewSet):
    queryset = ArtefatoRequisito.objects.all()
    serializer_class = ArtefatoRequisitoSerializer



