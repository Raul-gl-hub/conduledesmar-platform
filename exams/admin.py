from django.contrib import admin
from .models import Evaluation, EvaluationResult


@admin.register(Evaluation)
class EvaluationAdmin(admin.ModelAdmin):
    list_display = ("title", "subject", "max_score", "created_at")
    search_fields = ("title", "subject__name")


@admin.register(EvaluationResult)
class EvaluationResultAdmin(admin.ModelAdmin):
    list_display = ("student", "evaluation", "score", "status", "created_at")
    list_filter = ("status", "evaluation")
    search_fields = ("student__dni", "student__user__username")