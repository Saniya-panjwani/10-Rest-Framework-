from rest_framework import serializers
from .models import DoctorFinder

class DoctorFinderSerializer(serializers.ModelSerializer):

    class Meta:
        model = DoctorFinder
        fields = '__all__'