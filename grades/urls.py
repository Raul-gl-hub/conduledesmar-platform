from django.urls import path
from .views import create_grade

urlpatterns = [
    path("create/", create_grade, name="create_grade"),
]