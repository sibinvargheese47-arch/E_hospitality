# 🏥 E-Hospitality — Django Healthcare Suite

A fully functional, production-ready Django project converted from `hospital_premium.html`.

---

## Quick Start

```bash
cd ehospitality_project_v2
bash setup.sh
```

Then open **http://127.0.0.1:8000/**

---

## Demo Credentials

| Role    | Email                    | Password     |
|---------|--------------------------|--------------|
| Patient | patient@ehospital.com    | Patient@123  |
| Admin   | admin@ehospital.com      | Admin@456    |
| Doctor  | doctor@ehospital.com     | Doctor@789   |

---

## Project Structure

```
ehospitality_project/
│
├── manage.py
├── requirements.txt
├── setup.sh                    ← One-command setup
│
├── ehospitality/               ← Django project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── accounts/                   ← Auth & custom User model
│   ├── models.py               ← Custom User with role field
│   ├── views.py                ← login_view, logout_view
│   ├── forms.py                ← LoginForm, UserCreationAdminForm
│   ├── urls.py                 ← /accounts/login/, /accounts/logout/
│   └── admin.py
│
├── core/                       ← Shared models
│   ├── models.py               ← Appointment, MedicalRecord, Prescription, Billing
│   ├── urls.py                 ← Root redirect
│   └── management/commands/
│       └── seed_demo_data.py   ← Demo data seeder
│
├── dashboard/                  ← Role-based dashboards
│   ├── decorators.py           ← @patient_required, @admin_required, @doctor_required
│   ├── views_patient.py        ← Patient views
│   ├── views_admin.py          ← Admin views
│   ├── views_doctor.py         ← Doctor views
│   └── urls/
│       ├── patient_urls.py     ← /patient/...
│       ├── admin_urls.py       ← /admin-panel/...
│       └── doctor_urls.py      ← /doctor/...
│
├── static/
│   ├── css/main.css            ← Full luxury stylesheet
│   └── js/main.js              ← Animations, UX helpers
│
└── templates/
    ├── base.html
    ├── accounts/
    │   └── login.html          ← 3-role login screen
    └── dashboard/
        ├── base_dashboard.html ← Sidebar shell
        ├── patient/            ← 5 patient pages
        ├── admin/              ← 4 admin pages
        └── doctor/             ← 4 doctor pages
```

---

## URL Routes

| URL                         | View                   | Access      |
|-----------------------------|------------------------|-------------|
| `/`                         | Root redirect          | Any         |
| `/accounts/login/`          | login_view             | Anonymous   |
| `/accounts/logout/`         | logout_view            | Logged in   |
| `/patient/dashboard/`       | patient_dashboard      | Patient     |
| `/patient/appointments/`    | patient_appointments   | Patient     |
| `/patient/history/`         | patient_medical_history| Patient     |
| `/patient/prescriptions/`   | patient_prescriptions  | Patient     |
| `/patient/billing/`         | patient_billing        | Patient     |
| `/admin-panel/dashboard/`   | admin_dashboard        | Admin       |
| `/admin-panel/users/`       | admin_user_management  | Admin       |
| `/admin-panel/appointments/`| admin_appointments     | Admin       |
| `/admin-panel/billing/`     | admin_billing          | Admin       |
| `/doctor/dashboard/`        | doctor_dashboard       | Doctor      |
| `/doctor/patients/`         | doctor_patients        | Doctor      |
| `/doctor/schedule/`         | doctor_schedule        | Doctor      |
| `/doctor/prescribe/`        | doctor_eprescribe      | Doctor      |

---

## Security

- Custom `role_required` decorator enforces per-role access
- Cross-role access is silently redirected to the user's own dashboard
- `@login_required` wraps all dashboard views
- CSRF protection on all POST forms
- Passwords stored with Django's PBKDF2 + SHA256 hashing

---

## Models

### `accounts.User` (Custom AbstractUser)
- `role`: CharField — `patient` | `admin` | `doctor`
- `phone`: CharField
- `date_of_birth`: DateField
- Properties: `is_patient`, `is_admin_user`, `is_doctor`, `dashboard_url`

### `core.Appointment`
- patient → User(role=patient)
- doctor → User(role=doctor)
- appointment_date, department, location, status, notes

### `core.MedicalRecord`
- patient, doctor, title, description, record_date, record_type

### `core.Prescription`
- patient, doctor, medications (JSON), instructions, pharmacy, status

### `core.Billing`
- patient, description, amount, due_date, status

---

## Manual Setup (without setup.sh)

```bash
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py makemigrations accounts core
python manage.py migrate
python manage.py seed_demo_data   # Creates demo users + data
python manage.py runserver
```

---

## Production Checklist

- [ ] Change `SECRET_KEY` in settings.py (use environment variable)
- [ ] Set `DEBUG = False`
- [ ] Set `ALLOWED_HOSTS` to your domain
- [ ] Configure PostgreSQL instead of SQLite
- [ ] Run `collectstatic` and serve `/staticfiles/` via nginx
- [ ] Use `gunicorn` or `uvicorn` as WSGI server
- [ ] Enable HTTPS and set `SECURE_SSL_REDIRECT = True`

---

## Troubleshooting

### "No Doctor matches the given query" or other 404 errors
This happens when a **stale `db.sqlite3`** from a previous project version is present.

**Fix — delete the old database and start fresh:**
```powershell
# In the project folder:
del db.sqlite3
python manage.py migrate
python manage.py seed_demo_data
python manage.py runserver
```

Any unknown URL (e.g. `/doctors/`) is now automatically redirected to your dashboard or login page.
