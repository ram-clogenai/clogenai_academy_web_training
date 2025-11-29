# Week 4: Django Forms, User Interaction & Frontend Fundamentals - Complete Session Guide

## Table of Contents
1. [Frontend Basics: HTML, CSS & JavaScript](#section-1-frontend-basics)
2. [Django Forms: Building & Rendering](#section-2-django-forms)
3. [Form Submission, Validation & POST/Redirect/GET](#section-3-form-submission)
4. [Django Messages Framework](#section-4-messages-framework)
5. [Demo Application Structure](#demo-structure)
6. [Hands-On Exercises](#exercises)
7. [Running the Demo](#running)

---

## Overview

This week transforms your Django project into a truly interactive web application. You'll learn to:
- Handle user input through Django forms
- Validate data on the server side
- Provide user feedback with the messages framework
- Enhance UI with HTML, CSS, and JavaScript
- Apply security best practices (CSRF, file validation)

By week's end, you'll have built multiple interactive forms with validation, styling, and user feedback.

---

## Section 1: Frontend Basics - HTML, CSS & JavaScript {#section-1-frontend-basics}

### Learning Objectives
- Understand HTML/CSS/JS roles in Django templates
- Build accessible, semantic HTML forms
- Style pages with CSS (flexbox, grid, responsive design)
- Add JavaScript interactivity
- Use Django's static files system

### 1.0 What are HTML, CSS, and JavaScript?

Before diving into Django forms, it's essential to understand the three core technologies that power the web frontend:

#### HTML (HyperText Markup Language)
**What it is:** HTML is the standard markup language for creating web pages. It defines the **structure and content** of a webpage using a system of tags and elements.

**What it's used for:**
- Defining the structure of web pages (headings, paragraphs, lists, forms, tables, etc.)
- Creating semantic content that browsers and search engines can understand
- Building forms for user input (text fields, buttons, dropdowns, checkboxes)
- Embedding images, videos, and other media
- Creating links between pages

**Example:**
```html
<!-- HTML defines WHAT content appears on the page -->
<h1>Welcome to My Website</h1>
<p>This is a paragraph of text.</p>
<form>
    <label>Name:</label>
    <input type="text" name="username">
    <button type="submit">Submit</button>
</form>
```

#### CSS (Cascading Style Sheets)
**What it is:** CSS is a stylesheet language that controls the **visual presentation and layout** of HTML elements. It separates content (HTML) from presentation (CSS).

**What it's used for:**
- Styling HTML elements (colors, fonts, sizes, spacing)
- Creating responsive layouts that work on different screen sizes
- Positioning and aligning elements on the page
- Adding animations and transitions for interactive effects
- Creating consistent design systems across multiple pages
- Making websites visually appealing and user-friendly

**Example:**
```css
/* CSS defines HOW content looks */
h1 {
    color: blue;
    font-size: 32px;
    text-align: center;
}

form {
    background-color: #f5f5f5;
    padding: 20px;
    border-radius: 8px;
}

button {
    background-color: #007bff;
    color: white;
    padding: 10px 20px;
    border: none;
    cursor: pointer;
}
```

#### JavaScript (JS)
**What it is:** JavaScript is a programming language that adds **interactivity and dynamic behavior** to web pages. It runs in the browser and can manipulate HTML and CSS in real-time.

**What it's used for:**
- Adding interactive features (dropdowns, modals, tabs, accordions)
- Validating form inputs before submission (client-side validation)
- Making asynchronous requests to servers (AJAX/Fetch API) without page reloads
- Manipulating the DOM (Document Object Model) to update content dynamically
- Creating animations and visual effects
- Handling user events (clicks, mouse movements, keyboard input)
- Building complex single-page applications (SPAs)

**Example:**
```javascript
// JavaScript defines HOW content behaves and responds to user actions
document.querySelector('button').addEventListener('click', function() {
    const input = document.querySelector('input[name="username"]');
    
    if (input.value === '') {
        alert('Please enter your name!');
    } else {
        alert('Hello, ' + input.value + '!');
    }
});

// Auto-hide alerts after 3 seconds
setTimeout(function() {
    document.querySelector('.alert').style.display = 'none';
}, 3000);
```

#### How They Work Together

Think of building a house:
- **HTML** = The structure (walls, rooms, doors, windows)
- **CSS** = The design/decoration (paint, furniture, lighting)
- **JavaScript** = The functionality (electricity, plumbing, smart home features)

**In a Django Application:**
```html
<!-- HTML structure in Django template -->
{% load static %}
<!DOCTYPE html>
<html>
<head>
    <!-- CSS for styling -->
    <link rel="stylesheet" href="{% static 'css/style.css' %}">
</head>
<body>
    <h1>Contact Form</h1>
    
    <form method="post">
        {% csrf_token %}
        {{ form.as_p }}
        <button type="submit" id="submit-btn">Submit</button>
    </form>
    
    <!-- JavaScript for interactivity -->
    <script src="{% static 'js/script.js' %}"></script>
</body>
</html>
```

**Key Takeaway:** Django generates HTML on the server side, but you still need CSS for styling and JavaScript for interactive features. Understanding these three technologies is crucial for building modern, user-friendly web applications.

### 1.1 HTML Form Structure

#### Basic Form Elements
```html
<form method="post" action="{% url 'week_four:contact' %}">
    {% csrf_token %}
    
    <!-- Text Input -->
    <label for="name">Name:</label>
    <input type="text" id="name" name="name" required>
    
    <!-- Email Input -->
    <label for="email">Email:</label>
    <input type="email" id="email" name="email" required>
    
    <!-- Textarea -->
    <label for="message">Message:</label>
    <textarea id="message" name="message" rows="5"></textarea>
    
    <!-- File Upload -->
    <label for="file">Attachment:</label>
    <input type="file" id="file" name="attachment">
    
    <!-- Radio Buttons -->
    <fieldset>
        <legend>Contact Method:</legend>
        <input type="radio" id="email_method" name="contact_method" value="email">
        <label for="email_method">Email</label>
        
        <input type="radio" id="phone_method" name="contact_method" value="phone">
        <label for="phone_method">Phone</label>
    </fieldset>
    
    <!-- Checkbox -->
    <input type="checkbox" id="subscribe" name="subscribe">
    <label for="subscribe">Subscribe to newsletter</label>
    
    <!-- Submit Button -->
    <button type="submit">Send Message</button>
</form>
```

**Key Attributes:**
- `method="post"` - Required for data submission
- `enctype="multipart/form-data"` - Required for file uploads
- `id` and `for` - Link labels to inputs (accessibility)
- `required` - HTML5 validation (client-side only!)
- `name` - Field name sent to server

### 1.2 CSS Styling

#### Loading Static Files in Django
```html
{% load static %}
<!DOCTYPE html>
<html>
<head>
    <link rel="stylesheet" href="{% static 'week_four/css/contact.css' %}">
</head>
<body>
    <!-- Your content -->
    <script src="{% static 'week_four/js/contact.js' %}"></script>
</body>
</html>
```

#### Example CSS for Forms
```css
/* Form Container */
.form-container {
    max-width: 600px;
    margin: 40px auto;
    padding: 30px;
    background: white;
    border-radius: 8px;
    box-shadow: 0 2px 12px rgba(0,0,0,0.1);
}

/* Form Groups */
.form-group {
    margin-bottom: 20px;
}

.form-group label {
    display: block;
    font-weight: 600;
    margin-bottom: 8px;
    color: #333;
}

.form-group input,
.form-group textarea {
    width: 100%;
    padding: 10px;
    border: 2px solid #ddd;
    border-radius: 5px;
    font-size: 1rem;
    transition: border-color 0.3s ease;
}

.form-group input:focus,
.form-group textarea:focus {
    outline: none;
    border-color: #667eea;
    box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

/* Error States */
.form-group.error input,
.form-group.error textarea {
    border-color: #dc3545;
}

.error-message {
    color: #dc3545;
    font-size: 0.875rem;
    margin-top: 5px;
}

/* Buttons */
.btn {
    padding: 12px 24px;
    background: #667eea;
    color: white;
    border: none;
    border-radius: 5px;
    font-size: 1rem;
    cursor: pointer;
    transition: all 0.3s ease;
}

.btn:hover {
    background: #5568d3;
    transform: translateY(-2px);
}

.btn:disabled {
    background: #ccc;
    cursor: not-allowed;
}

/* Responsive Design */
@media (max-width: 768px) {
    .form-container {
        margin: 20px;
        padding: 20px;
    }
}
```

#### CSS Grid and Flexbox
```css
/* Two-column form layout */
.form-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 20px;
}

/* Flexbox for form actions */
.form-actions {
    display: flex;
    gap: 10px;
    justify-content: flex-end;
}
```

### 1.3 JavaScript Interactivity

#### Disable Submit Button on Form Submission
```javascript
document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('contact-form');
    const submitBtn = document.getElementById('submit-btn');
    
    form.addEventListener('submit', function() {
        submitBtn.disabled = true;
        submitBtn.textContent = 'Submitting...';
    });
});
```

#### Character Counter
```javascript
const messageField = document.querySelector('[name="message"]');
const charCount = document.getElementById('char-count');

messageField.addEventListener('input', function() {
    const count = this.value.length;
    charCount.textContent = count;
    
    if (count > 450) {
        charCount.style.color = 'red';
    } else {
        charCount.style.color = '#666';
    }
});
```

#### Auto-Fade Alerts
```javascript
setTimeout(function() {
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function(alert) {
        alert.style.transition = 'opacity 0.5s ease';
        alert.style.opacity = '0';
        setTimeout(() => alert.remove(), 500);
    });
}, 4000);
```

### 1.4 Mini-Project: Styled Contact Page

**Objective:** Create a fully styled contact form with:
- Custom HTML structure
- CSS styling with responsive design
- JavaScript for character counter and submit button disable
- Form validation display

**Demo Location:** `/week4/styled-contact/`

**Files to Examine:**
- `week_four/templates/week_four/styled_contact.html`
- `week_four/static/week_four/css/styled.css`
- `week_four/static/week_four/js/styled.js`

---

## Section 2: Django Forms - Building & Rendering {#section-2-django-forms}

### Learning Objectives
- Build Django `Form` and `ModelForm` classes
- Understand form fields, widgets, and validation
- Render forms in templates (multiple methods)
- Customize form appearance with widgets and CSS classes
- Handle file uploads

### 2.1 Creating Forms in Django

#### Basic Form Class
```python
from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your name'
        }),
        label='Full Name'
    )
    
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'your.email@example.com'
        })
    )
    
    subject = forms.CharField(
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    
    message = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 5,
            'placeholder': 'Type your message here...'
        })
    )
    
    attachment = forms.FileField(
        required=False,
        widget=forms.FileInput(attrs={'class': 'form-control'})
    )
```

#### ModelForm (Maps to Database Model)
```python
from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message', 'attachment']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'subject': forms.TextInput(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={'rows': 5, 'class': 'form-control'}),
            'attachment': forms.FileInput(attrs={'class': 'form-control'})
        }
        labels = {
            'name': 'Full Name',
            'email': 'Email Address',
            'subject': 'Subject (Optional)',
            'message': 'Your Message'
        }
```

### 2.2 Common Form Fields

```python
# Text fields
name = forms.CharField(max_length=100)
email = forms.EmailField()
url = forms.URLField()
slug = forms.SlugField()

# Numeric fields
age = forms.IntegerField(min_value=0, max_value=120)
price = forms.DecimalField(max_digits=10, decimal_places=2)
rating = forms.FloatField()

# Date/Time fields
birth_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
appointment = forms.DateTimeField()
duration = forms.TimeField()

# Boolean fields
agree_terms = forms.BooleanField(required=True)
subscribe = forms.BooleanField(required=False)

# Choice fields
CHOICES = [('1', 'Option 1'), ('2', 'Option 2')]
choice = forms.ChoiceField(choices=CHOICES)
multi_choice = forms.MultipleChoiceField(choices=CHOICES)

# File fields
image = forms.ImageField()
document = forms.FileField()
```

### 2.3 Custom Widgets

```python
from django import forms

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['name', 'email', 'rating', 'comments']
        widgets = {
            # Radio buttons for rating
            'rating': forms.RadioSelect(choices=[
                (1, '⭐ Poor'),
                (2, '⭐⭐ Fair'),
                (3, '⭐⭐⭐ Good'),
                (4, '⭐⭐⭐⭐ Very Good'),
                (5, '⭐⭐⭐⭐⭐ Excellent')
            ]),
            # Custom textarea
            'comments': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Share your thoughts...'
            }),
            # Date picker
            'date': forms.DateInput(attrs={'type': 'date'}),
            # Dropdown select
            'category': forms.Select(attrs={'class': 'form-select'}),
            # Checkboxes for multiple selection
            'tags': forms.CheckboxSelectMultiple()
        }
```

### 2.4 Rendering Forms in Templates

#### Method 1: Quick Rendering with `as_p`, `as_table`, `as_ul`
```html
<!-- Paragraphs -->
<form method="post">
    {% csrf_token %}
    {{ form.as_p }}
    <button type="submit">Submit</button>
</form>

<!-- Table rows -->
<form method="post">
    {% csrf_token %}
    <table>{{ form.as_table }}</table>
    <button type="submit">Submit</button>
</form>

<!-- List items -->
<form method="post">
    {% csrf_token %}
    <ul>{{ form.as_ul }}</ul>
    <button type="submit">Submit</button>
</form>
```

#### Method 2: Manual Field Rendering (Full Control)
```html
<form method="post" enctype="multipart/form-data">
    {% csrf_token %}
    
    <!-- Display non-field errors -->
    {% if form.non_field_errors %}
        <div class="alert alert-error">
            {{ form.non_field_errors }}
        </div>
    {% endif %}
    
    <!-- Render each field manually -->
    <div class="form-group {% if form.name.errors %}error{% endif %}">
        <label for="{{ form.name.id_for_label }}">
            {{ form.name.label }}
            {% if form.name.field.required %}<span class="required">*</span>{% endif %}
        </label>
        {{ form.name }}
        {% if form.name.errors %}
            {% for error in form.name.errors %}
                <div class="error-message">{{ error }}</div>
            {% endfor %}
        {% endif %}
        {% if form.name.help_text %}
            <small class="help-text">{{ form.name.help_text }}</small>
        {% endif %}
    </div>
    
    <!-- Repeat for other fields -->
    
    <button type="submit">Submit</button>
</form>
```

#### Method 3: Iterate Over Fields
```html
<form method="post">
    {% csrf_token %}
    
    {% for field in form %}
        <div class="form-field {% if field.errors %}error{% endif %}">
            {{ field.label_tag }}
            {{ field }}
            {% if field.errors %}
                <div class="field-errors">{{ field.errors }}</div>
            {% endif %}
            {% if field.help_text %}
                <small>{{ field.help_text }}</small>
            {% endif %}
        </div>
    {% endfor %}
    
    <button type="submit">Submit</button>
</form>
```

### 2.5 File Upload Handling

#### Model with File Field
```python
from django.db import models
from django.core.validators import FileExtensionValidator

def validate_file_size(value):
    filesize = value.size
    if filesize > 2 * 1024 * 1024:  # 2MB
        raise ValidationError("File size cannot exceed 2MB")

class ContactMessage(models.Model):
    attachment = models.FileField(
        upload_to='contact_attachments/',
        null=True,
        blank=True,
        validators=[
            FileExtensionValidator(allowed_extensions=['pdf', 'doc', 'docx', 'txt']),
            validate_file_size
        ]
    )
```

#### Form Template with File Upload
```html
<form method="post" enctype="multipart/form-data">
    {% csrf_token %}
    
    <div class="form-group">
        <label for="{{ form.attachment.id_for_label }}">Attachment</label>
        {{ form.attachment }}
        <small>Allowed: PDF, DOC, DOCX, TXT (max 2MB)</small>
    </div>
    
    <button type="submit">Upload</button>
</form>
```

#### View Handling File Upload
```python
def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST, request.FILES)  # Note request.FILES
        if form.is_valid():
            contact = form.save()
            # File is automatically saved to MEDIA_ROOT/contact_attachments/
            messages.success(request, 'Your message with attachment was submitted!')
            return redirect('week_four:thanks')
    else:
        form = ContactForm()
    return render(request, 'week_four/contact_form.html', {'form': form})
```

### 2.6 Mini-Project: Feedback Submission Form

**Objective:** Build a feedback form with:
- Rating field (radio buttons with star display)
- Name and email (optional)
- Comments textarea
- Image upload for screenshots
- Custom widget styling

**Demo Location:** `/week4/feedback/`

**Key Learning Points:**
- Using `RadioSelect` widget for ratings
- Making fields optional
- Image upload handling
- Custom CSS for radio buttons

---

## Section 3: Form Submission, Validation & POST/Redirect/GET {#section-3-form-submission}

### Learning Objectives
- Handle GET and POST requests in views
- Implement POST/Redirect/GET pattern
- Validate form data (field-level and cross-field)
- Display validation errors
- Understand CSRF protection

### 3.1 Basic Form View Pattern

```python
from django.shortcuts import render, redirect
from django.urls import reverse
from .forms import ContactForm

def contact_view(request):
    if request.method == 'POST':
        # Form submission (POST request)
        form = ContactForm(request.POST, request.FILES)
        if form.is_valid():
            # Process valid form data
            form.save()
            return redirect(reverse('week_four:thanks'))
        # If invalid, fall through to render form with errors
    else:
        # Display empty form (GET request)
        form = ContactForm()
    
    return render(request, 'week_four/contact_form.html', {'form': form})
```

### 3.2 POST/Redirect/GET (PRG) Pattern

**Problem:** If a user submits a form via POST and then refreshes the page, the browser will prompt to resubmit the form, potentially creating duplicate submissions.

**Solution:** After successfully processing a POST request, redirect to a different page (GET request).

```python
def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST, request.FILES)
        if form.is_valid():
            contact = form.save()
            
            # Store success message in session
            messages.success(request, f'Thank you, {contact.name}! Your message was submitted.')
            
            # REDIRECT (PRG pattern) - prevents duplicate submission on refresh
            return redirect(reverse('week_four:thanks'))
        else:
            # Show errors - don't redirect
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ContactForm()
    
    return render(request, 'week_four/contact_form.html', {'form': form})

def thanks_view(request):
    # This is a GET request after redirect
    return render(request, 'week_four/contact_thanks.html')
```

**Diagram:**
```
User submits form (POST) → 
View processes data → 
View redirects to success page (HTTP 302) → 
Browser makes GET request to success page → 
Success page displays
```

If user refreshes, they refresh the success page (GET), not the form submission (POST).

### 3.3 Form Validation

#### Field-Level Validation with `clean_<fieldname>()`
```python
from django import forms
from django.core.exceptions import ValidationError

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
    
    def clean_email(self):
        """Validate email field"""
        email = self.cleaned_data.get('email')
        
        # Check format
        if not '@' in email or not '.' in email.split('@')[-1]:
            raise ValidationError('Enter a valid email address.')
        
        # Block certain domains
        blocked_domains = ['tempmail.com', 'throwaway.email']
        domain = email.split('@')[-1].lower()
        if domain in blocked_domains:
            raise ValidationError('Please use a permanent email address.')
        
        return email
    
    def clean_message(self):
        """Validate message field"""
        message = self.cleaned_data.get('message')
        
        if len(message) < 10:
            raise ValidationError('Message must be at least 10 characters long.')
        
        if len(message) > 5000:
            raise ValidationError('Message cannot exceed 5000 characters.')
        
        # Check for spam keywords
        spam_keywords = ['viagra', 'casino', 'lottery']
        if any(keyword in message.lower() for keyword in spam_keywords):
            raise ValidationError('Message contains prohibited content.')
        
        return message
```

#### Cross-Field Validation with `clean()`
```python
class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'contact_method', 'message']
    
    def clean(self):
        """Validate multiple fields together"""
        cleaned_data = super().clean()
        contact_method = cleaned_data.get('contact_method')
        phone = cleaned_data.get('phone')
        email = cleaned_data.get('email')
        
        # Require phone if contact_method is 'phone'
        if contact_method == 'phone' and not phone:
            raise ValidationError(
                'Phone number is required when selecting phone as contact method.'
            )
        
        # If no subject, create one from message
        if not cleaned_data.get('subject'):
            message = cleaned_data.get('message', '')
            cleaned_data['subject'] = message[:50] if message else 'No subject'
        
        return cleaned_data
```

#### Model-Level Validators
```python
from django.core.validators import MinValueValidator, MaxValueValidator

class Feedback(models.Model):
    rating = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1, message='Rating must be at least 1'),
            MaxValueValidator(5, message='Rating cannot exceed 5')
        ]
    )
```

### 3.4 Displaying Validation Errors

#### Template Error Display
```html
<form method="post">
    {% csrf_token %}
    
    <!-- Non-field errors (from clean() method) -->
    {% if form.non_field_errors %}
        <div class="alert alert-error">
            <ul>
                {% for error in form.non_field_errors %}
                    <li>{{ error }}</li>
                {% endfor %}
            </ul>
        </div>
    {% endif %}
    
    <!-- Field-specific errors -->
    <div class="form-group {% if form.email.errors %}error{% endif %}">
        <label for="{{ form.email.id_for_label }}">Email</label>
        {{ form.email }}
        
        {% if form.email.errors %}
            {% for error in form.email.errors %}
                <div class="error-message">{{ error }}</div>
            {% endfor %}
        {% endif %}
    </div>
    
    <button type="submit">Submit</button>
</form>
```

### 3.5 CSRF Protection

Django automatically includes CSRF protection for POST requests.

**In Template:**
```html
<form method="post">
    {% csrf_token %}  <!-- Required! -->
    <!-- form fields -->
</form>
```

**What it Does:**
- Generates a unique token for each user session
- Includes token in form as hidden field
- Validates token on form submission
- Prevents Cross-Site Request Forgery attacks

**Testing CSRF:**
Try submitting a form without `{% csrf_token %}` - you'll get a 403 Forbidden error.

### 3.6 Honeypot Field (Spam Protection)

```python
class ContactForm(forms.ModelForm):
    # Hidden field that humans won't fill but bots will
    honeypot = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'style': 'display:none',
            'tabindex': '-1',
            'autocomplete': 'off'
        })
    )
    
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message']
    
    def clean_honeypot(self):
        """Reject if honeypot is filled"""
        honeypot = self.cleaned_data.get('honeypot')
        if honeypot:
            raise ValidationError('Bot submission detected.')
        return honeypot
```

### 3.7 Mini-Project: Contact Form Workflow

**Objective:** Implement complete form submission workflow:
- Display empty form on GET
- Process form on POST
- Validate all fields
- Save to database if valid
- Redirect to thank you page (PRG)
- Display errors if invalid
- Include honeypot spam protection
- Add file upload with validation

**Demo Location:** `/week4/contact/`

**Test Cases:**
1. Submit valid form → should save and redirect
2. Submit with invalid email → should show error
3. Submit with short message → should show error
4. Fill honeypot field → should reject
5. Upload file over 2MB → should show error
6. Refresh after submission → should not resubmit

---

## Section 4: Django Messages Framework {#section-4-messages-framework}

### Learning Objectives
- Use Django messages for flash notifications
- Display success, error, info, and warning messages
- Style messages with CSS
- Auto-dismiss messages with JavaScript
- Understand message levels and tags

### 4.1 Setting Up Messages

Messages framework is enabled by default in Django.

**Settings (already configured):**
```python
# settings.py

INSTALLED_APPS = [
    'django.contrib.messages',  # Required
]

MIDDLEWARE = [
    'django.contrib.sessions.middleware.SessionMiddleware',  # Required
    'django.contrib.messages.middleware.MessageMiddleware',  # Required
]

TEMPLATES = [{
    'OPTIONS': {
        'context_processors': [
            'django.contrib.messages.context_processors.messages',  # Required
        ],
    },
}]
```

### 4.2 Adding Messages in Views

```python
from django.contrib import messages

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save()
            
            # Success message
            messages.success(
                request, 
                f'Thank you, {contact.name}! Your message has been submitted.'
            )
            
            return redirect('week_four:thanks')
        else:
            # Error message
            messages.error(
                request,
                'Please correct the errors below and resubmit.'
            )
    else:
        form = ContactForm()
    
    return render(request, 'week_four/contact_form.html', {'form': form})
```

### 4.3 Message Levels

```python
from django.contrib import messages

# DEBUG - Development info (only shown if DEBUG=True)
messages.debug(request, 'Debug information for developers.')

# INFO - Informational messages
messages.info(request, 'Your session will expire in 5 minutes.')

# SUCCESS - Success confirmations
messages.success(request, 'Your profile was updated successfully!')

# WARNING - Warning messages
messages.warning(request, 'Your password will expire soon.')

# ERROR - Error notifications
messages.error(request, 'Failed to process your request. Please try again.')
```

### 4.4 Displaying Messages in Templates

```html
{% if messages %}
    <div class="messages">
        {% for message in messages %}
            <div class="alert alert-{{ message.tags }}" role="alert">
                <span class="alert-icon">
                    {% if message.tags == 'success' %}✓{% endif %}
                    {% if message.tags == 'error' %}✗{% endif %}
                    {% if message.tags == 'warning' %}⚠{% endif %}
                    {% if message.tags == 'info' %}ℹ{% endif %}
                </span>
                {{ message }}
                <button class="close" onclick="this.parentElement.remove()">×</button>
            </div>
        {% endfor %}
    </div>
{% endif %}
```

### 4.5 Styling Messages with CSS

```css
.messages {
    margin-bottom: 20px;
}

.alert {
    padding: 12px 16px;
    border-radius: 5px;
    margin-bottom: 10px;
    border-left: 4px solid;
    display: flex;
    align-items: center;
    animation: slideIn 0.3s ease;
}

@keyframes slideIn {
    from {
        opacity: 0;
        transform: translateY(-10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.alert-success {
    background: #d4edda;
    color: #155724;
    border-left-color: #28a745;
}

.alert-error,
.alert-danger {
    background: #f8d7da;
    color: #721c24;
    border-left-color: #dc3545;
}

.alert-warning {
    background: #fff3cd;
    color: #856404;
    border-left-color: #ffc107;
}

.alert-info {
    background: #d1ecf1;
    color: #0c5460;
    border-left-color: #17a2b8;
}

.alert-icon {
    font-size: 1.5rem;
    margin-right: 12px;
}

.alert .close {
    margin-left: auto;
    background: none;
    border: none;
    font-size: 1.5rem;
    cursor: pointer;
    opacity: 0.5;
}

.alert .close:hover {
    opacity: 1;
}
```

### 4.6 Auto-Dismiss with JavaScript

```javascript
// Auto-fade messages after 5 seconds
document.addEventListener('DOMContentLoaded', function() {
    setTimeout(function() {
        const messages = document.querySelectorAll('.messages .alert');
        messages.forEach(function(message) {
            message.style.transition = 'opacity 0.5s ease';
            message.style.opacity = '0';
            setTimeout(() => message.remove(), 500);
        });
    }, 5000);
});
```

### 4.7 Contextual Messages Based on Data

```python
def feedback_view(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save()
            
            # Different messages based on rating
            if feedback.rating >= 4:
                messages.success(
                    request,
                    f'Thank you for your {feedback.rating}-star rating! '
                    'We\'re glad you had a great experience.'
                )
            elif feedback.rating == 3:
                messages.info(
                    request,
                    'Thank you for your feedback. We\'ll work to improve your experience.'
                )
            else:
                messages.warning(
                    request,
                    'We\'re sorry to hear you had a less than ideal experience. '
                    'We\'ll review your feedback carefully.'
                )
            
            return redirect('week_four:feedback_success')
    else:
        form = FeedbackForm()
    
    return render(request, 'week_four/feedback_form.html', {'form': form})
```

### 4.8 Custom Message Tags (Bootstrap Compatible)

```python
# settings.py
from django.contrib.messages import constants as messages

MESSAGE_TAGS = {
    messages.DEBUG: 'debug',
    messages.INFO: 'info',
    messages.SUCCESS: 'success',
    messages.WARNING: 'warning',
    messages.ERROR: 'danger',  # Bootstrap uses 'danger' instead of 'error'
}
```

### 4.9 Mini-Project: User Feedback Alerts

**Objective:** Implement comprehensive messaging system:
- Show success message after form submission
- Show error message on validation failure
- Display contextual messages based on user input
- Style messages with different colors
- Add close button and auto-dismiss
- Test all message levels

**Demo Location:** `/week4/messages-demo/`

**Features:**
- Click buttons to trigger different message types
- See styled messages with icons
- Auto-fade after 4 seconds
- Manual close with × button

---

## Demo Application Structure {#demo-structure}

The `week_four` app contains multiple demo pages showcasing all concepts:

### Models (`models.py`)

```python
# ContactMessage - Main contact form with file upload
# Feedback - Rating-based feedback with image upload
# NewsletterSubscription - Simple email subscription
```

### Forms (`forms.py`)

```python
# ContactForm - Full-featured form with honeypot and validation
# FeedbackForm - Rating form with RadioSelect widget
# NewsletterForm - Simple form with boolean validation
# StyledContactForm - Non-model form for frontend demo
```

### Views (`views.py`)

```python
# home_view - Landing page with links to all demos
# contact_view - Contact form with file upload
# feedback_view - Feedback form with rating
# newsletter_view - Newsletter subscription
# styled_contact_view - Frontend basics demo
# ajax_feedback_view - AJAX submission demo
# form_rendering_demo - Shows different rendering techniques
# messages_demo_view - Messages framework showcase
```

### URL Patterns (`urls.py`)

```
/week4/ - Home page with demo links
/week4/contact/ - Contact form
/week4/contact/list/ - View all submissions (with pagination)
/week4/feedback/ - Feedback form
/week4/feedback/list/ - View all feedback
/week4/newsletter/ - Newsletter subscription
/week4/styled-contact/ - Styled contact demo
/week4/ajax-feedback/ - AJAX demo
/week4/form-rendering/ - Form rendering techniques
/week4/messages-demo/ - Messages framework demo
```

### Templates Structure

```
week_four/templates/week_four/
├── home.html - Landing page
├── contact_form.html - Contact form
├── contact_thanks.html - Success page
├── contact_list.html - List submissions (paginated)
├── feedback_form.html - Feedback form
├── feedback_success.html - Feedback success
├── feedback_list.html - View feedback
├── newsletter_form.html - Newsletter form
├── newsletter_success.html - Newsletter success
├── styled_contact.html - Frontend demo
├── ajax_feedback.html - AJAX demo
├── form_rendering_demo.html - Rendering techniques
└── messages_demo.html - Messages showcase
```

### Static Files Structure

```
week_four/static/week_four/
├── css/
│   ├── home.css - Landing page styles
│   ├── contact.css - Contact form styles
│   ├── feedback.css - Feedback styles
│   ├── newsletter.css - Newsletter styles
│   ├── styled.css - Frontend demo styles
│   ├── ajax.css - AJAX demo styles
│   ├── demo.css - Rendering demo styles
│   ├── success.css - Success page styles
│   └── messages.css - Messages demo styles
└── js/
    ├── contact.js - Contact form interactivity
    ├── feedback.js - Feedback form interactivity
    ├── styled.js - Frontend demo JavaScript
    ├── ajax.js - AJAX submission logic
    └── messages.js - Messages interactions
```

---

## Hands-On Exercises {#exercises}

### Exercise 1: Add Honeypot Spam Protection
**Objective:** Protect forms from bot submissions

1. Add a hidden honeypot field to ContactForm
2. Style it to be invisible (`display: none`)
3. Validate in `clean_honeypot()` - reject if filled
4. Test by filling the field manually

**Success Criteria:**
- Form submits normally when honeypot is empty
- Form is rejected with error when honeypot is filled

### Exercise 2: Client-Side Validation
**Objective:** Add HTML5 validation attributes

1. Add `required` attribute to mandatory fields
2. Add `pattern` attribute for email validation
3. Add `minlength` and `maxlength` attributes
4. Add `min` and `max` for numeric fields
5. Test by submitting invalid data

**Success Criteria:**
- Browser shows validation errors before submission
- Server-side validation still works if bypassed

### Exercise 3: Pagination for Contact Messages
**Objective:** Add pagination to contact list view

1. Import `Paginator` from `django.core.paginator`
2. Paginate contact messages (10 per page)
3. Add pagination controls in template
4. Style with CSS

**Code Hint:**
```python
from django.core.paginator import Paginator

def contact_list_view(request):
    messages = ContactMessage.objects.all()
    paginator = Paginator(messages, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'contact_list.html', {'page_obj': page_obj})
```

### Exercise 4: AJAX Form Submission
**Objective:** Submit form without page reload

1. Add JavaScript to intercept form submission
2. Use `fetch()` API to send data to server
3. Update view to detect AJAX and return JSON
4. Display success/error without reload

**Demo:** See `/week4/ajax-feedback/` for complete example

### Exercise 5: Multi-Step Form Wizard
**Objective:** Create a wizard with multiple steps

1. Create a form with 3 steps (personal info, preferences, review)
2. Store data in session between steps
3. Add prev/next buttons
4. Show progress indicator
5. Submit all data on final step

**Bonus:** Use JavaScript to save draft in localStorage

### Exercise 6: Custom Validators
**Objective:** Create reusable validators

1. Create a validator function for phone numbers
2. Create a validator for password strength
3. Create a validator for file types
4. Apply to form fields

**Example:**
```python
import re
from django.core.exceptions import ValidationError

def validate_phone_number(value):
    pattern = r'^\+?1?\d{9,15}$'
    if not re.match(pattern, value):
        raise ValidationError('Enter a valid phone number.')

class ContactForm(forms.Form):
    phone = forms.CharField(validators=[validate_phone_number])
```

### Exercise 7: Dynamic Forms
**Objective:** Add/remove form fields dynamically

1. Create a form to add multiple email addresses
2. Add JavaScript to add/remove email input fields
3. Process variable number of inputs in view
4. Validate all email addresses

### Exercise 8: Form Prefilling
**Objective:** Pre-fill form with existing data

1. Create an edit view for ContactMessage
2. Instantiate form with existing instance
3. Allow user to update and save
4. Show success message

**Code Hint:**
```python
def contact_edit_view(request, pk):
    contact = get_object_or_404(ContactMessage, pk=pk)
    if request.method == 'POST':
        form = ContactForm(request.POST, instance=contact)
        if form.is_valid():
            form.save()
            messages.success(request, 'Contact updated!')
            return redirect('week_four:contact_list')
    else:
        form = ContactForm(instance=contact)
    return render(request, 'contact_edit.html', {'form': form})
```

---

## Running the Demo {#running}

### 1. Install Dependencies

```bash
cd /path/to/django_training
python -m pip install -r requirements.txt
```

### 2. Run Migrations

```bash
python manage.py makemigrations week_four
python manage.py migrate
```

This creates three database tables:
- `week_four_contactmessage`
- `week_four_feedback`
- `week_four_newslettersubscription`

### 3. Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### 4. Start Development Server

```bash
python manage.py runserver
```

### 5. Access Demo Pages

- **Home:** http://127.0.0.1:8000/week4/
- **Contact Form:** http://127.0.0.1:8000/week4/contact/
- **Feedback Form:** http://127.0.0.1:8000/week4/feedback/
- **Newsletter:** http://127.0.0.1:8000/week4/newsletter/
- **Styled Contact:** http://127.0.0.1:8000/week4/styled-contact/
- **AJAX Demo:** http://127.0.0.1:8000/week4/ajax-feedback/
- **Form Rendering:** http://127.0.0.1:8000/week4/form-rendering/
- **Messages Demo:** http://127.0.0.1:8000/week4/messages-demo/
- **Admin:** http://127.0.0.1:8000/admin/

### 6. Testing the Forms

**Contact Form:**
1. Visit `/week4/contact/`
2. Fill in all required fields
3. Optionally upload a file (PDF, DOC, TXT - max 2MB)
4. Submit and observe redirect to success page
5. Try invalid data to see validation errors

**Feedback Form:**
1. Visit `/week4/feedback/`
2. Select a rating (radio buttons)
3. Optionally provide name, email, comments
4. Submit and see contextual message based on rating
5. View all feedback at `/week4/feedback/list/`

**Styled Contact:**
1. Visit `/week4/styled-contact/`
2. Observe custom styling and layout
3. Type in message field to see character counter
4. Submit to see button disable and loading state

**AJAX Feedback:**
1. Visit `/week4/ajax-feedback/`
2. Fill and submit form
3. Notice page doesn't reload
4. See success message appear dynamically

**Messages Demo:**
1. Visit `/week4/messages-demo/`
2. Click buttons to trigger different message types
3. Observe styled messages with auto-fade
4. Test manual close with × button

### 7. Admin Interface

1. Login to admin at `/admin/`
2. View `Contact Messages`, `Feedbacks`, `Newsletter Subscriptions`
3. Edit, filter, search submissions
4. Mark contact messages as read/unread
5. Activate/deactivate newsletter subscriptions

---

## Best Practices Summary

### Forms
✅ Always use `ModelForm` when working with models
✅ Add help_text for user guidance
✅ Use appropriate widgets for better UX
✅ Validate on both client and server side
✅ Provide clear, actionable error messages

### Views
✅ Use POST/Redirect/GET pattern
✅ Add messages for user feedback
✅ Handle both GET and POST in same view
✅ Validate CSRF tokens
✅ Check `request.FILES` for file uploads

### Templates
✅ Always include `{% csrf_token %}`
✅ Display field errors clearly
✅ Use semantic HTML
✅ Add ARIA attributes for accessibility
✅ Show help text and labels

### CSS
✅ Use consistent styling across forms
✅ Provide visual feedback (focus, hover, error states)
✅ Make forms responsive
✅ Use transitions for smooth UX
✅ Style error messages distinctly

### JavaScript
✅ Enhance progressively (forms work without JS)
✅ Disable submit button to prevent double-submission
✅ Show loading states
✅ Validate before submission
✅ Auto-dismiss non-critical messages

### Security
✅ Use CSRF protection (Django handles this)
✅ Validate file uploads (size, type)
✅ Sanitize user input
✅ Use honeypot fields for spam protection
✅ Never trust client-side validation alone

---

## Additional Resources

### Django Documentation
- [Forms Overview](https://docs.djangoproject.com/en/stable/topics/forms/)
- [ModelForms](https://docs.djangoproject.com/en/stable/topics/forms/modelforms/)
- [Form Validation](https://docs.djangoproject.com/en/stable/ref/forms/validation/)
- [Messages Framework](https://docs.djangoproject.com/en/stable/ref/contrib/messages/)
- [File Uploads](https://docs.djangoproject.com/en/stable/topics/http/file-uploads/)

### Frontend Resources
- [MDN HTML Forms](https://developer.mozilla.org/en-US/docs/Learn/Forms)
- [MDN CSS Flexbox](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Flexible_Box_Layout)
- [MDN CSS Grid](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Grid_Layout)
- [MDN JavaScript Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)

### Code Examples
All code examples in this guide are implemented in the `week_four` app. Review the source code for:
- `week_four/forms.py` - All form implementations
- `week_four/views.py` - View logic and validation
- `week_four/templates/` - Template rendering examples
- `week_four/static/` - CSS and JavaScript files

---

## Troubleshooting

### Form Not Submitting
- Check `{% csrf_token %}` is present
- Verify `method="post"` on form tag
- Check for JavaScript errors in browser console
- Ensure form `action` attribute is correct

### Validation Errors Not Showing
- Ensure form is rendered with errors: `{{ form.field.errors }}`
- Check if form is re-rendered after POST (not redirected)
- Verify validation logic in `clean_*()` methods

### File Upload Not Working
- Check `enctype="multipart/form-data"` on form tag
- Verify `request.FILES` is passed to form in view
- Check `MEDIA_ROOT` and `MEDIA_URL` in settings
- Ensure upload directory permissions are correct

### Messages Not Appearing
- Check `messages` context processor is enabled
- Ensure messages middleware is active
- Verify template includes message display code
- Check messages are added before redirect (not after)

### CSS/JS Not Loading
- Verify `{% load static %}` at top of template
- Check static files path: `{% static 'app/path/file.css' %}`
- Run `python manage.py collectstatic` if needed
- Check browser console for 404 errors
- Verify `STATIC_URL` and `STATICFILES_DIRS` in settings

### POST/Redirect/GET Not Working
- Ensure `redirect()` is used after form save
- Check redirect URL is correct
- Verify messages are added before redirect
- Test by refreshing after submission

---

## Next Steps

After mastering Week 4 content, you're ready for:

1. **Class-Based Views** - Convert function views to CBVs (CreateView, UpdateView)
2. **Form Sets** - Handle multiple forms on one page
3. **User Authentication** - Add login/register forms
4. **REST APIs** - Build JSON APIs with Django REST Framework
5. **Advanced Validation** - Async validation, custom validators
6. **Frontend Frameworks** - Integrate React or Vue.js
7. **Real-time Updates** - WebSockets for live form updates

---

**Happy Coding! 🚀**
