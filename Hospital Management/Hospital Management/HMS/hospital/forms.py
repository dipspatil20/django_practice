from django import forms
from .models import DoctorsModel, PatientsModel, AppointmentsModel

class DoctorsModelForm(forms.ModelForm):
    class Meta:
        model = DoctorsModel
        fields = ['name', 'contact', 'email', 'spec', 'is_avail']

class PatientsModelForm(forms.ModelForm):
    class Meta:
        model = PatientsModel
        fields = ['name', 'contact', 'email', 'cause']

class AppointmentsModelForm(forms.ModelForm):
    app_date = forms.DateField(widget=forms.DateInput(attrs={'type':'date'}))
    app_time = forms.TimeField(widget=forms.TimeInput(attrs={'type':'time'}))
    class Meta:
        model = AppointmentsModel
        fields = ['patient', 'doctor', 'app_date', 'app_time', 'status']
