from django.urls import path
from .views import activity_list, add_activity, edit_activity, delete_activity

urlpatterns = [
    path("", activity_list, name="activity_list"),
    path("add/", add_activity, name="add_activity"),
    path("edit/<int:pk>/", edit_activity, name="edit_activity"),
    path("delete/<int:pk>/", delete_activity, name="delete_activity"),
]
