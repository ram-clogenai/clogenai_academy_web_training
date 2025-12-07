# Week 5: Authentication & User Management - Complete Session Guide

## Table of Contents
1. [Overview & Learning Objectives](#overview)
2. [Django Authentication System Overview](#section-1)
3. [User Registration (Sign-Up) Flow](#section-2)
4. [Login & Logout Functionality](#section-3)
5. [Sessions & Access Control](#section-4)
6. [Capstone Integration](#section-5)
7. [Demo Application Structure](#demo-structure)
8. [Running the Demo](#running)
9. [Hands-On Exercises](#exercises)

---

## Overview & Learning Objectives {#overview}

Welcome to Week 5! This week focuses on **Authentication & User Management** — one of the most crucial aspects of any web application. You'll explore Django's built-in authentication system, which simplifies creating and managing user accounts, handling logins and logouts, and securing user sessions.

### What You'll Build
By the end of this week, you'll have a complete authentication system with:
- User registration (sign-up) with validation
- Login and logout functionality
- Protected dashboard pages
- Role-based access control (staff area)
- Session management understanding

### Learning Outcomes
By the end of this week, you'll be able to:
- ✅ Explain how Django's authentication and session frameworks work
- ✅ Create secure user registration (sign-up) and login/logout flows
- ✅ Use Django's built-in User model and UserCreationForm effectively
- ✅ Manage user sessions and understand how Django handles cookies
- ✅ Protect views and routes using decorators like `@login_required`
- ✅ Implement role and permission checks to restrict access
- ✅ Customize authentication templates (login, signup, logout)
- ✅ Handle invalid credentials, duplicate sign-ups, and other errors gracefully

---

## Section 1: Django Authentication System Overview {#section-1}

### 1.1 Authentication vs Authorization

Before diving into code, let's clarify two important concepts:

**Authentication** = *"Who are you?"*
- Verifying a user's identity
- Checking username and password
- Creating a session after successful verification
- Example: User enters credentials → System verifies → User is logged in

**Authorization** = *"What can you do?"*
- Determining what an authenticated user can access
- Checking permissions and roles
- Restricting access to certain views or data
- Example: Regular users can view dashboard, but only staff can access admin area

### 1.2 Django's Authentication Architecture

Django provides a complete authentication system through `django.contrib.auth`:

```python
# Key components
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
```

**Core Components:**

1. **User Model** (`django.contrib.auth.models.User`)
   - Built-in model for storing user information
   - Fields: username, email, password, first_name, last_name, etc.
   - Methods: `set_password()`, `check_password()`, `is_authenticated`, etc.

2. **Authentication Functions**
   - `authenticate()` - Verifies credentials
   - `login()` - Creates a session
   - `logout()` - Destroys the session

3. **Middleware**
   - `AuthenticationMiddleware` - Makes `request.user` available
   - `SessionMiddleware` - Manages session data

4. **Decorators**
   - `@login_required` - Restricts view to authenticated users
   - `@user_passes_test` - Custom permission checks

### 1.3 The User Model

Django's default User model includes these fields:

| Field | Type | Description |
|-------|------|-------------|
| `username` | CharField | Unique identifier for login |
| `password` | CharField | Hashed password (PBKDF2) |
| `email` | EmailField | User's email address |
| `first_name` | CharField | User's first name |
| `last_name` | CharField | User's last name |
| `is_active` | BooleanField | Account enabled/disabled |
| `is_staff` | BooleanField | Can access admin site |
| `is_superuser` | BooleanField | Has all permissions |
| `date_joined` | DateTimeField | When account was created |
| `last_login` | DateTimeField | Last successful login |

**Important Methods:**

```python
# Password handling (NEVER store plain passwords!)
user.set_password('new_password')  # Hashes and saves
user.check_password('plain_text')  # Returns True/False

# User info
user.get_full_name()     # Returns "First Last"
user.get_short_name()    # Returns first_name
user.get_username()      # Returns username

# Authentication check
user.is_authenticated    # True for real users, False for AnonymousUser
user.is_anonymous        # Opposite of is_authenticated
```

### 1.4 Password Security

Django uses **PBKDF2** (Password-Based Key Derivation Function 2) with SHA256 by default:

```python
# A hashed password looks like this:
'pbkdf2_sha256$720000$random_salt$hash_value'

# Why hashing?
# ✅ Passwords are never stored in plain text
# ✅ Even database admins can't see user passwords
# ✅ If database is compromised, passwords remain secure
# ✅ Each password has a unique salt (prevents rainbow table attacks)
```

**Password Validators** (configured in `settings.py`):
```python
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},  # Not similar to username
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},           # At least 8 characters
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},          # Not in common passwords list
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},         # Not entirely numeric
]
```

### 1.5 How Authentication Works

```
User enters credentials
        ↓
authenticate(username, password)
        ↓
Django checks User table
        ↓
Password hash comparison
        ↓
        ├─→ Valid: Returns User object
        └─→ Invalid: Returns None
        ↓
login(request, user)
        ↓
Session created with user ID
        ↓
Session ID stored in cookie
        ↓
User is now authenticated!
```

### 1.6 Hands-On: Exploring the User Model

Let's explore the User model in the Django shell:

```bash
# Start Django shell
python manage.py shell
```

```python
from django.contrib.auth.models import User

# View all users
users = User.objects.all()
for user in users:
    print(f"{user.username} - {user.email} - Staff: {user.is_staff}")

# Get a specific user
user = User.objects.get(username='admin')
print(user.date_joined)
print(user.last_login)
print(user.is_authenticated)  # True

# Check password
user.check_password('correct_password')  # True
user.check_password('wrong_password')    # False

# Create a new user (DON'T use this in production - use forms!)
user = User.objects.create_user(
    username='testuser',
    email='test@example.com',
    password='secure_password123'  # Will be hashed automatically
)
```

**🎓 Key Takeaway:** Always use `create_user()` or `set_password()` to handle passwords — never set the password field directly!

---

## Section 2: User Registration (Sign-Up) Flow {#section-2}

### 2.1 Understanding UserCreationForm

Django provides `UserCreationForm` — a built-in form for user registration:

```python
from django.contrib.auth.forms import UserCreationForm

# Default fields:
# - username
# - password1 (password)
# - password2 (password confirmation)
```

**Why use UserCreationForm?**
- ✅ Built-in password validation
- ✅ Automatic password hashing
- ✅ Password confirmation check
- ✅ Username uniqueness validation
- ✅ Clean, secure implementation

### 2.2 Customizing UserCreationForm

Let's create a custom form that adds email field:

**File: `week_five/forms.py`**

```python
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class CustomUserCreationForm(UserCreationForm):
    """
    Extended registration form with email field and custom styling.
    """
    email = forms.EmailField(
        required=True,
        help_text='Required. Enter a valid email address.',
        widget=forms.EmailInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter your email'
        })
    )
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Choose a username'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add CSS classes to password fields
        self.fields['password1'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'Enter password'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-input',
            'placeholder': 'Confirm password'
        })
    
    def clean_email(self):
        """Custom validation: Ensure email is unique."""
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('This email is already registered.')
        return email
```

**🎓 Learning Points:**
- `Meta.model`: Specifies which model to use (User)
- `Meta.fields`: Which fields to include in the form
- `widgets`: Customize HTML rendering (add CSS classes, placeholders)
- `clean_email()`: Custom validation method
- `__init__()`: Modify field attributes after form initialization

### 2.3 Registration View

**File: `week_five/views.py`**

```python
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CustomUserCreationForm


def register_view(request):
    """
    User registration view.
    
    GET: Display empty registration form
    POST: Process form submission and create user
    """
    # Redirect if already logged in
    if request.user.is_authenticated:
        messages.info(request, 'You are already logged in.')
        return redirect('week_five:dashboard')
    
    if request.method == 'POST':
        # Form submitted - validate and save
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            # Save the new user (password is hashed automatically)
            user = form.save()
            username = form.cleaned_data.get('username')
            
            # Success message
            messages.success(
                request, 
                f'Account created successfully for {username}! You can now log in.'
            )
            
            # Redirect to login page
            return redirect('week_five:login')
        else:
            # Form has errors - display them
            messages.error(request, 'Please correct the errors below.')
    else:
        # GET request - show empty form
        form = CustomUserCreationForm()
    
    context = {
        'form': form,
        'page_title': 'Create Account'
    }
    return render(request, 'week_five/register.html', context)
```

**Flow Breakdown:**

```
User visits /register/
        ↓
GET request
        ↓
Show empty form
        ↓
User fills form & submits
        ↓
POST request
        ↓
form.is_valid()
        ↓
        ├─→ Valid: Save user → Success message → Redirect to login
        └─→ Invalid: Show errors → Re-display form
```

### 2.4 Registration Template

**File: `week_five/templates/week_five/register.html`**

```html
{% extends 'week_five/base.html' %}

{% block title %}Register - Week 5{% endblock %}

{% block content %}
<div class="container">
    <div class="auth-wrapper">
        <div class="auth-card">
            <div class="auth-header">
                <h2>Create Your Account</h2>
                <p>Join Django Training Academy</p>
            </div>

            <form method="post" class="auth-form" novalidate>
                {% csrf_token %}
                
                <!-- Non-field errors (e.g., form-level validation) -->
                {% if form.non_field_errors %}
                    <div class="form-errors">
                        {{ form.non_field_errors }}
                    </div>
                {% endif %}

                <!-- Username field -->
                <div class="form-group">
                    <label for="{{ form.username.id_for_label }}">Username</label>
                    {{ form.username }}
                    {% if form.username.errors %}
                        <div class="field-error">{{ form.username.errors.0 }}</div>
                    {% endif %}
                    {% if form.username.help_text %}
                        <small class="help-text">{{ form.username.help_text }}</small>
                    {% endif %}
                </div>

                <!-- Email field -->
                <div class="form-group">
                    <label for="{{ form.email.id_for_label }}">Email</label>
                    {{ form.email }}
                    {% if form.email.errors %}
                        <div class="field-error">{{ form.email.errors.0 }}</div>
                    {% endif %}
                </div>

                <!-- Password fields -->
                <div class="form-group">
                    <label for="{{ form.password1.id_for_label }}">Password</label>
                    {{ form.password1 }}
                    {% if form.password1.errors %}
                        <div class="field-error">{{ form.password1.errors.0 }}</div>
                    {% endif %}
                    {% if form.password1.help_text %}
                        <small class="help-text">{{ form.password1.help_text }}</small>
                    {% endif %}
                </div>

                <div class="form-group">
                    <label for="{{ form.password2.id_for_label }}">Confirm Password</label>
                    {{ form.password2 }}
                    {% if form.password2.errors %}
                        <div class="field-error">{{ form.password2.errors.0 }}</div>
                    {% endif %}
                </div>

                <button type="submit" class="btn btn-primary btn-full">Create Account</button>
            </form>

            <div class="auth-footer">
                <p>Already have an account? <a href="{% url 'week_five:login' %}">Login here</a></p>
            </div>
        </div>
    </div>
</div>
{% endblock %}
```

**Template Features:**
- `{% csrf_token %}` - CSRF protection (required for POST forms)
- `novalidate` - Disables browser validation (use Django's instead)
- Field rendering: `{{ form.username }}`
- Error display: `{{ form.username.errors }}`
- Help text: `{{ form.username.help_text }}`

### 2.5 Common Registration Errors

**Error Handling Examples:**

```python
# 1. Username already exists
ValidationError: A user with that username already exists.
# Solution: Try a different username

# 2. Passwords don't match
ValidationError: The two password fields didn't match.
# Solution: Ensure password1 == password2

# 3. Password too short
ValidationError: This password is too short. It must contain at least 8 characters.
# Solution: Use longer password

# 4. Password too common
ValidationError: This password is too common.
# Solution: Use more complex password

# 5. Email already registered (custom validation)
ValidationError: This email is already registered.
# Solution: Try different email or login
```

---

## Section 3: Login & Logout Functionality {#section-3}

### 3.1 Understanding authenticate() and login()

Django provides two key functions for authentication:

```python
from django.contrib.auth import authenticate, login

# authenticate() - Verify credentials
user = authenticate(request, username='john', password='secret')
# Returns:
#   - User object if credentials valid
#   - None if credentials invalid

# login() - Create session
login(request, user)
# Creates session with user ID
# Sets session cookie in response
```

**Important:** Always call `authenticate()` before `login()`!

```python
# ❌ WRONG - Never do this
user = User.objects.get(username=username)
login(request, user)  # Bypasses authentication!

# ✅ CORRECT
user = authenticate(request, username=username, password=password)
if user is not None:
    login(request, user)
```

### 3.2 Login View Implementation

**File: `week_five/views.py`**

```python
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.shortcuts import render, redirect


def login_view(request):
    """
    User login view.
    
    Demonstrates:
    - authenticate() for credential verification
    - login() for session creation
    - Handling invalid credentials
    - 'next' parameter for redirect
    """
    # Don't show login to already-authenticated users
    if request.user.is_authenticated:
        messages.info(request, 'You are already logged in.')
        return redirect('week_five:dashboard')
    
    if request.method == 'POST':
        # Get credentials from form
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Authenticate user
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            # Credentials valid - log in
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            
            # Redirect to 'next' parameter or default to dashboard
            next_url = request.GET.get('next', 'week_five:dashboard')
            return redirect(next_url)
        else:
            # Invalid credentials
            messages.error(request, 'Invalid username or password.')
    
    context = {
        'page_title': 'Login'
    }
    return render(request, 'week_five/login.html', context)
```

**Key Concepts:**

1. **The 'next' Parameter:**
```python
# URL: /login/?next=/dashboard/
next_url = request.GET.get('next', 'default_url')

# Example: User tries to access protected page
# → Redirected to: /login/?next=/protected-page/
# → After login: Redirect to /protected-page/
```

2. **Why Check is_authenticated:**
```python
if request.user.is_authenticated:
    return redirect('dashboard')
# Prevents logged-in users from seeing login form
# Improves UX - no confusion about login state
```

### 3.3 Login Template

**File: `week_five/templates/week_five/login.html`**

```html
{% extends 'week_five/base.html' %}

{% block content %}
<div class="container">
    <div class="auth-wrapper">
        <div class="auth-card">
            <div class="auth-header">
                <h2>Welcome Back</h2>
                <p>Login to your account</p>
            </div>

            <form method="post">
                {% csrf_token %}
                
                <div class="form-group">
                    <label for="username">Username</label>
                    <input type="text" name="username" id="username" 
                           class="form-input" required>
                </div>

                <div class="form-group">
                    <label for="password">Password</label>
                    <input type="password" name="password" id="password" 
                           class="form-input" required>
                </div>

                <button type="submit" class="btn btn-primary btn-full">Login</button>
            </form>

            <div class="auth-footer">
                <p>Don't have an account? 
                   <a href="{% url 'week_five:register' %}">Register here</a>
                </p>
            </div>
        </div>
    </div>
</div>
{% endblock %}
```

### 3.4 Logout Implementation

**File: `week_five/views.py`**

```python
from django.contrib.auth import logout


def logout_view(request):
    """
    User logout view.
    
    Demonstrates:
    - logout() function
    - Session cleanup
    - Feedback message
    """
    username = request.user.username  # Get before logout!
    logout(request)
    messages.success(request, f'Goodbye, {username}! You have been logged out.')
    return redirect('week_five:home')
```

**What logout() Does:**
1. Deletes session data from database
2. Removes session cookie from browser
3. Sets `request.user` to AnonymousUser
4. User must login again to access protected pages

### 3.5 Alternative: Django's Built-in Views

Django provides ready-to-use authentication views:

```python
# urls.py
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(
        template_name='week_five/login.html'
    ), name='login'),
    
    path('logout/', auth_views.LogoutView.as_view(
        next_page='home'
    ), name='logout'),
]
```

**Pros & Cons:**

| Aspect | Built-in Views | Custom Views |
|--------|---------------|--------------|
| Setup | Quick & easy | More code needed |
| Customization | Limited | Full control |
| Learning | Less educational | Better understanding |
| Use Case | Production apps | Learning & demos |

**🎓 For this training, we use custom views to understand the internals!**

---

## Section 4: Sessions & Access Control {#section-4}

### 4.1 Understanding Django Sessions (Theory)

**What is a Session?**

HTTP is **stateless** — each request is independent. Sessions solve this by maintaining state across requests.

```
Request 1: User logs in → Session created
Request 2: User views page → Session identifies user
Request 3: User submits form → Session still active
Request 4: User logs out → Session destroyed
```

**How Sessions Work:**

```
1. User logs in successfully
   ↓
2. Django creates session record in database
   Session ID: "abc123xyz"
   Session Data: {"_auth_user_id": "5", ...}
   ↓
3. Session ID sent to browser as cookie
   Cookie: sessionid=abc123xyz
   ↓
4. Browser sends cookie with every request
   Request Header: Cookie: sessionid=abc123xyz
   ↓
5. Django loads session data using ID
   request.session = {...}
   request.user = User object (ID: 5)
```

### 4.2 Session Storage Backends

Django supports multiple session backends:

| Backend | Storage Location | Use Case |
|---------|-----------------|----------|
| **database** (default) | `django_session` table | Most applications |
| **cache** | Redis/Memcached | High-performance apps |
| **file** | File system | Development/testing |
| **cookie** | Encrypted cookie | Stateless/serverless |

**Configuration (`settings.py`):**

```python
# Session engine (default: database)
SESSION_ENGINE = 'django.contrib.sessions.backends.db'

# Cookie settings
SESSION_COOKIE_NAME = 'sessionid'
SESSION_COOKIE_AGE = 1209600  # 2 weeks in seconds
SESSION_COOKIE_HTTPONLY = True  # JS cannot access
SESSION_COOKIE_SECURE = False  # Set True for HTTPS

# Session behavior
SESSION_SAVE_EVERY_REQUEST = False  # Update on every request?
SESSION_EXPIRE_AT_BROWSER_CLOSE = False  # Keep session after close?
```

### 4.3 Session Security

**Security Features:**

1. **HTTP-Only Cookies**
```python
SESSION_COOKIE_HTTPONLY = True
# Cookie cannot be accessed by JavaScript
# Prevents XSS (Cross-Site Scripting) attacks
```

2. **Secure Flag (HTTPS)**
```python
SESSION_COOKIE_SECURE = True  # Production only!
# Cookie only transmitted over HTTPS
# Prevents session hijacking on insecure networks
```

3. **Session Rotation**
```python
# Django rotates session ID after login
# Old session ID becomes invalid
# Prevents session fixation attacks
```

4. **CSRF Protection**
```html
<form method="post">
    {% csrf_token %}  <!-- Required! -->
    ...
</form>
```

### 4.4 Working with Sessions (Conceptual)

**Storing Data:**

```python
# Set session data
request.session['favorite_color'] = 'blue'
request.session['cart_items'] = [1, 2, 3, 4]
request.session['preferences'] = {'theme': 'dark', 'lang': 'en'}

# Get session data
color = request.session.get('favorite_color', 'default')

# Check if key exists
if 'favorite_color' in request.session:
    print(request.session['favorite_color'])

# Delete session key
del request.session['favorite_color']

# Clear all session data
request.session.flush()  # Also deletes from backend
```

**Session in Authentication:**

```python
# What login() stores in session:
{
    '_auth_user_id': '5',           # User's primary key
    '_auth_user_backend': '...',    # Authentication backend
    '_auth_user_hash': '...',       # Password hash verification
}

# How request.user works:
# 1. SessionMiddleware loads session data
# 2. AuthenticationMiddleware reads '_auth_user_id'
# 3. Loads User object from database
# 4. Sets request.user = User object
```

### 4.5 Protecting Views with @login_required

The `@login_required` decorator restricts access to authenticated users:

**File: `week_five/views.py`**

```python
from django.contrib.auth.decorators import login_required


@login_required(login_url='week_five:login')
def dashboard(request):
    """
    Protected dashboard - requires authentication.
    
    If user is not authenticated:
    - Redirected to login_url
    - Current URL saved as 'next' parameter
    - After login, redirected back to dashboard
    """
    context = {
        'page_title': 'Dashboard',
        'user': request.user,
    }
    return render(request, 'week_five/dashboard.html', context)
```

**How it Works:**

```python
# Unauthenticated user visits /dashboard/
# ↓
@login_required checks request.user.is_authenticated
# ↓
False → Redirect to /login/?next=/dashboard/
# ↓
User logs in
# ↓
Redirect to /dashboard/ (from 'next' parameter)
```

**Global LOGIN_URL Setting:**

```python
# settings.py
LOGIN_URL = 'week_five:login'

# Now you can omit login_url parameter:
@login_required  # Uses LOGIN_URL from settings
def dashboard(request):
    ...
```

### 4.6 Role-Based Access Control

**Checking User Roles:**

```python
# In views
if request.user.is_staff:
    # Allow access to staff area
    pass

if request.user.is_superuser:
    # Allow access to admin functions
    pass

# In templates
{% if user.is_staff %}
    <a href="{% url 'staff_area' %}">Staff Area</a>
{% endif %}
```

**Using @user_passes_test:**

```python
from django.contrib.auth.decorators import user_passes_test


def is_staff(user):
    """Check if user is staff member."""
    return user.is_staff


@login_required(login_url='week_five:login')
@user_passes_test(is_staff, login_url='week_five:dashboard')
def staff_only(request):
    """
    Staff-only view.
    
    Requirements:
    1. User must be authenticated (@login_required)
    2. User must pass is_staff test
    3. Failed test redirects to dashboard
    """
    all_users = User.objects.all()
    context = {
        'all_users': all_users,
    }
    return render(request, 'week_five/staff_only.html', context)
```

**Permission Levels:**

```python
# 1. Basic User (logged in)
user.is_authenticated = True
user.is_staff = False
user.is_superuser = False
# Can access: Dashboard, profile

# 2. Staff User
user.is_authenticated = True
user.is_staff = True
user.is_superuser = False
# Can access: Dashboard, profile, admin site, staff area

# 3. Superuser
user.is_authenticated = True
user.is_staff = True
user.is_superuser = True
# Can access: Everything + all permissions
```

### 4.7 Template Access Control

**Conditional Rendering:**

```html
<!-- base.html navigation -->
<nav>
    {% if user.is_authenticated %}
        <span>Welcome, {{ user.username }}</span>
        <a href="{% url 'dashboard' %}">Dashboard</a>
        
        {% if user.is_staff %}
            <a href="{% url 'staff_area' %}">Staff Area</a>
        {% endif %}
        
        <a href="{% url 'logout' %}">Logout</a>
    {% else %}
        <a href="{% url 'login' %}">Login</a>
        <a href="{% url 'register' %}">Register</a>
    {% endif %}
</nav>
```

**User Context Processor:**

Django's `auth` context processor makes `user` available in all templates:

```python
# settings.py
TEMPLATES = [{
    'OPTIONS': {
        'context_processors': [
            'django.contrib.auth.context_processors.auth',  # Adds 'user'
            ...
        ],
    },
}]
```

---

## Section 5: Capstone Integration {#section-5}

### 5.1 Complete Authentication Flow

Let's bring everything together into one cohesive flow:

```
1. User visits homepage (not logged in)
   ↓
2. Clicks "Register"
   ↓
3. Fills registration form
   Username: johndoe
   Email: john@example.com
   Password: SecurePass123
   ↓
4. Form validated
   ✓ Username unique
   ✓ Email unique
   ✓ Password meets requirements
   ✓ Passwords match
   ↓
5. User created (password hashed)
   ↓
6. Success message: "Account created!"
   ↓
7. Redirected to login page
   ↓
8. User logs in with credentials
   ↓
9. authenticate() verifies credentials
   ✓ Valid
   ↓
10. login() creates session
   ↓
11. Session cookie sent to browser
   ↓
12. Redirected to dashboard
   ↓
13. Dashboard protected by @login_required
   ✓ User authenticated → Allow access
   ↓
14. User views dashboard (personalized with user data)
   ↓
15. User clicks "Logout"
   ↓
16. logout() called
   - Session deleted
   - Cookie removed
   ↓
17. Success message: "Goodbye!"
   ↓
18. Redirected to homepage
```

### 5.2 Testing the Complete Flow

**Test Scenario 1: New User Registration**

1. Navigate to `/week5/register/`
2. Fill form:
   - Username: `testuser1`
   - Email: `test1@example.com`
   - Password: `TestPass123!`
   - Confirm: `TestPass123!`
3. Submit → Should see success message
4. Redirected to login page

**Test Scenario 2: Login with Valid Credentials**

1. Navigate to `/week5/login/`
2. Enter: `testuser1` / `TestPass123!`
3. Submit → Should see "Welcome back!" message
4. Redirected to dashboard
5. Should see user-specific information

**Test Scenario 3: Access Control**

1. While logged in, visit `/week5/dashboard/`
   - ✅ Should see dashboard (authenticated)
2. Logout
3. Try visiting `/week5/dashboard/` again
   - ❌ Should redirect to `/week5/login/?next=/week5/dashboard/`
4. Login → Should redirect back to dashboard

**Test Scenario 4: Role-Based Access**

1. Login as regular user
2. Try visiting `/week5/staff/`
   - ❌ Should redirect (not staff)
3. Login as staff user (create via admin)
4. Visit `/week5/staff/`
   - ✅ Should see staff area

### 5.3 Creating Test Users

**Method 1: Registration Form**
```
Use the /week5/register/ page
Fastest for regular users
```

**Method 2: Django Admin**
```bash
# Create superuser
python manage.py createsuperuser

# Then use admin panel to create users
# Navigate to http://localhost:8000/admin/
```

**Method 3: Django Shell**
```python
from django.contrib.auth.models import User

# Regular user
user = User.objects.create_user(
    username='regularuser',
    email='regular@example.com',
    password='RegularPass123'
)

# Staff user
staff = User.objects.create_user(
    username='staffuser',
    email='staff@example.com',
    password='StaffPass123',
    is_staff=True
)

# Superuser
admin = User.objects.create_superuser(
    username='admin',
    email='admin@example.com',
    password='AdminPass123'
)
```

### 5.4 Messages Framework Integration

Django's messages framework provides user feedback:

```python
from django.contrib import messages

# Success (green)
messages.success(request, 'Account created successfully!')

# Error (red)
messages.error(request, 'Invalid username or password.')

# Warning (yellow)
messages.warning(request, 'Your session is about to expire.')

# Info (blue)
messages.info(request, 'You are already logged in.')
```

**Display Messages in Template:**

```html
{% if messages %}
    <div class="messages-container">
        {% for message in messages %}
            <div class="alert alert-{{ message.tags }}">
                {{ message }}
            </div>
        {% endfor %}
    </div>
{% endif %}
```

---

## Demo Application Structure {#demo-structure}

### 6.1 Project Structure

```
week_five/
├── __init__.py
├── admin.py                 # Admin configuration (uses default User admin)
├── apps.py                  # App configuration
├── forms.py                 # CustomUserCreationForm, CustomLoginForm
├── models.py                # No custom models (uses django.contrib.auth.models.User)
├── urls.py                  # URL routing
├── views.py                 # Authentication views
│
├── static/
│   └── week_five/
│       └── css/
│           └── auth.css     # Authentication page styles
│
├── templates/
│   └── week_five/
│       ├── base.html        # Base template with navbar
│       ├── home.html        # Week 5 landing page
│       ├── register.html    # Registration form
│       ├── login.html       # Login form
│       ├── dashboard.html   # Protected dashboard
│       ├── staff_only.html  # Staff-only area
│       ├── user_identity_demo.html   # User model exploration
│       └── session_info.html         # Session theory page
│
└── migrations/
    └── __init__.py
```

### 6.2 URL Configuration

**File: `week_five/urls.py`**

```python
from django.urls import path
from . import views

app_name = 'week_five'

urlpatterns = [
    # Home
    path('', views.home, name='home'),
    
    # Authentication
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
```

**Access URLs:**
- Home: `http://localhost:8000/week5/`
- Register: `http://localhost:8000/week5/register/`
- Login: `http://localhost:8000/week5/login/`
- Dashboard: `http://localhost:8000/week5/dashboard/`
- Staff Area: `http://localhost:8000/week5/staff/`

### 6.3 Settings Configuration

**Key Settings:**

```python
# settings.py

# Installed apps
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',       # Authentication system
    'django.contrib.contenttypes',
    'django.contrib.sessions',   # Session framework
    'django.contrib.messages',   # Messages framework
    'django.contrib.staticfiles',
    'week_five',
]

# Middleware (order matters!)
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',       # Sessions
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',    # Auth
    'django.contrib.messages.middleware.MessageMiddleware',       # Messages
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Authentication URLs
LOGIN_URL = 'week_five:login'              # Where to redirect for @login_required
LOGIN_REDIRECT_URL = 'week_five:dashboard' # Where to go after successful login
LOGOUT_REDIRECT_URL = 'week_five:home'     # Where to go after logout

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]
```

---

## Running the Demo {#running}

### 7.1 Setup Steps

```bash
# 1. Navigate to project directory
cd /path/to/django_training

# 2. Activate virtual environment
source .venv/bin/activate

# 3. Apply migrations (creates django_session table)
python manage.py migrate

# 4. Create a superuser (for admin access)
python manage.py createsuperuser
# Username: admin
# Email: admin@example.com
# Password: (choose secure password)

# 5. Run development server
python manage.py runserver

# 6. Open browser
# Navigate to: http://localhost:8000/week5/
```

### 7.2 Demo Walkthrough

**Part 1: User Registration**

1. Visit `http://localhost:8000/week5/`
2. Click "Register" button
3. Fill registration form:
   - Username: `student1`
   - Email: `student1@example.com`
   - Password: `StudentPass123`
   - Confirm Password: `StudentPass123`
4. Submit form
5. **Observe:** Success message, redirect to login

**Part 2: Login**

1. Should be on login page
2. Enter credentials: `student1` / `StudentPass123`
3. Submit
4. **Observe:** Welcome message, redirect to dashboard

**Part 3: Dashboard**

1. Should see personalized dashboard
2. **Observe:** Your username, email, join date
3. **Observe:** Authentication status indicators
4. Click "View User Identity Demo"

**Part 4: User Identity Demo**

1. **Observe:** All User model attributes displayed
2. **Observe:** Methods like `get_full_name()`, `is_authenticated`
3. **Observe:** Password is hashed (not plain text)
4. Return to dashboard

**Part 5: Session Theory**

1. Click "Learn About Sessions"
2. **Read:** How sessions work
3. **Read:** Session storage backends
4. **Read:** Session security features

**Part 6: Staff Area (if staff user)**

1. If regular user: Try visiting `/week5/staff/`
   - **Observe:** Redirected (access denied)
2. Login as superuser (`admin`)
3. Visit `/week5/staff/`
   - **Observe:** Can see all users table
   - **Observe:** User roles and status

**Part 7: Logout**

1. Click "Logout" in navbar
2. **Observe:** Goodbye message
3. Try visiting `/week5/dashboard/`
   - **Observe:** Redirected to login with `next` parameter

---

## Hands-On Exercises {#exercises}

### Exercise 1: Test User Registration Validation

**Goal:** Understand form validation

**Tasks:**
1. Try registering with username "admin" (already exists)
   - What error do you see?
2. Try passwords that don't match
   - What happens?
3. Try password "12345678" (too common)
   - What validation message appears?
4. Try email already in use
   - Where is this validated? (Hint: `forms.py`)

**Expected Learning:**
- ValidationError messages
- Username uniqueness
- Password validators
- Custom validation (email)

### Exercise 2: Explore Session Data

**Goal:** Understand session storage

**Tasks:**
1. Login to the application
2. Open Django Admin: `http://localhost:8000/admin/`
3. Navigate to "Sessions" table
4. Find your session:
   - Click on a session
   - Observe session key (the cookie value)
   - Observe session data (encrypted)
   - Observe expire date
5. Copy session key
6. Check your browser cookies:
   - Chrome: DevTools → Application → Cookies
   - Find `sessionid` cookie
   - Compare with session key in database

**Expected Learning:**
- Sessions stored in database
- Session ID in cookie
- Session expiry
- Encrypted session data

### Exercise 3: Test Access Control

**Goal:** Understand protected routes

**Tasks:**
1. **While logged out:**
   - Try accessing `/week5/dashboard/`
   - Note: Redirected to login
   - Check URL: Contains `?next=/week5/dashboard/`
   
2. **Login:**
   - Submit login form
   - Note: Redirected back to dashboard (from `next`)
   
3. **As regular user:**
   - Try accessing `/week5/staff/`
   - Note: Redirected (not staff)
   
4. **Logout and login as superuser:**
   - Access `/week5/staff/`
   - Note: Can access (is_staff=True)

**Expected Learning:**
- `@login_required` decorator
- `next` parameter functionality
- `@user_passes_test` decorator
- Role-based access control

### Exercise 4: Create Custom Staff User

**Goal:** Practice user creation and role assignment

**Tasks:**
1. Open Django shell:
   ```bash
   python manage.py shell
   ```
2. Create a staff user:
   ```python
   from django.contrib.auth.models import User
   
   staff_user = User.objects.create_user(
       username='instructor',
       email='instructor@example.com',
       password='InstructorPass123',
       first_name='John',
       last_name='Doe',
       is_staff=True  # Grant staff access
   )
   ```
3. Logout and login as `instructor`
4. Access staff area
5. Observe: Can now view user management

**Expected Learning:**
- `create_user()` method
- `is_staff` flag
- Programmatic user creation

### Exercise 5: Password Reset (Research)

**Goal:** Explore Django's built-in password reset

**Tasks:**
1. Research: How does Django's password reset work?
   - URL patterns needed
   - Email configuration required
   - Templates needed
   
2. Try implementing password reset (optional challenge):
   - Add URL patterns
   - Create templates
   - Configure email backend (console for testing)

**Expected Learning:**
- Django's auth views
- Email integration
- Token-based verification

---

## Additional Topics & Best Practices

### 8.1 Security Checklist

**Production Security Settings:**

```python
# settings.py (production)

# HTTPS only
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# Security headers
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'

# HSTS (HTTP Strict Transport Security)
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# Session security
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = 'Strict'
```

### 8.2 Common Pitfalls

**❌ DON'T:**

```python
# 1. Never store plain passwords
user.password = 'plain_password'  # WRONG!
user.save()

# 2. Never bypass authentication
user = User.objects.get(username=username)
login(request, user)  # WRONG - no authentication!

# 3. Never expose sensitive data in logs
logger.info(f"User {username} password: {password}")  # WRONG!

# 4. Never trust client-side validation alone
# Always validate on server side
```

**✅ DO:**

```python
# 1. Always hash passwords
user.set_password('plain_password')  # Hashes automatically
user.save()

# 2. Always authenticate before login
user = authenticate(username=username, password=password)
if user:
    login(request, user)

# 3. Log safely
logger.info(f"User {username} logged in successfully")

# 4. Server-side validation
if form.is_valid():  # Django validates
    ...
```

### 8.3 Next Steps

After mastering Week 5, explore:

1. **Custom User Models**
   - Extending User with additional fields
   - Replacing User model entirely

2. **Password Reset**
   - Built-in password reset views
   - Email configuration

3. **Social Authentication**
   - OAuth (Google, Facebook, GitHub)
   - `django-allauth` package

4. **Two-Factor Authentication (2FA)**
   - TOTP (Time-based One-Time Password)
   - SMS verification

5. **API Authentication**
   - Token authentication
   - JWT (JSON Web Tokens)
   - Django REST Framework

---

## Summary & Key Takeaways

### What We Learned

✅ **Authentication System**
- Django's built-in User model
- `authenticate()`, `login()`, `logout()` functions
- Password hashing with PBKDF2

✅ **User Registration**
- `UserCreationForm` for sign-up
- Custom form validation
- Email uniqueness checks

✅ **Login & Logout**
- Credential verification
- Session creation
- Cookie management

✅ **Access Control**
- `@login_required` decorator
- `@user_passes_test` for roles
- Template conditionals

✅ **Sessions (Theory)**
- How sessions work
- Session storage backends
- Session security

### Core Concepts

| Concept | Purpose | Example |
|---------|---------|---------|
| Authentication | Verify identity | `authenticate(username, password)` |
| Authorization | Check permissions | `if user.is_staff:` |
| Session | Maintain state | Cookie with session ID |
| Decorator | Protect views | `@login_required` |
| Password Hashing | Security | PBKDF2 algorithm |

### Commands to Remember

```bash
# Create superuser
python manage.py createsuperuser

# Clear expired sessions
python manage.py clearsessions

# Shell for testing
python manage.py shell
```

---

## Appendix: Quick Reference

### A. Common User Model Fields

```python
user.username        # Unique username
user.email           # Email address
user.first_name      # First name
user.last_name       # Last name
user.is_active       # Account enabled?
user.is_staff        # Can access admin?
user.is_superuser    # Has all permissions?
user.date_joined     # Account creation date
user.last_login      # Last login timestamp
```

### B. Common User Methods

```python
user.set_password(password)          # Hash and set password
user.check_password(password)        # Verify password
user.get_full_name()                 # Full name
user.get_short_name()                # First name
user.is_authenticated                # Is logged in?
user.has_perm(perm)                  # Check permission
user.has_perms([perm1, perm2])       # Check multiple
```

### C. Authentication Functions

```python
from django.contrib.auth import authenticate, login, logout

# Authenticate
user = authenticate(request, username='user', password='pass')

# Login
login(request, user)

# Logout
logout(request)
```

### D. Decorators

```python
from django.contrib.auth.decorators import login_required, user_passes_test

# Require authentication
@login_required
def view(request):
    ...

# Custom test
@user_passes_test(lambda u: u.is_staff)
def staff_view(request):
    ...
```

---

## Conclusion

Congratulations! 🎉 You've completed Week 5: Authentication & User Management.

You now have the skills to:
- Build secure user registration systems
- Implement login and logout functionality
- Protect routes with decorators
- Manage user roles and permissions
- Understand Django's session framework

**Next Week Preview:** Week 6 will cover advanced topics like REST APIs, file uploads, or deployment strategies.

Keep practicing, and happy coding! 🚀

---

**Week 5 Training Complete** ✅
