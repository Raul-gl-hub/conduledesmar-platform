from django import forms
from django.forms import modelformset_factory
from .models import Enrollment, EnrollmentDocument


class EnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = ["student", "license_type", "course", "observations", "total_cost"]
        widgets = {
            "student": forms.Select(attrs={"class": "form-select"}),
            "license_type": forms.Select(
                attrs={
                    "class": "form-select",
                    "id": "id_license_type",
                }
            ),
            "course": forms.Select(
                attrs={
                    "class": "form-select",
                    "id": "id_course",
                }
            ),
            "observations": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Escribe observaciones importantes de la matrícula",
                }
            ),
            "total_cost": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "0.00",
                    "id": "id_total_cost",
                    "step": "0.01",
                    "readonly": "readonly",
                }
            ),
        }


class EnrollmentDocumentForm(forms.ModelForm):
    class Meta:
        model = EnrollmentDocument
        fields = ["document_type", "file", "observations"]
        widgets = {
            "document_type": forms.Select(attrs={"class": "form-select"}),
            "file": forms.ClearableFileInput(attrs={"class": "form-control"}),
            "observations": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 2,
                    "placeholder": "Detalle breve del documento o comentario adicional",
                }
            ),
        }


EnrollmentDocumentFormSet = modelformset_factory(
    EnrollmentDocument,
    form=EnrollmentDocumentForm,
    extra=5,
    can_delete=False,
)