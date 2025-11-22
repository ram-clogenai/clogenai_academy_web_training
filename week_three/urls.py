from django.urls import path
from . import views

app_name = 'week_three'

urlpatterns = [
    path('', views.student_list, name='index'),
    path('students/', views.student_list, name='student_list'),
    path('students/<int:pk>/', views.student_detail, name='student_detail'),
    path('courses/', views.course_list, name='course_list'),
    path('analytics/', views.analytics, name='analytics'),
]
