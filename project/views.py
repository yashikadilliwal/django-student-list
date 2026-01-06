
from django.db.models.manager import BaseManager
from django.shortcuts import render
from students.models import Student


def home(request):
    students=Student.objects.all()
    context={
        'students':students,
            }
    return render(request, 'home.html',context)