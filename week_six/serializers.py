"""
Week 6: Serializers - Converting Python Objects to JSON

Serializers are the heart of DRF. They handle:
1. Serialization: Converting Django model instances → JSON
2. Deserialization: Converting JSON → Django model instances
3. Validation: Ensuring incoming data is valid

Think of serializers as "forms for your API" - similar to Django Forms but for API data.
"""

from rest_framework import serializers
from week_three.models import Student, Course, Enrollment


# =============================================================================
# SECTION 1: Basic Serializer (Manual Definition)
# =============================================================================

class StudentBasicSerializer(serializers.Serializer):
    """
    Basic Serializer: Manually define each field.
    
    Use Case: When you need complete control over serialization,
    or when you're not working directly with a Django model.
    
    Note: You must manually implement create() and update() methods.
    """
    id = serializers.IntegerField(read_only=True)
    first_name = serializers.CharField(max_length=50)
    last_name = serializers.CharField(max_length=50)
    email = serializers.EmailField()
    enrollment_date = serializers.DateField(required=False, allow_null=True)
    age = serializers.IntegerField(required=False, allow_null=True)
    
    def create(self, validated_data):
        """Create and return a new Student instance."""
        return Student.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        """Update and return an existing Student instance."""
        instance.first_name = validated_data.get('first_name', instance.first_name)
        instance.last_name = validated_data.get('last_name', instance.last_name)
        instance.email = validated_data.get('email', instance.email)
        instance.enrollment_date = validated_data.get('enrollment_date', instance.enrollment_date)
        instance.age = validated_data.get('age', instance.age)
        instance.save()
        return instance


# =============================================================================
# SECTION 2: ModelSerializer (Recommended Approach)
# =============================================================================

class StudentSerializer(serializers.ModelSerializer):
    """
    ModelSerializer: Automatically generates fields from the model.
    
    Benefits:
    - Automatic field generation based on model
    - Built-in create() and update() methods
    - Less code, more maintainable
    - Validation based on model field constraints
    
    This is the RECOMMENDED approach for most use cases.
    """
    # Custom computed field (read-only)
    full_name = serializers.SerializerMethodField()
    
    class Meta:
        model = Student
        fields = ['id', 'first_name', 'last_name', 'full_name', 'email', 
                  'enrollment_date', 'age']
        read_only_fields = ['id']  # ID is auto-generated, cannot be set by client
    
    def get_full_name(self, obj):
        """
        Method for SerializerMethodField.
        Method name must be 'get_<field_name>'.
        """
        return f"{obj.first_name} {obj.last_name}"
    
    def validate_age(self, value):
        """
        Field-level validation.
        Validates a single field - method name must be 'validate_<field_name>'.
        """
        if value is not None and value < 10:
            raise serializers.ValidationError("Age must be at least 10.")
        if value is not None and value > 100:
            raise serializers.ValidationError("Age must be less than 100.")
        return value
    
    def validate_email(self, value):
        """Ensure email is unique (excluding current instance on update)."""
        instance = self.instance  # None for create, existing object for update
        if Student.objects.filter(email=value).exclude(
            id=instance.id if instance else None
        ).exists():
            raise serializers.ValidationError("A student with this email already exists.")
        return value
    
    def validate(self, data):
        """
        Object-level validation.
        Validates multiple fields together.
        """
        # Example: Custom business rule
        first_name = data.get('first_name', '')
        last_name = data.get('last_name', '')
        
        if first_name.lower() == last_name.lower():
            raise serializers.ValidationError({
                'last_name': "First name and last name cannot be the same."
            })
        return data


class CourseSerializer(serializers.ModelSerializer):
    """
    Serializer for Course model.
    
    Demonstrates:
    - Basic ModelSerializer usage
    - Computed fields
    - Custom validation
    """
    # Computed field: number of enrolled students
    student_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Course
        fields = ['id', 'title', 'description', 'duration_weeks', 
                  'start_date', 'student_count']
        read_only_fields = ['id']
    
    def get_student_count(self, obj):
        """Return the number of students enrolled in this course."""
        return obj.students.count()
    
    def validate_duration_weeks(self, value):
        """Validate duration is reasonable."""
        if value <= 0:
            raise serializers.ValidationError("Duration must be at least 1 week.")
        if value > 52:
            raise serializers.ValidationError("Duration cannot exceed 52 weeks.")
        return value


# =============================================================================
# SECTION 3: Nested Serializers
# =============================================================================

class EnrollmentSerializer(serializers.ModelSerializer):
    """
    Serializer for Enrollment (join table between Student and Course).
    
    Demonstrates relationship serialization options.
    """
    # Option 1: Show only the primary key (default)
    # student = serializers.PrimaryKeyRelatedField(queryset=Student.objects.all())
    
    # Option 2: Show string representation
    student_name = serializers.StringRelatedField(source='student', read_only=True)
    course_title = serializers.StringRelatedField(source='course', read_only=True)
    
    # Keep IDs for write operations
    student = serializers.PrimaryKeyRelatedField(
        queryset=Student.objects.all(), 
        write_only=True
    )
    course = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all(), 
        write_only=True
    )
    
    class Meta:
        model = Enrollment
        fields = ['id', 'student', 'course', 'student_name', 'course_title',
                  'enrolled_on', 'grade']
        read_only_fields = ['id']


class StudentDetailSerializer(serializers.ModelSerializer):
    """
    Detailed Student serializer with nested course information.
    
    Use this for detail views where you want to show related data.
    """
    full_name = serializers.SerializerMethodField()
    # Nested serializer: shows full course details
    enrolled_courses = serializers.SerializerMethodField()
    
    class Meta:
        model = Student
        fields = ['id', 'first_name', 'last_name', 'full_name', 'email',
                  'enrollment_date', 'age', 'enrolled_courses']
    
    def get_full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}"
    
    def get_enrolled_courses(self, obj):
        """Get all courses the student is enrolled in with grades."""
        enrollments = Enrollment.objects.filter(student=obj).select_related('course')
        return [
            {
                'course_id': e.course.id,
                'course_title': e.course.title,
                'enrolled_on': e.enrolled_on,
                'grade': e.grade
            }
            for e in enrollments
        ]


class CourseDetailSerializer(serializers.ModelSerializer):
    """
    Detailed Course serializer with nested student information.
    """
    student_count = serializers.SerializerMethodField()
    enrolled_students = serializers.SerializerMethodField()
    
    class Meta:
        model = Course
        fields = ['id', 'title', 'description', 'duration_weeks', 
                  'start_date', 'student_count', 'enrolled_students']
    
    def get_student_count(self, obj):
        return obj.students.count()
    
    def get_enrolled_students(self, obj):
        """Get all students enrolled in this course."""
        enrollments = Enrollment.objects.filter(course=obj).select_related('student')
        return [
            {
                'student_id': e.student.id,
                'student_name': str(e.student),
                'enrolled_on': e.enrolled_on,
                'grade': e.grade
            }
            for e in enrollments
        ]


# =============================================================================
# SECTION 4: Write Serializers (Different fields for create/update)
# =============================================================================

class StudentCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating new students.
    
    Sometimes you need different serializers for read vs write operations.
    - Read: Show computed fields, nested data
    - Write: Accept only the fields needed for creation
    """
    
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'email', 'enrollment_date', 'age']
    
    def validate_age(self, value):
        if value is not None and value < 10:
            raise serializers.ValidationError("Age must be at least 10.")
        return value


# =============================================================================
# SECTION 5: Customizing Serialization Output
# =============================================================================

class StudentCustomOutputSerializer(serializers.ModelSerializer):
    """
    Demonstrates customizing the serialization output using to_representation().
    
    to_representation() is called during serialization (object → JSON).
    """
    
    class Meta:
        model = Student
        fields = ['id', 'first_name', 'last_name', 'email', 'age']
    
    def to_representation(self, instance):
        """
        Customize the output format.
        Called when converting model instance to JSON.
        """
        # Get the default representation
        data = super().to_representation(instance)
        
        # Add custom formatting
        data['display_name'] = f"{instance.first_name} {instance.last_name}".upper()
        
        # Conditional field inclusion
        if instance.age and instance.age < 18:
            data['is_minor'] = True
        
        # Remove null values from output (optional)
        return {key: value for key, value in data.items() if value is not None}
