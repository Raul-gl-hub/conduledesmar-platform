from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "dni", "status", "blood_type", "created_at")
    search_fields = ("dni", "user__username", "user__first_name", "user__last_name", "user__email")
    list_filter = ("status", "blood_type")