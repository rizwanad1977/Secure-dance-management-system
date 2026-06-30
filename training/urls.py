from django.urls import path
from .views import performance_list, add_performance

urlpatterns = [
    path("", performance_list, name="performance_list"),
    path("add/", add_performance, name="add_performance"),
]
