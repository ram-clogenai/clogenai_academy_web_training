# Django Training - Multi-Week Application

This Django application demonstrates progressive training content for interns learning Django, covering Weeks 2-9.

## Quick Start

1. **Activate Virtual Environment**
   ```bash
   source .venv/bin/activate
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run Migrations**
   ```bash
   python manage.py migrate
   ```

4. **Create Superuser (for Week 5 & 6)**
   ```bash
   python manage.py createsuperuser
   ```

5. **Start Development Server**
   ```bash
   python manage.py runserver
   ```

6. **Access the Application**
   - Week 2 (Blog): `http://127.0.0.1:8000/`
   - Week 3 (Models): `http://127.0.0.1:8000/week3/`
   - Week 4 (Forms): `http://127.0.0.1:8000/week4/`
   - Week 5 (Auth): `http://127.0.0.1:8000/week5/`
   - Week 6 (REST API): `http://127.0.0.1:8000/api/`
   - Week 7 (React): `http://localhost:5173/` (see Week 7 setup below)
   - Week 8 (AI Features): `http://127.0.0.1:8000/week8/`
   - Week 9 (Data Visualization): `http://127.0.0.1:8000/week9/`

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

### Week 6: REST APIs with Django REST Framework ✨ NEW

**Topics Covered:**
- Introduction to APIs & REST concepts
- HTTP methods (GET, POST, PUT, PATCH, DELETE)
- Django REST Framework setup and configuration
- Serializers (ModelSerializer, validation, nested serializers)
- ViewSets & Routers for CRUD operations
- API Authentication (Token, Session)
- Custom Permissions
- API Documentation with drf-spectacular (Swagger/OpenAPI)

**Available API Endpoints:**
- `/api/` - API root (list of all endpoints)
- `/api/students/` - Student CRUD operations
- `/api/courses/` - Course CRUD operations
- `/api/enrollments/` - Enrollment management
- `/api/hello/` - Simple welcome endpoint
- `/api/token/` - Get authentication token
- `/api/my-profile/` - Current user profile (protected)
- `/api/admin-stats/` - Admin statistics (admin only)
- `/api/docs/` - Swagger UI documentation
- `/api/redoc/` - ReDoc documentation
- `/api/schema/` - OpenAPI schema (JSON)

**Key Features:**
- ✅ Full CRUD with ModelViewSet
- ✅ Token Authentication
- ✅ Custom Permission Classes
- ✅ Search, Filter, and Ordering
- ✅ Pagination
- ✅ Browsable API for testing
- ✅ Interactive Swagger documentation
- ✅ Nested serializers for related data

📖 **[View Week 6 Session Guide](WEEK_6_SESSION_GUIDE.md)**

---

### Week 7: React Basics & API Integration ✨ NEW

**Topics Covered:**
- Introduction to React and component-based architecture
- Setting up React with Vite
- Functional components and JSX
- State management with useState hook
- Side effects with useEffect hook
- Fetching data from Django REST APIs
- Handling loading, error, and empty states
- Basic CSS styling in React
- CORS configuration for Django + React

**React App Setup:**
```bash
# Install Node.js dependencies (first time only)
cd react_app
npm install

# Start React development server
npm run dev
```

**Available Pages (React App - http://localhost:5173):**
- `/` - Home page with API connection status
- `Courses` - List of courses from Django API
- `Students` - List of students from Django API
- Click on items to view details

**Key Features:**
- ✅ Vite for fast development
- ✅ Functional components with hooks
- ✅ Real-time data from Django REST API
- ✅ Loading and error state handling
- ✅ Responsive CSS styling
- ✅ Environment variables for API URL
- ✅ CORS configured for development

**Running Both Servers:**
```bash
# Terminal 1: Django
python manage.py runserver

# Terminal 2: React
cd react_app && npm run dev
```

📖 **[View Week 7 Session Guide](WEEK_7_SESSION_GUIDE.md)**

---

### Week 8: AI Features in Web Apps ✨ NEW

**Topics Covered:**
- Introduction to AI APIs in web development
- Setting up and configuring AI providers (OpenAI, Gemini, Anthropic)
- Prompt engineering fundamentals
- Building Django views for AI features
- Input validation and safety practices
- Secure API key management with environment variables
- Error handling and fallback responses

**Week 8 Setup:**
```bash
# Set your OpenAI API key
export OPENAI_API_KEY='sk-your-api-key-here'

# Install required packages
pip install openai

# Run migrations
python manage.py makemigrations week_eight
python manage.py migrate

# Start server
python manage.py runserver
```

**Available Routes:**
- `/week8/` - AI Features home page
- `/week8/chatbot/` - Conversational AI chatbot
- `/week8/summarizer/` - Text summarization tool
- `/week8/qa/` - Question & Answer system
- `/week8/rewriter/` - Text rewriting in different styles
- `/week8/playground/` - Prompt engineering playground
- `/week8/api/status/` - Check AI service configuration
- `/week8/api/chat/` - JSON API for chat (POST)
- `/week8/api/summarize/` - JSON API for summarization (POST)

**Key Features:**
- ✅ AI Service wrapper for clean API integration
- ✅ Reusable prompt templates module
- ✅ Input validation and sanitization
- ✅ Multiple AI features (Chat, Summarize, Q&A, Rewrite)
- ✅ Prompt Playground for experimentation
- ✅ Graceful error handling
- ✅ Usage logging for debugging
- ✅ Support for multiple AI providers

📖 **[View Week 8 Session Guide](WEEK_8_SESSION_GUIDE.md)**

---

### Week 9: Data Visualization & Reports ✨ NEW

**Topics Covered:**
- Django ORM aggregations (annotate, aggregate, values)
- Date-based grouping (TruncDay, TruncMonth, TruncYear)
- Conditional aggregations (Case, When)
- Building REST API analytics endpoints
- Chart.js integration for data visualization
- Creating responsive dashboards with KPI cards
- CSV and JSON data export functionality

**Week 9 Setup:**
```bash
# Run migrations for Week 9 models
python manage.py makemigrations week_nine
python manage.py migrate

# Generate sample data for charts
python manage.py generate_week9_data

# Start server
python manage.py runserver
```

**Available Routes:**
- `/week9/` - Data Visualization home page
- `/week9/dashboard/` - Main analytics dashboard with KPIs
- `/week9/charts/activity/` - Activity analytics (daily, monthly, hourly)
- `/week9/charts/categories/` - Category distribution charts
- `/week9/charts/sales/` - Sales trends and top products
- `/week9/charts/enrollments/` - Student enrollment analytics
- `/week9/export/csv/<report_type>/` - Download data as CSV
- `/week9/export/json/<report_type>/` - Download data as JSON

**Available API Endpoints:**
- `/week9/api/` - API root listing all analytics endpoints
- `/week9/api/reports/dashboard/` - Dashboard KPIs (JSON)
- `/week9/api/reports/activity/summary/` - Activity summary
- `/week9/api/reports/activity/daily/?days=30` - Daily activity
- `/week9/api/reports/activity/monthly/?months=12` - Monthly activity
- `/week9/api/reports/categories/` - Category distribution
- `/week9/api/reports/sales/summary/` - Sales summary
- `/week9/api/reports/sales/daily/` - Daily sales trend
- `/week9/api/reports/sales/by-category/` - Sales by category
- `/week9/api/reports/enrollments/summary/` - Enrollment stats

**Key Features:**
- ✅ Django ORM aggregation functions (Count, Sum, Avg, Max, Min)
- ✅ Date-based analytics with TruncDay/Month/Year
- ✅ Chart.js integration (line, bar, pie, doughnut, polar charts)
- ✅ Interactive dashboard with KPI cards
- ✅ REST API endpoints for analytics data
- ✅ CSV and JSON export functionality
- ✅ Responsive design for mobile/desktop
- ✅ Sample data generation command

📖 **[View Week 9 Session Guide](WEEK_9_SESSION_GUIDE.md)**

---

### Week 10: Testing & Debugging ✨ NEW

**Topics Covered:**
- Introduction to Django's testing framework
- Test structure, discovery, and organization
- Testing views and forms with TestClient
- Testing API endpoints with DRF's APITestCase
- Fixtures and reusable test data
- Debugging techniques and workflow
- Using pdb, logging, and Django Debug Toolbar

**Week 10 Setup:**
```bash
# Run migrations for Week 10 models
python manage.py makemigrations week_ten
python manage.py migrate

# Load sample fixture data (optional)
python manage.py loaddata week_ten/fixtures/tasks.json

# Run the test suite
python manage.py test week_ten -v 2

# Start server
python manage.py runserver
```

**Available Routes:**
- `/week10/` - Testing & Debugging home page
- `/week10/tasks/` - Task list with filtering
- `/week10/tasks/create/` - Create new task
- `/week10/tasks/<id>/` - Task detail view
- `/week10/tasks/<id>/edit/` - Edit task
- `/week10/tasks/<id>/delete/` - Delete (archive) task
- `/week10/debug/` - Debugging exercises lab

**Available API Endpoints:**
- `/week10/api/tasks/` - Task CRUD API (list, create)
- `/week10/api/tasks/<id>/` - Task detail (retrieve, update, delete)
- `/week10/api/tasks/<id>/complete/` - Mark task as complete
- `/week10/api/tasks/summary/` - Task statistics summary
- `/week10/api/stats/` - Task counts and metrics

**Key Features:**
- ✅ Comprehensive test suite (models, views, forms, API)
- ✅ Test organization with tests/ package
- ✅ JSON fixtures for reusable test data
- ✅ View tests with TestClient
- ✅ API tests with APITestCase
- ✅ Debugging exercises with intentional bugs
- ✅ Task Management CRUD demo application
- ✅ Form validation and error handling tests

📖 **[View Week 10 Session Guide](WEEK_10_SESSION_GUIDE.md)**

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
