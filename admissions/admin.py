from django.contrib import admin
from .models import LicenseType, Enrollment, EnrollmentDocument


@admin.register(LicenseType)
class LicenseTypeAdmin(admin.ModelAdmin):
    list_display = ("name", "code", "official_cost", "is_active")
    search_fields = ("name", "code")


class EnrollmentDocumentInline(admin.TabularInline):
    model = EnrollmentDocument
    extra = 1


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("id", "student", "license_type", "status", "request_date")
    list_filter = ("status", "license_type")
    search_fields = ("student__dni", "student__user__username", "student__user__first_name", "student__user__last_name")
    inlines = [EnrollmentDocumentInline]


@admin.register(EnrollmentDocument)
class EnrollmentDocumentAdmin(admin.ModelAdmin):
    list_display = ("id", "enrollment", "document_type", "is_validated")
    list_filter = ("document_type", "is_validated")