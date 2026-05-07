from django.db import models


class AcademicPeriod(models.Model):
    name = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField()
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "academic_periods"
        verbose_name = "Período académico"
        verbose_name_plural = "Períodos académicos"

    def __str__(self):
        return self.name


class Course(models.Model):
    period = models.ForeignKey(
        AcademicPeriod,
        on_delete=models.CASCADE,
        related_name="courses"
    )
    license_type = models.ForeignKey(
        "admissions.LicenseType",
        on_delete=models.CASCADE,
        related_name="courses"
    )
    name = models.CharField(max_length=150)
    capacity = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "courses"
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"

    def __str__(self):
        return f"{self.name} - {self.period}"


class Subject(models.Model):
    name = models.CharField(max_length=150)
    code = models.CharField(max_length=20, unique=True)
    hours = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "subjects"
        verbose_name = "Materia"
        verbose_name_plural = "Materias"

    def __str__(self):
        return self.name