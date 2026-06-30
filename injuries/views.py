from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from reportlab.pdfgen import canvas

from .models import Injury
from .forms import InjuryForm
from users.decorators import allowed_roles


@login_required
def injury_list(request):

    injuries = Injury.objects.all().order_by('-date_reported')

    return render(
        request,
        'injury_list.html',
        {'injuries': injuries}
    )


@login_required
@allowed_roles(['admin', 'coach', 'artist'])
def add_injury(request):

    form = InjuryForm(request.POST or None, request.FILES or None)

    if form.is_valid():
        form.save()
        return redirect('injury_list')

    return render(
        request,
        'add_injury.html',
        {'form': form}
    )


@login_required
def injury_pdf(request):

    response = HttpResponse(
        content_type='application/pdf'
    )

    response['Content-Disposition'] = (
        'attachment; filename="injury_report.pdf"'
    )

    p = canvas.Canvas(response)

    p.drawString(
        100,
        800,
        "Injury Report"
    )

    injuries = Injury.objects.all()

    y = 760

    for injury in injuries:

        p.drawString(
            100,
            y,
            f"{injury.artist.username} | {injury.injury_name}"
        )

        y -= 20

    p.save()

    return response