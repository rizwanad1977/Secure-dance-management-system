import random
from .models import OTPModel


def generate_otp(user):
    """Generate a 6-digit OTP. Does NOT save — caller saves."""
    code = str(random.randint(100000, 999999))
    return code
