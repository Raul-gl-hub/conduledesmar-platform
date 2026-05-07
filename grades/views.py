from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import GradeForm
from django.contrib.auth.decorators import login_required


@login_required(login_url="login")
def create_grade(request):
    if request.method == "POST":
        form = GradeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Calificación registrada correctamente.")
            return redirect("create_grade")
    else:
        form = GradeForm()

    return render(request, "grades/create_grade.html", {"form": form})