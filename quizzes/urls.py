# quizzes/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.quiz_list, name='quiz_list'),
    path('<int:pk>/', views.quiz_redirect, name='quiz_redirect'),
    path('<int:pk>/question/<int:qnum>/', views.quiz_detail, name='quiz_detail_page'),
]
