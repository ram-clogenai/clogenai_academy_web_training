"""
Week 10: URL Configuration for Testing & Debugging Demo
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

app_name = 'week_ten'

# DRF Router for API endpoints
router = DefaultRouter()
router.register(r'tasks', views.TaskViewSet, basename='api-task')

urlpatterns = [
    # Home page
    path('', views.HomeView.as_view(), name='home'),
    
    # Task CRUD - Template Views
    path('tasks/', views.TaskListView.as_view(), name='task_list'),
    path('tasks/create/', views.TaskCreateView.as_view(), name='task_create'),
    path('tasks/<int:pk>/', views.TaskDetailView.as_view(), name='task_detail'),
    path('tasks/<int:pk>/edit/', views.TaskUpdateView.as_view(), name='task_edit'),
    path('tasks/<int:pk>/delete/', views.TaskDeleteView.as_view(), name='task_delete'),
    
    # Task Actions
    path('tasks/<int:pk>/comment/', views.add_comment, name='add_comment'),
    path('tasks/<int:pk>/toggle/', views.toggle_task_status, name='toggle_status'),
    path('tasks/quick-create/', views.quick_create_task, name='quick_create'),
    
    # API Endpoints
    path('api/', include(router.urls)),
    path('api/stats/', views.api_task_stats, name='api_stats'),
    
    # Debugging Demo
    path('debug/', views.debugging_demo, name='debugging_demo'),
]
