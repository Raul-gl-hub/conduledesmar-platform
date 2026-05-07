from django.db import models
from students.models import Student
from academic.models import Subject


class Attendance(models.Model):
    STATUS_CHOICES = [
        ("presente", "Presente"),
        ("ausente", "Ausente"),
        ("atrasado", "Atrasado"),
        ("justificado", "Justificado"),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="attendances"
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="attendances"
    )

    date = models.DateField(auto_now_add=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="presente"
    )

    observations = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "attendance"
        verbose_name = "Asistencia"
        verbose_name_plural = "Asistencias"

    def __str__(self):
        return f"{self.student} - {self.subject} - {self.date}"