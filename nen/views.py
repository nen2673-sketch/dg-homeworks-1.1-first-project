from django.shortcuts import render
from django.http import HttpResponse
import os
from datetime import datetime

# Главная страница
def home_view(request):
    return render(request, 'home.html')

# Текущее время
def current_time_view(request):
    now = datetime.now()
    formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")
    return HttpResponse(f"Текущее время: {formatted_time}")

# Содержимое рабочей директории
def workdir_view(request):
    files = os.listdir('.')  # список файлов текущей папки
    files_list = "<br>".join(files)
    return HttpResponse(f"Содержимое рабочей директории:<br>{files_list}")