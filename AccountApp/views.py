from django.http import HttpResponse,Http404
from django.urls import reverse_lazy

from AppointmentApp.forms import AppointmentForm
from AppointmentApp.models import Appointment
from .models import Doctor
from .models import Patient
from django.shortcuts import get_object_or_404, render
from django.views.generic import CreateView, DeleteView, ListView, UpdateView
from .forms import InscriptionForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required

# Create your views here.
def home(req,name):
    return HttpResponse(f"Hello {name}")
'''
def listDoctors(request):
    list = Doctor.objects.all()
    return render(request, 'accounts/liste.html', {'doctors': list})
'''
class ListDoctorsView(ListView):
    model = Doctor
    template_name = 'accounts/liste.html'
    context_object_name = 'doctors'

class AddDoctorView(CreateView):
    model = Doctor
    template_name = 'accounts/form.html'
    fields = ['username', 'first_name', 'last_name', 'email', 'password', 'license_number', 'phone', 'specialities']
    success_url = reverse_lazy('listDoctors')
@login_required
def detailDoctor(request, id):
    try:
        doctor = Doctor.objects.get(pk=id)
        liste_app = doctor.appointments.all()
    except Doctor.DoesNotExist:
        raise Http404("Doctor not found")
    return render(request, 'accounts/detail.html', {'doctor': doctor, 'liste': liste_app})

class ListPatient(ListView):
    model = Patient
    template_name = 'accounts/liste_patient.html'
    context_object_name = 'patients'

class MesRdvs(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = 'accounts/RendezVousByPatient.html'
    context_object_name = 'listerendezvous'
    def get_queryset(self):
        self.patient = get_object_or_404(Patient, pk=self.kwargs['user_id'])
        return Appointment.objects.filter(patient=self.patient).select_related('doctor')
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context
class UpdateRdvView(LoginRequiredMixin, UpdateView):
    model = Appointment
    template_name = 'accounts/rdv_patient_form.html'
    #fields = ['appointment_date','status']
    form_class = AppointmentForm

    def get_success_url(self):
        return reverse_lazy(
            'listeRendezVousByPatient',
            args=(self.object.patient_id,),
        )

class DeleteAppointmentView(LoginRequiredMixin, DeleteView):
    model = Appointment
    template_name = 'accounts/confirm_rdv.html'

    def get_success_url(self):
        return reverse_lazy(
            'listeRendezVousByPatient',
            args=(self.object.patient_id,),
        )
class PatientCreateView(CreateView):
    model = Patient
    template_name = 'accounts/forms_patient.html'
    form_class = InscriptionForm
    success_url = reverse_lazy('listPatients')