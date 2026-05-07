from django.contrib import admin
from .models import Vehicle, VehicleLog, GPSDevice, GPSVerificationLog


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ("plate", "brand", "model", "license_type", "year", "current_mileage", "is_active")
    list_filter = ("license_type", "is_active", "brand")
    search_fields = ("plate", "brand", "model")


@admin.register(VehicleLog)
class VehicleLogAdmin(admin.ModelAdmin):
    list_display = (
        "vehicle",
        "entry_type",
        "date",
        "student",
        "instructor",
        "start_mileage",
        "end_mileage",
        "responsible",
    )
    list_filter = ("entry_type", "date", "vehicle")
    search_fields = (
        "vehicle__plate",
        "responsible",
        "detail",
        "route",
        "instructor",
        "student__user__username",
        "student__user__first_name",
        "student__user__last_name",
    )


@admin.register(GPSDevice)
class GPSDeviceAdmin(admin.ModelAdmin):
    list_display = (
        "vehicle",
        "provider",
        "device_code",
        "imei",
        "installation_date",
        "last_validation_date",
        "status",
    )
    list_filter = ("status", "provider", "vehicle__license_type")
    search_fields = ("vehicle__plate", "device_code", "imei", "provider", "platform_name")


@admin.register(GPSVerificationLog)
class GPSVerificationLogAdmin(admin.ModelAdmin):
    list_display = ("gps_device", "verification_date", "verified_by", "result")
    list_filter = ("result", "verification_date")
    search_fields = ("gps_device__vehicle__plate", "verified_by", "detail")