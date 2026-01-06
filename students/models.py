from django.db import models

class Student(models.Model):

    # Choices for year
    YEAR_CHOICES = [
    ('1', 'First Year'),
    ('2', 'Second Year'),
    ('3', 'Third Year'),
    ('4', 'Fourth Year'),
    ('INT', 'Internship'),
]

    # Choices for gender
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='images')
    email = models.EmailField(max_length=100, unique=True)
    phone = models.CharField(max_length=10)

    # New fields
    year = models.CharField(max_length=20, choices=YEAR_CHOICES)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    

# Create your models here.
