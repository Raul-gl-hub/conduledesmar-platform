from django.urls import path
from .views import create_attendance, attendance_list

urlpatterns = [
    path("create/", create_attendance, name="create_attendance"),
    path("list/", attendance_list, name="attendance_list"),
]