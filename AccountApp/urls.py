from django.urls import path
from .views import *

urlpatterns = [
    path('home/<str:name>/', home, name='HomePage'),
    path('doctors/', ListDoctorsView.as_view(), name='listDoctors'),
    path('doctors/<int:id>/', detailDoctor, name='detail_doctor'),
    path('doctors/add/', AddDoctorView.as_view(), name='addDoctor'),
]