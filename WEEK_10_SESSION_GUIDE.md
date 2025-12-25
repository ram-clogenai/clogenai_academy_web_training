# Week 10: Testing & Debugging - Complete Session Guide

## Table of Contents
1. [Overview & Learning Objectives](#overview)
2. [Introduction to Testing in Django](#section-1)
3. [Testing Views & Forms](#section-2)
4. [Testing API Endpoints with DRF](#section-3)
5. [Fixtures & Reusable Test Data](#section-4)
6. [Debugging Techniques & Workflow](#section-5)
7. [Demo Application Structure](#demo-structure)
8. [Running the Demo](#running)
9. [Hands-On Exercises](#exercises)
10. [Quick Reference](#quick-reference)

---

## Overview & Learning Objectives {#overview}

Welcome to Week 10! This week focuses on **Testing & Debugging** — building confidence in your Django applications through systematic testing and efficient debugging practices.

### What You'll Learn
By the end of this week, you'll be able to:
- ✅ Write effective tests for Django models, views, and forms
- ✅ Test API endpoints using Django REST Framework's testing tools
- ✅ Create and use fixtures for reproducible test data
- ✅ Interpret Django tracebacks and error messages
- ✅ Use debugging tools (pdb, logging, Django Debug Toolbar)
- ✅ Follow a systematic debugging workflow
- ✅ Understand test discovery and organization

### What You'll Build
- A Task Management CRUD application with comprehensive tests
- Test suites for views, forms, models, and APIs
- JSON fixtures for reusable test data
- Debugging exercises with intentional bugs to fix

### Prerequisites
- Completed Weeks 1-9 (Django fundamentals)
- Basic understanding of Python classes and methods
- Familiarity with HTTP methods (GET, POST, PUT, DELETE)

---

## Section 1: Introduction to Testing in Django {#section-1}

### 1.1 Why Tests Matter

**Tests provide confidence:**
```
Without Tests:                    With Tests:
┌────────────────────┐           ┌────────────────────┐
│ Make a change      │           │ Make a change      │
│        ↓           │           │        ↓           │
│ Hope nothing broke │           │ Run tests          │
│        ↓           │           │        ↓           │
│ Ship to production │           │ ✓ All pass? Ship!  │
│        ↓           │           │ ✗ Fail? Fix first  │
│ 🔥 Bugs in prod!   │           │        ↓           │
└────────────────────┘           │ Confident deploy   │
                                 └────────────────────┘
```

**Benefits of Testing:**
- **Catch bugs early** - before users find them
- **Enable refactoring** - safely improve code
- **Document behavior** - tests show how code should work
- **Faster development** - catch regressions immediately
- **Better design** - testable code is often better code

### 1.2 Django's Test Framework

Django's testing framework is built on Python's `unittest` module:

```python
from django.test import TestCase

class MyTests(TestCase):
    def test_something(self):
        self.assertEqual(1 + 1, 2)
```

**Key Classes:**
| Class | Use Case |
|-------|----------|
| `TestCase` | General Django tests with database |
| `SimpleTestCase` | Tests without database access |
| `TransactionTestCase` | Tests requiring transaction control |
| `LiveServerTestCase` | Tests with real HTTP server |

### 1.3 Test Structure and Discovery

**Test Discovery Rules:**
1. Files matching `test*.py` in any subdirectory
2. Classes inheriting from `TestCase` 
3. Methods starting with `test_`

**Project Structure Options:**

```
# Option 1: Single tests.py file
myapp/
├── models.py
├── views.py
└── tests.py

# Option 2: tests/ package (recommended for larger apps)
myapp/
├── models.py
├── views.py
└── tests/
    ├── __init__.py
    ├── test_models.py
    ├── test_views.py
    ├── test_forms.py
    └── test_api.py
```

### 1.4 Running Tests

**Basic Commands:**
```bash
# Run all tests
python manage.py test

# Run tests for specific app
python manage.py test week_ten

# Run specific test module
python manage.py test week_ten.tests.test_views

# Run specific test class
python manage.py test week_ten.tests.test_views.TaskViewTests

# Run specific test method
python manage.py test week_ten.tests.test_views.TaskViewTests.test_task_list_view_status_code

# Run with verbosity (0=minimal, 1=normal, 2=verbose)
python manage.py test week_ten -v 2

# Run and stop at first failure
python manage.py test week_ten --failfast

# Keep database between test runs (faster)
python manage.py test week_ten --keepdb
```

### 1.5 Interpreting Test Results

**Success Output:**
```
$ python manage.py test week_ten
Creating test database for alias 'default'...
System check identified no issues (0 silenced).
....................
----------------------------------------------------------------------
Ran 20 tests in 0.542s

OK
Destroying test database for alias 'default'...
```

**Failure Output:**
```
$ python manage.py test week_ten
Creating test database for alias 'default'...
F..
======================================================================
FAIL: test_task_creation (week_ten.tests.test_models.TaskModelTests)
Test that a task can be created with required fields.
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/path/to/test_models.py", line 35, in test_task_creation
    self.assertEqual(task.priority, 'high')
AssertionError: 'medium' != 'high'

----------------------------------------------------------------------
Ran 3 tests in 0.125s

FAILED (failures=1)
```

### 1.6 Test Anatomy

```python
from django.test import TestCase
from week_ten.models import Task

class TaskModelTests(TestCase):
    """
    Test class - groups related tests together.
    Name should describe what's being tested.
    """
    
    @classmethod
    def setUpTestData(cls):
        """
        Runs ONCE for the entire test class.
        Use for data that won't be modified by tests.
        More efficient than setUp() for read-only data.
        """
        cls.task = Task.objects.create(title='Shared Task')
    
    def setUp(self):
        """
        Runs BEFORE each test method.
        Use for data that might be modified.
        """
        self.client = Client()
    
    def tearDown(self):
        """
        Runs AFTER each test method.
        Use for cleanup (usually not needed - DB rolls back).
        """
        pass
    
    def test_task_creation(self):
        """
        Test method - must start with 'test_'.
        Docstring appears in verbose output.
        """
        # Arrange - set up test data
        title = 'Test Task'
        
        # Act - perform the action
        task = Task.objects.create(title=title)
        
        # Assert - verify the result
        self.assertEqual(task.title, title)
        self.assertEqual(task.status, 'todo')  # Default value
```

---

## Section 2: Testing Views & Forms {#section-2}

### 2.1 Django's Test Client

The `TestClient` simulates HTTP requests without a running server:

```python
from django.test import TestCase, Client
from django.urls import reverse

class ViewTests(TestCase):
    def setUp(self):
        self.client = Client()
    
    def test_get_request(self):
        response = self.client.get('/week10/tasks/')
        # or using reverse()
        response = self.client.get(reverse('week_ten:task_list'))
        
        self.assertEqual(response.status_code, 200)
    
    def test_post_request(self):
        response = self.client.post(
            reverse('week_ten:task_create'),
            {
                'title': 'New Task',
                'priority': 'high',
                'status': 'todo',
            }
        )
        
        self.assertEqual(response.status_code, 302)  # Redirect
```

### 2.2 Testing Form Rendering (GET)

```python
def test_create_form_renders(self):
    """Test that GET request shows the form."""
    response = self.client.get(reverse('week_ten:task_create'))
    
    # Check status code
    self.assertEqual(response.status_code, 200)
    
    # Check template used
    self.assertTemplateUsed(response, 'week_ten/task_form.html')
    
    # Check form is in context
    self.assertIn('form', response.context)
    
    # Check form fields are present
    self.assertContains(response, 'name="title"')
    self.assertContains(response, 'name="priority"')
```

### 2.3 Testing Valid Form Submissions (POST)

```python
def test_create_task_valid_data(self):
    """Test POST with valid data creates task and redirects."""
    # Count tasks before
    task_count = Task.objects.count()
    
    # Submit form
    response = self.client.post(
        reverse('week_ten:task_create'),
        {
            'title': 'New Task',
            'description': 'Test description',
            'priority': 'medium',
            'status': 'todo',
        }
    )
    
    # Should redirect (PRG pattern)
    self.assertEqual(response.status_code, 302)
    self.assertRedirects(response, reverse('week_ten:task_list'))
    
    # Task should be created
    self.assertEqual(Task.objects.count(), task_count + 1)
    
    # Verify task data
    task = Task.objects.latest('created_at')
    self.assertEqual(task.title, 'New Task')
```

### 2.4 Testing Invalid Form Submissions

```python
def test_create_task_invalid_data(self):
    """Test POST with invalid data shows errors."""
    task_count = Task.objects.count()
    
    # Submit invalid form
    response = self.client.post(
        reverse('week_ten:task_create'),
        {
            'title': 'AB',  # Too short (min 3 chars)
            'priority': 'medium',
            'status': 'todo',
        }
    )
    
    # Should stay on form page (not redirect)
    self.assertEqual(response.status_code, 200)
    
    # Task should NOT be created
    self.assertEqual(Task.objects.count(), task_count)
    
    # Form should have errors
    self.assertFormError(
        response.context['form'], 
        'title', 
        'Title must be at least 3 characters long.'
    )
```

### 2.5 Testing Django Messages

```python
from django.contrib.messages import get_messages

def test_success_message_shown(self):
    """Test that success message appears after creation."""
    response = self.client.post(
        reverse('week_ten:task_create'),
        {
            'title': 'Message Test Task',
            'priority': 'medium',
            'status': 'todo',
        },
        follow=True  # Follow the redirect
    )
    
    # Get messages
    messages = list(get_messages(response.wsgi_request))
    
    # Check message exists and contains expected text
    self.assertEqual(len(messages), 1)
    self.assertIn('successfully', str(messages[0]))
```

### 2.6 Testing Form Classes Directly

```python
from week_ten.forms import TaskForm

class TaskFormTests(TestCase):
    """Test form validation directly."""
    
    def test_valid_form(self):
        """Test form with valid data."""
        form = TaskForm(data={
            'title': 'Valid Task',
            'priority': 'medium',
            'status': 'todo',
        })
        
        self.assertTrue(form.is_valid())
    
    def test_empty_title_invalid(self):
        """Test that empty title is rejected."""
        form = TaskForm(data={
            'title': '',
            'priority': 'medium',
            'status': 'todo',
        })
        
        self.assertFalse(form.is_valid())
        self.assertIn('title', form.errors)
    
    def test_title_too_short(self):
        """Test title minimum length validation."""
        form = TaskForm(data={
            'title': 'AB',
            'priority': 'medium',
            'status': 'todo',
        })
        
        self.assertFalse(form.is_valid())
        self.assertIn('3 characters', str(form.errors['title']))
```

---

## Section 3: Testing API Endpoints with DRF {#section-3}

### 3.1 DRF Test Classes

```python
from rest_framework.test import APITestCase, APIClient
from rest_framework import status

class TaskAPITests(APITestCase):
    """
    APITestCase provides:
    - self.client (APIClient) for making requests
    - Better JSON handling
    - Authentication helpers
    """
    
    def setUp(self):
        self.client = APIClient()
```

### 3.2 Testing List Endpoints

```python
def test_list_tasks(self):
    """Test GET /week10/api/tasks/ returns task list."""
    # Create test data
    Task.objects.create(title='Task 1')
    Task.objects.create(title='Task 2')
    
    # Make request
    url = reverse('week_ten:api-task-list')
    response = self.client.get(url)
    
    # Assert response
    self.assertEqual(response.status_code, status.HTTP_200_OK)
    self.assertEqual(len(response.data), 2)

def test_list_json_structure(self):
    """Test that list response has correct structure."""
    Task.objects.create(title='Test Task')
    
    response = self.client.get(reverse('week_ten:api-task-list'))
    
    # Check fields exist
    task_data = response.data[0]
    self.assertIn('id', task_data)
    self.assertIn('title', task_data)
    self.assertIn('priority', task_data)
    self.assertIn('status', task_data)
```

### 3.3 Testing Create Endpoints

```python
def test_create_task_valid(self):
    """Test POST /week10/api/tasks/ creates task."""
    url = reverse('week_ten:api-task-list')
    data = {
        'title': 'API Created Task',
        'priority': 'high',
        'status': 'todo'
    }
    
    response = self.client.post(url, data, format='json')
    
    self.assertEqual(response.status_code, status.HTTP_201_CREATED)
    self.assertEqual(response.data['title'], 'API Created Task')
    self.assertTrue(Task.objects.filter(title='API Created Task').exists())

def test_create_task_missing_title(self):
    """Test that missing title returns 400."""
    url = reverse('week_ten:api-task-list')
    data = {
        'priority': 'medium'
        # Missing 'title'
    }
    
    response = self.client.post(url, data, format='json')
    
    self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    self.assertIn('title', response.data)
```

### 3.4 Testing Retrieve, Update, Delete

```python
def test_retrieve_task(self):
    """Test GET /week10/api/tasks/<id>/ returns task details."""
    task = Task.objects.create(title='Detail Task')
    url = reverse('week_ten:api-task-detail', kwargs={'pk': task.pk})
    
    response = self.client.get(url)
    
    self.assertEqual(response.status_code, status.HTTP_200_OK)
    self.assertEqual(response.data['title'], 'Detail Task')

def test_update_task(self):
    """Test PUT /week10/api/tasks/<id>/ updates task."""
    task = Task.objects.create(title='Original Title')
    url = reverse('week_ten:api-task-detail', kwargs={'pk': task.pk})
    data = {
        'title': 'Updated Title',
        'priority': 'high',
        'status': 'done'
    }
    
    response = self.client.put(url, data, format='json')
    
    self.assertEqual(response.status_code, status.HTTP_200_OK)
    task.refresh_from_db()
    self.assertEqual(task.title, 'Updated Title')

def test_delete_task(self):
    """Test DELETE /week10/api/tasks/<id>/ removes task."""
    task = Task.objects.create(title='To Delete')
    url = reverse('week_ten:api-task-detail', kwargs={'pk': task.pk})
    
    response = self.client.delete(url)
    
    self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
```

### 3.5 Testing Error Responses

```python
def test_404_for_nonexistent_task(self):
    """Test that nonexistent task returns 404."""
    url = reverse('week_ten:api-task-detail', kwargs={'pk': 99999})
    
    response = self.client.get(url)
    
    self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

def test_validation_error_response(self):
    """Test that validation errors have correct structure."""
    url = reverse('week_ten:api-task-list')
    data = {'title': 'AB'}  # Too short
    
    response = self.client.post(url, data, format='json')
    
    self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    # Error message should indicate the problem
    self.assertIn('title', response.data)
```

### 3.6 Testing Authentication (if applicable)

```python
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token

class AuthenticatedAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.client = APIClient()
    
    def test_authenticated_request(self):
        """Test request with authentication."""
        self.client.force_authenticate(user=self.user)
        
        response = self.client.get(reverse('week_ten:api-task-list'))
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_unauthenticated_request_denied(self):
        """Test that unauthenticated request is denied (if auth required)."""
        # Don't authenticate
        response = self.client.post(
            reverse('week_ten:api-task-list'),
            {'title': 'Test'}
        )
        
        # Would be 401 if authentication is required
        # self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
```

---

## Section 4: Fixtures & Reusable Test Data {#section-4}

### 4.1 What Are Fixtures?

**Fixtures** are files containing serialized database data that can be loaded into the database for testing.

**Benefits:**
- Consistent test data across test runs
- Share data between multiple tests
- Easy to update and maintain
- Human-readable (JSON/YAML format)

### 4.2 Creating Fixtures

**Using `dumpdata` command:**
```bash
# Dump all data from an app
python manage.py dumpdata week_ten --indent 2 > week_ten/fixtures/all_data.json

# Dump specific model
python manage.py dumpdata week_ten.Task --indent 2 > week_ten/fixtures/tasks.json

# Dump specific records
python manage.py dumpdata week_ten.Task --pks=1,2,3 --indent 2 > week_ten/fixtures/sample_tasks.json

# Exclude certain models
python manage.py dumpdata week_ten --exclude week_ten.TaskComment > fixtures.json
```

**Manual Creation:**
```json
[
  {
    "model": "week_ten.task",
    "pk": 1,
    "fields": {
      "title": "Setup Development Environment",
      "description": "Install Python, Django, and configure VS Code",
      "priority": "high",
      "status": "done",
      "due_date": null,
      "is_archived": false
    }
  },
  {
    "model": "week_ten.task",
    "pk": 2,
    "fields": {
      "title": "Write Unit Tests",
      "description": "Create comprehensive tests for all models",
      "priority": "high",
      "status": "todo",
      "due_date": "2025-01-15",
      "is_archived": false
    }
  }
]
```

### 4.3 Loading Fixtures

**Command Line:**
```bash
# Load a fixture
python manage.py loaddata tasks.json

# Load multiple fixtures
python manage.py loaddata tasks.json comments.json

# Django searches in these locations:
# - <app>/fixtures/
# - Directories in FIXTURE_DIRS setting
```

**In Tests:**
```python
class TaskViewTestsWithFixtures(TestCase):
    # Load fixture for all tests in this class
    fixtures = ['tasks.json']
    
    def test_task_list_shows_fixture_data(self):
        """Test that fixture data is loaded."""
        response = self.client.get(reverse('week_ten:task_list'))
        
        # Fixtures loaded - should have tasks
        self.assertContains(response, 'Setup Development Environment')
        self.assertContains(response, 'Write Unit Tests')
```

### 4.4 Fixture Best Practices

**1. Keep Fixtures Small and Focused:**
```
fixtures/
├── tasks.json          # Just tasks
├── comments.json       # Just comments
├── users.json          # Just users
└── full_scenario.json  # Combined for integration tests
```

**2. Use Meaningful PKs:**
```json
{
  "model": "week_ten.task",
  "pk": 100,  // Use high numbers to avoid conflicts
  "fields": { ... }
}
```

**3. Handle Foreign Keys:**
```json
[
  {
    "model": "auth.user",
    "pk": 1,
    "fields": {
      "username": "testuser",
      "email": "test@example.com"
    }
  },
  {
    "model": "week_ten.task",
    "pk": 1,
    "fields": {
      "title": "Assigned Task",
      "assigned_to": 1,  // References user PK
      "created_by": 1
    }
  }
]
```

### 4.5 setUpTestData vs Fixtures

```python
class TestComparison(TestCase):
    # Option 1: Fixtures (loaded from file)
    fixtures = ['tasks.json']
    
    # Option 2: setUpTestData (created programmatically)
    @classmethod
    def setUpTestData(cls):
        cls.task = Task.objects.create(
            title='Programmatic Task',
            priority='high'
        )
```

| Aspect | Fixtures | setUpTestData |
|--------|----------|---------------|
| **Location** | JSON files | Python code |
| **Readability** | Good for simple data | Better for complex logic |
| **Maintenance** | Update files manually | Update code |
| **Flexibility** | Static data | Dynamic/computed data |
| **Dependencies** | Can handle FKs | Full Python control |

---

## Section 5: Debugging Techniques & Workflow {#section-5}

### 5.1 Common Django Errors

**1. TemplateDoesNotExist**
```
django.template.exceptions.TemplateDoesNotExist: myapp/template.html
```
**Causes & Fixes:**
- Wrong template path → Check `TEMPLATES['DIRS']` setting
- Missing `APP_DIRS: True` → Enable app template loading
- Typo in template name → Verify exact filename
- App not in `INSTALLED_APPS` → Add app to settings

**2. NoReverseMatch**
```
django.urls.exceptions.NoReverseMatch: Reverse for 'task_detail' not found
```
**Causes & Fixes:**
- Wrong URL name → Check `urls.py` for correct name
- Missing namespace → Use `app_name:view_name`
- Wrong arguments → Verify kwargs/args match pattern

**3. DoesNotExist**
```
week_ten.models.Task.DoesNotExist: Task matching query does not exist.
```
**Fix:** Use `get_object_or_404()` or handle exception:
```python
# Bad - crashes on missing record
task = Task.objects.get(pk=999)

# Good - returns 404 page
task = get_object_or_404(Task, pk=999)

# Also good - explicit handling
try:
    task = Task.objects.get(pk=999)
except Task.DoesNotExist:
    # Handle missing task
```

### 5.2 Reading Django Tracebacks

```
Traceback (most recent call last):
  File "/path/to/views.py", line 45, in task_detail    ← Location
    task = Task.objects.get(pk=pk)                      ← Code line
  File "/django/db/models/manager.py", line 85, in get
    return self.get_queryset().get(*args, **kwargs)
  File "/django/db/models/query.py", line 435, in get
    raise self.model.DoesNotExist(                      ← Error type
week_ten.models.Task.DoesNotExist: Task matching query does not exist.
```

**Reading Strategy:**
1. Start at the **bottom** - error message
2. Work **upward** to find YOUR code (not Django internals)
3. Look at the **line number** and **code**
4. Identify what variable/value caused the issue

### 5.3 Using Python Logging

**Setup in settings.py:**
```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'verbose',
        },
        'file': {
            'class': 'logging.FileHandler',
            'filename': 'debug.log',
            'formatter': 'verbose',
        },
    },
    'loggers': {
        'week_ten': {
            'handlers': ['console', 'file'],
            'level': 'DEBUG',
        },
    },
}
```

**Using in code:**
```python
import logging

logger = logging.getLogger(__name__)

def task_detail(request, pk):
    logger.debug(f'Fetching task with pk={pk}')
    
    try:
        task = Task.objects.get(pk=pk)
        logger.info(f'Found task: {task.title}')
    except Task.DoesNotExist:
        logger.warning(f'Task not found: pk={pk}')
        raise Http404
    
    logger.debug(f'Rendering template with task={task}')
    return render(request, 'task_detail.html', {'task': task})
```

**Log Levels:**
| Level | Use For |
|-------|---------|
| DEBUG | Detailed diagnostic info |
| INFO | Confirmation of expected behavior |
| WARNING | Something unexpected but handled |
| ERROR | Serious problem, functionality affected |
| CRITICAL | Program may not continue |

### 5.4 Using pdb (Python Debugger)

**Setting a Breakpoint:**
```python
def task_detail(request, pk):
    task = Task.objects.get(pk=pk)
    
    # Add breakpoint here
    import pdb; pdb.set_trace()
    # Or in Python 3.7+:
    breakpoint()
    
    return render(request, 'task_detail.html', {'task': task})
```

**pdb Commands:**
| Command | Action |
|---------|--------|
| `n` (next) | Execute current line, move to next |
| `s` (step) | Step into function call |
| `c` (continue) | Continue until next breakpoint |
| `p variable` | Print variable value |
| `pp variable` | Pretty-print variable |
| `l` (list) | Show current code location |
| `w` (where) | Show call stack |
| `q` (quit) | Exit debugger |

**Example Session:**
```
> /path/to/views.py(45)task_detail()
-> return render(request, 'task_detail.html', {'task': task})
(Pdb) p task
<Task: Write Unit Tests>
(Pdb) p task.priority
'high'
(Pdb) p task.__dict__
{'id': 1, 'title': 'Write Unit Tests', 'priority': 'high', ...}
(Pdb) c  # Continue execution
```

### 5.5 VS Code Debugger

**launch.json Configuration:**
```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Django",
            "type": "python",
            "request": "launch",
            "program": "${workspaceFolder}/manage.py",
            "args": ["runserver", "--noreload"],
            "django": true,
            "justMyCode": false
        },
        {
            "name": "Django Tests",
            "type": "python",
            "request": "launch",
            "program": "${workspaceFolder}/manage.py",
            "args": ["test", "week_ten", "-v", "2"],
            "django": true
        }
    ]
}
```

**Using VS Code Debugger:**
1. Click in the gutter to set breakpoints (red dot)
2. Press F5 to start debugging
3. Use Debug toolbar: Continue, Step Over, Step Into, Step Out
4. Inspect variables in the Variables panel
5. Evaluate expressions in the Debug Console

### 5.6 Django Debug Toolbar

**Installation:**
```bash
pip install django-debug-toolbar
```

**Configuration:**
```python
# settings.py
INSTALLED_APPS = [
    # ...
    'debug_toolbar',
]

MIDDLEWARE = [
    'debug_toolbar.middleware.DebugToolbarMiddleware',
    # ... other middleware
]

INTERNAL_IPS = ['127.0.0.1']

# urls.py
if settings.DEBUG:
    import debug_toolbar
    urlpatterns = [
        path('__debug__/', include(debug_toolbar.urls)),
    ] + urlpatterns
```

**Toolbar Panels:**
- **SQL**: All database queries (catch N+1 problems!)
- **Time**: Request timing breakdown
- **Templates**: Templates used and context
- **Cache**: Cache operations
- **Signals**: Django signals fired

### 5.7 Systematic Debugging Workflow

```
┌─────────────────────────────────────────────────────────────┐
│                   DEBUGGING WORKFLOW                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  1. REPRODUCE                                               │
│     • Find exact steps to trigger the bug                   │
│     • Document: URL, input data, user state                │
│                                                             │
│  2. ISOLATE                                                 │
│     • Narrow down: View? Form? Model? Template?            │
│     • Check logs and error messages                        │
│     • Use print() or logging to trace execution            │
│                                                             │
│  3. INSPECT                                                 │
│     • Set breakpoints with pdb or VS Code                  │
│     • Examine variable values at failure point             │
│     • Check database state                                  │
│                                                             │
│  4. FIX                                                     │
│     • Apply the minimal fix                                │
│     • Avoid fixing symptoms - fix root cause               │
│                                                             │
│  5. RETEST                                                  │
│     • Verify the fix works                                 │
│     • Run full test suite for regressions                  │
│     • Add new test to prevent recurrence                   │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Demo Application Structure {#demo-structure}

### File Overview

```
week_ten/
├── __init__.py
├── apps.py                 # App configuration
├── admin.py               # Admin site registration
├── models.py              # Task, TaskComment models
├── views.py               # Views and API endpoints
├── urls.py                # URL routing
├── forms.py               # TaskForm, TaskFilterForm, etc.
├── serializers.py         # DRF serializers
├── debugging_exercises.py # Intentional bugs for practice
│
├── fixtures/
│   └── tasks.json         # Sample test data
│
├── migrations/
│   ├── __init__.py
│   └── 0001_initial.py
│
├── templates/
│   └── week_ten/
│       ├── base.html
│       ├── home.html
│       ├── task_list.html
│       ├── task_detail.html
│       ├── task_form.html
│       ├── task_confirm_delete.html
│       └── debugging_demo.html
│
└── tests/
    ├── __init__.py
    ├── test_models.py     # Model tests
    ├── test_forms.py      # Form validation tests
    ├── test_views.py      # View tests
    └── test_api.py        # API endpoint tests
```

### Key Components

**Models (models.py):**
- `Task` - Main model with title, description, priority, status, due_date
- `TaskComment` - Comments on tasks

**Views (views.py):**
- `HomeView` - Landing page with statistics
- `TaskListView` - List with filtering/pagination
- `TaskCreateView` - Create new task
- `TaskUpdateView` - Edit existing task
- `TaskDeleteView` - Soft delete (archive)
- `TaskViewSet` - DRF API endpoints

**Forms (forms.py):**
- `TaskForm` - Main form with validation
- `TaskFilterForm` - Filter/search form
- `TaskCommentForm` - Comment form
- `QuickTaskForm` - AJAX quick-add form

---

## Running the Demo {#running}

### Step 1: Set Up Environment

```bash
# Navigate to project directory
cd /path/to/django_training

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Run Migrations

```bash
# Create migrations for week_ten
python manage.py makemigrations week_ten

# Apply migrations
python manage.py migrate
```

### Step 3: Load Sample Data (Optional)

```bash
# Load fixture data
python manage.py loaddata week_ten/fixtures/tasks.json
```

### Step 4: Run Development Server

```bash
python manage.py runserver
```

### Step 5: Access the Application

| URL | Description |
|-----|-------------|
| http://127.0.0.1:8000/week10/ | Week 10 Home |
| http://127.0.0.1:8000/week10/tasks/ | Task List |
| http://127.0.0.1:8000/week10/tasks/create/ | Create Task |
| http://127.0.0.1:8000/week10/tasks/1/ | Task Detail |
| http://127.0.0.1:8000/week10/debug/ | Debugging Lab |
| http://127.0.0.1:8000/week10/api/tasks/ | Task API |

### Step 6: Run Tests

```bash
# Run all week_ten tests
python manage.py test week_ten

# Run with verbose output
python manage.py test week_ten -v 2

# Run specific test module
python manage.py test week_ten.tests.test_views

# Run and stop on first failure
python manage.py test week_ten --failfast
```

---

## Hands-On Exercises {#exercises}

### Exercise 1: Setting Up Your Test Environment ⭐

**Objective:** Verify test discovery works correctly

**Tasks:**
1. Verify the `tests/` folder structure in `week_ten`
2. Run `python manage.py test week_ten --verbosity 2`
3. Observe how tests are discovered and run

**Expected Output:**
```
Creating test database...
test_task_creation (week_ten.tests.test_models.TaskModelTests) ... ok
test_task_str_method (week_ten.tests.test_models.TaskModelTests) ... ok
...
Ran X tests in Y.YYYs
OK
```

---

### Exercise 2: User Flow Testing Suite ⭐⭐

**Objective:** Write tests for the complete task creation flow

**Tasks:**
Write tests in `test_views.py` for:

1. **GET → Render form page**
   - Status code 200
   - Correct template used
   - Form in context

2. **POST valid → Save → Redirect → Success message**
   - Task created in database
   - Redirect to task list
   - Success message shown

3. **POST invalid → Remain on page → Error shown**
   - Task NOT created
   - Status code 200 (same page)
   - Form errors displayed

**Starter Code:**
```python
class TaskCreationFlowTests(TestCase):
    def test_get_renders_empty_form(self):
        """Test GET request shows empty form."""
        # Your code here
        pass
    
    def test_post_valid_creates_and_redirects(self):
        """Test valid POST creates task and redirects."""
        # Your code here
        pass
    
    def test_post_invalid_shows_errors(self):
        """Test invalid POST stays on page with errors."""
        # Your code here
        pass
```

---

### Exercise 3: API Behavior Validation ⭐⭐

**Objective:** Test API endpoints from Week 10

**Tasks:**
Test these scenarios:

1. **Missing title returns 400**
```python
def test_create_task_missing_title_returns_400(self):
    response = self.client.post(
        reverse('week_ten:api-task-list'),
        {'priority': 'high'},  # No title
        format='json'
    )
    self.assertEqual(response.status_code, 400)
    self.assertIn('title', response.data)
```

2. **Valid data returns expected JSON keys**
```python
def test_create_task_returns_correct_json(self):
    response = self.client.post(...)
    # Verify response has: id, title, priority, status, created_at
```

3. **Stats endpoint returns correct structure**
```python
def test_stats_endpoint_structure(self):
    response = self.client.get(reverse('week_ten:api_stats'))
    # Verify: total, completed, pending, overdue
```

---

### Exercise 4: Reusable Data Setup ⭐⭐

**Objective:** Create and use fixtures

**Tasks:**
1. Create a new fixture file `week_ten/fixtures/test_tasks.json` with:
   - 3 tasks with different priorities
   - 2 comments on one task

2. Load the fixture in a test:
```python
class FixtureTests(TestCase):
    fixtures = ['test_tasks.json']
    
    def test_fixture_loads_correctly(self):
        self.assertEqual(Task.objects.count(), 3)
        # More assertions...
```

3. Verify fixture data is accessible

---

### Exercise 5: Debugging Lab ⭐⭐⭐

**Objective:** Find and fix intentional bugs

**Location:** `week_ten/debugging_exercises.py`

**Bugs to Fix:**

1. **Template Variable KeyError**
   - Function: `buggy_task_detail_view`
   - Symptom: KeyError in template
   - Find and document the fix

2. **URL Pattern 404**
   - Look at the URL ordering example
   - Why does `/tasks/create/` return 404?
   - Document correct order

3. **Wrong Query Results**
   - Function: `buggy_get_completed_count`
   - Why does it return 0 even with completed tasks?
   - Fix and verify

4. **Missing Environment Variable**
   - Function: `buggy_api_call`
   - Why does it crash?
   - Implement safe access

**Deliverable:** Document each bug with:
- What the symptom was
- What the root cause was
- How you fixed it

---

### Mini-Project: Complete Test Suite ⭐⭐⭐⭐

**Objective:** Build comprehensive tests for a feature

**Create tests for the "Archive Task" feature:**

1. **Model Test:** `Task.is_archived` works correctly
2. **View Test:** DELETE soft-deletes (archives) task
3. **API Test:** Archived tasks excluded from list
4. **Form Test:** Archived tasks excluded from duplicate check

**Requirements:**
- At least 8 test methods
- Use `setUpTestData` or fixtures
- Test both success and failure cases
- Include edge cases

**Evaluation Criteria:**
- Test coverage completeness
- Proper use of assertions
- Clear test names and docstrings
- Edge cases covered

---

## Quick Reference {#quick-reference}

### Common Test Assertions

```python
# Equality
self.assertEqual(a, b)
self.assertNotEqual(a, b)

# Boolean
self.assertTrue(x)
self.assertFalse(x)

# None
self.assertIsNone(x)
self.assertIsNotNone(x)

# Membership
self.assertIn(item, container)
self.assertNotIn(item, container)

# HTTP Response
self.assertContains(response, 'text')
self.assertNotContains(response, 'text')
self.assertTemplateUsed(response, 'template.html')
self.assertRedirects(response, '/expected/url/')
self.assertFormError(response.context['form'], 'field', 'Error message')

# Exceptions
with self.assertRaises(ValueError):
    risky_function()
```

### Test Commands Cheat Sheet

```bash
# Run all tests
python manage.py test

# Run app tests
python manage.py test week_ten

# Run specific test file
python manage.py test week_ten.tests.test_views

# Run specific test class
python manage.py test week_ten.tests.test_views.TaskViewTests

# Run specific test method
python manage.py test week_ten.tests.test_views.TaskViewTests.test_home_view

# Verbosity levels
python manage.py test -v 0  # Minimal output
python manage.py test -v 1  # Normal (default)
python manage.py test -v 2  # Verbose

# Stop on first failure
python manage.py test --failfast

# Keep test database
python manage.py test --keepdb

# Run in parallel (faster for large test suites)
python manage.py test --parallel
```

### Debugging Commands

```python
# Quick debug print
print(f"DEBUG: {variable=}")

# Python debugger
import pdb; pdb.set_trace()
# Or Python 3.7+:
breakpoint()

# Logging
import logging
logger = logging.getLogger(__name__)
logger.debug('Debug message')
logger.info('Info message')
logger.warning('Warning message')
logger.error('Error message')
```

### API Testing Patterns

```python
from rest_framework.test import APITestCase
from rest_framework import status

class APITests(APITestCase):
    def test_list(self):
        response = self.client.get('/api/endpoint/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_create(self):
        response = self.client.post('/api/endpoint/', {'key': 'value'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
    
    def test_retrieve(self):
        response = self.client.get('/api/endpoint/1/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_update(self):
        response = self.client.put('/api/endpoint/1/', {'key': 'new'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_delete(self):
        response = self.client.delete('/api/endpoint/1/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
```

---

## Additional Resources

### Documentation
- [Django Testing Documentation](https://docs.djangoproject.com/en/stable/topics/testing/)
- [DRF Testing Documentation](https://www.django-rest-framework.org/api-guide/testing/)
- [Python unittest Documentation](https://docs.python.org/3/library/unittest.html)

### Tools
- [Django Debug Toolbar](https://django-debug-toolbar.readthedocs.io/)
- [Coverage.py](https://coverage.readthedocs.io/) - Measure test coverage
- [pytest-django](https://pytest-django.readthedocs.io/) - Alternative testing framework

### Best Practices
- [Two Scoops of Django](https://www.feldroy.com/books/two-scoops-of-django-3-x) - Testing chapter
- [Test-Driven Development with Python](https://www.obeythetestinggoat.com/) - Free online book

---

**Happy Testing! 🧪✅**
