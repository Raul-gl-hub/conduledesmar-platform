from django.conf import settings
from django.db import models


class Student(models.Model):
    STATUS_CHOICES = [
        ("preinscrito", "Preinscrito"),
        ("activo", "Activo"),
        ("suspendido", "Suspendido"),
        ("retirado", "Retirado"),
        ("graduado", "Graduado"),
    ]

    BLOOD_TYPE_CHOICES = [
        ("A+", "A+"),
        ("A-", "A-"),
        ("B+", "B+"),
        ("B-", "B-"),
        ("AB+", "AB+"),
        ("AB-", "AB-"),
        ("O+", "O+"),
        ("O-", "O-"),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="student_profile",
        verbose_name="Usuario"
    )
    dni = models.CharField(max_length=10, unique=True, verbose_name="Cédula")
    birth_date = models.DateField(blank=True, null=True, verbose_name="Fecha de nacimiento")
    gender = models.CharField(max_length=20, blank=True, null=True, verbose_name="Género")
    address = models.CharField(max_length=255, blank=True, null=True, verbose_name="Dirección")
    blood_type = models.CharField(
        max_length=3,
        choices=BLOOD_TYPE_CHOICES,
        blank=True,
        null=True,
        verbose_name="Tipo de sangre"
    )
    phone_secondary = models.CharField(max_length=20, blank=True, null=True, verbose_name="Teléfono secundario")
    emergency_contact_name = models.CharField(max_length=150, blank=True, null=True, verbose_name="Contacto de emergencia")
    emergency_contact_phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="Teléfono de emergencia")
    education_level = models.CharField(max_length=100, blank=True, null=True, verbose_name="Nivel de instrucción")
    profile_photo = models.ImageField(upload_to="students/photos/", blank=True, null=True, verbose_name="Foto")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="preinscrito", verbose_name="Estado")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Estudiante"
        verbose_name_plural = "Estudiantes"
        db_table = "students"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username} - {self.dni}"
