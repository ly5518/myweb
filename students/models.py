from django.db import models

# Create your models here.
class Person(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)

class Student(models.Model):
    student_id = models.CharField(max_length=10) 
    name = models.CharField(max_length=10)
    password = models.CharField(max_length=15)
    sex = models.CharField(max_length=2)
    school = models.CharField(max_length=20)
    major = models.CharField(max_length=20)
    age = models.IntegerField() #默认4字节
