from django import forms
from .models import Evaluation, EvaluationResult


class EvaluationForm(forms.ModelForm):
    class Meta:
        model = Evaluation
        fields = ["subject", "title", "description", "max_score"]
        widgets = {
            "subject": forms.Select(attrs={"class": "form-select"}),
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "Título de la evaluación"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Descripción de la evaluación"}),
            "max_score": forms.NumberInput(attrs={"class": "form-control", "placeholder": "Ej: 10.00"}),
        }


class EvaluationResultForm(forms.ModelForm):
    class Meta:
        model = EvaluationResult
        fields = ["evaluation", "student", "score", "status", "observations"]
        widgets = {
            "evaluation": forms.Select(attrs={"class": "form-select"}),
            "student": forms.Select(attrs={"class": "form-select"}),
            "score": forms.NumberInput(attrs={"class": "form-control", "placeholder": "Ej: 8.75"}),
            "status": forms.Select(attrs={"class": "form-select"}),
            "observations": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Observaciones del resultado"}),
        }