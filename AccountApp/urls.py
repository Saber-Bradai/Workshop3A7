from django.urls import path
from .views import *
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path('home/<str:name>/', home, name='HomePage'),
    path('doctors/', ListDoctorsView.as_view(), name='listDoctors'),
    path('doctors/<int:id>/', detailDoctor, name='detail_doctor'),
    path('doctors/add/', AddDoctorView.as_view(), name='addDoctor'),
    path('patients/', ListPatient.as_view(), name='listPatients'),
    path('patients/<int:user_id>/rendezvous/', MesRdvs.as_view(), name='listeRendezVousByPatient'),
    path('patients/<int:pk>/rendezvous/update/', UpdateRdvView.as_view(), name='updateRDVbyPatient'),
    path('patients/<int:pk>/rendezvous/delete/', DeleteAppointmentView.as_view(), name='deleteRDVbyPatient'),
    path('login/', LoginView.as_view(
        template_name='accounts/login_form.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('patients/register/', PatientCreateView.as_view(), name='patient_register'),

]