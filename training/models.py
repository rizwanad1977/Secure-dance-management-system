from django.db import models
from users.models import CustomUser

class PerformanceRecord(models.Model):
    artist = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="performance_records")
    date = models.DateField()
    performance_score = models.IntegerField(help_text="Score out of 100")
    duration_minutes = models.IntegerField(help_text="Session length in minutes")
    notes = models.TextField(blank=True, null=True)
    recorded_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, related_name="performance_recorded")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.artist.username} - {self.date} ({self.performance_score})"
