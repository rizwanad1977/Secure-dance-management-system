from django.db import models
from users.models import CustomUser

class Injury(models.Model):

    SEVERITY_CHOICES = (
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
    )

    STATUS_CHOICES = (
        ('Under Treatment', 'Under Treatment'),
        ('Recovered', 'Recovered'),
    )

    artist = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE
    )

    injury_name = models.CharField(
        max_length=200
    )

    severity = models.CharField(
        max_length=20,
        choices=SEVERITY_CHOICES
    )

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES
    )

    description = models.TextField()

    recovery_notes = models.TextField(
        blank=True,
        null=True
    )

    proof_document = models.FileField(upload_to='injury_proofs/', blank=True, null=True)


    date_reported = models.DateField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.artist.username} - {self.injury_name}"