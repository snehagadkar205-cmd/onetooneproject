from django.db import models

class student(models.Model):
    name = models.CharField(max_length=100)
    marks = models.IntegerField()
    city = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class course(models.Model):
    student = models.OneToOneField(student, on_delete=models.CASCADE)
    course_name = models.CharField(max_length=100)
    fees = models.IntegerField()

    def __str__(self):
        return self.course_name
