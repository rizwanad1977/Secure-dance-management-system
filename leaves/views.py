from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import LeaveRequest
from .forms import LeaveRequestForm
from users.decorators import allowed_roles


@login_required
def leave_list(request):
    """All roles see this — filtered by role."""
    if request.user.role == 'admin':
        leaves = LeaveRequest.objects.all().order_by('-created_at')
    elif request.user.role == 'coach':
        leaves = LeaveRequest.objects.all().order_by('-created_at')
    else:
        # Artist sees only their own
        leaves = LeaveRequest.objects.filter(
            artist=request.user
        ).order_by('-created_at')

    return render(request, 'leave_list.html', {'leaves': leaves})


@login_required
@allowed_roles(['artist'])
def apply_leave(request):
    """Artist applies for leave."""
    form = LeaveRequestForm(request.POST or None)

    if form.is_valid():
        leave = form.save(commit=False)
        leave.artist = request.user
        leave.save()
        messages.success(request, 'Leave request submitted successfully.')
        return redirect('leave_list')

    return render(request, 'apply_leave.html', {'form': form})


@login_required
@allowed_roles(['admin'])
def approve_leave(request, pk):
    """Admin approves a leave request."""
    leave = get_object_or_404(LeaveRequest, pk=pk)
    leave.status = 'Approved'
    leave.reviewed_by = request.user
    leave.admin_remarks = request.POST.get('admin_remarks', '')
    leave.save()
    messages.success(request, f'Leave approved for {leave.artist.username}.')
    return redirect('leave_list')


@login_required
@allowed_roles(['admin'])
def reject_leave(request, pk):
    """Admin rejects a leave request."""
    leave = get_object_or_404(LeaveRequest, pk=pk)
    leave.status = 'Rejected'
    leave.reviewed_by = request.user
    leave.admin_remarks = request.POST.get('admin_remarks', '')
    leave.save()
    messages.warning(request, f'Leave rejected for {leave.artist.username}.')
    return redirect('leave_list')
