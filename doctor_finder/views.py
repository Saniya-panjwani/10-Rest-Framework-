from django.shortcuts import render

from rest_framework import generics

from .models import DoctorFinder
from .serializers import DoctorFinderSerializer


class DoctorFinderView(generics.ListCreateAPIView):

    queryset = DoctorFinder.objects.all()
    serializer_class = DoctorFinderSerializer
