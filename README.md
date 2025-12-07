# Django Training - Multi-Week Application

This Django application demonstrates progressive training content for interns learning Django, covering Weeks 2-5.

## Quick Start

1. **Activate Virtual Environment**
   ```bash
   source .venv/bin/activate
   ```

2. **Run Migrations**
   ```bash
   python manage.py migrate
   ```

3. **Create Superuser (for Week 5)**
   ```bash
   python manage.py createsuperuser
   ```

4. **Start Development Server**
   ```bash
   python manage.py runserver
   ```

5. **Access the Application**
   - Week 2 (Blog): `http://127.0.0.1:8000/`
   - Week 3 (Models): `http://127.0.0.1:8000/week3/`
   - Week 4 (Forms): `http://127.0.0.1:8000/week4/`
   - Week 5 (Auth): `http://127.0.0.1:8000/week5/`

---

## 📚 Training Content by Week

### Week 2: Views, Templates & Static Files

**Topics Covered:**
- Structuring Views and URL Routing
- Working with Context Data
- Template Inheritance (DRY Principle)
- Static Files Management (CSS, JavaScript, Images)
- Context Processors for Global Variables

**Available Routes:**
- `/` - Blog homepage with post list
- `/posts/<id>/` - Individual blog post
- `/about/` - About page
- `/hello/` - Basic greeting page
- `/hello/<username>/` - Personalized greeting
- `/polls/` - Poll results display

📖 **[View Week 2 Session Guide](WEEK_2_SESSION_GUIDE.md)**

---

### Week 3: Models & Database

**Topics Covered:**
- Django ORM (Object-Relational Mapping)
- Model design and relationships
- QuerySet API and filtering
- Database migrations
- Admin interface customization

**Available Routes:**
- `/week3/students/` - Student list with enrollment data
- `/week3/students/<id>/` - Student detail page
- `/week3/courses/` - Course listing
- `/week3/analytics/` - Enrollment analytics

📖 **[View Week 3 Session Guide](WEEK_3_SESSION_GUIDE.md)**

---

### Week 4: Forms & User Interaction

**Topics Covered:**
- Django Forms framework
- Form rendering and validation
- POST/Redirect/GET pattern
- CSRF protection
- Messages framework
- AJAX form submission
- Frontend: HTML, CSS, JavaScript basics

**Available Routes:**
- `/week4/` - Week 4 home page
- `/week4/contact/` - Contact form demo
- `/week4/newsletter/` - Newsletter subscription
- `/week4/feedback/` - Feedback form with AJAX
- `/week4/styled-contact/` - Styled contact form
- `/week4/form-demo/` - Form rendering techniques

📖 **[View Week 4 Session Guide](WEEK_4_SESSION_GUIDE.md)**

---

### Week 5: Authentication & User Management ✨ NEW

**Topics Covered:**
- Django authentication system
- User registration (sign-up) with validation
- Login and logout functionality
- Session management (theory)
- Access control with decorators
- Role-based permissions
- Password security and hashing
- CSRF protection

**Available Routes:**
- `/week5/` - Authentication system overview
- `/week5/register/` - User registration form
- `/week5/login/` - Login page
- `/week5/logout/` - Logout action
- `/week5/dashboard/` - Protected user dashboard
- `/week5/staff/` - Staff-only area (role-based access)
- `/week5/user-identity/` - User model exploration
- `/week5/session-info/` - Session management theory

**Key Features:**
- ✅ Secure password hashing (PBKDF2)
- ✅ Form validation and error handling
- ✅ Django messages framework integration
- ✅ `@login_required` decorator for protected views
- ✅ `@user_passes_test` for role-based access
- ✅ Customized authentication forms
- ✅ Professional UI with responsive design

📖 **[View Week 5 Session Guide](WEEK_5_SESSION_GUIDE.md)**

---

## Week 2 Training Content

### Topics Covered
- Structuring Views and URL Routing
- Working with Context Data
- Template Inheritance (DRY Principle)
- Static Files Management (CSS, JavaScript, Images)
- Context Processors for Global Variables

### Available Routes

#### 1. Dynamic Greeting Pages
- `/hello/` - Basic greeting page
- `/hello/<username>/` - Personalized greeting (e.g., `/hello/John/`)

**Learning Points:**
- URL parameter capture
- Dynamic view rendering
- Context data passing

#### 2. Poll Results
- `/polls/` - Display poll results with dynamic data

**Learning Points:**
- Working with complex context data
- Template loops (`{% for %}`)
- Template filters (`{% widthratio %}`)
- Calculating derived data in views

#### 3. Blog System
- `/` - Blog homepage with post list
- `/posts/<id>/` - Individual blog post (e.g., `/posts/1/`)
- `/about/` - About page

**Learning Points:**
- Template inheritance with `base.html`
- Static file loading (`{% load static %}`)
- URL reversing (`{% url %}`)
- The `|safe` filter for HTML content

## Project Structure

```
week_two/
├── static/
│   ├── css/
│   │   └── style.css          # Main stylesheet
│   └── images/
│       ├── blog1.jpg           # Blog post images (SVG placeholders)
│       ├── blog2.jpg
│       ├── blog3.jpg
│       └── placeholder.jpg
├── templates/
│   └── week_two/
│       ├── base.html           # Base template with header/footer
│       ├── hello.html          # Greeting page
│       ├── hello_username.html # Personalized greeting
│       ├── poll_results.html   # Poll results display
│       ├── blog_home.html      # Blog listing page
│       ├── blog_post.html      # Single post detail
│       └── about.html          # About page
├── context_processors.py       # Global context processor
├── views.py                    # All view functions
└── urls.py                     # URL routing configuration

templates/
```

## Key Concepts Demonstrated

### 1. Views and Route Design
- Function-based views
- URL parameter capture (string and integer)
- Context dictionary creation
- HTTP 404 error handling

### 2. Context Data
- Passing data from views to templates
- Complex nested data structures
- Calculated/derived data (e.g., total votes)
- Global context processor for site-wide variables

### 3. Template Inheritance
- Base template (`base.html`) with blocks
- Child templates extending base
- `{% block %}` and `{% extends %}` tags
- Reusable header, footer, and navigation

### 4. Static Files
- CSS styling
- Image handling with SVG placeholders
- `{% load static %}` tag usage
- Proper static file configuration

### 5. Django Template Language (DTL)
- Variables: `{{ variable }}`
- Tags: `{% for %}`, `{% if %}`, `{% url %}`
- Filters: `|safe`, `|first`, `{% widthratio %}`
- Comments: `{# comment #}`

## Training Exercises

### Exercise 1: Dynamic Greeting Page ✓
Create routes with and without parameters to display personalized messages.

### Exercise 2: Poll Results Summary ✓
Display poll data with progress bars showing vote percentages.

### Exercise 3: Blog Layout System ✓
Implement template inheritance with a base template and multiple child pages.

### Exercise 4: Static Files Management ✓
Add CSS styling and images to create a professional-looking interface.

### Bonus: Single Post Detail ✓
Create a detail page for individual blog posts with 404 handling.

## Context Processor

The `site_info` context processor provides global variables available in all templates:
- `site_name` - "Django Training Academy"
- `site_year` - Current year
- `app_title` - "Week 2: Views, Templates & Static Files"

## Testing Static Files

To test static file collection (production simulation):
```bash
python manage.py collectstatic
```

## Additional Notes

- All sample data is hardcoded in views for demonstration purposes
- In a real application, data would come from database models
- SVG images are used as placeholders for portability
- Responsive design is included in the CSS

## Next Steps

After completing Week 2, you should be able to:
- Create structured Django views
- Design clean URL patterns
- Build reusable template hierarchies
- Manage static files properly
- Pass and use context data effectively
- Create professional-looking Django applications

Happy Learning! 🚀
