from django.shortcuts import render, redirect, get_object_or_404
from .forms import UserForm, DoctorForm, PatientForm, AppointmentForm
from .models import Doctor, Patient, Appointment
from datetime import datetime
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, 'home.html', {'year': datetime.now().year})


# ------------------- DOCTOR CRUD ------------------- #
@login_required
def view_doctors(request):
    doctors = Doctor.objects.select_related('user').all()
    return render(request, 'doctor_list.html', {'doctors': doctors, 'year': datetime.now().year})
@login_required
def add_doctor(request):
    if request.method == 'POST':
        uform = UserForm(request.POST)
        dform = DoctorForm(request.POST)
        if uform.is_valid() and dform.is_valid():
            user = uform.save(commit=False)
            user.set_password(uform.cleaned_data['password'])
            user.save()
            doctor = dform.save(commit=False)
            doctor.user = user
            doctor.save()
            return redirect('view_doctors')
    else:
        uform = UserForm()
        dform = DoctorForm()
    return render(request, 'doctor_form.html', {'uform': uform, 'dform': dform, 'year': datetime.now().year})
@login_required
def edit_doctor(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    user = doctor.user

    if request.method == 'POST':
        uform = UserForm(request.POST, instance=user)
        dform = DoctorForm(request.POST, instance=doctor)
        if uform.is_valid() and dform.is_valid():
            uform.save()
            dform.save()
            return redirect('view_doctors')
    else:
        uform = UserForm(instance=user)
        uform.fields['password'].widget.attrs['readonly'] = True
        dform = DoctorForm(instance=doctor)

    return render(request, 'doctor_form.html', {'uform': uform, 'dform': dform, 'year': datetime.now().year})
@login_required
def delete_doctor(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    user = doctor.user
    if request.method == 'POST':
        user.delete()
        return redirect('view_doctors')
    return render(request, 'confirm_delete.html', {'obj': doctor, 'type': 'Doctor', 'year': datetime.now().year})


# ------------------- PATIENT CRUD ------------------- #
def view_patients(request):
    patients = Patient.objects.select_related('user', 'assigned_doctor__user').all()
    return render(request, 'patient_list.html', {'patients': patients, 'year': datetime.now().year})

def add_patient(request):
    if request.method == 'POST':
        uform = UserForm(request.POST)
        pform = PatientForm(request.POST)
        if uform.is_valid() and pform.is_valid():
            user = uform.save(commit=False)
            user.set_password(uform.cleaned_data['password'])
            user.save()
            patient = pform.save(commit=False)
            patient.user = user
            patient.save()
            return redirect('view_patients')
    else:
        uform = UserForm()
        pform = PatientForm()
    return render(request, 'patient_form.html', {'uform': uform, 'pform': pform, 'year': datetime.now().year})

def edit_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    user = patient.user

    if request.method == 'POST':
        uform = UserForm(request.POST, instance=user)
        pform = PatientForm(request.POST, instance=patient)
        if uform.is_valid() and pform.is_valid():
            if 'password' in uform.changed_data and uform.cleaned_data['password']:
                user.set_password(uform.cleaned_data['password'])
            user.save()
            pform.save()
            return redirect('view_patients')
    else:
        uform = UserForm(instance=user)
        uform.fields['password'].widget.attrs['placeholder'] = 'Enter new password to change (leave blank to keep current)'
        pform = PatientForm(instance=patient)

    return render(request, 'patient_form.html', {'uform': uform, 'pform': pform, 'year': datetime.now().year})

def delete_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    user = patient.user
    if request.method == 'POST':
        user.delete()
        return redirect('view_patients')
    return render(request, 'confirm_delete.html', {'obj': patient, 'type': 'Patient', 'year': datetime.now().year})


# ------------------- APPOINTMENT CRUD ------------------- #
def view_appointments(request):
    appointments = Appointment.objects.select_related('doctor__user', 'patient__user').all()
    return render(request, 'appointment_list.html', {'appointments': appointments, 'year': datetime.now().year})

def book_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('view_appointments')
    else:
        form = AppointmentForm()
    return render(request, 'book_appointment.html', {'form': form, 'year': datetime.now().year})

def edit_appointment(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        form = AppointmentForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            return redirect('view_appointments')
    else:
        form = AppointmentForm(instance=appointment)
    return render(request, 'book_appointment.html', {'form': form, 'year': datetime.now().year})

def delete_appointment(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        appointment.delete()
        return redirect('view_appointments')
    return render(request, 'confirm_delete.html', {'obj': appointment, 'type': 'Appointment', 'year': datetime.now().year})
