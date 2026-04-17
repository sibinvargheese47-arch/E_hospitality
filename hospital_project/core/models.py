from django.db import models
from accounts.models import User


class Appointment(models.Model):
    STATUS_CHOICES = [
        ('confirmed', 'Confirmed'),
        ('pending', 'Pending'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ]

    patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='patient_appointments',
                                limit_choices_to={'role': 'patient'})
    doctor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='doctor_appointments',
                               limit_choices_to={'role': 'doctor'})
    appointment_date = models.DateTimeField()
    department = models.CharField(max_length=100)
    location = models.CharField(max_length=100, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-appointment_date']

    def __str__(self):
        return f"{self.patient} → {self.doctor} on {self.appointment_date.strftime('%d %b %Y %H:%M')}"

    @property
    def status_class(self):
        return {
            'confirmed': 's-confirmed',
            'pending': 's-pending',
            'cancelled': 's-cancelled',
            'completed': 's-confirmed',
        }.get(self.status, 's-pending')


class MedicalRecord(models.Model):
    patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='medical_records',
                                limit_choices_to={'role': 'patient'})
    doctor = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True,
                               related_name='issued_records', limit_choices_to={'role': 'doctor'})
    title = models.CharField(max_length=200)
    description = models.TextField()
    record_date = models.DateField()
    record_type = models.CharField(max_length=50, default='General')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-record_date']

    def __str__(self):
        return f"{self.patient} — {self.title} ({self.record_date})"


class Prescription(models.Model):
    STATUS_CHOICES = [
        ('sent', 'Sent'),
        ('dispensed', 'Dispensed'),
        ('cancelled', 'Cancelled'),
    ]

    patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='prescriptions',
                                limit_choices_to={'role': 'patient'})
    doctor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='issued_prescriptions',
                               limit_choices_to={'role': 'doctor'})
    medications = models.TextField(help_text='JSON list of medications')
    instructions = models.TextField(blank=True)
    pharmacy = models.CharField(max_length=200, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='sent')
    issued_date = models.DateField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-issued_date']

    def __str__(self):
        return f"Rx: {self.patient} by Dr. {self.doctor} — {self.issued_date}"

    @property
    def medications_list(self):
        import json
        try:
            return json.loads(self.medications)
        except Exception:
            return [self.medications]


class Billing(models.Model):
    STATUS_CHOICES = [
        ('paid', 'Paid'),
        ('pending', 'Pending'),
        ('overdue', 'Overdue'),
    ]

    patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bills',
                                limit_choices_to={'role': 'patient'})
    description = models.CharField(max_length=300)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    due_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.patient} — ₹{self.amount} ({self.status})"

    @property
    def status_class(self):
        return {
            'paid': 's-confirmed',
            'pending': 's-pending',
            'overdue': 's-cancelled',
        }.get(self.status, 's-pending')
