from django.core.management.base import BaseCommand
from users.models import CustomUser

class Command(BaseCommand):
    help = "Fill demo profile details"

    def handle(self, *args, **kwargs):
        data = {
            "artist1": ("Maya", "Sharma", "07700 900123", 19, "Contemporary Dance", "Raj Sharma - 07700 900456"),
            "coach1":  ("David", "Lee", "07700 900200", 34, "Ballet Coach", "Anna Lee - 07700 900201"),
            "maya_d":  ("Maya", "Davies", "07700 900300", 16, "Hip Hop", "Sara Davies - 07700 900301"),
            "leo_k":   ("Leo", "Kovac", "07700 900400", 22, "Jazz", "Ivan Kovac - 07700 900401"),
            "sara_p":  ("Sara", "Patel", "07700 900500", 25, "Salsa", "Ravi Patel - 07700 900501"),
            "admin":   ("System", "Admin", "07700 900000", 40, "Administrator", "Office - 07700 900001"),
        }
        for uname, (fn, ln, ph, age, spec, ec) in data.items():
            u = CustomUser.objects.filter(username=uname).first()
            if u:
                u.first_name = fn
                u.last_name = ln
                u.phone = ph
                u.age = age
                u.specialization = spec
                u.emergency_contact = ec
                u.save()
                self.stdout.write(self.style.SUCCESS(f"Updated {uname}"))
            else:
                self.stdout.write(f"Skipped {uname} (not found)")
        self.stdout.write(self.style.SUCCESS("All profiles filled!"))
