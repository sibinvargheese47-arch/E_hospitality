from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from dashboard.decorators import admin_required
from accounts.models import User
from core.models import Appointment, MedicalRecord, Prescription, Billing
from accounts.forms import UserCreationAdminForm


@admin_required
def admin_dashboard(request):
    total_patients = User.objects.filter(role='patient').count()
    total_doctors = User.objects.filter(role='doctor').count()
    today_appointments = Appointment.objects.filter(
        appointment_date__date__isnull=False
    ).count()
    pending_appointments = Appointment.objects.filter(status='pending').count()
    recent_appts = Appointment.objects.order_by('-created_at')[:5]

    dept_data = [
        {'label': 'Cardiology',    'val': 34, 'max': 40, 'color': '#1A4A35'},
        {'label': 'Radiology',     'val': 22, 'max': 40, 'color': '#1A3A6B'},
        {'label': 'Endocrinology', 'val': 18, 'max': 40, 'color': '#7C3D8F'},
        {'label': 'Emergency',     'val': 28, 'max': 40, 'color': '#6B1F35'},
        {'label': 'General OPD',   'val': 25, 'max': 40, 'color': '#B8892A'},
    ]
    for d in dept_data:
        d['pct'] = round(d['val'] / d['max'] * 100)

    return render(request, 'dashboard/admin/dashboard.html', {
        'total_patients': total_patients,
        'total_doctors': total_doctors,
        'today_appointments': today_appointments,
        'pending_appointments': pending_appointments,
        'recent_appts': recent_appts,
        'dept_data': dept_data,
    })


@admin_required
def admin_user_management(request):
    role_filter = request.GET.get('role', '')
    users = User.objects.all().order_by('role', 'first_name')
    if role_filter:
        users = users.filter(role=role_filter)

    form = None
    if request.method == 'POST':
        form = UserCreationAdminForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'User created successfully.')
            return redirect('admin_panel:user_management')
    else:
        form = UserCreationAdminForm()

    return render(request, 'dashboard/admin/user_management.html', {
        'users': users,
        'form': form,
        'role_filter': role_filter,
    })


@admin_required
def admin_appointments(request):
    appts = Appointment.objects.select_related('patient', 'doctor').order_by('-appointment_date')
    return render(request, 'dashboard/admin/appointments.html', {
        'appointments': appts,
    })


@admin_required
def admin_billing(request):
    bills = Billing.objects.select_related('patient').order_by('-created_at')
    total_revenue = sum(b.amount for b in bills if b.status == 'paid')
    total_pending = sum(b.amount for b in bills if b.status == 'pending')
    return render(request, 'dashboard/admin/billing.html', {
        'bills': bills,
        'total_revenue': total_revenue,
        'total_pending': total_pending,
    })


@admin_required
def admin_toggle_user(request, user_id):
    """Toggle a user's active status."""
    if request.method == 'POST':
        target = get_object_or_404(User, pk=user_id)
        if target != request.user:  # Can't deactivate yourself
            target.is_active = not target.is_active
            target.save()
            status = 'activated' if target.is_active else 'deactivated'
            messages.success(request, f'User {target.username} {status}.')
    return redirect('admin_panel:user_management')


@admin_required
def admin_facility(request):
    facility_data = [
        {'dept': 'Cardiology',    'rooms': 12, 'beds': 24, 'doctors': 8,  'status': 'High',     'status_class': 's-pending'},
        {'dept': 'Radiology',     'rooms': 6,  'beds': 10, 'doctors': 5,  'status': 'Normal',   'status_class': 's-confirmed'},
        {'dept': 'Endocrinology', 'rooms': 8,  'beds': 16, 'doctors': 6,  'status': 'Normal',   'status_class': 's-confirmed'},
        {'dept': 'Emergency',     'rooms': 15, 'beds': 30, 'doctors': 12, 'status': 'Critical', 'status_class': 's-cancelled'},
        {'dept': 'General OPD',   'rooms': 20, 'beds': 40, 'doctors': 10, 'status': 'Normal',   'status_class': 's-confirmed'},
        {'dept': 'Orthopaedics',  'rooms': 10, 'beds': 20, 'doctors': 7,  'status': 'Normal',   'status_class': 's-confirmed'},
    ]
    return render(request, 'dashboard/admin/facility.html', {
        'facility_data': facility_data,
    })
