from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=250)
    age=models.BigIntegerField()
    kurs=models.PositiveIntegerField(max_length=5)
    def __str__(self):
        return self.name

class Reja(models.Model):
    sarlavha=models.CharField(max_length=250)
    batafsil=models.CharField()
    sana=models.DateField(auto_now=True)
    bajarildi=models.BooleanField()
    student=models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )
    def __str__(self):
        return self.sarlavha
