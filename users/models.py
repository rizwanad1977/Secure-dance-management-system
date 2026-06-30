from django.contrib.auth.models import AbstractUser
from django.db import models


# =========================
# CUSTOM USER MODEL
# =========================

class CustomUser(AbstractUser):

    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('coach', 'Coach'),
        ('artist', 'Artist'),
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES
    )

    phone = models.CharField(
        max_length=15,
        blank=True
    )

    emergency_contact = models.CharField(
        max_length=100,
        blank=True
    )

    profile_image = models.ImageField(
        upload_to='profiles/',
        blank=True,
        null=True
    )

    age = models.IntegerField(
        null=True,
        blank=True
    )

    specialization = models.CharField(
        max_length=100,
        blank=True
    )

    def __str__(self):
        return self.username


# =========================
# OTP MODEL (2FA SYSTEM)
# =========================

class OTPModel(models.Model):

    user = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE
    )

    otp = models.CharField(
        max_length=6
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.otp}"