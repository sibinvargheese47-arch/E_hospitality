from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = [
        ('patient', 'Patient'),
        ('admin', 'Admin'),
        ('doctor', 'Doctor'),
    ]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='patient')
    phone = models.CharField(max_length=20, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.role})"

    @property
    def is_patient(self):
        return self.role == 'patient'

    @property
    def is_admin_user(self):
        return self.role == 'admin'

    @property
    def is_doctor(self):
        return self.role == 'doctor'

    @property
    def dashboard_url(self):
        urls = {
            'patient': '/patient/dashboard/',
            'admin': '/admin-panel/dashboard/',
            'doctor': '/doctor/dashboard/',
        }
        return urls.get(self.role, '/')
