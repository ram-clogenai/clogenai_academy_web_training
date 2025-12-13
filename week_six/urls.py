"""
Week 6: URL Configuration with DRF Routers

Routers automatically generate URL patterns for ViewSets.
This simplifies URL configuration and ensures consistent API URLs.

Router Types:
- SimpleRouter: Basic URL patterns
- DefaultRouter: Adds API root view and format suffixes
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView
)

from . import views


app_name = 'week_six'

# =============================================================================
# Router Configuration
# =============================================================================

# DefaultRouter provides:
# - API root view at /api/
# - URL patterns for all registered viewsets
# - Format suffixes (.json, .api) for all URLs
router = DefaultRouter()

# Register ViewSets with the router
# Format: router.register(prefix, viewset, basename)
# - prefix: URL prefix (e.g., 'students' → /api/students/)
# - viewset: The ViewSet class
# - basename: Used for URL names (optional, inferred from queryset if not provided)

router.register(r'students', views.StudentViewSet, basename='student')
router.register(r'courses', views.CourseViewSet, basename='course')
router.register(r'enrollments', views.EnrollmentViewSet, basename='enrollment')


# =============================================================================
# URL Patterns
# =============================================================================

urlpatterns = [
    # -------------------------------------------------------------------------
    # API Root and ViewSet URLs (from router)
    # -------------------------------------------------------------------------
    path('', include(router.urls)),
    
    # -------------------------------------------------------------------------
    # Simple API Views (non-ViewSet)
    # -------------------------------------------------------------------------
    
    # Welcome endpoint
    path('hello/', views.hello_api, name='hello-api'),
    path('welcome/', views.HelloAPIView.as_view(), name='welcome-api'),
    
    # Class-based API views (alternative to ViewSet)
    path('students-view/', views.StudentListAPIView.as_view(), name='student-list-view'),
    path('students-view/<int:pk>/', views.StudentDetailAPIView.as_view(), name='student-detail-view'),
    
    # -------------------------------------------------------------------------
    # Authentication Endpoints
    # -------------------------------------------------------------------------
    
    # Token authentication endpoint
    # POST with username/password to get token
    path('token/', obtain_auth_token, name='api-token'),
    
    # Protected endpoints
    path('my-profile/', views.MyProfileView.as_view(), name='my-profile'),
    path('admin-stats/', views.AdminOnlyView.as_view(), name='admin-stats'),
    
    # -------------------------------------------------------------------------
    # API Documentation (drf-spectacular)
    # -------------------------------------------------------------------------
    
    # OpenAPI schema (JSON/YAML)
    path('schema/', SpectacularAPIView.as_view(), name='schema'),
    
    # Swagger UI - Interactive documentation
    path('docs/', SpectacularSwaggerView.as_view(url_name='week_six:schema'), name='swagger-ui'),
    
    # ReDoc - Alternative documentation UI
    path('redoc/', SpectacularRedocView.as_view(url_name='week_six:schema'), name='redoc'),
]


# =============================================================================
# Generated URL Patterns Reference
# =============================================================================
"""
The router automatically generates these URL patterns:

Students:
- GET    /api/students/                    → List all students
- POST   /api/students/                    → Create a student
- GET    /api/students/{id}/               → Retrieve a student
- PUT    /api/students/{id}/               → Update a student (full)
- PATCH  /api/students/{id}/               → Update a student (partial)
- DELETE /api/students/{id}/               → Delete a student
- GET    /api/students/by-course/{id}/     → Custom action: students by course
- GET    /api/students/{id}/enrollment_stats/ → Custom action: enrollment stats

Courses:
- GET    /api/courses/                     → List all courses
- POST   /api/courses/                     → Create a course
- GET    /api/courses/{id}/                → Retrieve a course
- PUT    /api/courses/{id}/                → Update a course (full)
- PATCH  /api/courses/{id}/                → Update a course (partial)
- DELETE /api/courses/{id}/                → Delete a course
- POST   /api/courses/{id}/enroll/         → Custom action: enroll student
- GET    /api/courses/{id}/students/       → Custom action: list students

Enrollments:
- GET    /api/enrollments/                 → List all enrollments
- POST   /api/enrollments/                 → Create an enrollment
- GET    /api/enrollments/{id}/            → Retrieve an enrollment
- PUT    /api/enrollments/{id}/            → Update an enrollment
- PATCH  /api/enrollments/{id}/            → Update an enrollment (partial)
- DELETE /api/enrollments/{id}/            → Delete an enrollment
- PATCH  /api/enrollments/{id}/set_grade/  → Custom action: set grade

Other Endpoints:
- GET    /api/                             → API root (list of endpoints)
- GET    /api/hello/                       → Welcome message (function view)
- GET    /api/welcome/                     → Welcome message (class view)
- POST   /api/token/                       → Get auth token
- GET    /api/my-profile/                  → Current user profile
- GET    /api/admin-stats/                 → Admin statistics

Documentation:
- GET    /api/schema/                      → OpenAPI schema (JSON)
- GET    /api/docs/                        → Swagger UI
- GET    /api/redoc/                       → ReDoc documentation
"""
