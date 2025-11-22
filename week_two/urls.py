from django.urls import path
from . import views

app_name = 'week_two'

urlpatterns = [
    # Dynamic Greeting Page routes
    path('hello/', views.hello, name='hello'),
    path('hello/<str:username>/', views.hello_username, name='hello_username'),
    
    # Poll Results route
    path('polls/', views.poll_results, name='poll_results'),
    
    # Blog routes
    path('', views.blog_home, name='blog_home'),
    path('about/', views.about, name='about'),
    path('posts/<int:post_id>/', views.blog_post, name='blog_post'),
]
