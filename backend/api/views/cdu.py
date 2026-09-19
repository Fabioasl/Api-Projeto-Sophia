from django.db.migrations import serializer
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from ..models.cdu import Cdu
from ..serializers.cdu import CduSerializer




class CduViewSet(viewsets.ModelViewSet):
    queryset = Cdu.objects.all()
    serializer_class = CduSerializer



