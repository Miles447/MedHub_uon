from django.urls import path
from . import views

urlpatterns = [
    path('', views.quiz_list, name='quiz_list'),
    path('<int:pk>/question/<int:qnum>/', views.quiz_detail_page, name='quiz_detail_page'),
    path('<int:pk>/result/', views.quiz_result, name='quiz_result'),
]
