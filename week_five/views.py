from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import CustomUserCreationForm, CustomLoginForm


def home(request):
    """
    Week 5 home page - Authentication system overview.
    Shows different options based on authentication status.
    """
    context = {
        'total_users': User.objects.count(),
    }
    return render(request, 'week_five/home.html', context)


def register_view(request):
    """
    User registration view using CustomUserCreationForm.
    
    Learning Points:
    - Using UserCreationForm for secure password handling
    - Form validation (username uniqueness, email validation)
    - Password confirmation and complexity validation
    - Using Django messages framework for feedback
    - Redirect after successful registration
    """
    if request.user.is_authenticated:
        messages.info(request, 'You are already logged in.')
        return redirect('week_five:dashboard')
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            # Save the new user (password is hashed automatically)
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created successfully for {username}! You can now log in.')
            return redirect('week_five:login')
        else:
            # Form has errors - they will be displayed in template
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CustomUserCreationForm()
    
    context = {
        'form': form,
        'page_title': 'Create Account'
    }
    return render(request, 'week_five/register.html', context)


def login_view(request):
    """
    User login view using authenticate() and login().
    
    Learning Points:
    - Using authenticate() to verify credentials
    - Using login() to create session
    - Handling invalid credentials gracefully
    - Redirect to 'next' parameter or default page
    - Preventing already-logged-in users from seeing login form
    """
    if request.user.is_authenticated:
        messages.info(request, 'You are already logged in.')
        return redirect('week_five:dashboard')
    
    if request.method == 'POST':
        form = CustomLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            
            # Authenticate user
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                # Login successful
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                
                # Redirect to 'next' parameter or dashboard
                next_url = request.GET.get('next', 'week_five:dashboard')
                return redirect(next_url)
            else:
                # Invalid credentials
                messages.error(request, 'Invalid username or password.')
    else:
        form = CustomLoginForm()
    
    context = {
        'form': form,
        'page_title': 'Login'
    }
    return render(request, 'week_five/login.html', context)


def logout_view(request):
    """
    User logout view using logout().
    
    Learning Points:
    - Using logout() to clear session
    - Providing feedback after logout
    - Redirecting to appropriate page
    """
    username = request.user.username
    logout(request)
    messages.success(request, f'Goodbye, {username}! You have been logged out.')
    return redirect('week_five:home')


@login_required(login_url='week_five:login')
def dashboard(request):
    """
    Protected dashboard view - requires authentication.
    
    Learning Points:
    - Using @login_required decorator
    - Accessing request.user for authenticated user data
    - Automatic redirect to login page for unauthenticated users
    - Using 'next' parameter to return after login
    """
    context = {
        'page_title': 'Dashboard',
        'user': request.user,
    }
    return render(request, 'week_five/dashboard.html', context)


def is_staff(user):
    """Helper function to check if user is staff."""
    return user.is_staff


@login_required(login_url='week_five:login')
@user_passes_test(is_staff, login_url='week_five:dashboard')
def staff_only(request):
    """
    Staff-only view demonstrating role-based access control.
    
    Learning Points:
    - Using @user_passes_test decorator
    - Implementing role-based access control
    - Checking user.is_staff attribute
    - Redirecting unauthorized users
    """
    all_users = User.objects.all().order_by('-date_joined')
    
    context = {
        'page_title': 'Staff Area',
        'all_users': all_users,
    }
    return render(request, 'week_five/staff_only.html', context)


@login_required(login_url='week_five:login')
def user_identity_demo(request):
    """
    Demo view showing request.user attributes and methods.
    
    Learning Points:
    - Exploring User model fields
    - Understanding user attributes (username, email, is_staff, etc.)
    - Checking authentication status
    - Accessing user metadata (date_joined, last_login)
    """
    context = {
        'page_title': 'User Identity Demo',
    }
    return render(request, 'week_five/user_identity_demo.html', context)


def session_info(request):
    """
    Informational view about Django sessions (no implementation).
    
    Learning Points:
    - Understanding session architecture (theory)
    - How Django stores session data
    - Session cookies and security
    - Session expiry and timeout
    """
    context = {
        'page_title': 'Session Management Info',
    }
    return render(request, 'week_five/session_info.html', context)
