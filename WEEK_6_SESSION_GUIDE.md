# Week 6: REST APIs with Django REST Framework - Complete Session Guide

## Table of Contents
1. [Overview & Learning Objectives](#overview)
2. [Introduction to APIs & REST Concepts](#section-1)
3. [Getting Started with Django REST Framework](#section-2)
4. [Serializers: Converting Python Objects to JSON](#section-3)
5. [ViewSets & Routers: Simplifying API Logic](#section-4)
6. [API Authentication & Permissions](#section-5)
7. [API Documentation with drf-spectacular](#section-6)
8. [Demo Application Structure](#demo-structure)
9. [Running the Demo](#running)
10. [Hands-On Exercises](#exercises)

---

## Overview & Learning Objectives {#overview}

Welcome to Week 6! This week focuses on **REST APIs with Django REST Framework (DRF)** — a powerful toolkit for building Web APIs in Django. You'll learn how to expose your Django models as clean, consistent API endpoints that can be consumed by frontend apps, mobile clients, or third-party systems.

### What You'll Build
By the end of this week, you'll have:
- A fully functional REST API for Students and Courses
- CRUD operations via HTTP methods
- Token-based authentication
- Interactive Swagger/OpenAPI documentation
- Search, filter, and pagination capabilities

### Learning Outcomes
By the end of this week, you'll be able to:
- ✅ Explain what APIs are and why REST is widely used
- ✅ Set up and configure Django REST Framework in a Django project
- ✅ Build API endpoints using Serializers, ViewSets, and Routers
- ✅ Perform full CRUD operations via HTTP methods
- ✅ Apply authentication and permission controls to secure APIs
- ✅ Use DRF's Browsable API for interactive debugging
- ✅ Document APIs using drf-spectacular with Swagger/Redoc UI

---

## Section 1: Introduction to APIs & REST Concepts {#section-1}

### 1.1 What is an API?

**API (Application Programming Interface)** is a set of rules and protocols that allows different software applications to communicate with each other.

Think of an API as a **waiter in a restaurant**:
- You (the client) don't go to the kitchen directly
- You tell the waiter (API) what you want
- The waiter communicates with the kitchen (server)
- The waiter brings back your order (response)

```
┌─────────────┐         ┌─────────────┐         ┌─────────────┐
│   Client    │ ──────> │     API     │ ──────> │   Server    │
│  (Browser,  │         │  (Waiter)   │         │  (Kitchen)  │
│   Mobile)   │ <────── │             │ <────── │  Database   │
└─────────────┘         └─────────────┘         └─────────────┘
     Request                                        Response
```

### 1.2 Why APIs Matter

**APIs enable:**
- 📱 Mobile apps to communicate with backend servers
- 🔗 Third-party integrations (payment gateways, social login)
- 🤝 Microservices architecture (services talking to each other)
- 🌐 Single-Page Applications (SPAs) like React, Vue, Angular
- 🔄 Automation and scripting

**Real-World Examples:**
- Twitter API → Build Twitter clients
- Google Maps API → Embed maps in your app
- Stripe API → Process payments
- GitHub API → Access repository data

### 1.3 What is REST?

**REST (REpresentational State Transfer)** is an architectural style for designing networked applications. It's the most common pattern for web APIs.

**REST Principles:**

1. **Client-Server Architecture**
   - Client and server are separate
   - Client handles UI, server handles data

2. **Statelessness**
   - Each request contains all needed information
   - Server doesn't store client state between requests

3. **Resource-Based**
   - Everything is a "resource" (users, products, orders)
   - Resources are identified by URLs

4. **Uniform Interface**
   - Standard HTTP methods (GET, POST, PUT, DELETE)
   - Consistent URL patterns

5. **Representation**
   - Resources can have multiple representations (JSON, XML)
   - JSON is the de facto standard today

### 1.4 HTTP Methods & CRUD Operations

REST APIs use HTTP methods to perform CRUD operations:

| HTTP Method | CRUD Operation | Description | Example |
|-------------|---------------|-------------|---------|
| `GET` | **R**ead | Retrieve resource(s) | Get list of students |
| `POST` | **C**reate | Create new resource | Add a new student |
| `PUT` | **U**pdate | Replace entire resource | Update all student fields |
| `PATCH` | **U**pdate | Partial update | Update only email |
| `DELETE` | **D**elete | Remove resource | Delete a student |

**URL Design Patterns:**

```
# Collection (plural noun)
GET    /api/students/          # List all students
POST   /api/students/          # Create a student

# Single Resource
GET    /api/students/1/        # Get student with ID 1
PUT    /api/students/1/        # Replace student 1
PATCH  /api/students/1/        # Update parts of student 1
DELETE /api/students/1/        # Delete student 1

# Related Resources
GET    /api/students/1/courses/    # Get courses for student 1
POST   /api/courses/1/enroll/      # Custom action: enroll in course 1
```

### 1.5 HTTP Status Codes

Status codes tell the client what happened:

| Code | Category | Meaning | Example |
|------|----------|---------|---------|
| **2xx** | Success | Request succeeded | |
| 200 | OK | Request successful | GET request worked |
| 201 | Created | Resource created | POST created new item |
| 204 | No Content | Success, no body | DELETE successful |
| **4xx** | Client Error | Problem with request | |
| 400 | Bad Request | Invalid data | Missing required field |
| 401 | Unauthorized | Not authenticated | No token provided |
| 403 | Forbidden | Not authorized | Token valid but no permission |
| 404 | Not Found | Resource doesn't exist | Invalid ID |
| **5xx** | Server Error | Server problem | |
| 500 | Internal Server Error | Server crashed | Bug in code |

### 1.6 JSON Response Format

JSON (JavaScript Object Notation) is the standard format for API responses:

```json
// Single object
{
    "id": 1,
    "first_name": "John",
    "last_name": "Doe",
    "email": "john@example.com",
    "age": 22
}

// List of objects
{
    "count": 100,
    "next": "/api/students/?page=2",
    "previous": null,
    "results": [
        {"id": 1, "first_name": "John", ...},
        {"id": 2, "first_name": "Jane", ...}
    ]
}

// Error response
{
    "error": "Student not found",
    "detail": "No student with ID 999 exists"
}
```

### 1.7 REST API vs Django Templates

| Aspect | Template Views | REST API |
|--------|---------------|----------|
| **Response** | HTML pages | JSON data |
| **Client** | Browser | Any (mobile, SPA, CLI) |
| **State** | Sessions, cookies | Tokens |
| **Rendering** | Server-side | Client-side |
| **Use Case** | Full-stack Django | Decoupled frontend |

**When to use REST APIs:**
- Building mobile apps
- Using frontend frameworks (React, Vue, Angular)
- Providing data to third parties
- Microservices architecture
- When clients need raw data, not HTML

### 1.8 Hands-On: Exploring HTTP Requests

**Using Browser Developer Tools:**

1. Open DevTools (F12 or Cmd+Option+I)
2. Go to Network tab
3. Visit any website
4. Observe:
   - Request Method (GET, POST)
   - Status Code (200, 404)
   - Response Headers
   - Response Body

**Using curl (Command Line):**

```bash
# Simple GET request
curl https://api.github.com/users/octocat

# GET with headers
curl -H "Accept: application/json" https://api.github.com/users/octocat

# POST request
curl -X POST -H "Content-Type: application/json" \
  -d '{"name": "test"}' https://api.example.com/items/
```

**Using Postman:**

1. Download Postman (free)
2. Create a new request
3. Set method (GET/POST)
4. Enter URL
5. Add headers/body as needed
6. Click Send

---

## Section 2: Getting Started with Django REST Framework {#section-2}

### 2.1 What is Django REST Framework?

**Django REST Framework (DRF)** is a powerful, flexible toolkit for building Web APIs in Django. It provides:

- 📦 Serialization (model ↔ JSON)
- 🔐 Authentication & permissions
- 🌐 Browsable API (test in browser)
- 📖 Schema generation (OpenAPI)
- 🔍 Filtering, searching, pagination

**Why DRF?**
- Built on Django (familiar patterns)
- Excellent documentation
- Large community
- Battle-tested in production
- Extensive customization options

### 2.2 Installation and Setup

**Step 1: Install packages**

```bash
pip install djangorestframework
pip install django-filter
pip install drf-spectacular
```

**Step 2: Update requirements.txt**

```
Django==5.2.8
djangorestframework>=3.14.0
django-filter>=23.5
drf-spectacular>=0.27.0
```

**Step 3: Add to INSTALLED_APPS**

```python
# settings.py
INSTALLED_APPS = [
    # ... Django apps
    'rest_framework',
    'rest_framework.authtoken',  # For token authentication
    'django_filters',            # For filtering
    'drf_spectacular',           # For API documentation
    'week_six',                  # Our API app
]
```

**Step 4: Configure REST_FRAMEWORK settings**

```python
# settings.py
REST_FRAMEWORK = {
    # Authentication
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.SessionAuthentication',
        'rest_framework.authentication.TokenAuthentication',
    ],
    
    # Permissions
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
    
    # Renderers (output formats)
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
        'rest_framework.renderers.BrowsableAPIRenderer',
    ],
    
    # Filtering
    'DEFAULT_FILTER_BACKENDS': [
        'django_filters.rest_framework.DjangoFilterBackend',
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter',
    ],
    
    # Pagination
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10,
    
    # Schema (for documentation)
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
}
```

### 2.3 The Browsable API

DRF's killer feature is the **Browsable API** — an interactive HTML interface for your API:

**Features:**
- View responses in browser
- Test POST/PUT/DELETE directly
- See authentication status
- View available methods
- Auto-generated forms for input

**How to Use:**
1. Visit your API endpoint in browser
2. See formatted JSON response
3. Use forms to create/update data
4. Toggle between HTML and JSON views

```
http://127.0.0.1:8000/api/students/
```

### 2.4 Your First API View

**Function-Based View (Simple):**

```python
# views.py
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def hello_api(request):
    return Response({
        'message': 'Welcome to the API!',
        'version': '1.0'
    })
```

**Class-Based APIView (More Control):**

```python
# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

class HelloAPIView(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        return Response({
            'message': 'Welcome to the API!',
            'authenticated': request.user.is_authenticated
        })
```

**URL Configuration:**

```python
# urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('hello/', views.hello_api, name='hello-api'),
    path('welcome/', views.HelloAPIView.as_view(), name='welcome-api'),
]
```

### 2.5 Response Object

DRF's `Response` object handles content negotiation:

```python
from rest_framework.response import Response
from rest_framework import status

# Basic response
return Response({'message': 'Success'})

# With status code
return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)

# With headers
return Response(
    {'id': 1, 'name': 'Test'},
    status=status.HTTP_201_CREATED,
    headers={'Location': '/api/items/1/'}
)
```

**Status Module:**

```python
from rest_framework import status

status.HTTP_200_OK          # 200
status.HTTP_201_CREATED     # 201
status.HTTP_204_NO_CONTENT  # 204
status.HTTP_400_BAD_REQUEST # 400
status.HTTP_401_UNAUTHORIZED # 401
status.HTTP_403_FORBIDDEN    # 403
status.HTTP_404_NOT_FOUND    # 404
```

---

## Section 3: Serializers - Converting Python Objects to JSON {#section-3}

### 3.1 What are Serializers?

**Serializers** handle the conversion between complex Python objects (like Django models) and primitive data types (JSON).

Think of serializers as **"Django Forms for APIs"**:
- Forms: HTML ↔ Python
- Serializers: JSON ↔ Python

**Two-Way Process:**

```
Serialization (Output):
Django Model → Serializer → JSON → Client

Deserialization (Input):
Client → JSON → Serializer → Validated Data → Django Model
```

### 3.2 Basic Serializer

Define fields manually (full control but more code):

```python
from rest_framework import serializers

class StudentBasicSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    first_name = serializers.CharField(max_length=50)
    last_name = serializers.CharField(max_length=50)
    email = serializers.EmailField()
    age = serializers.IntegerField(required=False, allow_null=True)
    
    def create(self, validated_data):
        """Called when serializer.save() is used for new objects."""
        return Student.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        """Called when serializer.save() is used for existing objects."""
        instance.first_name = validated_data.get('first_name', instance.first_name)
        instance.last_name = validated_data.get('last_name', instance.last_name)
        instance.email = validated_data.get('email', instance.email)
        instance.age = validated_data.get('age', instance.age)
        instance.save()
        return instance
```

### 3.3 ModelSerializer (Recommended)

Automatically generate fields from a Django model:

```python
from rest_framework import serializers
from week_three.models import Student

class StudentSerializer(serializers.ModelSerializer):
    # Custom computed field
    full_name = serializers.SerializerMethodField()
    
    class Meta:
        model = Student
        fields = ['id', 'first_name', 'last_name', 'full_name', 'email', 'age']
        read_only_fields = ['id']
    
    def get_full_name(self, obj):
        """Method for SerializerMethodField (get_<field_name>)."""
        return f"{obj.first_name} {obj.last_name}"
```

**Meta Options:**

| Option | Description | Example |
|--------|-------------|---------|
| `model` | Django model to serialize | `model = Student` |
| `fields` | Fields to include | `['id', 'name']` or `'__all__'` |
| `exclude` | Fields to exclude | `['password']` |
| `read_only_fields` | Fields that can't be set | `['id', 'created_at']` |
| `extra_kwargs` | Additional field options | See below |

```python
class Meta:
    model = Student
    fields = '__all__'  # Include all fields
    extra_kwargs = {
        'email': {'required': True},
        'age': {'min_value': 10, 'max_value': 100}
    }
```

### 3.4 Field Types

Common serializer field types:

```python
# Text fields
CharField(max_length=100)
TextField()
EmailField()
URLField()
SlugField()

# Numeric fields
IntegerField()
FloatField()
DecimalField(max_digits=10, decimal_places=2)

# Boolean
BooleanField()
NullBooleanField()

# Date/Time
DateField()
TimeField()
DateTimeField()

# Choice
ChoiceField(choices=['A', 'B', 'C'])

# File
FileField()
ImageField()

# Relationships
PrimaryKeyRelatedField()
StringRelatedField()
SlugRelatedField()

# Special
SerializerMethodField()  # Computed field
HiddenField()            # Not in input/output
ReadOnlyField()
```

**Field Arguments:**

```python
serializers.CharField(
    max_length=100,       # Maximum length
    min_length=1,         # Minimum length
    required=True,        # Must be provided
    allow_null=False,     # Can be None
    allow_blank=False,    # Can be empty string
    default='default',    # Default value
    read_only=False,      # Output only
    write_only=False,     # Input only
    help_text='Help',     # Documentation
    error_messages={...}  # Custom errors
)
```

### 3.5 Validation

**Field-Level Validation:**

```python
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'email', 'age']
    
    def validate_age(self, value):
        """
        Validate single field.
        Method name must be 'validate_<field_name>'.
        """
        if value is not None and value < 10:
            raise serializers.ValidationError("Age must be at least 10.")
        if value is not None and value > 100:
            raise serializers.ValidationError("Age must be less than 100.")
        return value
    
    def validate_email(self, value):
        """Ensure email is unique."""
        if Student.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already registered.")
        return value
```

**Object-Level Validation:**

```python
def validate(self, data):
    """
    Validate multiple fields together.
    Called after all field validations pass.
    """
    first_name = data.get('first_name', '')
    last_name = data.get('last_name', '')
    
    if first_name.lower() == last_name.lower():
        raise serializers.ValidationError({
            'last_name': "First and last name cannot be the same."
        })
    
    return data
```

**Using Validators:**

```python
from rest_framework.validators import UniqueValidator

class StudentSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(
        validators=[
            UniqueValidator(
                queryset=Student.objects.all(),
                message="This email is already registered."
            )
        ]
    )
```

### 3.6 Nested Serializers

Show related objects in output:

```python
class EnrollmentSerializer(serializers.ModelSerializer):
    # Show string representation of related objects
    student_name = serializers.StringRelatedField(source='student')
    course_title = serializers.StringRelatedField(source='course')
    
    class Meta:
        model = Enrollment
        fields = ['id', 'student_name', 'course_title', 'enrolled_on', 'grade']


class StudentDetailSerializer(serializers.ModelSerializer):
    # Nested serializer for related data
    enrolled_courses = serializers.SerializerMethodField()
    
    class Meta:
        model = Student
        fields = ['id', 'first_name', 'last_name', 'email', 'enrolled_courses']
    
    def get_enrolled_courses(self, obj):
        enrollments = Enrollment.objects.filter(student=obj)
        return [
            {
                'course': e.course.title,
                'enrolled_on': e.enrolled_on,
                'grade': e.grade
            }
            for e in enrollments
        ]
```

### 3.7 Customizing Output with to_representation

```python
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['id', 'first_name', 'last_name', 'email', 'age']
    
    def to_representation(self, instance):
        """
        Customize the output format.
        Called during serialization (object → JSON).
        """
        data = super().to_representation(instance)
        
        # Add computed field
        data['display_name'] = f"{instance.first_name} {instance.last_name}".upper()
        
        # Conditional field
        if instance.age and instance.age < 18:
            data['is_minor'] = True
        
        # Remove null values
        return {k: v for k, v in data.items() if v is not None}
```

### 3.8 Testing Serializers in Django Shell

```bash
python manage.py shell
```

```python
from week_three.models import Student
from week_six.serializers import StudentSerializer

# Get a student
student = Student.objects.first()

# Serialize (object → JSON)
serializer = StudentSerializer(student)
print(serializer.data)

# Serialize multiple
students = Student.objects.all()
serializer = StudentSerializer(students, many=True)
print(serializer.data)

# Deserialize (JSON → object)
data = {'first_name': 'New', 'last_name': 'Student', 'email': 'new@example.com'}
serializer = StudentSerializer(data=data)
if serializer.is_valid():
    student = serializer.save()
    print(f"Created: {student}")
else:
    print(f"Errors: {serializer.errors}")
```

---

## Section 4: ViewSets & Routers - Simplifying API Logic {#section-4}

### 4.1 Understanding ViewSets

**ViewSets** combine the logic for multiple related views into a single class:

```
Traditional Views:                ViewSet:
├── StudentListView      ────>    StudentViewSet
├── StudentDetailView    ────>    (handles all)
├── StudentCreateView    ────>
├── StudentUpdateView    ────>
└── StudentDeleteView    ────>
```

**ViewSet Actions:**

| Action | HTTP Method | URL Pattern | Description |
|--------|-------------|-------------|-------------|
| `list` | GET | /students/ | List all |
| `create` | POST | /students/ | Create new |
| `retrieve` | GET | /students/{id}/ | Get one |
| `update` | PUT | /students/{id}/ | Full update |
| `partial_update` | PATCH | /students/{id}/ | Partial update |
| `destroy` | DELETE | /students/{id}/ | Delete |

### 4.2 ModelViewSet

Full CRUD with minimal code:

```python
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from week_three.models import Student
from .serializers import StudentSerializer

class StudentViewSet(viewsets.ModelViewSet):
    """
    API endpoint for students.
    
    Provides: list, create, retrieve, update, partial_update, destroy
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated]
```

That's it! 6 API endpoints with ~10 lines of code.

### 4.3 Adding Filtering, Search, and Ordering

```python
from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    
    # Enable filter backends
    filter_backends = [
        DjangoFilterBackend,      # Exact match filtering
        filters.SearchFilter,     # Text search
        filters.OrderingFilter    # Sorting
    ]
    
    # Filterable fields (exact match)
    filterset_fields = ['age', 'enrollment_date']
    
    # Searchable fields (partial match)
    search_fields = ['first_name', 'last_name', 'email']
    
    # Sortable fields
    ordering_fields = ['first_name', 'last_name', 'age']
    ordering = ['last_name']  # Default ordering
```

**Usage:**

```
# Filter by age
GET /api/students/?age=22

# Search by name
GET /api/students/?search=john

# Sort by name descending
GET /api/students/?ordering=-first_name

# Combine
GET /api/students/?search=john&ordering=age
```

### 4.4 Different Serializers for Different Actions

```python
class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    
    def get_serializer_class(self):
        """Return different serializer based on action."""
        if self.action == 'retrieve':
            return StudentDetailSerializer  # Full details
        elif self.action in ['create', 'update', 'partial_update']:
            return StudentCreateSerializer  # Write fields only
        return StudentSerializer  # Default for list
```

### 4.5 Custom Actions

Add custom endpoints to ViewSets:

```python
from rest_framework.decorators import action
from rest_framework.response import Response

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    
    @action(detail=False, methods=['get'])
    def by_age(self, request):
        """
        Custom action: Filter students by age range.
        URL: GET /api/students/by_age/?min=18&max=25
        
        detail=False → Collection action (no pk required)
        """
        min_age = request.query_params.get('min', 0)
        max_age = request.query_params.get('max', 100)
        
        students = self.queryset.filter(age__gte=min_age, age__lte=max_age)
        serializer = self.get_serializer(students, many=True)
        
        return Response({
            'count': students.count(),
            'students': serializer.data
        })
    
    @action(detail=True, methods=['get'])
    def enrollment_stats(self, request, pk=None):
        """
        Custom action: Get enrollment stats for a student.
        URL: GET /api/students/{id}/enrollment_stats/
        
        detail=True → Instance action (pk required)
        """
        student = self.get_object()
        enrollments = Enrollment.objects.filter(student=student)
        
        return Response({
            'student': str(student),
            'total_courses': enrollments.count(),
            'enrollments': EnrollmentSerializer(enrollments, many=True).data
        })
    
    @action(detail=True, methods=['post'])
    def enroll_in_course(self, request, pk=None):
        """
        Custom action: Enroll student in a course.
        URL: POST /api/students/{id}/enroll_in_course/
        Body: {"course_id": 1}
        """
        student = self.get_object()
        course_id = request.data.get('course_id')
        
        # ... enrollment logic ...
        
        return Response({'status': 'enrolled'}, status=201)
```

### 4.6 Routers

Routers automatically generate URL patterns for ViewSets:

```python
# urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'students', views.StudentViewSet, basename='student')
router.register(r'courses', views.CourseViewSet, basename='course')

urlpatterns = [
    path('', include(router.urls)),
]
```

**Generated URLs:**

```
/api/students/                  → list, create
/api/students/{id}/             → retrieve, update, destroy
/api/students/by_age/           → custom action
/api/students/{id}/enrollment_stats/ → custom action

/api/courses/                   → list, create
/api/courses/{id}/              → retrieve, update, destroy
```

**Router Types:**

| Router | Features |
|--------|----------|
| `SimpleRouter` | Basic URL patterns |
| `DefaultRouter` | + API root view + format suffixes |

```python
# DefaultRouter adds:
# GET /api/  → API root (list of all endpoints)
# Supports format suffixes: /api/students.json
```

### 4.7 ViewSet vs APIView

**When to use ViewSet:**
- Standard CRUD operations
- URL patterns follow REST conventions
- Want automatic URL generation
- Multiple related views

**When to use APIView:**
- Non-CRUD operations
- Custom URL patterns
- Single-purpose endpoints
- Complex custom logic

---

## Section 5: API Authentication & Permissions {#section-5}

### 5.1 Why API Authentication?

APIs need to know **who is making the request**:
- Restrict access to authorized users
- Track usage per user
- Apply rate limiting
- Personalize responses

### 5.2 DRF Authentication Methods

| Method | How it Works | Use Case |
|--------|--------------|----------|
| **Session** | Django sessions + cookies | Same-origin web apps |
| **Token** | Token in header | Mobile, SPAs, third-party |
| **Basic** | Username:password in header | Testing, simple cases |
| **JWT** | JSON Web Tokens | Stateless, scalable |

### 5.3 Token Authentication Setup

**Step 1: Add to INSTALLED_APPS**

```python
INSTALLED_APPS = [
    ...
    'rest_framework.authtoken',
]
```

**Step 2: Run migrations**

```bash
python manage.py migrate
```

**Step 3: Configure in settings**

```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ],
}
```

**Step 4: Add token URL**

```python
# urls.py
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path('api/token/', obtain_auth_token, name='api-token'),
]
```

### 5.4 Getting and Using Tokens

**Get Token:**

```bash
# POST request with credentials
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'

# Response:
# {"token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"}
```

**Use Token in Requests:**

```bash
# Include token in Authorization header
curl http://127.0.0.1:8000/api/students/ \
  -H "Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"
```

**In Postman:**
1. Go to Authorization tab
2. Select "API Key" or "Bearer Token"
3. Enter: `Token YOUR_TOKEN_HERE`
4. Add to Header

### 5.5 Built-in Permission Classes

```python
from rest_framework.permissions import (
    AllowAny,              # Anyone can access
    IsAuthenticated,       # Must be logged in
    IsAdminUser,           # Must be staff/admin
    IsAuthenticatedOrReadOnly,  # Auth for write, anyone for read
)

class MyView(APIView):
    permission_classes = [IsAuthenticated]
```

**Permission Matrix:**

| Permission | Anonymous | Authenticated | Admin |
|------------|-----------|---------------|-------|
| `AllowAny` | ✅ | ✅ | ✅ |
| `IsAuthenticated` | ❌ | ✅ | ✅ |
| `IsAdminUser` | ❌ | ❌ | ✅ |
| `IsAuthenticatedOrReadOnly` | 📖 | ✅ | ✅ |

### 5.6 Custom Permission Classes

```python
from rest_framework import permissions

class IsStaffOrReadOnly(permissions.BasePermission):
    """
    Read: Anyone
    Write: Staff only
    """
    
    def has_permission(self, request, view):
        # Safe methods (GET, HEAD, OPTIONS) allowed for all
        if request.method in permissions.SAFE_METHODS:
            return True
        # Write methods require staff
        return request.user and request.user.is_staff


class IsOwnerOrAdmin(permissions.BasePermission):
    """
    Object-level permission: Only owner or admin can modify.
    """
    
    def has_object_permission(self, request, view, obj):
        # Read allowed for all authenticated
        if request.method in permissions.SAFE_METHODS:
            return True
        # Admin can do anything
        if request.user.is_staff:
            return True
        # Owner can modify their own
        return obj.user == request.user
```

**Using Custom Permissions:**

```python
class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsStaffOrReadOnly]
```

### 5.7 View-Level vs Object-Level Permissions

```python
class IsOwnerOrAdmin(permissions.BasePermission):
    
    def has_permission(self, request, view):
        """
        VIEW-LEVEL: Called for ALL requests.
        Decides if user can access the view at all.
        """
        return request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        """
        OBJECT-LEVEL: Called for retrieve/update/delete.
        Decides if user can access THIS specific object.
        
        Only called AFTER has_permission returns True.
        """
        return obj.owner == request.user or request.user.is_staff
```

### 5.8 Protected Endpoint Example

```python
class MyProfileView(APIView):
    """
    Get current user's profile.
    Requires authentication.
    """
    authentication_classes = [TokenAuthentication, SessionAuthentication]
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        user = request.user
        return Response({
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'is_staff': user.is_staff
        })
```

---

## Section 6: API Documentation with drf-spectacular {#section-6}

### 6.1 Why API Documentation?

Good documentation is essential for API adoption:
- Developers can understand your API quickly
- Interactive testing without writing code
- Auto-generated from code (always up-to-date)
- Standard OpenAPI/Swagger format

### 6.2 Installing drf-spectacular

```bash
pip install drf-spectacular
```

```python
# settings.py
INSTALLED_APPS = [
    ...
    'drf_spectacular',
]

REST_FRAMEWORK = {
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
}

SPECTACULAR_SETTINGS = {
    'TITLE': 'Django Training API',
    'DESCRIPTION': 'REST API for Week 6 Training',
    'VERSION': '1.0.0',
    'SERVE_INCLUDE_SCHEMA': False,
}
```

### 6.3 Adding Documentation URLs

```python
# urls.py
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView
)

urlpatterns = [
    # Schema (JSON/YAML)
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    
    # Swagger UI
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    
    # ReDoc (alternative UI)
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]
```

### 6.4 Accessing Documentation

After setup:
- **Swagger UI**: `http://127.0.0.1:8000/api/docs/`
- **ReDoc**: `http://127.0.0.1:8000/api/redoc/`
- **Schema (JSON)**: `http://127.0.0.1:8000/api/schema/`

### 6.5 Enhancing Documentation with @extend_schema

```python
from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiExample

class StudentViewSet(viewsets.ModelViewSet):
    
    @extend_schema(
        description="Retrieve a list of all students",
        parameters=[
            OpenApiParameter(
                name='search',
                description='Search by name or email',
                required=False,
                type=str
            ),
        ],
        responses={200: StudentSerializer(many=True)},
        examples=[
            OpenApiExample(
                'Example Response',
                value=[
                    {'id': 1, 'first_name': 'John', 'last_name': 'Doe'}
                ]
            )
        ]
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @extend_schema(
        description="Create a new student",
        request=StudentCreateSerializer,
        responses={201: StudentSerializer}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
```

### 6.6 Swagger UI Features

Once your API is documented:

1. **View Endpoints**: All endpoints organized by tags
2. **Try it Out**: Test requests directly in browser
3. **Authentication**: Enter token for protected endpoints
4. **Schema**: See request/response formats
5. **Examples**: View sample requests/responses

---

## Demo Application Structure {#demo-structure}

```
week_six/
├── __init__.py
├── admin.py
├── apps.py
├── models.py              # Uses week_three models
├── serializers.py         # Data conversion (JSON ↔ Python)
│   ├── StudentSerializer
│   ├── StudentDetailSerializer
│   ├── CourseSerializer
│   └── EnrollmentSerializer
├── views.py               # API endpoints
│   ├── HelloAPIView       # Welcome endpoint
│   ├── StudentViewSet     # Student CRUD
│   ├── CourseViewSet      # Course CRUD
│   ├── EnrollmentViewSet  # Enrollment CRUD
│   ├── MyProfileView      # Protected profile
│   └── AdminOnlyView      # Admin-only stats
├── permissions.py         # Custom permission classes
│   ├── IsStaffOrReadOnly
│   └── IsOwnerOrAdmin
└── urls.py               # Router configuration
```

---

## Running the Demo {#running}

### Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run migrations (creates auth token table)
python manage.py migrate

# 3. Create superuser (if not exists)
python manage.py createsuperuser

# 4. Start server
python manage.py runserver
```

### Access Points

| URL | Description |
|-----|-------------|
| `/api/` | API root (list of endpoints) |
| `/api/students/` | Student API |
| `/api/courses/` | Course API |
| `/api/enrollments/` | Enrollment API |
| `/api/hello/` | Welcome message |
| `/api/token/` | Get auth token |
| `/api/my-profile/` | Current user profile |
| `/api/docs/` | Swagger documentation |
| `/api/redoc/` | ReDoc documentation |

### Testing with curl

```bash
# List students
curl http://127.0.0.1:8000/api/students/

# Get auth token
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "yourpassword"}'

# Create student (with token)
curl -X POST http://127.0.0.1:8000/api/students/ \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"first_name": "John", "last_name": "Doe", "email": "john@example.com"}'
```

### Testing with Postman

1. **Import Collection**: Create requests for each endpoint
2. **Set Variables**: Base URL, token
3. **Test Flow**: Token → Create → List → Update → Delete

---

## Hands-On Exercises {#exercises}

### Exercise 1: HTTP Request Explorer ⭐
**Objective**: Understand HTTP basics

1. Open browser DevTools (Network tab)
2. Visit GitHub API: `https://api.github.com/users/octocat`
3. Observe: Method, Status, Headers, Response
4. Try with curl: `curl https://api.github.com/users/octocat`

### Exercise 2: Hello API ⭐
**Objective**: Create your first DRF endpoint

1. Create a simple APIView returning JSON
2. Test in browser (Browsable API)
3. Test with curl

### Exercise 3: Student Serializer Builder ⭐⭐
**Objective**: Master serializers

1. Create StudentSerializer with validation
2. Add computed `full_name` field
3. Test in Django shell
4. Add age validation (must be 10-100)

### Exercise 4: Course API Backend ⭐⭐
**Objective**: Build CRUD with ViewSets

1. Create CourseViewSet
2. Register with router
3. Add search by title
4. Test all CRUD operations

### Exercise 5: Protected Student Dashboard ⭐⭐⭐
**Objective**: Implement authentication

1. Enable Token Authentication
2. Create protected endpoint
3. Test with/without token
4. Create custom permission

### Exercise 6: Swagger-Ready API ⭐⭐⭐
**Objective**: Document your API

1. Install drf-spectacular
2. Add documentation URLs
3. Annotate ViewSets with @extend_schema
4. Explore Swagger UI

---

## Summary

### Key Takeaways

1. **REST APIs** expose data as resources via HTTP methods
2. **Serializers** convert between Python objects and JSON
3. **ViewSets** provide CRUD with minimal code
4. **Routers** auto-generate URL patterns
5. **Authentication** verifies identity (who are you?)
6. **Permissions** control access (what can you do?)
7. **Documentation** makes APIs usable

### DRF Best Practices

✅ Use ModelSerializer for models
✅ Use ViewSets for CRUD operations
✅ Validate at serializer level
✅ Use proper HTTP status codes
✅ Document with drf-spectacular
✅ Test with Browsable API first
✅ Use Token auth for non-browser clients
✅ Keep serializers focused (one purpose)

### Common Mistakes

❌ Forgetting `many=True` for lists
❌ Not handling validation errors
❌ Exposing sensitive fields
❌ Missing authentication on write endpoints
❌ Not using pagination for large datasets

---

## Additional Resources

- [DRF Official Documentation](https://www.django-rest-framework.org/)
- [DRF Tutorial](https://www.django-rest-framework.org/tutorial/quickstart/)
- [drf-spectacular Docs](https://drf-spectacular.readthedocs.io/)
- [HTTP Status Codes](https://httpstatuses.com/)
- [REST API Design Best Practices](https://restfulapi.net/)

---

Happy Learning! 🚀

Remember: APIs are contracts between systems. Design them thoughtfully, document them thoroughly, and test them rigorously.
