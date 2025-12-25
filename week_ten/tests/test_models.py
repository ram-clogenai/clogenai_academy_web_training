"""
Week 10: Model Tests

This module demonstrates testing Django models.
Tests verify model creation, validation, methods, and properties.
"""

from django.test import TestCase
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import date, timedelta

from week_ten.models import Task, TaskComment


class TaskModelTests(TestCase):
    """
    Tests for the Task model.
    
    These tests demonstrate:
    - Creating model instances
    - Testing model methods
    - Testing model properties
    - Testing field validators
    - Testing relationships
    """
    
    @classmethod
    def setUpTestData(cls):
        """
        Set up data for the whole TestCase.
        
        This method runs once for the entire test class.
        Use for data that won't be modified by tests.
        """
        cls.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_task_creation(self):
        """Test that a task can be created with required fields."""
        task = Task.objects.create(
            title='Test Task',
            description='This is a test task',
            priority='medium',
            status='todo'
        )
        
        self.assertEqual(task.title, 'Test Task')
        self.assertEqual(task.priority, 'medium')
        self.assertEqual(task.status, 'todo')
        self.assertFalse(task.is_archived)
    
    def test_task_str_method(self):
        """Test the __str__ method returns the title."""
        task = Task.objects.create(title='My Important Task')
        
        self.assertEqual(str(task), 'My Important Task')
    
    def test_task_default_values(self):
        """Test that default values are set correctly."""
        task = Task.objects.create(title='Minimal Task')
        
        self.assertEqual(task.priority, 'medium')
        self.assertEqual(task.status, 'todo')
        self.assertFalse(task.is_archived)
        self.assertIsNone(task.due_date)
        self.assertIsNone(task.assigned_to)
    
    def test_task_with_user_assignment(self):
        """Test creating a task with assigned user."""
        task = Task.objects.create(
            title='Assigned Task',
            assigned_to=self.user,
            created_by=self.user
        )
        
        self.assertEqual(task.assigned_to, self.user)
        self.assertEqual(task.created_by, self.user)
    
    def test_task_is_overdue_property_when_overdue(self):
        """Test is_overdue returns True for past due date."""
        yesterday = date.today() - timedelta(days=1)
        task = Task.objects.create(
            title='Overdue Task',
            due_date=yesterday,
            status='todo'
        )
        
        self.assertTrue(task.is_overdue)
    
    def test_task_is_overdue_property_when_not_overdue(self):
        """Test is_overdue returns False for future due date."""
        tomorrow = date.today() + timedelta(days=1)
        task = Task.objects.create(
            title='Future Task',
            due_date=tomorrow,
            status='todo'
        )
        
        self.assertFalse(task.is_overdue)
    
    def test_task_is_overdue_when_completed(self):
        """Test is_overdue returns False for completed tasks."""
        yesterday = date.today() - timedelta(days=1)
        task = Task.objects.create(
            title='Completed Task',
            due_date=yesterday,
            status='done'  # Completed tasks are never overdue
        )
        
        self.assertFalse(task.is_overdue)
    
    def test_task_mark_complete_method(self):
        """Test the mark_complete method."""
        task = Task.objects.create(
            title='Task to Complete',
            status='in_progress'
        )
        
        task.mark_complete()
        task.refresh_from_db()
        
        self.assertEqual(task.status, 'done')
    
    def test_task_get_absolute_url(self):
        """Test the get_absolute_url method."""
        task = Task.objects.create(title='URL Test Task')
        
        url = task.get_absolute_url()
        
        self.assertEqual(url, f'/week10/tasks/{task.pk}/')
    
    def test_task_priority_display_class(self):
        """Test the priority_display_class property."""
        task_low = Task.objects.create(title='Low Priority', priority='low')
        task_urgent = Task.objects.create(title='Urgent Task', priority='urgent')
        
        self.assertEqual(task_low.priority_display_class, 'badge-secondary')
        self.assertEqual(task_urgent.priority_display_class, 'badge-danger')
    
    def test_task_ordering(self):
        """Test that tasks are ordered by created_at descending."""
        task1 = Task.objects.create(title='First Task')
        task2 = Task.objects.create(title='Second Task')
        task3 = Task.objects.create(title='Third Task')
        
        tasks = list(Task.objects.all())
        
        # Most recent first
        self.assertEqual(tasks[0], task3)
        self.assertEqual(tasks[1], task2)
        self.assertEqual(tasks[2], task1)
    
    def test_task_title_min_length_validator(self):
        """Test that title must be at least 3 characters."""
        task = Task(title='AB')  # Too short
        
        with self.assertRaises(ValidationError):
            task.full_clean()


class TaskCommentModelTests(TestCase):
    """Tests for the TaskComment model."""
    
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(
            username='commenter',
            password='testpass123'
        )
        cls.task = Task.objects.create(title='Task for Comments')
    
    def test_comment_creation(self):
        """Test creating a comment on a task."""
        comment = TaskComment.objects.create(
            task=self.task,
            author=self.user,
            content='This is a test comment'
        )
        
        self.assertEqual(comment.task, self.task)
        self.assertEqual(comment.author, self.user)
        self.assertIn('test comment', comment.content)
    
    def test_comment_str_method(self):
        """Test the __str__ method."""
        comment = TaskComment.objects.create(
            task=self.task,
            author=self.user,
            content='Test comment'
        )
        
        self.assertIn(self.task.title, str(comment))
        self.assertIn(self.user.username, str(comment))
    
    def test_comment_ordering(self):
        """Test that comments are ordered by created_at ascending."""
        comment1 = TaskComment.objects.create(
            task=self.task, content='First'
        )
        comment2 = TaskComment.objects.create(
            task=self.task, content='Second'
        )
        
        comments = list(self.task.comments.all())
        
        # Oldest first
        self.assertEqual(comments[0], comment1)
        self.assertEqual(comments[1], comment2)
    
    def test_comment_cascade_delete(self):
        """Test that comments are deleted when task is deleted."""
        comment = TaskComment.objects.create(
            task=self.task,
            content='Will be deleted'
        )
        comment_id = comment.id
        
        self.task.delete()
        
        self.assertFalse(TaskComment.objects.filter(id=comment_id).exists())
