from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib import messages
from django.core.paginator import Paginator
from django.views.decorators.http import require_http_methods
from django.http import JsonResponse

from .forms import ContactForm, FeedbackForm, NewsletterForm, StyledContactForm
from .models import ContactMessage, Feedback, NewsletterSubscription


def home_view(request):
    """
    Week 4 home page - demonstrates navigation to different form examples.
    """
    return render(request, 'week_four/home.html')


# ============================================================================
# CONTACT FORM - Demonstrates POST/Redirect/GET, validation, and file uploads
# ============================================================================

def contact_view(request):
    """
    Contact form view demonstrating:
    - POST/Redirect/GET pattern
    - Form validation and error handling
    - File upload handling
    - Django messages framework
    - CSRF protection
    """
    if request.method == 'POST':
        form = ContactForm(request.POST, request.FILES)
        if form.is_valid():
            # Save the contact message
            contact_msg = form.save()
            
            # Add success message
            messages.success(
                request, 
                f'Thank you, {contact_msg.name}! Your message has been submitted successfully.'
            )
            
            # Redirect to thank you page (PRG pattern)
            return redirect(reverse('week_four:thanks'))
        else:
            # Add error message
            messages.error(
                request, 
                'Please correct the errors below and resubmit the form.'
            )
    else:
        # GET request - show empty form
        form = ContactForm()
    
    return render(request, 'week_four/contact_form.html', {'form': form})


def thanks_view(request):
    """Thank you page after successful contact form submission"""
    return render(request, 'week_four/contact_thanks.html')


def contact_list_view(request):
    """
    List all contact messages with pagination.
    In production, this would be restricted to admin users only.
    """
    contact_messages = ContactMessage.objects.all()
    
    # Pagination - 10 items per page
    paginator = Paginator(contact_messages, 10)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'week_four/contact_list.html', {
        'page_obj': page_obj,
        'total_count': paginator.count
    })


# ============================================================================
# FEEDBACK FORM - Demonstrates ModelForm with choices and custom validation
# ============================================================================

@require_http_methods(["GET", "POST"])
def feedback_view(request):
    """
    Feedback submission form demonstrating:
    - ModelForm with choices (rating)
    - RadioSelect widget
    - Optional fields
    - Cross-field validation
    """
    if request.method == 'POST':
        form = FeedbackForm(request.POST, request.FILES)
        if form.is_valid():
            feedback = form.save()
            
            # Different messages based on rating
            if feedback.rating >= 4:
                messages.success(
                    request,
                    f'Thank you for your {feedback.rating}-star rating! We\'re glad you had a great experience.'
                )
            elif feedback.rating == 3:
                messages.info(
                    request,
                    'Thank you for your feedback. We\'ll work to improve your experience.'
                )
            else:
                messages.warning(
                    request,
                    'We\'re sorry to hear you had a less than ideal experience. We\'ll review your feedback carefully.'
                )
            
            return redirect(reverse('week_four:feedback_success'))
        else:
            messages.error(request, 'Please correct the errors in the form.')
    else:
        form = FeedbackForm()
    
    return render(request, 'week_four/feedback_form.html', {'form': form})


def feedback_success_view(request):
    """Success page after feedback submission"""
    return render(request, 'week_four/feedback_success.html')


def feedback_list_view(request):
    """List all feedback submissions"""
    feedbacks = Feedback.objects.all()
    
    # Calculate average rating
    total_feedback = feedbacks.count()
    if total_feedback > 0:
        avg_rating = sum(f.rating for f in feedbacks) / total_feedback
    else:
        avg_rating = 0
    
    return render(request, 'week_four/feedback_list.html', {
        'feedbacks': feedbacks,
        'average_rating': round(avg_rating, 1),
        'total_count': total_feedback
    })


# ============================================================================
# NEWSLETTER - Demonstrates simple form with duplicate checking
# ============================================================================

def newsletter_view(request):
    """
    Newsletter subscription form demonstrating:
    - Simple ModelForm
    - Duplicate email checking
    - Boolean field validation
    """
    if request.method == 'POST':
        form = NewsletterForm(request.POST)
        if form.is_valid():
            subscription = form.save()
            messages.success(
                request,
                f'Welcome, {subscription.name or "there"}! You\'ve been subscribed to our newsletter.'
            )
            return redirect(reverse('week_four:newsletter_success'))
        else:
            messages.error(request, 'Please check the form for errors.')
    else:
        form = NewsletterForm()
    
    return render(request, 'week_four/newsletter_form.html', {'form': form})


def newsletter_success_view(request):
    """Success page after newsletter subscription"""
    return render(request, 'week_four/newsletter_success.html')


# ============================================================================
# STYLED CONTACT - Demonstrates frontend basics and custom rendering
# ============================================================================

def styled_contact_view(request):
    """
    Styled contact page demonstrating:
    - Custom HTML/CSS styling
    - Manual form field rendering
    - JavaScript interactivity
    - Responsive design
    """
    if request.method == 'POST':
        form = StyledContactForm(request.POST)
        if form.is_valid():
            # In a real app, you'd process the data here
            # For demo, just show success message
            messages.success(
                request,
                'Your message has been received! We\'ll get back to you soon.'
            )
            return redirect(reverse('week_four:styled_contact'))
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = StyledContactForm()
    
    return render(request, 'week_four/styled_contact.html', {'form': form})


# ============================================================================
# AJAX DEMO - Demonstrates AJAX form submission (progressive enhancement)
# ============================================================================

def ajax_feedback_view(request):
    """
    AJAX feedback submission demonstrating:
    - JSON response
    - Progressive enhancement
    - Client-side form handling
    """
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        
        # Check if this is an AJAX request
        is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
        
        if form.is_valid():
            feedback = form.save()
            
            if is_ajax:
                # Return JSON response for AJAX requests
                return JsonResponse({
                    'success': True,
                    'message': f'Thank you for your {feedback.rating}-star rating!',
                    'rating': feedback.rating,
                    'feedback_id': feedback.pk
                })
            else:
                # Traditional redirect for non-AJAX requests
                messages.success(request, 'Thank you for your feedback!')
                return redirect(reverse('week_four:feedback_success'))
        else:
            if is_ajax:
                # Return errors as JSON
                return JsonResponse({
                    'success': False,
                    'errors': form.errors
                }, status=400)
            else:
                messages.error(request, 'Please correct the errors.')
    else:
        form = FeedbackForm()
    
    return render(request, 'week_four/ajax_feedback.html', {'form': form})


# ============================================================================
# CUSTOM RENDERING DEMO - Shows different ways to render forms
# ============================================================================

def form_rendering_demo(request):
    """
    Demonstrates different form rendering techniques:
    - {{ form.as_p }}
    - {{ form.as_table }}
    - {{ form.as_ul }}
    - Manual field rendering
    - Custom widget rendering
    """
    form = ContactForm()
    feedback_form = FeedbackForm()
    
    return render(request, 'week_four/form_rendering_demo.html', {
        'contact_form': form,
        'feedback_form': feedback_form
    })


# ============================================================================
# MESSAGES DEMO - Demonstrates all message types
# ============================================================================

def messages_demo_view(request):
    """
    Demonstrates all Django message types:
    - success
    - info
    - warning
    - error
    - debug
    """
    action = request.GET.get('action')
    
    if action == 'success':
        messages.success(request, 'This is a success message! Operation completed successfully.')
    elif action == 'info':
        messages.info(request, 'This is an info message. Here\'s some useful information.')
    elif action == 'warning':
        messages.warning(request, 'This is a warning message. Please be careful!')
    elif action == 'error':
        messages.error(request, 'This is an error message. Something went wrong!')
    elif action == 'debug':
        messages.debug(request, 'This is a debug message. Visible in DEBUG mode only.')
    elif action == 'all':
        messages.debug(request, 'Debug: This message helps with debugging.')
        messages.info(request, 'Info: Here is some information.')
        messages.success(request, 'Success: The operation was successful!')
        messages.warning(request, 'Warning: Please review this carefully.')
        messages.error(request, 'Error: An error occurred during processing.')
    
    return render(request, 'week_four/messages_demo.html')
