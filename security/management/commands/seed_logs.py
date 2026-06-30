from django.core.management.base import BaseCommand
from security.utils import create_log
from users.models import CustomUser

class Command(BaseCommand):
    help = "Generate sample security log events"
    def handle(self, *args, **kwargs):
        admin = CustomUser.objects.filter(role="admin").first()
        coach = CustomUser.objects.filter(role="coach").first()
        artist = CustomUser.objects.filter(role="artist").first()
        events = [
            (admin, "LOGIN", "User logged in via OTP", "192.168.1.10"),
            (None, "LOGIN_FAILED", "Failed login for unknown user", "192.168.1.55"),
            (None, "LOGIN_FAILED", "Captcha failed", "192.168.1.55"),
            (coach, "LOGIN", "User logged in via OTP", "192.168.1.12"),
            (artist, "ACCESS_DENIED", "Permission denied", "192.168.1.20"),
            (coach, "LOGOUT", "User logged out", "192.168.1.12"),
            (admin, "PASSWORD_CHANGED", "Password changed successfully", "192.168.1.10"),
        ]
        for user, ev, desc, ip in events:
            create_log(user=user, event_type=ev, description=desc, ip_address=ip)
        self.stdout.write(self.style.SUCCESS("Sample security events created!"))
