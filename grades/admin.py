from django.contrib import admin
from .models import Grade


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ("student", "subject", "score", "status", "created_at")
    list_filter = ("status", "subject")
    search_fields = ("student__dni", "student__user__username")