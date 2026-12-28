from rest_framework import serializers

from AccountApp.models import Speciality



class SpecialitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Speciality
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')