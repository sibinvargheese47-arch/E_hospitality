from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods

from .forms import LoginForm
from .models import User


@require_http_methods(["GET", "POST"])
def login_view(request):
    """Handle login for all roles. Redirects authenticated users to their dashboard."""
    if request.user.is_authenticated:
        return redirect(request.user.dashboard_url)

    error = None
    selected_role = request.POST.get('role', request.GET.get('role', 'patient'))
    if selected_role not in ('patient', 'admin', 'doctor'):
        selected_role = 'patient'

    if request.method == 'POST':
        username_or_email = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        role = request.POST.get('role', 'patient')

        if not username_or_email:
            error = 'Please enter your email.'
        elif not password:
            error = 'Please enter your password.'
        else:
            # Try email lookup first, then username
            user = None
            try:
                u = User.objects.get(email__iexact=username_or_email)
                user = authenticate(request, username=u.username, password=password)
            except User.DoesNotExist:
                user = authenticate(request, username=username_or_email, password=password)

            if user is not None:
                if user.role == role:
                    login(request, user)
                    # Role-based redirect — never cross-access
                    return redirect(user.dashboard_url)
                else:
                    error = f'This account is not registered as a {role}. Please select the correct role.'
            else:
                error = 'Invalid credentials. Please check and try again.'

        selected_role = role  # Keep tab on error

    # Demo credentials context for display
    demo_creds = {
        'patient': {'email': 'patient@ehospital.com', 'password': 'Patient@123'},
        'admin':   {'email': 'admin@ehospital.com',   'password': 'Admin@456'},
        'doctor':  {'email': 'doctor@ehospital.com',  'password': 'Doctor@789'},
    }

    return render(request, 'accounts/login.html', {
        'error': error,
        'selected_role': selected_role,
        'demo_creds': demo_creds,
    })


@login_required
def logout_view(request):
    logout(request)
    return redirect('/accounts/login/')


@login_required
def profile_view(request):
    return render(request, 'accounts/profile.html', {'user': request.user})
