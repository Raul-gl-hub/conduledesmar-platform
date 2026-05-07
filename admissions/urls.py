from django.urls import path
from .views import create_enrollment, enrollment_list, load_courses_by_license

urlpatterns = [
    path("create/", create_enrollment, name="create_enrollment"),
    path("list/", enrollment_list, name="enrollment_list"),
     path("ajax/load-courses/", load_courses_by_license, name="load_courses_by_license"),
]