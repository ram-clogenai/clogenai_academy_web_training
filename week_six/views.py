"""
Week 6: Views and ViewSets - Building REST API Endpoints

This module demonstrates different approaches to building API views in DRF:
1. APIView - Class-based views with full control
2. ViewSets - Combine logic for related views
3. ModelViewSet - Full CRUD with minimal code

Each approach has its use case:
- APIView: Maximum flexibility, custom endpoints
- ViewSet: When you need list/detail without full CRUD
- ModelViewSet: Standard CRUD operations (most common)
"""

from rest_framework import status, viewsets, filters
from rest_framework.decorators import api_view, action
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import (
    AllowAny, 
    IsAuthenticated, 
    IsAdminUser
)
from rest_framework.authentication import (
    SessionAuthentication,
    TokenAuthentication
)
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiExample

from week_three.models import Student, Course, Enrollment
from .serializers import (
    StudentSerializer,
    StudentDetailSerializer,
    StudentCreateSerializer,
    CourseSerializer,
    CourseDetailSerializer,
    EnrollmentSerializer
)
from .permissions import IsStaffOrReadOnly, IsOwnerOrAdmin


# =============================================================================
# SECTION 1: Function-Based API Views (Simple but Limited)
# =============================================================================

@api_view(['GET'])
def hello_api(request):
    """
    Simple function-based API view.
    
    @api_view decorator:
    - Converts regular function to DRF view
    - Handles content negotiation
    - Provides request parsing
    - Returns Response object
    
    Usage: Quick, simple endpoints
    """
    return Response({
        'message': 'Welcome to the Week 6 REST API!',
        'description': 'Learning Django REST Framework',
        'version': '1.0',
        'endpoints': {
            'students': '/api/students/',
            'courses': '/api/courses/',
            'enrollments': '/api/enrollments/',
            'docs': '/api/docs/'
        }
    })


@api_view(['GET', 'POST'])
def student_list_function(request):
    """
    Function-based view for listing and creating students.
    
    Demonstrates handling multiple HTTP methods in one function.
    Note: This approach can get messy with more methods - prefer class-based views.
    """
    if request.method == 'GET':
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        serializer = StudentCreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# =============================================================================
# SECTION 2: Class-Based APIView (Maximum Control)
# =============================================================================

class HelloAPIView(APIView):
    """
    Class-based API view for the welcome message.
    
    APIView provides:
    - Separate methods for each HTTP verb (get, post, put, delete)
    - Built-in permission and authentication handling
    - Content negotiation
    - Exception handling
    
    Use when you need custom logic that doesn't fit CRUD patterns.
    """
    permission_classes = [AllowAny]  # Anyone can access this endpoint
    
    @extend_schema(
        description="Get welcome message and API information",
        responses={200: dict},
        examples=[
            OpenApiExample(
                'Success Response',
                value={
                    'message': 'Welcome to the Week 6 REST API!',
                    'version': '1.0'
                }
            )
        ]
    )
    def get(self, request):
        """Handle GET requests."""
        return Response({
            'message': 'Welcome to the Week 6 REST API!',
            'description': 'Learning Django REST Framework',
            'version': '1.0',
            'authenticated': request.user.is_authenticated,
            'user': str(request.user) if request.user.is_authenticated else 'Anonymous'
        })


class StudentListAPIView(APIView):
    """
    API view for listing students and creating new ones.
    
    Demonstrates:
    - Handling GET (list) and POST (create) in separate methods
    - Using serializers for data validation
    - Proper HTTP status codes
    """
    permission_classes = [IsAuthenticated]  # Must be logged in
    
    @extend_schema(
        description="Get list of all students",
        responses={200: StudentSerializer(many=True)}
    )
    def get(self, request):
        """
        GET /api/students-view/
        Returns list of all students.
        """
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)
    
    @extend_schema(
        description="Create a new student",
        request=StudentCreateSerializer,
        responses={201: StudentSerializer}
    )
    def post(self, request):
        """
        POST /api/students-view/
        Create a new student.
        """
        serializer = StudentCreateSerializer(data=request.data)
        if serializer.is_valid():
            student = serializer.save()
            # Return full student data after creation
            return Response(
                StudentSerializer(student).data, 
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class StudentDetailAPIView(APIView):
    """
    API view for retrieving, updating, and deleting a single student.
    
    URL pattern: /api/students-view/<id>/
    """
    permission_classes = [IsAuthenticated]
    
    def get_object(self, pk):
        """Helper method to get student or raise 404."""
        try:
            return Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            return None
    
    @extend_schema(
        description="Get a specific student by ID",
        responses={200: StudentDetailSerializer, 404: dict}
    )
    def get(self, request, pk):
        """GET /api/students-view/<pk>/ - Retrieve a student."""
        student = self.get_object(pk)
        if not student:
            return Response(
                {'error': 'Student not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        serializer = StudentDetailSerializer(student)
        return Response(serializer.data)
    
    @extend_schema(
        description="Update a student",
        request=StudentCreateSerializer,
        responses={200: StudentSerializer}
    )
    def put(self, request, pk):
        """PUT /api/students-view/<pk>/ - Update a student (full update)."""
        student = self.get_object(pk)
        if not student:
            return Response(
                {'error': 'Student not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @extend_schema(
        description="Partially update a student",
        request=StudentCreateSerializer,
        responses={200: StudentSerializer}
    )
    def patch(self, request, pk):
        """PATCH /api/students-view/<pk>/ - Partial update."""
        student = self.get_object(pk)
        if not student:
            return Response(
                {'error': 'Student not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        # partial=True allows updating only some fields
        serializer = StudentSerializer(student, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @extend_schema(
        description="Delete a student",
        responses={204: None}
    )
    def delete(self, request, pk):
        """DELETE /api/students-view/<pk>/ - Delete a student."""
        student = self.get_object(pk)
        if not student:
            return Response(
                {'error': 'Student not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# =============================================================================
# SECTION 3: ViewSets with Routers (Recommended for CRUD)
# =============================================================================

class StudentViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Student model - provides full CRUD operations.
    
    ModelViewSet automatically provides:
    - list()    → GET /api/students/
    - create()  → POST /api/students/
    - retrieve() → GET /api/students/{id}/
    - update()  → PUT /api/students/{id}/
    - partial_update() → PATCH /api/students/{id}/
    - destroy() → DELETE /api/students/{id}/
    
    Benefits:
    - Minimal code for full CRUD
    - Automatic URL routing with routers
    - Built-in filtering, search, ordering
    - Easy to add custom actions
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsStaffOrReadOnly]
    
    # Enable filtering, searching, and ordering
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['age', 'enrollment_date']  # Exact match filters
    search_fields = ['first_name', 'last_name', 'email']  # Text search
    ordering_fields = ['first_name', 'last_name', 'enrollment_date', 'age']
    ordering = ['last_name', 'first_name']  # Default ordering
    
    def get_serializer_class(self):
        """
        Return different serializers for different actions.
        
        This is a common pattern:
        - List: Basic info (faster)
        - Detail: Full info with nested data
        - Create/Update: Write-specific serializer
        """
        if self.action == 'retrieve':
            return StudentDetailSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return StudentCreateSerializer
        return StudentSerializer
    
    @extend_schema(
        description="Get students by course",
        parameters=[
            OpenApiParameter(
                name='course_id',
                description='Filter students by course ID',
                required=True,
                type=int
            )
        ],
        responses={200: StudentSerializer(many=True)}
    )
    @action(detail=False, methods=['get'], url_path='by-course/(?P<course_id>[^/.]+)')
    def by_course(self, request, course_id=None):
        """
        Custom action: Get all students enrolled in a specific course.
        
        URL: /api/students/by-course/{course_id}/
        
        @action decorator creates custom endpoints on viewsets.
        - detail=False: Action on collection (no pk in URL)
        - detail=True: Action on single instance (pk required)
        """
        try:
            course = Course.objects.get(pk=course_id)
        except Course.DoesNotExist:
            return Response(
                {'error': 'Course not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        students = course.students.all()
        serializer = self.get_serializer(students, many=True)
        return Response({
            'course': course.title,
            'student_count': students.count(),
            'students': serializer.data
        })
    
    @extend_schema(
        description="Get enrollment statistics for a student",
        responses={200: dict}
    )
    @action(detail=True, methods=['get'])
    def enrollment_stats(self, request, pk=None):
        """
        Custom action: Get enrollment statistics for a specific student.
        
        URL: /api/students/{id}/enrollment_stats/
        
        detail=True means this action requires a student ID.
        """
        student = self.get_object()
        enrollments = Enrollment.objects.filter(student=student)
        
        return Response({
            'student': str(student),
            'total_courses': enrollments.count(),
            'courses_with_grade': enrollments.exclude(grade__isnull=True).count(),
            'enrollments': EnrollmentSerializer(enrollments, many=True).data
        })


class CourseViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Course model.
    
    Demonstrates:
    - Full CRUD operations
    - Custom action for enrollment
    - Search and filter capabilities
    """
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsStaffOrReadOnly]
    
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['duration_weeks', 'start_date']
    search_fields = ['title', 'description']
    ordering_fields = ['title', 'start_date', 'duration_weeks']
    ordering = ['title']
    
    def get_serializer_class(self):
        if self.action == 'retrieve':
            return CourseDetailSerializer
        return CourseSerializer
    
    @extend_schema(
        description="Enroll a student in this course",
        request={
            'application/json': {
                'type': 'object',
                'properties': {
                    'student_id': {'type': 'integer'},
                    'enrolled_on': {'type': 'string', 'format': 'date'}
                },
                'required': ['student_id']
            }
        },
        responses={201: EnrollmentSerializer}
    )
    @action(detail=True, methods=['post'])
    def enroll(self, request, pk=None):
        """
        Enroll a student in this course.
        
        URL: POST /api/courses/{id}/enroll/
        Body: {"student_id": 1, "enrolled_on": "2024-01-15"}
        """
        course = self.get_object()
        student_id = request.data.get('student_id')
        
        if not student_id:
            return Response(
                {'error': 'student_id is required'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            student = Student.objects.get(pk=student_id)
        except Student.DoesNotExist:
            return Response(
                {'error': 'Student not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Check if already enrolled
        if Enrollment.objects.filter(student=student, course=course).exists():
            return Response(
                {'error': 'Student is already enrolled in this course'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Create enrollment
        enrollment = Enrollment.objects.create(
            student=student,
            course=course,
            enrolled_on=request.data.get('enrolled_on')
        )
        
        return Response(
            EnrollmentSerializer(enrollment).data, 
            status=status.HTTP_201_CREATED
        )
    
    @extend_schema(
        description="Get all students enrolled in this course",
        responses={200: StudentSerializer(many=True)}
    )
    @action(detail=True, methods=['get'])
    def students(self, request, pk=None):
        """
        Get all students enrolled in this course.
        
        URL: GET /api/courses/{id}/students/
        """
        course = self.get_object()
        students = course.students.all()
        serializer = StudentSerializer(students, many=True)
        return Response({
            'course': course.title,
            'student_count': students.count(),
            'students': serializer.data
        })


class EnrollmentViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Enrollment model.
    
    Manages the many-to-many relationship between students and courses.
    """
    queryset = Enrollment.objects.all().select_related('student', 'course')
    serializer_class = EnrollmentSerializer
    permission_classes = [IsStaffOrReadOnly]
    
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['student', 'course', 'grade']
    ordering_fields = ['enrolled_on', 'grade']
    ordering = ['-enrolled_on']
    
    @extend_schema(
        description="Set or update grade for an enrollment",
        request={
            'application/json': {
                'type': 'object',
                'properties': {
                    'grade': {'type': 'string', 'maxLength': 5}
                },
                'required': ['grade']
            }
        },
        responses={200: EnrollmentSerializer}
    )
    @action(detail=True, methods=['patch'])
    def set_grade(self, request, pk=None):
        """
        Set or update the grade for an enrollment.
        
        URL: PATCH /api/enrollments/{id}/set_grade/
        Body: {"grade": "A"}
        """
        enrollment = self.get_object()
        grade = request.data.get('grade')
        
        if not grade:
            return Response(
                {'error': 'grade is required'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        enrollment.grade = grade
        enrollment.save()
        
        return Response(EnrollmentSerializer(enrollment).data)


# =============================================================================
# SECTION 4: Protected Views (Authentication Required)
# =============================================================================

class MyProfileView(APIView):
    """
    Protected endpoint that returns the current user's profile.
    
    Demonstrates:
    - Token authentication
    - Accessing request.user
    - Returning user-specific data
    """
    authentication_classes = [TokenAuthentication, SessionAuthentication]
    permission_classes = [IsAuthenticated]
    
    @extend_schema(
        description="Get current user's profile information",
        responses={200: dict}
    )
    def get(self, request):
        """
        GET /api/my-profile/
        Returns authenticated user's information.
        """
        user = request.user
        return Response({
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'is_staff': user.is_staff,
            'is_superuser': user.is_superuser,
            'date_joined': user.date_joined,
            'last_login': user.last_login
        })


class AdminOnlyView(APIView):
    """
    Admin-only endpoint demonstration.
    
    Only staff/admin users can access this endpoint.
    """
    permission_classes = [IsAdminUser]
    
    @extend_schema(
        description="Admin-only endpoint with system statistics",
        responses={200: dict}
    )
    def get(self, request):
        """
        GET /api/admin-stats/
        Returns system statistics (admin only).
        """
        return Response({
            'message': 'Welcome, admin!',
            'statistics': {
                'total_students': Student.objects.count(),
                'total_courses': Course.objects.count(),
                'total_enrollments': Enrollment.objects.count()
            }
        })
