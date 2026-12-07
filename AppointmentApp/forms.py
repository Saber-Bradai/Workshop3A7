from django import forms

from AppointmentApp.models import Appointment


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ["appointment_date", "reason"]
        labels = {
            "appointment_date": "Date du rendez-vous",
            "reason": "Raison du rendez-vous",
        }
        widgets = {
            "appointment_date": forms.DateTimeInput(
                format="%Y-%m-%dT%H:%M",
                attrs={"type": "datetime-local"},
            ),
            "reason": forms.Textarea(attrs={"rows": 4}),
        }
