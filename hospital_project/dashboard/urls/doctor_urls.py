from django.urls import path
from dashboard import views_doctor as v

app_name = 'doctor_panel'

urlpatterns = [
    path('dashboard/', v.doctor_dashboard, name='dashboard'),
    path('patients/',  v.doctor_patients,  name='patients'),
    path('schedule/',  v.doctor_schedule,  name='schedule'),
    path('prescribe/', v.doctor_eprescribe, name='eprescribe'),
]
