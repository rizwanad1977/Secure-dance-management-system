from django.db import models
from users.models import CustomUser


class SecurityLog(models.Model):

    EVENT_CHOICES = (
        ('LOGIN', 'LOGIN'),
        ('LOGOUT', 'LOGOUT'),
        ('ACCESS_DENIED', 'ACCESS_DENIED'),
        ('LOGIN_FAILED', 'LOGIN_FAILED'),
        ('PASSWORD_CHANGED', 'PASSWORD_CHANGED'),
    )

    user = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    event_type = models.CharField(
        max_length=50,
        choices=EVENT_CHOICES
    )

    ip_address = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    timestamp = models.DateTimeField(
        auto_now_add=True
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.event_type} - {self.timestamp}"