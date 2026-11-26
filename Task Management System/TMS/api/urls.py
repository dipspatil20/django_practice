from django.urls import path
from .import views

urlpatterns = [
    path('api/',views.create_read, name='cr'),
    path('api/<int:id>', views.read_update_delete, name='rud')   
]
