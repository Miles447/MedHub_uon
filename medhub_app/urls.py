
from django.urls import include, path

from quizzes import admin
from .import views

urlpatterns = [
    path('', views.home, name='home'),
    path('documents/', views.documents, name='documents'),
    path('histology/', views.histology, name='histology'),
    path('videos/', views.videos, name='videos'),
     
]
