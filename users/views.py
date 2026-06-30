import random
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.core.mail import send_mail
from django.utils import timezone
from datetime import timedelta

from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash

from .models import CustomUser, OTPModel
from .forms import ArtistForm, ProfileEditForm
from .decorators import allowed_roles
from .utils import generate_otp

from attendance.models import Attendance
from injuries.models import Injury
from security.models import SecurityLog
from security.utils import create_log


# =========================
# LOGIN VIEW (OTP LOGIN)
# =========================
def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:

            # BUG FIX: generate_otp no longer saves ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â save exactly once here
            otp = generate_otp(user)
            OTPModel.objects.create(user=user, otp=otp)

            send_mail(
                "Your OTP Code",
                f"Your OTP is {otp}",
                "system@sdms.com",
                [user.email],
                fail_silently=False,
            )

            request.session['otp_user_id'] = user.id
            return redirect('verify_otp')

        else:
            create_log(
                user=None,
                event_type='LOGIN_FAILED',
                description=f'Failed login for {username}',
                ip_address=request.META.get('REMOTE_ADDR')
            )

    a, b = random.randint(1, 9), random.randint(1, 9)
    request.session["captcha_answer"] = a + b
    return render(request, 'login.html', {"captcha_q": f"{a} + {b}"})


# =========================
# VERIFY OTP VIEW
# =========================
def verify_otp(request):

    if request.method == "POST":

        otp_input = request.POST.get("otp")
        user_id = request.session.get('otp_user_id')

        if user_id:

            # BUG FIX: only accept OTPs created in last 10 minutes
            cutoff = timezone.now() - timedelta(minutes=3)

            otp_obj = OTPModel.objects.filter(
                user_id=user_id,
                otp=otp_input,
                created_at__gte=cutoff
            ).order_by('-created_at').first()

            if otp_obj:

                user = CustomUser.objects.get(id=user_id)
                login(request, user, backend='django.contrib.auth.backends.ModelBackend')

                # BUG FIX: delete OTP after use so it can't be reused
                otp_obj.delete()
                # Also clean up any old OTPs for this user
                OTPModel.objects.filter(user_id=user_id).delete()

                del request.session['otp_user_id']

                create_log(
                    user=user,
                    event_type='LOGIN',
                    description='User logged in via OTP',
                    ip_address=request.META.get('REMOTE_ADDR')
                )

                return redirect('role_redirect')

    return render(request, 'verify_otp.html')


# =========================
# DASHBOARD
# =========================
@login_required
def dashboard(request):

    context = {
        "total_artists": CustomUser.objects.filter(role='artist').count(),
        "attendance_count": Attendance.objects.count(),
        "injury_count": Injury.objects.count(),
        "security_count": SecurityLog.objects.count(),
        "recent_attendance": Attendance.objects.all().order_by('-date')[:5],
        "recent_injuries": Injury.objects.all().order_by('-date_reported')[:5],
        "recent_logs": SecurityLog.objects.all().order_by('-timestamp')[:5],
    }

    return render(request, 'dashboard.html', context)


# =========================
# ARTIST LIST
# =========================
@login_required
def artist_list(request):

    query = request.GET.get('q', '').strip()
    role = request.GET.get('role', '').strip()

    artists = CustomUser.objects.all()

    if query:
        artists = artists.filter(
            Q(username__icontains=query) |
            Q(email__icontains=query)
        )

    if role:
        artists = artists.filter(role=role)

    return render(request, 'artist_list.html', {
        'artists': artists,
        'query': query,
        'role': role
    })


# =========================
# ADD ARTIST (ADMIN ONLY)
# =========================
@login_required
@allowed_roles(['admin'])
def add_artist(request):

    form = ArtistForm(request.POST or None)

    if form.is_valid():
        # BUG FIX: set a usable password so artist can actually log in
        user = form.save(commit=False)
        raw_password = request.POST.get('password', '')
        if raw_password:
            user.set_password(raw_password)
        else:
            # Set unusable password ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â admin must reset later
            user.set_unusable_password()
        user.save()
        return redirect('artist_list')

    return render(request, 'add_artist.html', {'form': form})


# =========================
# ROLE REDIRECT
# =========================
@login_required
def role_based_redirect(request):

    role = request.user.role

    if role == 'admin':
        return redirect('admin_dashboard')
    elif role == 'coach':
        return redirect('coach_dashboard')
    elif role == 'artist':
        return redirect('artist_dashboard')

    return redirect('login')


# =========================
# DASHBOARDS
# =========================
@login_required
@allowed_roles(['admin'])
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')


@login_required
@allowed_roles(['coach'])
def coach_dashboard(request):
    return render(request, 'coach_dashboard.html')


@login_required
@allowed_roles(['artist'])
def artist_dashboard(request):
    return render(request, 'artist_dashboard.html')


# =========================
# USER PROFILE
# =========================
@login_required
def profile(request):
    return render(request, 'profile.html')


# =========================
# EDIT PROFILE
# =========================
@login_required
def edit_profile(request):

    form = ProfileEditForm(request.POST or None, instance=request.user)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Profile updated successfully.')
        return redirect('profile')

    return render(request, 'edit_profile.html', {'form': form})


# =========================
# CHANGE PASSWORD
# =========================
@login_required
def change_password(request):

    if request.method == 'POST':

        form = PasswordChangeForm(user=request.user, data=request.POST)

        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)

            create_log(
                user=request.user,
                event_type='PASSWORD_CHANGED',
                description='Password changed successfully',
                ip_address=request.META.get('REMOTE_ADDR')
            )

            messages.success(request, 'Your password was changed successfully.')
            return redirect('profile')

    else:
        form = PasswordChangeForm(user=request.user)

    return render(request, 'change_password.html', {'form': form})


# =========================
# SECURITY LOGS PAGE
# =========================
@login_required
@allowed_roles(['admin'])
def security_logs(request):
    logs = SecurityLog.objects.all().order_by('-timestamp')
    return render(request, 'security_logs.html', {'logs': logs})
