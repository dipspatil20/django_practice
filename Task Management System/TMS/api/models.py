from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=15)
    contact = models.IntegerField()
    email = models.EmailField()
    desig = models.CharField(max_length=20)

    def __str__(self):
        return self.name
    