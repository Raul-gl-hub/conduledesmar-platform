from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import EvaluationForm, EvaluationResultForm
from django.contrib.auth.decorators import login_required

@login_required(login_url="login")
def create_evaluation(request):
    if request.method == "POST":
        form = EvaluationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Evaluación creada correctamente.")
            return redirect("create_evaluation")
    else:
        form = EvaluationForm()

    return render(request, "exams/create_evaluation.html", {"form": form})


@login_required(login_url="login")
def create_evaluation_result(request):
    if request.method == "POST":
        form = EvaluationResultForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Resultado de evaluación registrado correctamente.")
            return redirect("create_evaluation_result")
    else:
        form = EvaluationResultForm()

    return render(request, "exams/create_evaluation_result.html", {"form": form})