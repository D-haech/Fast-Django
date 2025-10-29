from django.db import models
from django.contrib.auth.models import User




# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=100)
    class_name = models.CharField(max_length=50)
    admission_number = models.CharField(unique= True, max_length=20)
    date_of_birth = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.name} ({self.class_name})"
    
class Subject (models.Model):
    name= models.CharField(max_length=100)
    teacher = models.ForeignKey(User,null=True, blank=True, on_delete=models.SET_NULL,)

    def __str__(self):
        return self.name

class ProgressRecord(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    score = models.FloatField()
    term = models.CharField( max_length=20)
    date_recorded = models.DateTimeField( auto_now=True)

    def __str__(self):
        return self.student.name
    






