"""
URL configuration for django_training project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('week_two.urls')),
    path('week3/', include('week_three.urls')),
    path('week4/', include('week_four.urls')),
    path('week5/', include('week_five.urls')),
    path('api/', include('week_six.urls')),  # Week 6: REST API endpoints
    path('week8/', include('week_eight.urls')),  # Week 8: AI Features
    path('week9/', include('week_nine.urls')),  # Week 9: Data Visualization & Reports
    path('week10/', include('week_ten.urls')),  # Week 10: Testing & Debugging
]
