from django.db import models
from users.models import CustomUser

class Activity(models.Model):
    STATUS_CHOICES = (
        ("Upcoming", "Upcoming"),
        ("Ongoing", "Ongoing"),
        ("Full", "Full"),
        ("Completed", "Completed"),
    )
    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=200, blank=True)
    event_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Upcoming")
    created_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, related_name="activities_created")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.status})"
