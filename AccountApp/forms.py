from django .contrib.auth.forms import UserCreationForm

from django import forms
from .models import Patient
class InscriptionForm(UserCreationForm):
    class Meta(UserCreationForm):
        model = Patient
        fields = ['username', 'first_name', 'last_name', 'email', 'national_id', 'phone','birth_date']
        labels = {
           'national_id': 'Identifiant National'
        }
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }