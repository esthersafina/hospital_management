from django.contrib import admin
from .models import Doctor, Patient, Appointment

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['user', 'department', 'phone']
    search_fields = ['user__first_name', 'user__last_name', 'department']

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['user', 'symptoms', 'assigned_doctor']
    search_fields = ['user__first_name', 'user__last_name', 'symptoms']

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'date']
    list_filter = ['date', 'doctor']
    search_fields = ['patient__user__first_name', 'doctor__user__first_name', 'description']
