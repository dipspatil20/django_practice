from django.db import models

# Create your models here.
class DoctorsModel(models.Model):
    name = models.CharField(max_length=30)
    contact = models.IntegerField(blank=False)
    email = models.EmailField(blank=False)
    spec = models.CharField(max_length=30)
    is_avail = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class PatientsModel(models.Model):
    name = models.CharField(max_length=30)
    contact = models.IntegerField(blank=False)
    email = models.EmailField(blank=False)
    cause = models.CharField(max_length=30)

    def __str__(self):
        return self.name

class AppointmentsModel(models.Model):
    patient = models.ForeignKey(PatientsModel, on_delete=models.CASCADE)
    doctor = models.ForeignKey(DoctorsModel, on_delete=models.CASCADE)
    app_date = models.DateField()
    app_time = models.TimeField()
    status = models.CharField(max_length=15) # completed, pending