# Week 2: Structuring Views, Building Templates, and Managing Static Content
## Django Training Session Guide

---

## Table of Contents
1. [Introduction](#introduction)
2. [Views and Route Design](#views-and-route-design)
3. [Working With Context Data](#working-with-context-data)
4. [Templates & Template Inheritance](#templates--template-inheritance)
5. [Static Files Module](#static-files-module)
6. [Putting It All Together: Blog Homepage Build](#putting-it-all-together-blog-homepage-build)
7. [Summary & Key Takeaways](#summary--key-takeaways)

---

## Introduction

Welcome to Week 2 of Django Training! This week focuses on understanding Django's architecture — how data flows between the backend and frontend through views, URLs, and templates.

### What We'll Build Today
- ✅ Dynamic greeting pages with URL parameters
- ✅ Poll results page with context data
- ✅ Blog system with template inheritance
- ✅ Static file management (CSS, images)

### Learning Objectives
By the end of this session, you will be able to:
- Structure Django views to manage data flow
- Design maintainable URL patterns
- Pass dynamic data using context
- Implement template inheritance
- Manage static files properly
- Build responsive pages with Django templates

---

## Views and Route Design

### Understanding Django Views

A **view** is a Python function that takes a web request and returns a web response. It contains the business logic that processes data and determines what to show the user.

### Basic View Structure

Let's start with a simple view:

```python
# week_two/views.py
from django.shortcuts import render

def hello(request):
    """Basic hello page without username"""
    context = {
        'message': 'Welcome to Django Week 2 Training!',
        'page_title': 'Hello Page'
    }
    return render(request, 'week_two/hello.html', context)
```

**Key Components:**
- `request` - Contains information about the HTTP request
- `context` - Dictionary of data to pass to the template
- `render()` - Combines template with context and returns HttpResponse

### URL Routing

URLs map web addresses to view functions. Django uses a URLconf (URL configuration) to route requests.

#### App-Level URLs

```python
# week_two/urls.py
from django.urls import path
from . import views

app_name = 'week_two'

urlpatterns = [
    path('hello/', views.hello, name='hello'),
    path('hello/<str:username>/', views.hello_username, name='hello_username'),
]
```

**Important Concepts:**
- `app_name` - Namespace for URL names (avoids conflicts)
- `path()` - Maps URL pattern to view function
- `name` - Allows reverse URL lookup in templates
- `<str:username>` - URL parameter (captures dynamic segments)

#### Project-Level URLs

```python
# django_training/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('week_two.urls')),
]
```

The `include()` function allows referencing other URLconfs, keeping the project modular.

### Dynamic URL Parameters

Views can capture values from URLs:

```python
def hello_username(request, username):
    """Personalized greeting with username from URL parameter"""
    context = {
        'username': username,
        'message': f'Hello, {username}! Welcome to Django Training.',
        'page_title': f'Hello {username}'
    }
    return render(request, 'week_two/hello_username.html', context)
```

**How It Works:**
1. User visits `/hello/john/`
2. Django matches pattern `hello/<str:username>/`
3. Captures `username = "john"`
4. Passes it to the view function
5. View uses it in the context

### URL Parameter Types

Django supports several parameter types:
- `<str:name>` - Matches any string (excluding `/`)
- `<int:id>` - Matches integers
- `<slug:slug>` - Matches slugs (letters, numbers, hyphens, underscores)
- `<uuid:uuid>` - Matches UUIDs
- `<path:path>` - Matches any string including `/`

**Example:**
```python
path('posts/<int:post_id>/', views.blog_post, name='blog_post'),
```

### 🎯 Mini-Project: Dynamic Greeting Page

**Try It Out:**

1. **Visit the basic hello page:**
   ```
   http://localhost:8000/hello/
   ```

2. **Visit with your name:**
   ```
   http://localhost:8000/hello/YourName/
   ```

3. **Test with different names:**
   - `/hello/Alice/`
   - `/hello/Bob/`
   - `/hello/Charlie/`

**What to Observe:**
- How the URL parameter changes the content
- The view function captures the parameter
- Context passes data to the template

---

## Working With Context Data

### What is Context?

**Context** is a dictionary that passes data from views to templates. It's the bridge between your Python logic and HTML presentation.

### Basic Context Usage

```python
def poll_results(request):
    """Display poll results with dynamic data"""
    polls = [
        {
            'id': 1,
            'question': 'What is your favorite Python framework?',
            'options': [
                {'name': 'Django', 'votes': 45},
                {'name': 'Flask', 'votes': 30},
                {'name': 'FastAPI', 'votes': 25},
            ]
        }
    ]
    
    # Calculate total votes
    for poll in polls:
        poll['total_votes'] = sum(option['votes'] for option in poll['options'])
    
    context = {
        'polls': polls,
        'page_title': 'Poll Results'
    }
    return render(request, 'week_two/poll_results.html', context)
```

### Working with Complex Data

Context can contain:
- **Simple values:** strings, numbers, booleans
- **Lists:** `['item1', 'item2', 'item3']`
- **Dictionaries:** `{'key': 'value'}`
- **Nested structures:** Lists of dictionaries, etc.
- **Objects:** Django model instances

**Example with nested data:**
```python
context = {
    'posts': [
        {
            'id': 1,
            'title': 'Getting Started with Django',
            'author': 'John Doe',
            'date': '2025-11-10',
            'excerpt': 'Learn the basics...',
        }
    ]
}
```

### Context Processors

**Context processors** add variables to **every** template automatically — no need to pass them in each view.

#### Creating a Context Processor

```python
# week_two/context_processors.py
from datetime import datetime

def site_info(request):
    """
    Global context processor providing site-wide information
    """
    return {
        'site_name': 'Clogenai Academy Django Training',
        'site_year': datetime.now().year,
        'app_title': 'Week 2: Views, Templates & Static Files',
    }
```

#### Registering the Context Processor

```python
# django_training/settings.py
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'week_two.context_processors.site_info',  # Our custom processor
            ],
        },
    },
]
```

#### Using Context Processor Variables

Now `site_name`, `site_year`, and `app_title` are available in **all templates**:

```django-html
<footer>
    <p>&copy; {{ site_year }} {{ site_name }}. All rights reserved.</p>
</footer>
```

### 🎯 Exercise: Poll Results Summary

**Check the Implementation:**

1. **Visit the polls page:**
   ```
   http://localhost:8000/polls/
   ```

2. **What to Observe:**
   - Multiple polls displayed dynamically
   - Vote counts and percentages
   - Progress bars showing vote distribution
   - Total votes calculated in the view

3. **Code Analysis:**

   **In the view:**
   ```python
   # Calculate total votes for each poll
   for poll in polls:
       poll['total_votes'] = sum(option['votes'] for option in poll['options'])
   ```

   **In the template:**
   ```django-html
   {% for poll in polls %}
       <h2>{{ poll.question }}</h2>
       <p>Total Votes: {{ poll.total_votes }}</p>
       
       {% for option in poll.options %}
           <span>{{ option.name }}: {{ option.votes }} votes</span>
           {% widthratio option.votes poll.total_votes 100 as percentage %}
           <div style="width: {{ percentage }}%;">{{ percentage }}%</div>
       {% endfor %}
   {% endfor %}
   ```

**Key Concepts:**
- Business logic in views (calculating totals)
- Presentation logic in templates (displaying data)
- Nested loops for complex data structures
- Template filters for calculations (`widthratio`)

---

## Templates & Template Inheritance

### Django Template Language (DTL)

Django templates use a special syntax for dynamic content:

#### Variables
```django-html
{{ variable_name }}
{{ post.title }}
{{ user.username }}
```

#### Tags
```django-html
{% if condition %}...{% endif %}
{% for item in list %}...{% endfor %}
{% url 'app:name' %}
{% load static %}
```

#### Filters
```django-html
{{ text|lower }}
{{ date|date:"Y-m-d" }}
{{ number|floatformat:2 }}
{{ list|length }}
```

### Template Organization

Django looks for templates in two places:

1. **Project-level templates:** `templates/` (configured in `TEMPLATES.DIRS`)
2. **App-level templates:** `week_two/templates/week_two/`

**Why the double folder?** To avoid naming conflicts between apps.

### Template Inheritance

**Template inheritance** is the most powerful feature — it allows you to create a base layout and reuse it across all pages.

#### Base Template (Parent)

```django-html
<!-- week_two/templates/week_two/base.html -->
{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}{{ page_title }} - {{ site_name }}{% endblock %}</title>
    <link rel="stylesheet" href="{% static 'css/style.css' %}">
    {% block extra_css %}{% endblock %}
</head>
<body>
    <!-- Navigation Header -->
    <header class="main-header">
        <nav class="navbar">
            <div class="container">
                <div class="nav-brand">
                    <h1>{{ site_name }}</h1>
                    <p class="tagline">{{ app_title }}</p>
                </div>
                <ul class="nav-menu">
                    <li><a href="{% url 'week_two:blog_home' %}">Home</a></li>
                    <li><a href="{% url 'week_two:about' %}">About</a></li>
                    <li><a href="{% url 'week_two:hello' %}">Hello Demo</a></li>
                    <li><a href="{% url 'week_two:poll_results' %}">Polls</a></li>
                </ul>
            </div>
        </nav>
    </header>

    <!-- Main Content Area -->
    <main class="main-content">
        <div class="container">
            {% block content %}
            <!-- Child templates override this block -->
            {% endblock %}
        </div>
    </main>

    <!-- Footer -->
    <footer class="main-footer">
        <div class="container">
            <p>&copy; {{ site_year }} {{ site_name }}. All rights reserved.</p>
        </div>
    </footer>

    {% block extra_js %}{% endblock %}
</body>
</html>
```

**Key Elements:**
- `{% block title %}...{% endblock %}` - Blocks that child templates can override
- `{% load static %}` - Enables static file tags
- `{{ site_name }}`, `{{ site_year }}` - Context processor variables
- `{% url 'week_two:blog_home' %}` - Reverse URL lookup

#### Child Template (Extending Base)

```django-html
<!-- week_two/templates/week_two/blog_home.html -->
{% extends 'week_two/base.html' %}
{% load static %}

{% block content %}
<div class="blog-home">
    <div class="page-header">
        <h1>Django Training Blog</h1>
        <p class="subtitle">Learn Django through practical examples</p>
    </div>
    
    <div class="blog-posts">
        {% for post in posts %}
        <article class="blog-card">
            <h2><a href="{% url 'week_two:blog_post' post.id %}">{{ post.title }}</a></h2>
            <div class="blog-meta">
                <span class="author">By {{ post.author }}</span>
                <span class="date">{{ post.date }}</span>
            </div>
            <p class="excerpt">{{ post.excerpt }}</p>
            <a href="{% url 'week_two:blog_post' post.id %}" class="read-more">Read More →</a>
        </article>
        {% empty %}
        <p class="no-posts">No blog posts available yet.</p>
        {% endfor %}
    </div>
</div>
{% endblock %}
```

**How It Works:**
1. `{% extends 'week_two/base.html' %}` - Inherits from base template
2. `{% block content %}` - Overrides the content block
3. Everything outside blocks is ignored in child templates
4. Navigation, header, footer come from base template automatically

### Template Tags Deep Dive

#### Loops
```django-html
{% for post in posts %}
    <h2>{{ post.title }}</h2>
{% empty %}
    <p>No posts available.</p>
{% endfor %}
```

**Loop variables:**
- `{{ forloop.counter }}` - Current iteration (1-indexed)
- `{{ forloop.counter0 }}` - Current iteration (0-indexed)
- `{{ forloop.first }}` - True if first iteration
- `{{ forloop.last }}` - True if last iteration

#### Conditionals
```django-html
{% if post.image %}
    <img src="{% static 'images/' %}{{ post.image }}" alt="{{ post.title }}">
{% else %}
    <img src="{% static 'images/placeholder.jpg' %}" alt="{{ post.title }}">
{% endif %}
```

#### URL Reversing
```django-html
<!-- Without parameters -->
<a href="{% url 'week_two:blog_home' %}">Home</a>

<!-- With parameters -->
<a href="{% url 'week_two:blog_post' post.id %}">Read More</a>
<a href="{% url 'week_two:hello_username' username='Alice' %}">Hello Alice</a>
```

### Template Filters

Filters modify variables before displaying:

```django-html
<!-- Text formatting -->
{{ text|lower }}
{{ text|upper }}
{{ text|title }}
{{ text|truncatewords:30 }}

<!-- Dates -->
{{ date|date:"Y-m-d" }}
{{ date|date:"F j, Y" }}

<!-- Numbers -->
{{ value|floatformat:2 }}
{{ list|length }}

<!-- Default values -->
{{ value|default:"No value provided" }}

<!-- Safe HTML -->
{{ html_content|safe }}

<!-- Math -->
{% widthratio votes total_votes 100 %}
```

### 🎯 Mini-Project: Blog Layout System

**Explore the Implementation:**

1. **Visit the blog homepage:**
   ```
   http://localhost:8000/
   ```

2. **Visit the about page:**
   ```
   http://localhost:8000/about/
   ```

3. **Notice:**
   - Both pages share the same header and footer
   - Navigation is consistent
   - Only the main content changes
   - Context processor variables appear on all pages

4. **File Structure:**
   ```
   templates/
       week_two/
           base.html          ← Base template
           blog_home.html     ← Extends base
           about.html         ← Extends base
           blog_post.html     ← Extends base
   ```

---

## Static Files Module

### Understanding Static Files

**Static files** are files that don't change dynamically:
- CSS stylesheets
- JavaScript files
- Images
- Fonts
- Favicon

### Static File Structure

Django supports two levels of static files:

```
django_training/
    static/                    ← Project-level static files
        css/
        js/
        images/
    week_two/
        static/                ← App-level static files
            css/
                style.css
            images/
                blog1.jpg
                blog2.jpg
```

### Configuring Static Files

```python
# django_training/settings.py

# URL prefix for static files
STATIC_URL = 'static/'

# Additional locations for static files
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

# Directory where collectstatic gathers files (for production)
STATIC_ROOT = BASE_DIR / 'staticfiles'
```

**Key Settings:**
- `STATIC_URL` - URL path (e.g., `/static/css/style.css`)
- `STATICFILES_DIRS` - Where Django looks for static files in development
- `STATIC_ROOT` - Where `collectstatic` puts files for production

### Using Static Files in Templates

#### Load the Static Tag

Every template using static files must load the tag:

```django-html
{% load static %}
```

#### Linking CSS

```django-html
<link rel="stylesheet" href="{% static 'css/style.css' %}">
```

This generates: `/static/css/style.css`

#### Linking Images

```django-html
<img src="{% static 'images/blog1.jpg' %}" alt="Blog post">
```

#### Dynamic Static Paths

```django-html
{% for post in posts %}
    {% if post.image %}
        <img src="{% static 'images/' %}{{ post.image }}" alt="{{ post.title }}">
    {% else %}
        <img src="{% static 'images/placeholder.jpg' %}" alt="Placeholder">
    {% endif %}
{% endfor %}
```

### Development vs Production

#### Development Mode (`DEBUG = True`)
Django automatically serves static files. No additional setup needed.

```python
# settings.py
DEBUG = True
```

#### Production Mode (`DEBUG = False`)
You must collect static files into one directory:

```bash
python manage.py collectstatic
```

This copies all static files from:
- `STATICFILES_DIRS`
- Each app's `static/` folder

Into `STATIC_ROOT` directory.

Then configure your web server (Nginx, Apache) to serve from `STATIC_ROOT`.

### Static File Best Practices

1. **Organize by type:**
   ```
   static/
       css/
       js/
       images/
       fonts/
   ```

2. **Use app-specific static folders:**
   ```
   week_two/
       static/
           week_two/    ← Namespaced
               css/
               images/
   ```

3. **Always use `{% static %}` tag** - Never hardcode paths

4. **Version your static files** in production (cache busting)

### CSS Overview (style.css)

Our stylesheet includes:

```css
/* Reset and base styles */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

/* Navigation styling */
.main-header {
    background: linear-gradient(135deg, #0c4a6e 0%, #0369a1 100%);
    color: white;
}

/* Blog card styling */
.blog-card {
    background: white;
    border-radius: 10px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    margin-bottom: 2rem;
}

/* Poll results styling */
.progress-bar {
    background-color: #e0e0e0;
    border-radius: 10px;
    overflow: hidden;
}

.progress-fill {
    background: linear-gradient(90deg, #0369a1 0%, #0ea5e9 100%);
    height: 30px;
    transition: width 0.3s ease;
}
```

### 🎯 Mini-Project: Styling the Blog

**Verify Static Files:**

1. **Check CSS is loading:**
   - Open browser DevTools (F12)
   - Go to Network tab
   - Refresh the page
   - Look for `style.css` (should be 200 OK)

2. **Inspect elements:**
   - Right-click on the header
   - Select "Inspect"
   - See the gradient styles applied

3. **Test static images:**
   ```
   http://localhost:8000/
   ```
   Images should appear in blog cards.

4. **Test collectstatic:**
   ```bash
   python manage.py collectstatic --noinput
   ```
   
   Check `staticfiles/` folder - all static files should be copied there.

---

## Putting It All Together: Blog Homepage Build

### The Complete Flow

Let's trace how everything works together:

#### 1. URL Request
User visits: `http://localhost:8000/`

#### 2. URL Routing
```python
# django_training/urls.py
path('', include('week_two.urls'))

# week_two/urls.py
path('', views.blog_home, name='blog_home')
```

Django matches the URL and calls `views.blog_home(request)`

#### 3. View Processing
```python
def blog_home(request):
    posts = [
        {
            'id': 1,
            'title': 'Getting Started with Django',
            'author': 'John Doe',
            'date': '2025-11-10',
            'excerpt': 'Learn the basics...',
        },
        # ... more posts
    ]
    
    context = {
        'posts': posts,
        'page_title': 'Blog Home'
    }
    return render(request, 'week_two/blog_home.html', context)
```

The view:
- Prepares data (posts list)
- Creates context dictionary
- Renders template with context

#### 4. Template Rendering
```django-html
{% extends 'week_two/base.html' %}
{% load static %}

{% block content %}
    {% for post in posts %}
        <article class="blog-card">
            <h2>{{ post.title }}</h2>
            <span>{{ post.author }}</span>
            <p>{{ post.excerpt }}</p>
        </article>
    {% endfor %}
{% endblock %}
```

Django:
1. Loads `base.html`
2. Injects context processor variables (`site_name`, `site_year`)
3. Replaces `{% block content %}` with child template content
4. Resolves `{% static %}` tags to actual URLs
5. Loops through posts and renders each one

#### 5. Response
Django sends the complete HTML to the browser, along with CSS and images.

### Complete File Organization

```
django_training/
│
├── manage.py
├── db.sqlite3
├── requirements.txt
│
├── django_training/           # Project configuration
│   ├── __init__.py
│   ├── settings.py           # TEMPLATES, STATIC settings
│   ├── urls.py               # Root URLconf
│   └── wsgi.py
│
├── templates/                # Project-level templates
│
├── static/                   # Project-level static files
│   ├── css/
│   ├── js/
│   └── images/
│
└── week_two/                 # Django app
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── tests.py
    ├── views.py              # View functions
    ├── urls.py               # App URLconf
    ├── context_processors.py # Custom context processor
    │
    ├── templates/
    │   └── week_two/
    │       ├── base.html     # Base template
    │       ├── blog_home.html
    │       ├── blog_post.html
    │       ├── about.html
    │       ├── hello.html
    │       ├── hello_username.html
    │       └── poll_results.html
    │
    ├── static/
    │   └── css/
    │       └── style.css     # Stylesheet
    │
    └── migrations/
```

### 🎯 Capstone Mini-Project: Blog Homepage

**Complete Feature Walkthrough:**

#### 1. Homepage with Blog Posts
```
http://localhost:8000/
```

**Features:**
- Dynamic blog post listing
- Post excerpts and metadata
- Read more links
- Responsive layout

#### 2. Single Post Page (Bonus)
```
http://localhost:8000/posts/1/
http://localhost:8000/posts/2/
```

**Features:**
- Full blog post content
- URL parameter (`post_id`)
- 404 handling for invalid IDs
- HTML content rendering with `|safe` filter

**View Implementation:**
```python
def blog_post(request, post_id):
    posts = {
        1: {'title': '...', 'content': '...'},
        2: {'title': '...', 'content': '...'},
    }
    
    post = posts.get(post_id)
    if not post:
        raise Http404("Blog post not found")
    
    context = {'post': post}
    return render(request, 'week_two/blog_post.html', context)
```

#### 3. About Page
```
http://localhost:8000/about/
```

**Features:**
- Static content
- Template inheritance
- Team member list from context

#### 4. Navigation & Layout
**Every page includes:**
- Header with site name (from context processor)
- Navigation menu
- Footer with copyright year (from context processor)
- Consistent styling from `style.css`

#### 5. Poll Results
```
http://localhost:8000/polls/
```

**Features:**
- Multiple polls
- Vote counts and percentages
- Progress bar visualization
- Nested template loops

---

## Summary & Key Takeaways

### What We Covered

#### 1. Views and URL Design
✅ View functions process requests and return responses  
✅ URLconfs map URLs to views  
✅ URL parameters capture dynamic segments  
✅ `render()` combines templates with context  

**Key Pattern:**
```python
# views.py
def my_view(request, param):
    context = {'data': param}
    return render(request, 'template.html', context)

# urls.py
path('page/<str:param>/', views.my_view, name='my_view')
```

#### 2. Context Data
✅ Context passes data from views to templates  
✅ Context can contain any Python data structure  
✅ Context processors provide global variables  
✅ Separate business logic (views) from presentation (templates)  

**Key Pattern:**
```python
# View
context = {'posts': posts, 'title': 'Blog'}
return render(request, 'template.html', context)

# Template
{{ title }}
{% for post in posts %}...{% endfor %}
```

#### 3. Template Inheritance
✅ `base.html` contains common layout  
✅ Child templates extend base and override blocks  
✅ DRY principle - Don't Repeat Yourself  
✅ Consistent design across all pages  

**Key Pattern:**
```django-html
<!-- base.html -->
{% block content %}{% endblock %}

<!-- child.html -->
{% extends 'base.html' %}
{% block content %}...{% endblock %}
```

#### 4. Static Files
✅ `{% load static %}` enables static file tags  
✅ `{% static 'path/to/file' %}` generates URLs  
✅ `STATIC_URL`, `STATICFILES_DIRS`, `STATIC_ROOT`  
✅ `collectstatic` for production  

**Key Pattern:**
```django-html
{% load static %}
<link rel="stylesheet" href="{% static 'css/style.css' %}">
<img src="{% static 'images/photo.jpg' %}" alt="Photo">
```

#### 5. Template Tags & Filters
✅ `{% for %}`, `{% if %}`, `{% url %}`  
✅ `{{ variable|filter }}`  
✅ `{% empty %}` for handling empty lists  
✅ `{% widthratio %}` for calculations  

### Django Request-Response Cycle

```
1. Browser Request
   ↓
2. URL Routing (urls.py)
   ↓
3. View Function (views.py)
   ↓
4. Context Preparation
   ↓
5. Template Rendering (templates/)
   ├── Load base template
   ├── Apply context processors
   ├── Process template tags
   └── Resolve static URLs
   ↓
6. HTTP Response
   ↓
7. Browser Renders (with CSS, images)
```

### Best Practices

#### Views
- Keep views focused - one responsibility per view
- Validate data in views, not templates
- Use `get_object_or_404()` for database queries
- Return appropriate HTTP responses

#### Templates
- Use template inheritance for consistent layouts
- Keep logic minimal in templates
- Use descriptive block names
- Comment complex template logic

#### URLs
- Use clear, readable URL patterns
- Name all URLs for reverse lookup
- Use namespaces (`app_name`) to avoid conflicts
- Keep URLs RESTful when possible

#### Static Files
- Organize by type (css/, js/, images/)
- Use app-specific static folders for modularity
- Always use `{% static %}` tag
- Run `collectstatic` before deploying

#### Context
- Use meaningful variable names
- Keep context dictionaries clean and organized
- Use context processors for site-wide data
- Don't pass unnecessary data

### Common Patterns

#### List View Pattern
```python
def list_view(request):
    items = get_items()  # From database or elsewhere
    context = {'items': items}
    return render(request, 'list.html', context)
```

#### Detail View Pattern
```python
def detail_view(request, item_id):
    item = get_item_or_404(Item, id=item_id)
    context = {'item': item}
    return render(request, 'detail.html', context)
```

#### Template Inheritance Pattern
```django-html
<!-- base.html -->
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}Default{% endblock %}</title>
    {% block extra_css %}{% endblock %}
</head>
<body>
    <header>...</header>
    <main>{% block content %}{% endblock %}</main>
    <footer>...</footer>
    {% block extra_js %}{% endblock %}
</body>
</html>
```

### Next Steps

Now that you understand views, templates, and static files, you're ready to:
- Connect to databases with Django models (Week 3)
- Handle user input with forms (Week 4)
- Implement user authentication (Week 5)
- Build APIs with Django REST Framework (Week 6)

### Testing Your Knowledge

**Can you answer these?**

1. What's the difference between `STATIC_URL` and `STATIC_ROOT`?
2. How do context processors differ from regular context?
3. When would you use `{% empty %}` in a for loop?
4. Why do we namespace URLs with `app_name`?
5. What's the benefit of template inheritance?
6. How do you pass URL parameters to views?
7. When should you use `raise Http404()`?

### Debugging Tips

**Static files not loading?**
- Check `{% load static %}` is at the top
- Verify `STATIC_URL` in settings
- Check file path is correct
- Open DevTools Network tab to see 404s

**Template not found?**
- Check `DIRS` in `TEMPLATES` setting
- Verify `APP_DIRS = True`
- Check template path matches exactly

**URL not matching?**
- Check URL pattern syntax
- Verify `include()` in project urls.py
- Use `{% url %}` tag for debugging
- Check for trailing slashes

**Context variable not showing?**
- Check variable name in context dictionary
- Verify template syntax `{{ variable }}`
- Check for typos
- Use `{{ variable|pprint }}` for debugging

---

## Hands-On Exercises

### Exercise 1: Add a New Page
Create a "Contact" page that extends `base.html`.

**Requirements:**
- URL: `/contact/`
- View function: `contact`
- Template: `contact.html`
- Should include contact information
- Should use template inheritance

### Exercise 2: Modify Context Processor
Add a new global variable called `contact_email` to the context processor.

**Steps:**
1. Edit `context_processors.py`
2. Add `'contact_email': 'info@djangoacademy.com'`
3. Use it in the footer of `base.html`

### Exercise 3: Create a Gallery Page
Build an image gallery page.

**Requirements:**
- Display multiple images using a loop
- Images from static folder
- Grid layout (use CSS)
- Each image should have a caption

### Exercise 4: Add URL Parameters
Create a route `/hello/<str:name>/<int:age>/` that displays both name and age.

**Requirements:**
- Capture both parameters
- Display personalized message with age
- Handle edge cases (age < 0)

---

## Resources for Further Learning

### Official Django Documentation
- [Django Templates](https://docs.djangoproject.com/en/stable/topics/templates/)
- [Static Files](https://docs.djangoproject.com/en/stable/howto/static-files/)
- [URL Dispatcher](https://docs.djangoproject.com/en/stable/topics/http/urls/)
- [Views](https://docs.djangoproject.com/en/stable/topics/http/views/)

### Code Organization
- [Django Best Practices](https://django-best-practices.readthedocs.io/)
- [Two Scoops of Django](https://www.feldroy.com/books/two-scoops-of-django-3-x)

---

## Conclusion

Congratulations! 🎉 You've completed Week 2 of Django Training. You now understand:

- How Django processes requests through views and URLs
- How to pass data from backend to frontend using context
- How to build reusable layouts with template inheritance
- How to manage and serve static files properly
- How to build complete web pages combining all these concepts

These are fundamental skills that you'll use in every Django project. Practice building more pages, experiment with different layouts, and get comfortable with the Django workflow.

**Keep building, keep learning! 🚀**

---

*This session guide is part of Clogenai Academy Django Training - Week 2*
