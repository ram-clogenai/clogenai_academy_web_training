"""
Week 10: Debugging Exercises

This module contains intentional bugs for the debugging lab.
Students should identify and fix these bugs as part of the learning exercise.

DO NOT USE THIS FILE IN PRODUCTION - it's for educational purposes only!
"""

import os
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from week_ten.models import Task


# =============================================================================
# EXERCISE 1: Template Variable KeyError
# =============================================================================
# Bug: The context variable name doesn't match what the template expects
# 
# The view passes 'task_data' but the template uses {{ task.title }}
# Fix: Change 'task_data' to 'task' in the context

def buggy_task_detail_view(request, pk):
    """
    BUG: Template expects 'task' but we pass 'task_data'
    
    Error: KeyError or empty content in template
    """
    task = get_object_or_404(Task, pk=pk)
    
    # BUG: Wrong context variable name
    context = {
        'task_data': task,  # Should be 'task'
        'page_title': f'Task: {task.title}'
    }
    
    return render(request, 'week_ten/task_detail.html', context)


# FIXED VERSION:
def fixed_task_detail_view(request, pk):
    """Fixed version with correct context variable name."""
    task = get_object_or_404(Task, pk=pk)
    
    context = {
        'task': task,  # Correct variable name
        'page_title': f'Task: {task.title}'
    }
    
    return render(request, 'week_ten/task_detail.html', context)


# =============================================================================
# EXERCISE 2: URL Pattern 404 Error
# =============================================================================
# Bug: URL pattern order causes 'create' to be treated as a task ID
#
# The pattern <int:pk>/ comes before 'create/' which means 'create' 
# tries to be parsed as an integer, causing a mismatch

"""
BUG in urls.py:

urlpatterns = [
    path('tasks/<int:pk>/', task_detail, name='task_detail'),  # This catches everything!
    path('tasks/create/', task_create, name='task_create'),    # Never reached!
]

FIXED:

urlpatterns = [
    path('tasks/create/', task_create, name='task_create'),    # Specific first!
    path('tasks/<int:pk>/', task_detail, name='task_detail'),  # Generic second
]
"""


# =============================================================================
# EXERCISE 3: Query Producing Wrong Results
# =============================================================================
# Bug: Using wrong status value in filter

def buggy_get_completed_count():
    """
    BUG: Using 'completed' instead of 'done' for status
    
    The Task model uses 'done' not 'completed'
    """
    # BUG: Wrong status value
    count = Task.objects.filter(status='completed').count()  # Returns 0!
    return count


def fixed_get_completed_count():
    """Fixed version with correct status value."""
    count = Task.objects.filter(status='done').count()  # Correct!
    return count


def buggy_analytics_view(request):
    """
    BUG: Multiple query issues
    """
    # BUG 1: Using wrong status value
    completed = Task.objects.filter(status='completed').count()
    
    # BUG 2: Not filtering out archived tasks
    total = Task.objects.count()  # Includes archived!
    
    # BUG 3: Wrong field name for pending calculation
    pending = Task.objects.filter(is_done=False).count()  # Field doesn't exist!
    
    return JsonResponse({
        'completed': completed,
        'total': total,
        'pending': pending
    })


def fixed_analytics_view(request):
    """Fixed analytics view."""
    # Fix 1: Correct status value
    completed = Task.objects.filter(status='done', is_archived=False).count()
    
    # Fix 2: Filter out archived tasks
    total = Task.objects.filter(is_archived=False).count()
    
    # Fix 3: Use correct filter
    pending = Task.objects.exclude(status='done').filter(is_archived=False).count()
    
    return JsonResponse({
        'completed': completed,
        'total': total,
        'pending': pending
    })


# =============================================================================
# EXERCISE 4: Missing Environment Variable
# =============================================================================
# Bug: Accessing environment variable without a default value

def buggy_api_call():
    """
    BUG: os.environ['KEY'] raises KeyError if not set
    
    This crashes if the environment variable isn't set
    """
    # BUG: No default value, will crash if not set
    api_key = os.environ['EXTERNAL_API_KEY']  # KeyError!
    
    # Try to use the API key
    return f"Using API key: {api_key[:4]}..."


def fixed_api_call():
    """Fixed version with safe environment variable access."""
    # Fix: Use .get() with a default value
    api_key = os.environ.get('EXTERNAL_API_KEY', '')
    
    if not api_key:
        return "API key not configured"
    
    return f"Using API key: {api_key[:4]}..."


def even_better_api_call():
    """Even better: Check and handle missing config gracefully."""
    api_key = os.environ.get('EXTERNAL_API_KEY')
    
    if not api_key:
        # Log the issue
        import logging
        logger = logging.getLogger(__name__)
        logger.warning("EXTERNAL_API_KEY not set in environment")
        
        # Return a helpful error
        return {
            'error': 'API not configured',
            'message': 'Please set EXTERNAL_API_KEY environment variable'
        }
    
    return {'status': 'ok', 'key_preview': f"{api_key[:4]}..."}


# =============================================================================
# EXERCISE 5: N+1 Query Problem
# =============================================================================
# Bug: Inefficient queries in a loop

def buggy_task_list_with_comments():
    """
    BUG: N+1 query problem
    
    This makes 1 query for tasks + N queries for comments (one per task)
    """
    tasks = Task.objects.all()  # 1 query
    
    result = []
    for task in tasks:
        # BUG: This triggers a new query for each task!
        comment_count = task.comments.count()  # N queries!
        result.append({
            'title': task.title,
            'comments': comment_count
        })
    
    return result


def fixed_task_list_with_comments():
    """Fixed version using select_related/prefetch_related."""
    from django.db.models import Count
    
    # Fix: Use annotation to get count in single query
    tasks = Task.objects.annotate(
        comment_count=Count('comments')
    )  # 1 query!
    
    result = []
    for task in tasks:
        result.append({
            'title': task.title,
            'comments': task.comment_count  # No extra query!
        })
    
    return result


# =============================================================================
# EXERCISE 6: Form Validation Bug
# =============================================================================
# Bug: Not calling parent's clean method

from django import forms

class BuggyTaskForm(forms.Form):
    """
    BUG: Not calling super().clean() loses other validations
    """
    title = forms.CharField(max_length=200)
    priority = forms.ChoiceField(choices=[
        ('low', 'Low'), ('medium', 'Medium'), ('high', 'High')
    ])
    
    def clean(self):
        # BUG: Missing super().clean()
        title = self.cleaned_data.get('title')
        
        if title and len(title) < 3:
            raise forms.ValidationError('Title too short')
        
        # BUG: Not returning cleaned_data
        # return cleaned_data


class FixedTaskForm(forms.Form):
    """Fixed form with proper clean method."""
    title = forms.CharField(max_length=200)
    priority = forms.ChoiceField(choices=[
        ('low', 'Low'), ('medium', 'Medium'), ('high', 'High')
    ])
    
    def clean(self):
        # Fix: Call parent's clean method
        cleaned_data = super().clean()
        
        title = cleaned_data.get('title')
        
        if title and len(title) < 3:
            raise forms.ValidationError('Title too short')
        
        # Fix: Return cleaned_data
        return cleaned_data
