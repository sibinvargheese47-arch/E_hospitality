from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages


def role_required(*roles):
    """Decorator to restrict access based on user role."""
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect('/accounts/login/')
            if request.user.role not in roles:
                # Redirect to their own dashboard — no cross-access
                return redirect(request.user.dashboard_url)
            return view_func(request, *args, **kwargs)
        return _wrapped
    return decorator


def patient_required(view_func):
    return role_required('patient')(view_func)


def admin_required(view_func):
    return role_required('admin')(view_func)


def doctor_required(view_func):
    return role_required('doctor')(view_func)
