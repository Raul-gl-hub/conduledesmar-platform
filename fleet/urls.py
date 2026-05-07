from django.urls import path
from .views import (
    create_gps_device,
    create_gps_verification,
    create_vehicle,
    create_vehicle_log,
    gps_device_list,
    gps_verification_list,
    printable_gps_report,
    printable_vehicle_log_report,
    vehicle_list,
    vehicle_log_list,
)

urlpatterns = [
    path("vehicles/", vehicle_list, name="vehicle_list"),
    path("vehicles/create/", create_vehicle, name="create_vehicle"),

    path("logs/", vehicle_log_list, name="vehicle_log_list"),
    path("logs/create/", create_vehicle_log, name="create_vehicle_log"),
    path("logs/report/", printable_vehicle_log_report, name="vehicle_log_report"),

    path("gps/", gps_device_list, name="gps_device_list"),
    path("gps/create/", create_gps_device, name="create_gps_device"),
    path("gps/verifications/", gps_verification_list, name="gps_verification_list"),
    path("gps/verifications/create/", create_gps_verification, name="create_gps_verification"),
    path("gps/report/", printable_gps_report, name="gps_report"),
]