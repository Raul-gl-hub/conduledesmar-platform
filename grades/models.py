from django.db import models
from students.models import Student
from academic.models import Subject


class Grade(models.Model):
    STATUS_CHOICES = [
        ("aprobado", "Aprobado"),
        ("reprobado", "Reprobado"),
        ("pendiente", "Pendiente"),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="grades"
    )
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="grades"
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
        db_table = "grades"
        verbose_name = "Calificación"
        verbose_name_plural = "Calificaciones"

    def __str__(self):
        return f"{self.student} - {self.subject} - {self.score}"