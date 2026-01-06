from django.shortcuts import get_object_or_404, render
from students.models import Student

# Create your views here.
def student_details(request, id):
    student=get_object_or_404(Student,id=id) 
    context={
        'student':student,
    }
    return render(request, 'student_details.html', context)