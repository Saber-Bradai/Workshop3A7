from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Speciality
from .serializers import SpecialitySerializer

class SpecialityViewSet(viewsets.ModelViewSet):
    queryset = Speciality.objects.all()
    serializer_class = SpecialitySerializer
    permission_classes = [IsAuthenticated]