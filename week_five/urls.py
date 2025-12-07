from django.urls import path
from . import views

app_name = 'week_five'

urlpatterns = [
    # Home page
    path('', views.home, name='home'),
    
    # Authentication URLs
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Protected pages
    path('dashboard/', views.dashboard, name='dashboard'),
    path('staff/', views.staff_only, name='staff_only'),
    
    # Demo pages
    path('user-identity/', views.user_identity_demo, name='user_identity_demo'),
    path('session-info/', views.session_info, name='session_info'),
]
