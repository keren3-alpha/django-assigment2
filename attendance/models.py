from django.db import models

# Create your models here.
class StudentAttendance(models.Model):
    name = models.CharField()
    student_id = models.CharField(max_length=50, unique=True)
    is_present = models.BooleanField()
    date = models.DateField()