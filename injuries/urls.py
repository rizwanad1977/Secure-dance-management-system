from django.urls import path
from .views import injury_list, add_injury, injury_pdf

urlpatterns = [
    path('', injury_list, name='injury_list'),
    path('add/', add_injury, name='add_injury'),
    path('pdf/', injury_pdf, name='injury_pdf'),
]