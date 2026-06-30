from .models import SecurityLog


def create_log(user, event_type, description="", ip_address=None):

    SecurityLog.objects.create(
        user=user,
        event_type=event_type,
        description=description,
        ip_address=ip_address
    )