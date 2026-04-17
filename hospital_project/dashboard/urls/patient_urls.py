from django.urls import path
from dashboard import views_patient as v

app_name = 'patient'

urlpatterns = [
    path('dashboard/',     v.patient_dashboard,      name='dashboard'),
    path('appointments/',  v.patient_appointments,   name='appointments'),
    path('history/',       v.patient_medical_history, name='medical_history'),
    path('prescriptions/', v.patient_prescriptions,  name='prescriptions'),
    path('billing/',       v.patient_billing,         name='billing'),
]
