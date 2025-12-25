"""
Week 10: Forms for Testing & Debugging Demo

This module contains forms for the Task Management CRUD application.
These forms demonstrate form validation and are designed to be tested.
"""

from django import forms
from django.core.exceptions import ValidationError
from django.utils import timezone
from .models import Task, TaskComment


class TaskForm(forms.ModelForm):
    """
    Form for creating and editing tasks.
    
    Demonstrates:
    - ModelForm usage
    - Custom widgets
    - Field-level validation
    - Cross-field validation
    """
    
    class Meta:
        model = Task
        fields = ['title', 'description', 'priority', 'status', 'due_date', 'assigned_to']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter task title',
                'autofocus': True,
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Describe the task in detail...',
            }),
            'priority': forms.Select(attrs={
                'class': 'form-select',
            }),
            'status': forms.Select(attrs={
                'class': 'form-select',
            }),
            'due_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
            }),
            'assigned_to': forms.Select(attrs={
                'class': 'form-select',
            }),
        }
    
    def clean_title(self):
        """Validate the title field."""
        title = self.cleaned_data.get('title', '').strip()
        
        if not title:
            raise ValidationError('Title is required.')
        
        if len(title) < 3:
            raise ValidationError('Title must be at least 3 characters long.')
        
        if len(title) > 200:
            raise ValidationError('Title cannot exceed 200 characters.')
        
        # Check for duplicate titles (excluding current instance)
        existing = Task.objects.filter(title__iexact=title, is_archived=False)
        if self.instance.pk:
            existing = existing.exclude(pk=self.instance.pk)
        
        if existing.exists():
            raise ValidationError('A task with this title already exists.')
        
        return title
    
    def clean_due_date(self):
        """Validate the due date is not in the past for new tasks."""
        due_date = self.cleaned_data.get('due_date')
        
        if due_date:
            # For new tasks, due date cannot be in the past
            if not self.instance.pk and due_date < timezone.now().date():
                raise ValidationError('Due date cannot be in the past.')
        
        return due_date
    
    def clean(self):
        """Cross-field validation."""
        cleaned_data = super().clean()
        priority = cleaned_data.get('priority')
        due_date = cleaned_data.get('due_date')
        
        # If priority is 'urgent' but no due date, require setting one
        if priority == 'urgent' and not due_date:
            self.add_error(
                'due_date',
                'Urgent tasks should have a due date.'
            )
        
        return cleaned_data


class TaskFilterForm(forms.Form):
    """
    Form for filtering tasks list.
    
    Demonstrates:
    - Regular Form (not ModelForm)
    - Optional fields
    - Choice fields with empty option
    """
    
    PRIORITY_CHOICES = [('', 'All Priorities')] + list(Task.PRIORITY_CHOICES)
    STATUS_CHOICES = [('', 'All Statuses')] + list(Task.STATUS_CHOICES)
    
    search = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search tasks...',
        })
    )
    priority = forms.ChoiceField(
        choices=PRIORITY_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    status = forms.ChoiceField(
        choices=STATUS_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    show_archived = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )


class TaskCommentForm(forms.ModelForm):
    """Form for adding comments to tasks."""
    
    class Meta:
        model = TaskComment
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Add a comment...',
            })
        }
    
    def clean_content(self):
        """Validate comment content."""
        content = self.cleaned_data.get('content', '').strip()
        
        if not content:
            raise ValidationError('Comment cannot be empty.')
        
        if len(content) < 2:
            raise ValidationError('Comment must be at least 2 characters.')
        
        return content


class QuickTaskForm(forms.Form):
    """
    Simplified form for quickly adding tasks.
    Used for AJAX submissions.
    """
    
    title = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Quick add a task...',
        })
    )
    priority = forms.ChoiceField(
        choices=Task.PRIORITY_CHOICES,
        initial='medium',
        widget=forms.Select(attrs={'class': 'form-select form-select-sm'})
    )
