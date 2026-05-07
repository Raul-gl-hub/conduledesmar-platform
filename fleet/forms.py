from django import forms
from .models import Vehicle, VehicleLog, GPSDevice, GPSVerificationLog


class VehicleForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        fields = [
            "license_type",
            "plate",
            "brand",
            "model",
            "year",
            "color",
            "current_mileage",
            "is_active",
            "notes",
        ]
        widgets = {
            "license_type": forms.Select(attrs={"class": "form-select"}),
            "plate": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej: ABC-1234"}),
            "brand": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej: Chevrolet"}),
            "model": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej: Aveo"}),
            "year": forms.NumberInput(attrs={"class": "form-control", "placeholder": "Ej: 2020"}),
            "color": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej: Blanco"}),
            "current_mileage": forms.NumberInput(attrs={"class": "form-control", "placeholder": "Ej: 45200"}),
            "is_active": forms.Select(
                attrs={"class": "form-select"},
                choices=[(True, "Sí"), (False, "No")]
            ),
            "notes": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Observaciones del vehículo"}),
        }


class VehicleLogForm(forms.ModelForm):
    class Meta:
        model = VehicleLog
        fields = [
            "vehicle",
            "student",
            "entry_type",
            "date",
            "start_mileage",
            "end_mileage",
            "route",
            "instructor",
            "responsible",
            "detail",
            "instructor_report",
            "observations",
            "workshop_name",
            "mechanic_name",
            "reported_cost",
            "invoice_number",
            "school_approval_notes",
            "support_file",
        ]
        widgets = {
            "vehicle": forms.Select(attrs={"class": "form-select"}),
            "student": forms.Select(attrs={"class": "form-select"}),
            "entry_type": forms.Select(attrs={"class": "form-select", "id": "id_entry_type"}),
            "date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "start_mileage": forms.NumberInput(attrs={"class": "form-control", "placeholder": "Kilometraje inicial"}),
            "end_mileage": forms.NumberInput(attrs={"class": "form-control", "placeholder": "Kilometraje final"}),
            "route": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej: Circuito urbano / Ruta de práctica"}),
            "instructor": forms.TextInput(attrs={"class": "form-control", "placeholder": "Nombre del instructor"}),
            "responsible": forms.TextInput(attrs={"class": "form-control", "placeholder": "Responsable del registro o mantenimiento"}),
            "detail": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej: Práctica de conducción / Cambio de aceite / Revisión de frenos"}),
            "observations": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Observaciones adicionales"}),
            "workshop_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Nombre del taller"}),
            "mechanic_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Nombre del mecánico"}),
            "reported_cost": forms.NumberInput(attrs={"class": "form-control", "placeholder": "0.00", "step": "0.01"}),
            "invoice_number": forms.TextInput(attrs={"class": "form-control", "placeholder": "Número de factura o comprobante"}),
            "school_approval_notes": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Conformidad, validación o notas de revisión interna"}),
            "support_file": forms.ClearableFileInput(attrs={"class": "form-control"}),
            "instructor_report": forms.Textarea( attrs={
        "class": "form-control",
        "rows": 3,
        "placeholder": "Describe lo que el instructor reporta que se realizó en el vehículo o lo informado por el taller/mecánico",
    }
),      
        }

    def clean(self):
        cleaned_data = super().clean()
        entry_type = cleaned_data.get("entry_type")
        start_mileage = cleaned_data.get("start_mileage")
        end_mileage = cleaned_data.get("end_mileage")
        student = cleaned_data.get("student")
        workshop_name = cleaned_data.get("workshop_name")
        mechanic_name = cleaned_data.get("mechanic_name")
        reported_cost = cleaned_data.get("reported_cost")

        if end_mileage is not None and start_mileage is not None and end_mileage < start_mileage:
            self.add_error("end_mileage", "El kilometraje final no puede ser menor al inicial.")

        if entry_type == "uso":
            if end_mileage is None:
                self.add_error("end_mileage", "Para uso vehicular debes ingresar el kilometraje final.")
            if not student:
                self.add_error("student", "Para uso vehicular debes seleccionar el estudiante que realizó la práctica.")

        if entry_type in ["preventivo", "correctivo"]:
            if not workshop_name:
                self.add_error("workshop_name", "Debes indicar el taller para registrar un mantenimiento.")
            if not mechanic_name:
                self.add_error("mechanic_name", "Debes indicar el mecánico o responsable técnico.")
            if reported_cost is None:
                self.add_error("reported_cost", "Debes registrar el costo reportado del mantenimiento.")

        return cleaned_data
    
class GPSDeviceForm(forms.ModelForm):
    class Meta:
        model = GPSDevice
        fields = [
            "vehicle",
            "provider",
            "device_code",
            "imei",
            "phone_number",
            "installation_date",
            "last_validation_date",
            "status",
            "platform_name",
            "platform_user",
            "notes",
            "support_file",
        ]
        widgets = {
            "vehicle": forms.Select(attrs={"class": "form-select"}),
            "provider": forms.TextInput(attrs={"class": "form-control", "placeholder": "Proveedor del GPS"}),
            "device_code": forms.TextInput(attrs={"class": "form-control", "placeholder": "Código interno o serial"}),
            "imei": forms.TextInput(attrs={"class": "form-control", "placeholder": "IMEI del dispositivo"}),
            "phone_number": forms.TextInput(attrs={"class": "form-control", "placeholder": "Número SIM o teléfono"}),
            "installation_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "last_validation_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "status": forms.Select(attrs={"class": "form-select"}),
            "platform_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Nombre de la plataforma GPS"}),
            "platform_user": forms.TextInput(attrs={"class": "form-control", "placeholder": "Usuario de acceso o referencia"}),
            "notes": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Observaciones del dispositivo GPS"}),
            "support_file": forms.ClearableFileInput(attrs={"class": "form-control"}),
        }


class GPSVerificationLogForm(forms.ModelForm):
    class Meta:
        model = GPSVerificationLog
        fields = [
            "gps_device",
            "verification_date",
            "verified_by",
            "result",
            "detail",
            "observations",
            "support_file",
        ]
        widgets = {
            "gps_device": forms.Select(attrs={"class": "form-select"}),
            "verification_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "verified_by": forms.TextInput(attrs={"class": "form-control", "placeholder": "Persona que realizó la verificación"}),
            "result": forms.Select(attrs={"class": "form-select"}),
            "detail": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej: señal verificada, plataforma operativa, equipo sin novedad"}),
            "observations": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Observaciones adicionales"}),
            "support_file": forms.ClearableFileInput(attrs={"class": "form-control"}),
        }