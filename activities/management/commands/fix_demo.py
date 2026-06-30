from django.core.management.base import BaseCommand
from datetime import date, timedelta
from users.models import CustomUser
from attendance.models import Attendance
from activities.models import Activity

class Command(BaseCommand):
    help = "Fix activity dates and add more artist1 attendance"
    def handle(self, *args, **kwargs):
        today = date.today()

        # fix activity dates to match their status
        fixes = {
            "Spring Showcase": today + timedelta(days=21),   # Upcoming
            "Weekly Rehearsal": today,                        # Ongoing
            "Summer Workshop": today + timedelta(days=7),     # Full
            "Winter Recital": today - timedelta(days=30),     # Completed (past)
        }
        for title, d in fixes.items():
            a = Activity.objects.filter(title=title).first()
            if a:
                a.event_date = d
                a.save()
                self.stdout.write(self.style.SUCCESS(f"Date fixed: {title}"))

        # add more attendance for artist1
        artist1 = CustomUser.objects.filter(username="artist1").first()
        if artist1:
            added = 0
            for i in range(6, 20):  # extra days going back
                d = today - timedelta(days=i)
                obj, created = Attendance.objects.get_or_create(
                    artist=artist1, date=d,
                    defaults={"status": "Present" if i % 5 else "Absent", "remarks": ""},
                )
                if created:
                    added += 1
            self.stdout.write(self.style.SUCCESS(f"Added {added} attendance rows for artist1"))

        self.stdout.write(self.style.SUCCESS("Done!"))
