from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('surprise/', views.surprise, name='surprise'),
    path('valentine/', views.valentine, name='valentine'),
    path('memory-ride/', views.memory_ride, name='memory_ride'),  # new page
]
