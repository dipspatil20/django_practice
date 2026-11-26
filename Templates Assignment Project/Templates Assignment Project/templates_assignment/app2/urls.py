from django.urls import path
from app2 import views

urlpatterns = [
    path('fashion', views.fashion),
    path('groceries', views.groceries),
    path('elect', views.electronics)
]