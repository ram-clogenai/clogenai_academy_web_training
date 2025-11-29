from django.urls import path
from . import views

app_name = 'week_four'

urlpatterns = [
    # Home page
    path('', views.home_view, name='home'),
    
    # Contact form pages
    path('contact/', views.contact_view, name='contact'),
    path('contact/thanks/', views.thanks_view, name='thanks'),
    path('contact/list/', views.contact_list_view, name='contact_list'),
    
    # Feedback form pages
    path('feedback/', views.feedback_view, name='feedback'),
    path('feedback/success/', views.feedback_success_view, name='feedback_success'),
    path('feedback/list/', views.feedback_list_view, name='feedback_list'),
    
    # Newsletter subscription
    path('newsletter/', views.newsletter_view, name='newsletter'),
    path('newsletter/success/', views.newsletter_success_view, name='newsletter_success'),
    
    # Styled contact demo (frontend basics)
    path('styled-contact/', views.styled_contact_view, name='styled_contact'),
    
    # AJAX demo
    path('ajax-feedback/', views.ajax_feedback_view, name='ajax_feedback'),
    
    # Form rendering demo
    path('form-rendering/', views.form_rendering_demo, name='form_rendering_demo'),
    
    # Messages framework demo
    path('messages-demo/', views.messages_demo_view, name='messages_demo'),
]
