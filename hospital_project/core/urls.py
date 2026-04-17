from django.urls import path
from django.shortcuts import redirect
from django.http import HttpResponseNotFound
from django.template import loader


def root_redirect(request):
    if request.user.is_authenticated:
        return redirect(request.user.dashboard_url)
    return redirect('/accounts/login/')


def custom_404(request, exception=None):
    """Friendly 404 — redirect authenticated users to their dashboard, others to login."""
    if request.user.is_authenticated:
        return redirect(request.user.dashboard_url)
    return redirect('/accounts/login/')


urlpatterns = [
    path('', root_redirect, name='root'),
]
