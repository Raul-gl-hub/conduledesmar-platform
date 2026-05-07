from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import AcademicPeriod, Course


@login_required(login_url="login")
def period_list(request):
    periods = AcademicPeriod.objects.all().order_by("-start_date")
    return render(request, "academic/period_list.html", {"periods": periods})


@login_required(login_url="login")
def course_list(request):
    courses = Course.objects.select_related("period", "license_type").all().order_by("-id")
    return render(request, "academic/course_list.html", {"courses": courses})