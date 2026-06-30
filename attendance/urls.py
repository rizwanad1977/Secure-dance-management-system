from django.urls import path
from .views import attendance_list, add_attendance, attendance_pdf

urlpatterns = [
    path('', attendance_list, name='attendance_list'),

    path('add/', add_attendance, name='add_attendance'),

    path(
        'pdf/',
        attendance_pdf,
        name='attendance_pdf'
    ),
]