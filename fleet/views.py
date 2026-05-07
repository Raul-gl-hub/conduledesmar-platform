from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import redirect, render

from .forms import (
    VehicleForm,
    VehicleLogForm,
    GPSDeviceForm,
    GPSVerificationLogForm,
)
from .models import Vehicle, VehicleLog, GPSDevice, GPSVerificationLog
from admissions.models import LicenseType


@login_required(login_url="login")
def vehicle_list(request):
    search = request.GET.get("search", "").strip()
    license_type_id = request.GET.get("license_type", "").strip()

    vehicles = Vehicle.objects.select_related("license_type").order_by("plate")

    if search:
        vehicles = vehicles.filter(
            Q(plate__icontains=search) |
            Q(brand__icontains=search) |
            Q(model__icontains=search)
        )

    if license_type_id:
        vehicles = vehicles.filter(license_type_id=license_type_id)

    license_types = LicenseType.objects.all().order_by("name")

    return render(
        request,
        "fleet/vehicle_list.html",
        {
            "vehicles": vehicles,
            "search": search,
            "license_types": license_types,
            "selected_license_type": license_type_id,
        }
    )


@login_required(login_url="login")
def create_vehicle(request):
    if request.method == "POST":
        form = VehicleForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Vehículo registrado correctamente.")
            return redirect("vehicle_list")
    else:
        form = VehicleForm()

    return render(request, "fleet/create_vehicle.html", {"form": form})


@login_required(login_url="login")
def vehicle_log_list(request):
    search = request.GET.get("search", "").strip()
    entry_type = request.GET.get("entry_type", "").strip()
    vehicle_id = request.GET.get("vehicle", "").strip()
    license_type_id = request.GET.get("license_type", "").strip()
    only_type_b = request.GET.get("only_type_b", "").strip()

    logs = VehicleLog.objects.select_related(
        "vehicle",
        "vehicle__license_type",
        "student",
        "student__user",
    ).order_by("-date", "-created_at")

    if search:
        logs = logs.filter(
            Q(vehicle__plate__icontains=search) |
            Q(responsible__icontains=search) |
            Q(detail__icontains=search) |
            Q(route__icontains=search) |
            Q(instructor__icontains=search) |
            Q(student__user__username__icontains=search) |
            Q(student__user__first_name__icontains=search) |
            Q(student__user__last_name__icontains=search) |
            Q(workshop_name__icontains=search) |
            Q(mechanic_name__icontains=search) |
            Q(invoice_number__icontains=search)
        )

    if entry_type:
        logs = logs.filter(entry_type=entry_type)

    if vehicle_id:
        logs = logs.filter(vehicle_id=vehicle_id)

    if license_type_id:
        logs = logs.filter(vehicle__license_type_id=license_type_id)

    if only_type_b == "1":
        logs = logs.filter(vehicle__license_type__name__icontains="B")

    vehicles = Vehicle.objects.filter(is_active=True).order_by("plate")
    license_types = LicenseType.objects.all().order_by("name")

    return render(
        request,
        "fleet/vehicle_log_list.html",
        {
            "logs": logs,
            "vehicles": vehicles,
            "license_types": license_types,
            "search": search,
            "selected_entry_type": entry_type,
            "selected_vehicle": vehicle_id,
            "selected_license_type": license_type_id,
            "only_type_b": only_type_b,
            "entry_type_choices": VehicleLog.ENTRY_TYPE_CHOICES,
        }
    )


@login_required(login_url="login")
def create_vehicle_log(request):
    if request.method == "POST":
        form = VehicleLogForm(request.POST, request.FILES)
        if form.is_valid():
            log = form.save()

            if log.end_mileage and log.end_mileage > log.vehicle.current_mileage:
                log.vehicle.current_mileage = log.end_mileage
            elif log.start_mileage > log.vehicle.current_mileage:
                log.vehicle.current_mileage = log.start_mileage

            log.vehicle.save()

            messages.success(request, "Registro de bitácora guardado correctamente.")
            return redirect("vehicle_log_list")
    else:
        form = VehicleLogForm()

    return render(request, "fleet/create_vehicle_log.html", {"form": form})


@login_required(login_url="login")
def printable_vehicle_log_report(request):
    entry_type = request.GET.get("entry_type", "").strip()
    vehicle_id = request.GET.get("vehicle", "").strip()
    license_type_id = request.GET.get("license_type", "").strip()
    only_type_b = request.GET.get("only_type_b", "").strip()

    logs = VehicleLog.objects.select_related(
        "vehicle",
        "vehicle__license_type",
        "student",
        "student__user",
    ).order_by("-date", "-created_at")

    if entry_type:
        logs = logs.filter(entry_type=entry_type)

    if vehicle_id:
        logs = logs.filter(vehicle_id=vehicle_id)

    if license_type_id:
        logs = logs.filter(vehicle__license_type_id=license_type_id)

    if only_type_b == "1":
        logs = logs.filter(vehicle__license_type__name__icontains="B")

    return render(
        request,
        "fleet/vehicle_log_report.html",
        {
            "logs": logs,
            "only_type_b": only_type_b,
        }
    )
@login_required(login_url="login")
def gps_device_list(request):
    search = request.GET.get("search", "").strip()
    status = request.GET.get("status", "").strip()
    license_type_id = request.GET.get("license_type", "").strip()
    only_type_b = request.GET.get("only_type_b", "").strip()

    devices = GPSDevice.objects.select_related("vehicle", "vehicle__license_type").order_by("vehicle__plate")

    if search:
        devices = devices.filter(
            Q(vehicle__plate__icontains=search) |
            Q(provider__icontains=search) |
            Q(device_code__icontains=search) |
            Q(imei__icontains=search) |
            Q(platform_name__icontains=search)
        )

    if status:
        devices = devices.filter(status=status)

    if license_type_id:
        devices = devices.filter(vehicle__license_type_id=license_type_id)

    if only_type_b == "1":
        devices = devices.filter(vehicle__license_type__name__icontains="B")

    license_types = LicenseType.objects.all().order_by("name")

    return render(
        request,
        "fleet/gps_device_list.html",
        {
            "devices": devices,
            "search": search,
            "selected_status": status,
            "selected_license_type": license_type_id,
            "only_type_b": only_type_b,
            "license_types": license_types,
            "status_choices": GPSDevice.STATUS_CHOICES,
        }
    )


@login_required(login_url="login")
def create_gps_device(request):
    if request.method == "POST":
        form = GPSDeviceForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Dispositivo GPS registrado correctamente.")
            return redirect("gps_device_list")
    else:
        form = GPSDeviceForm()

    return render(request, "fleet/create_gps_device.html", {"form": form})


@login_required(login_url="login")
def gps_verification_list(request):
    search = request.GET.get("search", "").strip()
    result = request.GET.get("result", "").strip()
    only_type_b = request.GET.get("only_type_b", "").strip()

    verifications = GPSVerificationLog.objects.select_related(
        "gps_device",
        "gps_device__vehicle",
        "gps_device__vehicle__license_type",
    ).order_by("-verification_date", "-created_at")

    if search:
        verifications = verifications.filter(
            Q(gps_device__vehicle__plate__icontains=search) |
            Q(verified_by__icontains=search) |
            Q(detail__icontains=search)
        )

    if result:
        verifications = verifications.filter(result=result)

    if only_type_b == "1":
        verifications = verifications.filter(gps_device__vehicle__license_type__name__icontains="B")

    return render(
        request,
        "fleet/gps_verification_list.html",
        {
            "verifications": verifications,
            "search": search,
            "selected_result": result,
            "only_type_b": only_type_b,
            "result_choices": GPSVerificationLog.RESULT_CHOICES,
        }
    )


@login_required(login_url="login")
def create_gps_verification(request):
    if request.method == "POST":
        form = GPSVerificationLogForm(request.POST, request.FILES)
        if form.is_valid():
            verification = form.save()

            gps = verification.gps_device
            gps.last_validation_date = verification.verification_date
            gps.save()

            messages.success(request, "Verificación GPS registrada correctamente.")
            return redirect("gps_verification_list")
    else:
        form = GPSVerificationLogForm()

    return render(request, "fleet/create_gps_verification.html", {"form": form})


@login_required(login_url="login")
def printable_gps_report(request):
    only_type_b = request.GET.get("only_type_b", "").strip()

    devices = GPSDevice.objects.select_related("vehicle", "vehicle__license_type").order_by("vehicle__plate")

    if only_type_b == "1":
        devices = devices.filter(vehicle__license_type__name__icontains="B")

    return render(
        request,
        "fleet/gps_report.html",
        {
            "devices": devices,
            "only_type_b": only_type_b,
        }
    )