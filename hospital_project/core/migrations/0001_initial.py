import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('accounts', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Appointment',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('appointment_date', models.DateTimeField()),
                ('department', models.CharField(max_length=100)),
                ('location', models.CharField(blank=True, max_length=100)),
                ('status', models.CharField(
                    choices=[
                        ('confirmed', 'Confirmed'),
                        ('pending', 'Pending'),
                        ('cancelled', 'Cancelled'),
                        ('completed', 'Completed'),
                    ],
                    default='pending',
                    max_length=20,
                )),
                ('notes', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('patient', models.ForeignKey(
                    limit_choices_to={'role': 'patient'},
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='patient_appointments',
                    to=settings.AUTH_USER_MODEL,
                )),
                ('doctor', models.ForeignKey(
                    limit_choices_to={'role': 'doctor'},
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='doctor_appointments',
                    to=settings.AUTH_USER_MODEL,
                )),
            ],
            options={
                'ordering': ['-appointment_date'],
            },
        ),
        migrations.CreateModel(
            name='MedicalRecord',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=200)),
                ('description', models.TextField()),
                ('record_date', models.DateField()),
                ('record_type', models.CharField(default='General', max_length=50)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('patient', models.ForeignKey(
                    limit_choices_to={'role': 'patient'},
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='medical_records',
                    to=settings.AUTH_USER_MODEL,
                )),
                ('doctor', models.ForeignKey(
                    blank=True,
                    limit_choices_to={'role': 'doctor'},
                    null=True,
                    on_delete=django.db.models.deletion.SET_NULL,
                    related_name='issued_records',
                    to=settings.AUTH_USER_MODEL,
                )),
            ],
            options={
                'ordering': ['-record_date'],
            },
        ),
        migrations.CreateModel(
            name='Prescription',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('medications', models.TextField(help_text='JSON list of medications')),
                ('instructions', models.TextField(blank=True)),
                ('pharmacy', models.CharField(blank=True, max_length=200)),
                ('status', models.CharField(
                    choices=[
                        ('sent', 'Sent'),
                        ('dispensed', 'Dispensed'),
                        ('cancelled', 'Cancelled'),
                    ],
                    default='sent',
                    max_length=20,
                )),
                ('issued_date', models.DateField(auto_now_add=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('patient', models.ForeignKey(
                    limit_choices_to={'role': 'patient'},
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='prescriptions',
                    to=settings.AUTH_USER_MODEL,
                )),
                ('doctor', models.ForeignKey(
                    limit_choices_to={'role': 'doctor'},
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='issued_prescriptions',
                    to=settings.AUTH_USER_MODEL,
                )),
            ],
            options={
                'ordering': ['-issued_date'],
            },
        ),
        migrations.CreateModel(
            name='Billing',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('description', models.CharField(max_length=300)),
                ('amount', models.DecimalField(decimal_places=2, max_digits=10)),
                ('due_date', models.DateField()),
                ('status', models.CharField(
                    choices=[
                        ('paid', 'Paid'),
                        ('pending', 'Pending'),
                        ('overdue', 'Overdue'),
                    ],
                    default='pending',
                    max_length=20,
                )),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('patient', models.ForeignKey(
                    limit_choices_to={'role': 'patient'},
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='bills',
                    to=settings.AUTH_USER_MODEL,
                )),
            ],
            options={
                'ordering': ['-created_at'],
            },
        ),
    ]
