from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from users.models import CustomUser
from attendance.models import Attendance
from injuries.models import Injury
from security.models import SecurityLog


@login_required
def reports_dashboard(request):

    context = {
        "total_artists": CustomUser.objects.count(),
        "total_attendance": Attendance.objects.count(),
        "total_injuries": Injury.objects.count(),
        "total_security_logs": SecurityLog.objects.count(),
    }

    return render(request, "reports_dashboard.html", context)