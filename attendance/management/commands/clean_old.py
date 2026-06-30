from django.core.management.base import BaseCommand
from attendance.models import Attendance

class Command(BaseCommand):
    help = "Delete junk attendance records before 2020"
    def handle(self, *args, **kwargs):
        old = Attendance.objects.filter(date__year__lt=2020)
        count = old.count()
        old.delete()
        self.stdout.write(self.style.SUCCESS(f"Deleted {count} old record(s)"))
