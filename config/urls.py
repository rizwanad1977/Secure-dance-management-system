from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from .views import home, dashboard, logout_view, permission_denied_view
from users.views import login_view, verify_otp

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', home, name='home'),
    path('login/', login_view, name='login'),
    path('verify-otp/', verify_otp, name='verify_otp'),
    path('dashboard/', dashboard, name='dashboard'),
    path('logout/', logout_view, name='logout'),

    path('artists/', include('users.urls')),
    path('attendance/', include('attendance.urls')),
    path('injuries/', include('injuries.urls')),
    path('security/', include('security.urls')),
    path('reports/', include('reports.urls')),
    path('analytics/', include('analytics.urls')),
    path('leaves/', include('leaves.urls')),
    path('activities/', include('activities.urls')),
    path('training/', include('training.urls')),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler403 = 'config.views.permission_denied_view'