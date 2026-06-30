from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
from datetime import date
from reportlab.pdfgen import canvas

from .models import Attendance
from users.models import CustomUser
from users.decorators import allowed_roles


@login_required
def attendance_list(request):
    if request.user.role == 'artist':
        records = Attendance.objects.filter(artist=request.user).order_by('-date')
    else:
        records = Attendance.objects.all().order_by('-date')
    return render(request, 'attendance_list.html', {'records': records})


@login_required
@allowed_roles(['admin', 'coach'])
def add_attendance(request):
    if request.method == 'POST':
        artist_id = request.POST.get('artist')
        d = request.POST.get('date')
        status = request.POST.get('status')
        remarks = request.POST.get('remarks', '')

        # Block future dates
        if d and d > date.today().isoformat():
            messages.error(request, 'You cannot mark attendance for a future date.')
        elif artist_id and d and status:
            Attendance.objects.create(
                artist_id=artist_id, date=d, status=status, remarks=remarks
            )
            return redirect('attendance_list')

    artists = CustomUser.objects.filter(role='artist').exclude(username__icontains='demo').order_by('username')
    return render(request, 'add_attendance.html', {
        'artists': artists,
        'today': date.today().isoformat(),
    })


@login_required
def attendance_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="attendance_report.pdf"'
    p = canvas.Canvas(response)
    p.drawString(100, 800, "Attendance Report")
    if request.user.role == 'artist':
        records = Attendance.objects.filter(artist=request.user)
    else:
        records = Attendance.objects.all()
    y = 760
    for record in records:
        p.drawString(100, y, f"{record.artist.username} | {record.date} | {record.status}")
        y -= 20
    p.save()
    return response
