from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from django.contrib.auth.forms import AuthenticationForm

urlpatterns = [
    path('', views.home, name='home'),

    # Login URL
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='login.html',
            authentication_form=AuthenticationForm,
            redirect_authenticated_user=True
        ),
        name='login'
    ),

    # Logout URL (POST logout)
    path(
        'logout/',
        auth_views.LogoutView.as_view(next_page='login'),
        name='logout'
    ),

    # Doctor CRUD URLs
    path('doctors/', views.view_doctors, name='view_doctors'),
    path('doctors/add/', views.add_doctor, name='add_doctor'),
    path('doctors/edit/<int:pk>/', views.edit_doctor, name='edit_doctor'),
    path('doctors/delete/<int:pk>/', views.delete_doctor, name='delete_doctor'),

    # Patient CRUD URLs
    path('patients/', views.view_patients, name='view_patients'),
    path('patients/add/', views.add_patient, name='add_patient'),
    path('patients/edit/<int:pk>/', views.edit_patient, name='edit_patient'),
    path('patients/delete/<int:pk>/', views.delete_patient, name='delete_patient'),

    # Appointment CRUD URLs
    path('appointments/', views.view_appointments, name='view_appointments'),
    path('appointments/book/', views.book_appointment, name='book_appointment'),
    path('appointments/edit/<int:pk>/', views.edit_appointment, name='edit_appointment'),
    path('appointments/delete/<int:pk>/', views.delete_appointment, name='delete_appointment'),
]
