from django import forms
from .models import TasksModel, CategoryModel, UserTaskModel

class TasksModelForm(forms.ModelForm):
    class Meta:
        model = TasksModel
        fields = ['tname', 'desc', 'tstatus']

class CategoryModelForm(forms.ModelForm):
    class Meta:
        model = CategoryModel
        fields = ['cat']

class UserTaskModelForm(forms.ModelForm):
    class Meta:
        model = UserTaskModel
        fields = ['cat', 'task', 'status']
