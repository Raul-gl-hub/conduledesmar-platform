from django.db import models
from students.models import Student



class LicenseType(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, unique=True)
    official_cost = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "license_types"
        verbose_name = "Tipo de licencia"
        verbose_name_plural = "Tipos de licencia"

    def __str__(self):
        return self.name


class Enrollment(models.Model):
    STATUS_CHOICES = [
        ("pendiente", "Pendiente"),
        ("revision", "En revisión"),
        ("aprobada", "Aprobada"),
        ("rechazada", "Rechazada"),
        ("anulada", "Anulada"),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="enrollments"
    )

    license_type = models.ForeignKey(
        LicenseType,
        on_delete=models.SET_NULL,
        null=True,
        related_name="enrollments"
    )

    course = models.ForeignKey(
        "academic.Course",
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name="enrollments"
    )

    request_date = models.DateField(auto_now_add=True)
    approved_date = models.DateField(blank=True, null=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pendiente"
    )

    observations = models.TextField(blank=True, null=True)

    total_cost = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "enrollments"
        verbose_name = "Matrícula"
        verbose_name_plural = "Matrículas"

    def __str__(self):
        return f"{self.student} - {self.license_type}"


class EnrollmentDocument(models.Model):
    DOCUMENT_TYPES = [
        ("cedula", "Cédula"),
        ("votacion", "Certificado de votación"),
        ("foto", "Foto carnet"),
        ("estudios", "Certificado de estudios"),
        ("sangre", "Tipo de sangre"),
        ("otros", "Otros"),
    ]

    enrollment = models.ForeignKey(
        Enrollment,
        on_delete=models.CASCADE,
        related_name="documents"
    )

    document_type = models.CharField(
        max_length=50,
        choices=DOCUMENT_TYPES
    )

    file = models.FileField(upload_to="enrollments/documents/")
    is_validated = models.BooleanField(default=False)
    observations = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "enrollment_documents"
        verbose_name = "Documento de matrícula"
        verbose_name_plural = "Documentos de matrícula"

    def __str__(self):
        return f"{self.enrollment} - {self.document_type}"