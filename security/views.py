from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from reportlab.pdfgen import canvas

from .models import SecurityLog
from users.decorators import allowed_roles


@login_required
@allowed_roles(['admin'])
def security_logs(request):
    logs = SecurityLog.objects.all().order_by('-timestamp')
    return render(request, 'security_logs.html', {'logs': logs})


@login_required
@allowed_roles(['admin'])
def security_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="security_audit.pdf"'
    p = canvas.Canvas(response)
    p.drawString(100, 800, "Security Audit Report")
    logs = SecurityLog.objects.all()
    y = 760
    for log in logs:
        p.drawString(100, y, f"{log.user} | {log.event_type}")
        y -= 20
    p.save()
    return response
