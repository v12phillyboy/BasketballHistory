from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('timeline/', views.timeline, name='timeline'),
    path('memory/', views.memory, name='memory'),
    path('memory/<int:pk>/', views.memory_detail, name='memory_detail'),
    path('register/', views.register, name='register'),
    path('memory/add/', views.add_memory, name='add_memory'),
    path('memory/<int:pk>/edit/', views.edit_memory, name='edit_memory'),
    path('memory/<int:pk>/delete/', views.delete_memory, name='delete_memory'),
]




