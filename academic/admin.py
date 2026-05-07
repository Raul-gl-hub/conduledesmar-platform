from django.contrib import admin
from .models import AcademicPeriod, Course, Subject


@admin.register(AcademicPeriod)
class AcademicPeriodAdmin(admin.ModelAdmin):
    list_display = ("name", "start_date", "end_date", "is_active")
    search_fields = ("name",)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("name", "period", "license_type", "capacity", "is_active")
    list_filter = ("period", "license_type", "is_active")
    search_fields = ("name",)


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("name", "code", "hours", "is_active")
    search_fields = ("name", "code")