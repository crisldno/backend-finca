from django.shortcuts import render
from rest_framework import viewsets
from .models import Planilla
from .serializers import PlanillaSerializer

class PlanillaViewSet(viewsets.ModelViewSet):
    queryset = Planilla.objects.all()
    serializer_class = PlanillaSerializer