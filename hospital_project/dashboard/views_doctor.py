import json
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.http import JsonResponse
from dashboard.decorators import doctor_required
from accounts.models import User
from core.models import Appointment, Prescription, MedicalRecord


@doctor_required
def doctor_dashboard(request):
    user = request.user
    my_patients_ids = (
        Appointment.objects
        .filter(doctor=user)
        .values_list('patient_id', flat=True)
        .distinct()
    )
    total_patients = len(my_patients_ids)
    prescriptions_today = Prescription.objects.filter(
        doctor=user, issued_date__isnull=False
    ).count()
    today_appts = Appointment.objects.filter(
        doctor=user, status__in=['confirmed', 'pending']
    ).order_by('appointment_date')[:4]
    recent_rx = Prescription.objects.filter(doctor=user).order_by('-issued_date')[:3]
    critical_count = Appointment.objects.filter(doctor=user, status='cancelled').count()

    next_appt = (
        Appointment.objects
        .filter(doctor=user, status__in=['confirmed', 'pending'])
        .order_by('appointment_date')
        .first()
    )

    return render(request, 'dashboard/doctor/dashboard.html', {
        'total_patients': total_patients,
        'prescriptions_today': prescriptions_today,
        'today_appts': today_appts,
        'recent_rx': recent_rx,
        'critical_count': critical_count,
        'next_appt': next_appt,
    })


@doctor_required
def doctor_patients(request):
    user = request.user
    patient_ids = (
        Appointment.objects
        .filter(doctor=user)
        .values_list('patient_id', flat=True)
        .distinct()
    )
    patients = User.objects.filter(pk__in=patient_ids, role='patient')
    return render(request, 'dashboard/doctor/patients.html', {
        'patients': patients,
    })


@doctor_required
def doctor_schedule(request):
    appts = Appointment.objects.filter(
        doctor=request.user
    ).order_by('appointment_date')
    return render(request, 'dashboard/doctor/schedule.html', {
        'appointments': appts,
    })


@doctor_required
def doctor_eprescribe(request):
    user = request.user
    # Patients belonging to this doctor
    patient_ids = (
        Appointment.objects
        .filter(doctor=user)
        .values_list('patient_id', flat=True)
        .distinct()
    )
    patients = User.objects.filter(pk__in=patient_ids, role='patient')
    recent_rx = Prescription.objects.filter(doctor=user).order_by('-issued_date')[:5]

    if request.method == 'POST':
        patient_id = request.POST.get('patient')
        medications_raw = request.POST.get('medications', '')
        instructions = request.POST.get('instructions', '')
        pharmacy = request.POST.get('pharmacy', '')

        if patient_id and medications_raw:
            med_list = [m.strip() for m in medications_raw.split(',') if m.strip()]
            Prescription.objects.create(
                patient_id=patient_id,
                doctor=user,
                medications=json.dumps(med_list),
                instructions=instructions,
                pharmacy=pharmacy,
                status='sent',
            )
            messages.success(request, 'Prescription sent successfully.')
            return redirect('doctor_panel:eprescribe')

    return render(request, 'dashboard/doctor/eprescribe.html', {
        'patients': patients,
        'recent_rx': recent_rx,
        'pharmacies': [
            'Apollo Pharmacy, Kollam',
            'MedPlus, Kottarakkara',
            "Patient's preferred pharmacy",
        ],
    })
