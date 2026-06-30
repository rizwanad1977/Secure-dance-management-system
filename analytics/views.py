from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from attendance.models import Attendance
from injuries.models import Injury
from security.models import SecurityLog


# BUG FIX: analytics was missing @login_required — anyone could access it
@login_required
def analytics_dashboard(request):

    attendance_present = Attendance.objects.filter(status='Present').count()
    attendance_absent = Attendance.objects.filter(status='Absent').count()

    low_injuries = Injury.objects.filter(severity='Low').count()
    medium_injuries = Injury.objects.filter(severity='Medium').count()
    high_injuries = Injury.objects.filter(severity='High').count()

    login_logs = SecurityLog.objects.filter(event_type='LOGIN').count()
    denied_logs = SecurityLog.objects.filter(event_type='ACCESS_DENIED').count()

    context = {
        'attendance_present': attendance_present,
        'attendance_absent': attendance_absent,
        'low_injuries': low_injuries,
        'medium_injuries': medium_injuries,
        'high_injuries': high_injuries,
        'login_logs': login_logs,
        'denied_logs': denied_logs,
    }

    return render(request, 'analytics_dashboard.html', context)
