from django.urls import path
from .views import create_evaluation, create_evaluation_result

urlpatterns = [
    path("create/", create_evaluation, name="create_evaluation"),
    path("result/create/", create_evaluation_result, name="create_evaluation_result"),
]