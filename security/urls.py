from django.urls import path
from .views import security_logs, security_pdf

urlpatterns = [
    path(
        '',
        security_logs,
        name='security_logs'
    ),

    path(
        'pdf/',
        security_pdf,
        name='security_pdf'
    ),
]