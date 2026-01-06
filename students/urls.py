from django.urls import path
from . import views

urlpatterns = [
    path('<int:id>/',views.student_details,name='student_details')
]


