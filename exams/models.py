from django.db import models
from students.models import Student
from academic.models import Subject


class Evaluation(models.Model):
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="evaluations"
    )
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True, null=True)
    max_score = models.DecimalField(max_digits=5, decimal_places=2, default=10.00)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "evaluations"
        verbose_name = "Evaluación"
        verbose_name_plural = "Evaluaciones"

    def __str__(self):
        return f"{self.title} - {self.subject}"


class EvaluationResult(models.Model):
    STATUS_CHOICES = [
        ("aprobado", "Aprobado"),
        ("reprobado", "Reprobado"),
        ("pendiente", "Pendiente"),
    ]

    evaluation = models.ForeignKey(
        Evaluation,
        on_delete=models.CASCADE,
        related_name="results"
    )
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="evaluation_results"
    )
    score = models.DecimalField(max_digits=5, decimal_places=2)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pendiente"
    )
    observations = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "evaluation_results"
        verbose_name = "Resultado de evaluación"
        verbose_name_plural = "Resultados de evaluación"

    def __str__(self):
        return f"{self.student} - {self.evaluation} - {self.score}"