from django.http import HttpResponse,Http404
from django.urls import reverse_lazy
from .models import Doctor
from django.shortcuts import render
from django.views.generic import CreateView, ListView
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

def detailDoctor(request, id):
    try:
        doctor = Doctor.objects.get(pk=id)
        liste_app = doctor.appointments.all()
    except Doctor.DoesNotExist:
        raise Http404("Doctor not found")
    return render(request, 'accounts/detail.html', {'doctor': doctor, 'liste': liste_app})
