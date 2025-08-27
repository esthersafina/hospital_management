from django import forms
from django.contrib.auth.models import User
from .models import Doctor, Patient, Appointment

class UserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, label='Password')

    class Meta:
        model = User
        fields = ['username', 'password', 'first_name', 'last_name', 'email']

class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ['department', 'phone']

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['symptoms', 'assigned_doctor']

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['patient', 'doctor', 'date', 'description', 'status']

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user and hasattr(user, 'patient'):
            patient_instance = user.patient
            self.fields['patient'].queryset = Patient.objects.filter(user=user)
            self.fields['patient'].initial = patient_instance
            self.fields['patient'].widget = forms.HiddenInput()
