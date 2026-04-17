from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from dashboard.decorators import patient_required
from core.models import Appointment, MedicalRecord, Prescription, Billing


@patient_required
def patient_dashboard(request):
    user = request.user
    next_appt = (
        Appointment.objects
        .filter(patient=user, status__in=['confirmed', 'pending'])
        .order_by('appointment_date')
        .first()
    )
    active_prescriptions = Prescription.objects.filter(patient=user, status='sent').count()
    outstanding_bill = (
        Billing.objects
        .filter(patient=user, status__in=['pending', 'overdue'])
        .values_list('amount', flat=True)
    )
    total_outstanding = sum(outstanding_bill)
    visits_this_year = MedicalRecord.objects.filter(
        patient=user, record_date__year=2026
    ).count()

    recent_appts = Appointment.objects.filter(patient=user).order_by('-appointment_date')[:3]
    prescriptions = Prescription.objects.filter(patient=user).order_by('-issued_date')[:4]

    return render(request, 'dashboard/patient/dashboard.html', {
        'next_appt': next_appt,
        'active_prescriptions': active_prescriptions,
        'total_outstanding': total_outstanding,
        'visits_this_year': visits_this_year,
        'recent_appts': recent_appts,
        'prescriptions': prescriptions,
    })


@patient_required
def patient_appointments(request):
    appts = Appointment.objects.filter(patient=request.user).order_by('-appointment_date')
    return render(request, 'dashboard/patient/appointments.html', {
        'appointments': appts,
    })


@patient_required
def patient_medical_history(request):
    records = MedicalRecord.objects.filter(patient=request.user).order_by('-record_date')
    return render(request, 'dashboard/patient/medical_history.html', {
        'records': records,
    })


@patient_required
def patient_prescriptions(request):
    prescriptions = Prescription.objects.filter(patient=request.user).order_by('-issued_date')
    return render(request, 'dashboard/patient/prescriptions.html', {
        'prescriptions': prescriptions,
    })


@patient_required
def patient_billing(request):
    bills = Billing.objects.filter(patient=request.user).order_by('-created_at')
    total_due = sum(b.amount for b in bills if b.status in ('pending', 'overdue'))
    return render(request, 'dashboard/patient/billing.html', {
        'bills': bills,
        'total_due': total_due,
    })
