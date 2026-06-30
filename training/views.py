from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from users.decorators import allowed_roles
from .models import PerformanceRecord
from .forms import PerformanceForm

@login_required
@allowed_roles(["admin", "coach"])
def performance_list(request):
    records = PerformanceRecord.objects.select_related("artist").order_by("-date")
    return render(request, "performance_list.html", {"records": records})

@login_required
@allowed_roles(["coach"])
def add_performance(request):
    form = PerformanceForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        record = form.save(commit=False)
        record.recorded_by = request.user
        record.save()
        messages.success(request, "Performance record saved.")
        return redirect("performance_list")
    return render(request, "add_performance.html", {"form": form})
