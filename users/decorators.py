from functools import wraps
from django.core.exceptions import PermissionDenied
from security.models import SecurityLog


def allowed_roles(allowed=[]):

    def decorator(view_func):

        # BUG FIX: @wraps preserves function name for Django's login_required stacking
        @wraps(view_func)
        def wrapper_func(request, *args, **kwargs):

            if request.user.role in allowed:
                return view_func(request, *args, **kwargs)

            SecurityLog.objects.create(
                user=request.user,
                event_type='ACCESS_DENIED',
                ip_address=request.META.get('REMOTE_ADDR'),
                description=f'Unauthorized access attempt to {view_func.__name__}'
            )

            raise PermissionDenied

        return wrapper_func

    return decorator
