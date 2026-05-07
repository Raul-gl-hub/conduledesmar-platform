from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from students.models import Student
from admissions.models import Enrollment
from attendance.models import Attendance
from grades.models import Grade
from exams.models import Evaluation
from academic.models import AcademicPeriod, Course


@login_required(login_url="login")
def dashboard(request):
    total_students = Student.objects.count()
    total_enrollments = Enrollment.objects.count()
    total_attendances = Attendance.objects.count()
    total_grades = Grade.objects.count()
    total_evaluations = Evaluation.objects.count()
    total_periods = AcademicPeriod.objects.count()
    total_courses = Course.objects.count()

    recent_enrollments = Enrollment.objects.select_related(
        "student__user", "license_type", "course"
    ).order_by("-id")[:5]

    recent_courses = Course.objects.select_related(
        "period", "license_type"
    ).order_by("-id")[:5]

    recent_periods = AcademicPeriod.objects.order_by("-id")[:5]

    context = {
        "total_students": total_students,
        "total_enrollments": total_enrollments,
        "total_attendances": total_attendances,
        "total_grades": total_grades,
        "total_evaluations": total_evaluations,
        "total_periods": total_periods,
        "total_courses": total_courses,
        "recent_enrollments": recent_enrollments,
        "recent_courses": recent_courses,
        "recent_periods": recent_periods,
    }

    return render(request, "core/dashboard.html", context)