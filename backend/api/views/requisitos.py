from django.db.migrations import serializer
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from ..models.requisitos import Requisitos
from ..serializers.requisitos import RequisitosSerializer




class RequisitosViewSet(viewsets.ModelViewSet):
    queryset = Requisitos.objects.all()
    serializer_class = RequisitosSerializer



