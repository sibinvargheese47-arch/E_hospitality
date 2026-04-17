from django.urls import path
from dashboard import views_admin as v

app_name = 'admin_panel'

urlpatterns = [
    path('dashboard/',              v.admin_dashboard,      name='dashboard'),
    path('users/',                  v.admin_user_management, name='user_management'),
    path('facility/',               v.admin_facility,       name='facility'),
    path('appointments/',           v.admin_appointments,   name='appointments'),
    path('billing/',                v.admin_billing,        name='billing'),
    path('users/<int:user_id>/toggle/', v.admin_toggle_user, name='toggle_user'),
]
