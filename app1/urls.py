from django.urls import path
from app1 import views
urlpatterns = [
    path('',views.home, name='home'),
    path('skill/', views.skill, name='skill'),
    path('project/', views.project, name='project'),
]
