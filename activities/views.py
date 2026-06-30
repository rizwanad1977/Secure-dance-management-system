from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from users.decorators import allowed_roles
from .models import Activity
from .forms import ActivityForm

@login_required
def activity_list(request):
    activities = Activity.objects.all().order_by("-event_date")
    return render(request, "activity_list.html", {"activities": activities})

@login_required
@allowed_roles(["admin"])
def add_activity(request):
    form = ActivityForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        activity = form.save(commit=False)
        activity.created_by = request.user
        activity.save()
        messages.success(request, "Activity created successfully.")
        return redirect("activity_list")
    return render(request, "add_activity.html", {"form": form})

@login_required
@allowed_roles(["admin"])
def edit_activity(request, pk):
    activity = get_object_or_404(Activity, pk=pk)
    form = ActivityForm(request.POST or None, instance=activity)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Activity updated successfully.")
        return redirect("activity_list")
    return render(request, "add_activity.html", {"form": form, "edit": True})

@login_required
@allowed_roles(["admin"])
def delete_activity(request, pk):
    activity = get_object_or_404(Activity, pk=pk)
    activity.delete()
    messages.success(request, "Activity deleted.")
    return redirect("activity_list")
