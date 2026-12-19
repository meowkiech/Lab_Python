from django.http import JsonResponse
from django.shortcuts import render
from django.utils import timezone
import psutil


def index(request):
    return render(request, "dashboard/index.html")


def metrics(request):
    data = {
        "time": timezone.localtime().strftime("%H:%M:%S"),
        "cpu": psutil.cpu_percent(interval=0.1),
        "memory": psutil.virtual_memory().percent,
    }
    response = JsonResponse(data)
    response["Cache-Control"] = "no-store"
    return response
