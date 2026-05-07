from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import EnrollmentForm, EnrollmentDocumentFormSet
from .models import Enrollment
from django.http import JsonResponse
from academic.models import Course
from .models import LicenseType


@login_required(login_url="login")
def create_enrollment(request):
    if request.method == "POST":
        enrollment_form = EnrollmentForm(request.POST)
        document_formset = EnrollmentDocumentFormSet(
            request.POST,
            request.FILES,
            queryset=Enrollment.objects.none()
        )

        if enrollment_form.is_valid() and document_formset.is_valid():
            enrollment = enrollment_form.save()

            for form in document_formset:
                if form.cleaned_data:
                    file = form.cleaned_data.get("file")
                    document_type = form.cleaned_data.get("document_type")

                    if file and document_type:
                        document = form.save(commit=False)
                        document.enrollment = enrollment
                        document.save()

            messages.success(request, "Matrícula y documentos guardados correctamente.")
            return redirect("create_enrollment")
    else:
        enrollment_form = EnrollmentForm()
        document_formset = EnrollmentDocumentFormSet(
            queryset=Enrollment.objects.none()
        )

    return render(
        request,
        "admissions/create_enrollment.html",
        {
            "enrollment_form": enrollment_form,
            "document_formset": document_formset,
        },
    )

@login_required(login_url="login")
def enrollment_list(request):
    enrollments = Enrollment.objects.select_related(
        "student__user", "license_type", "course"
    ).all().order_by("-id")

    return render(
        request,
        "admissions/enrollment_list.html",
        {"enrollments": enrollments},
    )

@login_required(login_url="login")
def load_courses_by_license(request):
    license_type_id = request.GET.get("license_type_id")

    courses_data = []
    official_cost = ""

    if license_type_id:
        courses = Course.objects.filter(
            license_type_id=license_type_id,
            is_active=True
        ).order_by("name")

        courses_data = [
            {"id": course.id, "name": course.name}
            for course in courses
        ]

        try:
            license_type = LicenseType.objects.get(id=license_type_id)
            official_cost = str(license_type.official_cost)
        except LicenseType.DoesNotExist:
            official_cost = ""

    return JsonResponse({
        "courses": courses_data,
        "official_cost": official_cost,
    })