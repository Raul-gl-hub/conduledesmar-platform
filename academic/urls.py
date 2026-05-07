from django.urls import path
from .views import period_list, course_list

urlpatterns = [
    path("periods/", period_list, name="period_list"),
    path("courses/", course_list, name="course_list"),
]