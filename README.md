# Week 2 Training - Django Application

This Django application demonstrates the Week 2 training content for interns learning Django.

## Setup Instructions

1. **Activate Virtual Environment**
   ```bash
   source .venv/bin/activate
   ```

2. **Run Migrations**
   ```bash
   python manage.py migrate
   ```

3. **Start Development Server**
   ```bash
   python manage.py runserver
   ```

4. **Access the Application**
   Open your browser and navigate to: `http://127.0.0.1:8000/`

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
