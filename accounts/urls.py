from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Empty path goes to home
]
