from django.db import models
from admissions.models import LicenseType
from students.models import Student


class Vehicle(models.Model):
    license_type = models.ForeignKey(
        LicenseType,
        on_delete=models.PROTECT,
        related_name="vehicles"
    )
    plate = models.CharField(max_length=10, unique=True)
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    color = models.CharField(max_length=50, blank=True, null=True)
    current_mileage = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    notes = models.TextField(blank=True, null=True)

    class Meta:
        db_table = "fleet_vehicles"
        verbose_name = "Vehículo"
        verbose_name_plural = "Vehículos"
        ordering = ["plate"]

    def __str__(self):
        return f"{self.plate} - {self.brand} {self.model}"


class VehicleLog(models.Model):
    ENTRY_TYPE_CHOICES = [
        ("uso", "Uso vehicular"),
        ("preventivo", "Mantenimiento preventivo"),
        ("correctivo", "Mantenimiento correctivo"),
    ]

    vehicle = models.ForeignKey(
        Vehicle,
        on_delete=models.CASCADE,
        related_name="logs"
    )
    student = models.ForeignKey(
        Student,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="vehicle_logs"
    )
    entry_type = models.CharField(
        max_length=20,
        choices=ENTRY_TYPE_CHOICES
    )
    date = models.DateField()
    start_mileage = models.PositiveIntegerField()
    end_mileage = models.PositiveIntegerField(blank=True, null=True)
    route = models.CharField(max_length=255, blank=True, null=True)
    instructor = models.CharField(max_length=150, blank=True, null=True)
    responsible = models.CharField(max_length=150)
    detail = models.CharField(max_length=255)
    instructor_report = models.TextField(blank=True, null=True)
    observations = models.TextField(blank=True, null=True)

    # Nuevos campos para mantenimiento
    workshop_name = models.CharField(max_length=150, blank=True, null=True)
    mechanic_name = models.CharField(max_length=150, blank=True, null=True)
    reported_cost = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    invoice_number = models.CharField(max_length=100, blank=True, null=True)
    school_approval_notes = models.TextField(blank=True, null=True)
    support_file = models.FileField(upload_to="fleet/supports/", blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "fleet_vehicle_logs"
        verbose_name = "Bitácora vehicular"
        verbose_name_plural = "Bitácoras vehiculares"
        ordering = ["-date", "-created_at"]

    def __str__(self):
        return f"{self.vehicle.plate} - {self.get_entry_type_display()} - {self.date}"

    @property
    def distance_traveled(self):
        if self.end_mileage is not None and self.end_mileage >= self.start_mileage:
            return self.end_mileage - self.start_mileage
        return 0

    @property
    def is_type_b(self):
        if self.vehicle and self.vehicle.license_type:
            return str(self.vehicle.license_type).strip().lower().endswith("b") or "tipo b" in str(self.vehicle.license_type).strip().lower()
        return False
    
class GPSDevice(models.Model):
    STATUS_CHOICES = [
        ("activo", "Activo"),
        ("inactivo", "Inactivo"),
        ("revision", "En revisión"),
    ]

    vehicle = models.OneToOneField(
        Vehicle,
        on_delete=models.CASCADE,
        related_name="gps_device"
    )
    provider = models.CharField(max_length=150)
    device_code = models.CharField(max_length=100, unique=True)
    imei = models.CharField(max_length=50, blank=True, null=True)
    phone_number = models.CharField(max_length=30, blank=True, null=True)
    installation_date = models.DateField()
    last_validation_date = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="activo")
    platform_name = models.CharField(max_length=150, blank=True, null=True)
    platform_user = models.CharField(max_length=150, blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    support_file = models.FileField(upload_to="fleet/gps_supports/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "fleet_gps_devices"
        verbose_name = "Dispositivo GPS"
        verbose_name_plural = "Dispositivos GPS"
        ordering = ["vehicle__plate"]

    def __str__(self):
        return f"{self.vehicle.plate} - {self.device_code}"


class GPSVerificationLog(models.Model):
    RESULT_CHOICES = [
        ("ok", "Operativo"),
        ("falla", "Con fallas"),
        ("revision", "Requiere revisión"),
    ]

    gps_device = models.ForeignKey(
        GPSDevice,
        on_delete=models.CASCADE,
        related_name="verifications"
    )
    verification_date = models.DateField()
    verified_by = models.CharField(max_length=150)
    result = models.CharField(max_length=20, choices=RESULT_CHOICES)
    detail = models.CharField(max_length=255)
    observations = models.TextField(blank=True, null=True)
    support_file = models.FileField(upload_to="fleet/gps_verifications/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "fleet_gps_verification_logs"
        verbose_name = "Verificación GPS"
        verbose_name_plural = "Verificaciones GPS"
        ordering = ["-verification_date", "-created_at"]

    def __str__(self):
        return f"{self.gps_device.vehicle.plate} - {self.verification_date} - {self.get_result_display()}"