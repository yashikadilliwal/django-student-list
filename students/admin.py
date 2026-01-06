from django.contrib import admin
from .models import Student
# Register your models here.

class StudentAdmin(admin.ModelAdmin):
    list_display = (
        'first_name',
        'last_name',
        'year',
        'gender',
        'email',
    )

    list_filter = (
        'year',
        'gender',
    )

    search_fields = (
        'first_name',
        'last_name',
        'email',
    )


admin.site.register(Student, StudentAdmin)