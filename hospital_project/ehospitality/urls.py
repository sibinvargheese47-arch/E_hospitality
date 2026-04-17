from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect

def _fallback(request, path=''):
    """Catch-all: redirect to dashboard or login for any unknown URL."""
    if request.user.is_authenticated:
        return redirect(request.user.dashboard_url)
    return redirect('/accounts/login/')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('patient/', include('dashboard.urls.patient_urls')),
    path('doctor/', include('dashboard.urls.doctor_urls')),
    path('admin-panel/', include('dashboard.urls.admin_urls')),
    path('', include('core.urls')),
    # Catch-all — must be LAST. Handles stale links like /doctors/, /old-app/, etc.
    re_path(r'^.*$', _fallback, name='catchall'),
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Also used when DEBUG=False
handler404 = 'ehospitality.urls._fallback'
