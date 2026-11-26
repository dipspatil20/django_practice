from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class TasksModel(models.Model):
    tname = models.CharField(max_length=30)
    desc = models.TextField(max_length=200)
    tadded_at = models.DateTimeField(auto_now_add=True)
    tstatus = models.BooleanField(default=False)
    def __str__(self):
        return self.tname

class CategoryModel(models.Model):
    cat = models.CharField(max_length=30)
    def __str__(self):
        return self.cat

class UserTaskModel(models.Model):
    cat = models.ForeignKey(CategoryModel, on_delete=models.CASCADE)
    task = models.ForeignKey(TasksModel, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)
    status = models.BooleanField(default=False)


