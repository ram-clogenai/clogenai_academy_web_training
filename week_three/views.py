from django.shortcuts import render, get_object_or_404
from django.db.models import Count
from .models import Student, Course, Enrollment


def index(request):
    return render(request, 'week_two/blog_home.html', {'page_title': 'Week 3 - Models Demo'})


def student_list(request):
    students = Student.objects.all()
    return render(request, 'week_three/student_list.html', {'students': students, 'page_title': 'Students'})


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'week_three/student_detail.html', {'student': student, 'page_title': str(student)})


def course_list(request):
    courses = Course.objects.all()
    return render(request, 'week_three/course_list.html', {'courses': courses, 'page_title': 'Courses'})


def analytics(request):
    # Total enrollments per course
    courses = Course.objects.annotate(total_enrolled=Count('enrollment'))
    # Students enrolled in multiple courses
    students_multi = Student.objects.annotate(num_courses=Count('courses')).filter(num_courses__gt=1)

    context = {
        'courses': courses,
        'students_multi': students_multi,
        'page_title': 'Enrollment Analytics'
    }
    return render(request, 'week_three/enrollment_analytics.html', context)
