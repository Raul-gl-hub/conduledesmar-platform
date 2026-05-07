from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render, redirect

from .forms import AttendanceForm
from .models import Attendance
from academic.models import Subject


@login_required(login_url="login")
def create_attendance(request):
    if request.method == "POST":
        form = AttendanceForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Asistencia registrada correctamente.")
            return redirect("attendance_list")
    else:
        form = AttendanceForm()

    return render(
        request,
        "attendance/create_attendance.html",
        {
            "form": form
        }
    )


@login_required(login_url="login")
def attendance_list(request):
    search = request.GET.get("search", "").strip()
    subject_id = request.GET.get("subject", "").strip()
    status = request.GET.get("status", "").strip()

    attendances = Attendance.objects.select_related(
        "student__user",
        "subject"
    ).order_by("-date", "-created_at")

    if search:
        attendances = attendances.filter(
            Q(student__user__username__icontains=search) |
            Q(student__user__first_name__icontains=search) |
            Q(student__user__last_name__icontains=search) |
            Q(student__dni__icontains=search)
        )

    if subject_id:
        attendances = attendances.filter(subject_id=subject_id)

    if status:
        attendances = attendances.filter(status=status)

    subjects = Subject.objects.filter(is_active=True).order_by("name")

    context = {
        "attendances": attendances,
        "subjects": subjects,
        "selected_subject": subject_id,
        "selected_status": status,
        "search": search,
        "status_choices": Attendance.STATUS_CHOICES,
    }

    return render(request, "attendance/attendance_list.html", context)