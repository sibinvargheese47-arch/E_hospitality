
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
