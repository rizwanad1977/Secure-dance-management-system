from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from users.models import CustomUser
from attendance.models import Attendance
from injuries.models import Injury
from leaves.models import LeaveRequest
from security.models import SecurityLog
from security.utils import create_log


def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'home.html')


@login_required
def dashboard(request):
    role = request.user.role

    # ---------- ADMIN ----------
    if role == 'admin':
        context = {
            'total_artists': CustomUser.objects.filter(role='artist').count(),
            'attendance_count': Attendance.objects.count(),
            'pending_leaves': LeaveRequest.objects.filter(status='Pending').count(),
            'injury_count': Injury.objects.count(),
            'security_count': SecurityLog.objects.count(),
            'recent_attendance': Attendance.objects.select_related('artist').order_by('-date')[:5],
            'recent_injuries': Injury.objects.select_related('artist').order_by('-date_reported')[:5],
            'recent_logs': SecurityLog.objects.select_related('user').order_by('-timestamp')[:5],
        }
        return render(request, 'dashboards/admin_dashboard.html', context)

    # ---------- COACH ----------
    if role == 'coach':
        context = {
            'pending_injuries': Injury.objects.select_related('artist')
                .filter(status='Under Treatment').order_by('-date_reported')[:8],
            'pending_injury_count': Injury.objects.filter(status='Under Treatment').count(),
            'recent_attendance': Attendance.objects.select_related('artist').order_by('-date')[:8],
            'total_artists': CustomUser.objects.filter(role='artist').count(),
            'attendance_count': Attendance.objects.count(),
        }
        return render(request, 'dashboards/coach_dashboard.html', context)

    # ---------- ARTIST (own data only) ----------
    me = request.user
    context = {
        'my_attendance': Attendance.objects.filter(artist=me).order_by('-date')[:8],
        'my_injuries': Injury.objects.filter(artist=me).order_by('-date_reported')[:8],
        'my_leaves': LeaveRequest.objects.filter(artist=me).order_by('-created_at')[:8],
        'present_count': Attendance.objects.filter(artist=me, status='Present').count(),
        'absent_count': Attendance.objects.filter(artist=me, status='Absent').count(),
        'active_injuries': Injury.objects.filter(artist=me, status='Under Treatment').count(),
        'pending_leaves': LeaveRequest.objects.filter(artist=me, status='Pending').count(),
    }
    return render(request, 'dashboards/artist_dashboard.html', context)


def logout_view(request):
    if request.user.is_authenticated:
        create_log(
            user=request.user,
            event_type='LOGOUT',
            description='User logged out',
            ip_address=request.META.get('REMOTE_ADDR')
        )
    logout(request)
    return redirect('login')


def permission_denied_view(request, exception):
    create_log(
        user=request.user if request.user.is_authenticated else None,
        event_type='ACCESS_DENIED',
        description='Permission denied',
        ip_address=request.META.get('REMOTE_ADDR')
    )
    return render(request, '403.html', status=403)
