from django.core.management.base import BaseCommand
from datetime import date, timedelta
from users.models import CustomUser
from attendance.models import Attendance
from injuries.models import Injury
from leaves.models import LeaveRequest
from activities.models import Activity
from training.models import PerformanceRecord

class Command(BaseCommand):
    help = "Load demo sample data"

    def handle(self, *args, **kwargs):
        admin = CustomUser.objects.filter(role="admin").first()
        coach = CustomUser.objects.filter(role="coach").first()

        # make sure we have a few artists
        artist_names = ["artist1", "maya_d", "leo_k", "sara_p"]
        artists = []
        for name in artist_names:
            a, created = CustomUser.objects.get_or_create(
                username=name,
                defaults={"role": "artist", "email": name + "@demo.com",
                          "age": 18, "specialization": "Contemporary"},
            )
            if created:
                a.set_password("Test1234!")
                a.save()
            artists.append(a)

        today = date.today()

        # attendance
        for i, a in enumerate(artists):
            for d in range(5):
                Attendance.objects.get_or_create(
                    artist=a, date=today - timedelta(days=d),
                    defaults={"status": "Present" if (i + d) % 4 else "Absent",
                              "remarks": ""},
                )

        # injuries
        inj = [
            ("Ankle sprain", "Medium", "Under Treatment", "Twisted during rehearsal"),
            ("Knee strain", "Low", "Recovered", "Minor strain, fully healed"),
            ("Wrist injury", "High", "Under Treatment", "Fall during lift practice"),
        ]
        for a, (nm, sev, st, desc) in zip(artists, inj):
            Injury.objects.get_or_create(
                artist=a, injury_name=nm,
                defaults={"severity": sev, "status": st, "description": desc,
                          "date_reported": today - timedelta(days=7)},
            )

        # leave requests
        LeaveRequest.objects.get_or_create(
            artist=artists[0], leave_type="Sick Leave",
            start_date=today, end_date=today + timedelta(days=2),
            defaults={"reason": "Flu, doctor advised rest", "status": "Pending"},
        )
        LeaveRequest.objects.get_or_create(
            artist=artists[1], leave_type="Personal Leave",
            start_date=today + timedelta(days=3), end_date=today + timedelta(days=4),
            defaults={"reason": "Family event", "status": "Approved"},
        )

        # activities
        acts = [
            ("Spring Showcase", "Annual dance showcase performance", "Main Hall", "Upcoming"),
            ("Weekly Rehearsal", "Group practice session", "Studio B", "Ongoing"),
            ("Summer Workshop", "Guest choreographer workshop", "Studio A", "Full"),
            ("Winter Recital", "End of year recital", "Auditorium", "Completed"),
        ]
        for t, d, loc, st in acts:
            Activity.objects.get_or_create(
                title=t, defaults={"description": d, "location": loc, "status": st,
                                   "event_date": today + timedelta(days=10), "created_by": admin},
            )

        # performance records
        scores = [(82, 60), (74, 45), (58, 90), (90, 75)]
        for a, (sc, dur) in zip(artists, scores):
            PerformanceRecord.objects.get_or_create(
                artist=a, date=today - timedelta(days=2),
                defaults={"performance_score": sc, "duration_minutes": dur,
                          "notes": "Good progress on technique", "recorded_by": coach},
            )

        self.stdout.write(self.style.SUCCESS("Demo data loaded!"))
