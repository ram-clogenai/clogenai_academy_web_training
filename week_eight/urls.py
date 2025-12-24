"""
Week 8: URL Configuration for AI Features

This module defines URL patterns for all AI feature views.
"""

from django.urls import path
from . import views

app_name = 'week_eight'

urlpatterns = [
    # Main pages
    path('', views.home, name='home'),
    path('chatbot/', views.chatbot, name='chatbot'),
    path('summarizer/', views.summarizer, name='summarizer'),
    path('qa/', views.qa, name='qa'),
    path('rewriter/', views.rewriter, name='rewriter'),
    path('playground/', views.playground, name='playground'),
    
    # API endpoints
    path('api/status/', views.api_status, name='api_status'),
    path('api/chat/', views.api_chat, name='api_chat'),
    path('api/summarize/', views.api_summarize, name='api_summarize'),
]
