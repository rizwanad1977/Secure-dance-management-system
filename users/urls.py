from django.urls import path

from .views import (
    artist_list,
    add_artist,
    role_based_redirect,
    admin_dashboard,
    coach_dashboard,
    artist_dashboard,
    profile,
    edit_profile,
    change_password,
    security_logs,
    # NOTE: login_view and verify_otp are registered in config/urls.py only
    # to avoid duplicate URL name conflicts
)

urlpatterns = [
    path('', artist_list, name='artist_list'),

    path('add/', add_artist, name='add_artist'),

    path('redirect/', role_based_redirect, name='role_redirect'),

    path('admin-dashboard/', admin_dashboard, name='admin_dashboard'),

    path('coach-dashboard/', coach_dashboard, name='coach_dashboard'),

    path('artist-dashboard/', artist_dashboard, name='artist_dashboard'),

    path('profile/', profile, name='profile'),

    # EDIT PROFILE
    path('profile/edit/', edit_profile, name='edit_profile'),

    # PASSWORD CHANGE
    path('change-password/', change_password, name='change_password'),

    # SECURITY LOGS
    path('security-logs/', security_logs, name='security_logs'),
]