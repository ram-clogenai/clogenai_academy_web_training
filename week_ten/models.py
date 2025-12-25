"""
Week 10: Models for Testing & Debugging Demo

This module contains models for a simple Task Management CRUD application.
These models are designed to demonstrate testing concepts.
"""

from django.db import models
from django.urls import reverse
from django.core.validators import MinLengthValidator
from django.contrib.auth.models import User


class Task(models.Model):
    """
    Task model for the CRUD demo application.
    
    This model demonstrates:
    - Various field types (CharField, TextField, DateField, etc.)
    - Field validators
    - Model methods
    - Relationships (ForeignKey)
    - Custom model managers
    """
    
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    ]
    
    STATUS_CHOICES = [
        ('todo', 'To Do'),
        ('in_progress', 'In Progress'),
        ('review', 'In Review'),
        ('done', 'Done'),
    ]
    
    title = models.CharField(
        max_length=200,
        validators=[MinLengthValidator(3, 'Title must be at least 3 characters long')],
        help_text='Brief title for the task'
    )
    description = models.TextField(
        blank=True,
        help_text='Detailed description of the task'
    )
    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default='medium',
        help_text='Task priority level'
    )
    status = models.CharField(
        max_length=15,
        choices=STATUS_CHOICES,
        default='todo',
        help_text='Current status of the task'
    )
    due_date = models.DateField(
        null=True,
        blank=True,
        help_text='Expected completion date'
    )
    assigned_to = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_tasks',
        help_text='User assigned to this task'
    )
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='created_tasks',
        help_text='User who created this task'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_archived = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Task'
        verbose_name_plural = 'Tasks'
        indexes = [
            models.Index(fields=['status', 'priority']),
            models.Index(fields=['due_date']),
        ]
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('week_ten:task_detail', kwargs={'pk': self.pk})
    
    @property
    def is_overdue(self):
        """Check if the task is overdue."""
        from django.utils import timezone
        if self.due_date and self.status != 'done':
            return self.due_date < timezone.now().date()
        return False
    
    @property
    def priority_display_class(self):
        """Return CSS class for priority display."""
        classes = {
            'low': 'badge-secondary',
            'medium': 'badge-info',
            'high': 'badge-warning',
            'urgent': 'badge-danger',
        }
        return classes.get(self.priority, 'badge-secondary')
    
    def mark_complete(self):
        """Mark the task as complete."""
        self.status = 'done'
        self.save()
        return self


class TaskComment(models.Model):
    """
    Comment model for tasks.
    Demonstrates related models for testing relationships.
    """
    
    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name='comments'
    )
    author = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['created_at']
    
    def __str__(self):
        return f"Comment on '{self.task.title}' by {self.author or 'Anonymous'}"
