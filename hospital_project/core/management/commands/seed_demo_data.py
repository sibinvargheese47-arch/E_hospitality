"""
Management command: python manage.py seed_demo_data

Creates the three demo users and sample appointments, prescriptions, and bills
so the dashboards have live data on first run.
"""
import json
from datetime import date, timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone
from accounts.models import User
from core.models import Appointment, MedicalRecord, Prescription, Billing


class Command(BaseCommand):
    help = 'Seed demo users and sample hospital data'

    def handle(self, *args, **options):
        self.stdout.write('🏥  Seeding E-Hospitality demo data...\n')

        # ── USERS ────────────────────────────────
        patient = self._create_user(
            username='patient',
            email='patient@ehospital.com',
            password='Patient@123',
            role='patient',
            first_name='Arjun',
            last_name='Kumar',
            phone='+91 98001 11111',
            dob=date(1982, 4, 14),
        )

        admin = self._create_user(
            username='admin',
            email='admin@ehospital.com',
            password='Admin@456',
            role='admin',
            first_name='Priya',
            last_name='Menon',
            phone='+91 98002 22222',
        )

        doctor = self._create_user(
            username='doctor',
            email='doctor@ehospital.com',
            password='Doctor@789',
            role='doctor',
            first_name='Deepa',
            last_name='Sharma',
            phone='+91 98003 33333',
        )

        # ── APPOINTMENTS ─────────────────────────
        now = timezone.now()
        appts_data = [
            dict(patient=patient, doctor=doctor, appointment_date=now + timedelta(days=5, hours=2),
                 department='Cardiology', location='Block A', status='confirmed',
                 notes='Routine check — Diabetes + BP review'),
            dict(patient=patient, doctor=doctor, appointment_date=now - timedelta(days=35),
                 department='Cardiology', location='Block A', status='completed',
                 notes='Echo and stress test'),
            dict(patient=patient, doctor=doctor, appointment_date=now + timedelta(days=23),
                 department='Endocrinology', location='OPD', status='pending',
                 notes='HbA1c review'),
        ]
        for d in appts_data:
            Appointment.objects.get_or_create(
                patient=d['patient'], doctor=d['doctor'],
                appointment_date=d['appointment_date'],
                defaults=d,
            )
        self.stdout.write(f'  ✓ {len(appts_data)} appointments')

        # ── MEDICAL RECORDS ───────────────────────
        records_data = [
            dict(patient=patient, doctor=doctor, title='Cardiology Consultation',
                 description='Echo and stress test — mild hypertension noted. BP: 132/84.',
                 record_date=date(2026, 4, 9), record_type='Consultation'),
            dict(patient=patient, doctor=doctor, title='Diabetes Review',
                 description='HbA1c: 7.4%. Metformin dosage maintained at 500mg twice daily.',
                 record_date=date(2026, 2, 28), record_type='Review'),
            dict(patient=patient, doctor=doctor, title='Annual Health Checkup',
                 description='Full panel blood work. Lipid profile slightly elevated. Advised dietary changes.',
                 record_date=date(2026, 1, 10), record_type='Annual'),
        ]
        for d in records_data:
            MedicalRecord.objects.get_or_create(
                patient=d['patient'], title=d['title'], record_date=d['record_date'],
                defaults=d,
            )
        self.stdout.write(f'  ✓ {len(records_data)} medical records')

        # ── PRESCRIPTIONS ─────────────────────────
        rx_data = [
            dict(patient=patient, doctor=doctor,
                 medications=json.dumps(['Metformin 500mg', 'Amlodipine 5mg', 'Rosuvastatin 10mg', 'Aspirin 75mg']),
                 instructions='Metformin 2x daily with meals. Amlodipine 1x morning. Rosuvastatin 1x night. Aspirin 1x morning.',
                 pharmacy='Apollo Pharmacy, Kollam', status='sent'),
            dict(patient=patient, doctor=doctor,
                 medications=json.dumps(['Bisoprolol 5mg']),
                 instructions='1x daily, morning.',
                 pharmacy='MedPlus, Kottarakkara', status='dispensed'),
        ]
        for d in rx_data:
            Prescription.objects.get_or_create(
                patient=d['patient'], doctor=d['doctor'], pharmacy=d['pharmacy'],
                defaults=d,
            )
        self.stdout.write(f'  ✓ {len(rx_data)} prescriptions')

        # ── BILLING ───────────────────────────────
        bills_data = [
            dict(patient=patient, description='Cardiology Consultation — Apr 9',
                 amount=1200, due_date=date(2026, 5, 1), status='pending'),
            dict(patient=patient, description='Lab Tests (HbA1c, Lipid Panel)',
                 amount=1200, due_date=date(2026, 5, 1), status='pending'),
            dict(patient=patient, description='Echocardiogram — Feb 28',
                 amount=3500, due_date=date(2026, 3, 15), status='paid'),
            dict(patient=patient, description='Annual Health Checkup — Jan 10',
                 amount=2800, due_date=date(2026, 1, 25), status='paid'),
        ]
        for d in bills_data:
            Billing.objects.get_or_create(
                patient=d['patient'], description=d['description'],
                defaults=d,
            )
        self.stdout.write(f'  ✓ {len(bills_data)} billing records')

        self.stdout.write('\n✅  Demo data seeded successfully!\n')
        self.stdout.write('─' * 50)
        self.stdout.write('\n  Login credentials:\n')
        self.stdout.write('  Patient  →  patient@ehospital.com / Patient@123')
        self.stdout.write('  Admin    →  admin@ehospital.com   / Admin@456')
        self.stdout.write('  Doctor   →  doctor@ehospital.com  / Doctor@789\n')

    def _create_user(self, username, email, password, role,
                     first_name='', last_name='', phone='', dob=None):
        user, created = User.objects.get_or_create(
            email=email,
            defaults=dict(
                username=username,
                role=role,
                first_name=first_name,
                last_name=last_name,
                phone=phone,
                date_of_birth=dob,
                is_staff=(role == 'admin'),
                is_superuser=(role == 'admin'),
            ),
        )
        if created:
            user.set_password(password)
            user.save()
            self.stdout.write(f'  ✓ Created {role}: {email}')
        else:
            self.stdout.write(f'  · Exists  {role}: {email}')
        return user
