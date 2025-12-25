"""
Week 10: Form Tests

This module demonstrates testing Django forms.
Tests verify form validation, error messages, and form behavior.
"""

from django.test import TestCase
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import date, timedelta

from week_ten.forms import TaskForm, TaskFilterForm, TaskCommentForm, QuickTaskForm
from week_ten.models import Task


class TaskFormTests(TestCase):
    """
    Tests for the TaskForm.
    
    These tests demonstrate:
    - Testing valid form data
    - Testing invalid form data
    - Testing specific validation errors
    - Testing cross-field validation
    """
    
    def test_valid_form_data(self):
        """Test that form is valid with correct data."""
        form_data = {
            'title': 'Valid Task Title',
            'description': 'A description for the task',
            'priority': 'medium',
            'status': 'todo',
        }
        form = TaskForm(data=form_data)
        
        self.assertTrue(form.is_valid())
    
    def test_empty_title_invalid(self):
        """Test that empty title is rejected."""
        form_data = {
            'title': '',
            'priority': 'medium',
            'status': 'todo',
        }
        form = TaskForm(data=form_data)
        
        self.assertFalse(form.is_valid())
        self.assertIn('title', form.errors)
    
    def test_title_too_short(self):
        """Test that title with less than 3 characters is rejected."""
        form_data = {
            'title': 'AB',  # Only 2 characters
            'priority': 'medium',
            'status': 'todo',
        }
        form = TaskForm(data=form_data)
        
        self.assertFalse(form.is_valid())
        self.assertIn('title', form.errors)
        self.assertIn('3 characters', str(form.errors['title']))
    
    def test_title_whitespace_only(self):
        """Test that whitespace-only title is rejected."""
        form_data = {
            'title': '   ',
            'priority': 'medium',
            'status': 'todo',
        }
        form = TaskForm(data=form_data)
        
        self.assertFalse(form.is_valid())
        self.assertIn('title', form.errors)
    
    def test_duplicate_title_rejected(self):
        """Test that duplicate task titles are rejected."""
        # Create an existing task
        Task.objects.create(title='Existing Task')
        
        form_data = {
            'title': 'Existing Task',  # Same title
            'priority': 'medium',
            'status': 'todo',
        }
        form = TaskForm(data=form_data)
        
        self.assertFalse(form.is_valid())
        self.assertIn('title', form.errors)
        self.assertIn('already exists', str(form.errors['title']))
    
    def test_duplicate_title_allowed_on_edit(self):
        """Test that same title is allowed when editing same task."""
        task = Task.objects.create(title='My Task')
        
        form_data = {
            'title': 'My Task',
            'priority': 'high',
            'status': 'in_progress',
        }
        form = TaskForm(data=form_data, instance=task)
        
        self.assertTrue(form.is_valid())
    
    def test_past_due_date_rejected_for_new_task(self):
        """Test that past due date is rejected for new tasks."""
        yesterday = date.today() - timedelta(days=1)
        
        form_data = {
            'title': 'New Task',
            'priority': 'medium',
            'status': 'todo',
            'due_date': yesterday,
        }
        form = TaskForm(data=form_data)
        
        self.assertFalse(form.is_valid())
        self.assertIn('due_date', form.errors)
        self.assertIn('past', str(form.errors['due_date']))
    
    def test_past_due_date_allowed_on_edit(self):
        """Test that past due date is allowed when editing existing task."""
        yesterday = date.today() - timedelta(days=1)
        task = Task.objects.create(title='Old Task', due_date=yesterday)
        
        form_data = {
            'title': 'Old Task',
            'priority': 'medium',
            'status': 'todo',
            'due_date': yesterday,
        }
        form = TaskForm(data=form_data, instance=task)
        
        self.assertTrue(form.is_valid())
    
    def test_urgent_priority_without_due_date_shows_warning(self):
        """Test that urgent priority without due date triggers validation error."""
        # First, clear any existing tasks to avoid duplicate title error
        Task.objects.filter(title__iexact='Urgent Task Without Date').delete()
        
        form_data = {
            'title': 'Urgent Task Without Date',
            'priority': 'urgent',
            'status': 'todo',
            # No due_date - should trigger validation error for urgent tasks
        }
        form = TaskForm(data=form_data)
        
        # The form's clean() method should add an error for urgent tasks without due_date
        self.assertFalse(form.is_valid())
        self.assertIn('due_date', form.errors)
    
    def test_valid_future_due_date(self):
        """Test that future due date is accepted."""
        tomorrow = date.today() + timedelta(days=1)
        
        form_data = {
            'title': 'Future Task',
            'priority': 'medium',
            'status': 'todo',
            'due_date': tomorrow,
        }
        form = TaskForm(data=form_data)
        
        self.assertTrue(form.is_valid())
    
    def test_form_widgets_have_css_classes(self):
        """Test that form widgets have Bootstrap CSS classes."""
        form = TaskForm()
        
        # Check that widgets have form-control class
        self.assertIn('form-control', form.fields['title'].widget.attrs.get('class', ''))
        self.assertIn('form-select', form.fields['priority'].widget.attrs.get('class', ''))


class TaskFilterFormTests(TestCase):
    """Tests for the TaskFilterForm."""
    
    def test_all_fields_optional(self):
        """Test that filter form works with no data (all optional)."""
        form = TaskFilterForm(data={})
        
        self.assertTrue(form.is_valid())
    
    def test_valid_priority_filter(self):
        """Test filtering by valid priority."""
        form = TaskFilterForm(data={'priority': 'high'})
        
        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data['priority'], 'high')
    
    def test_valid_status_filter(self):
        """Test filtering by valid status."""
        form = TaskFilterForm(data={'status': 'done'})
        
        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data['status'], 'done')
    
    def test_search_filter(self):
        """Test search field."""
        form = TaskFilterForm(data={'search': 'important task'})
        
        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data['search'], 'important task')


class TaskCommentFormTests(TestCase):
    """Tests for the TaskCommentForm."""
    
    def test_valid_comment(self):
        """Test valid comment submission."""
        form = TaskCommentForm(data={'content': 'This is a great comment!'})
        
        self.assertTrue(form.is_valid())
    
    def test_empty_comment_rejected(self):
        """Test that empty comment is rejected."""
        form = TaskCommentForm(data={'content': ''})
        
        self.assertFalse(form.is_valid())
        self.assertIn('content', form.errors)
    
    def test_whitespace_only_comment_rejected(self):
        """Test that whitespace-only comment is rejected."""
        form = TaskCommentForm(data={'content': '   '})
        
        self.assertFalse(form.is_valid())
        self.assertIn('content', form.errors)
    
    def test_comment_too_short(self):
        """Test that very short comment is rejected."""
        form = TaskCommentForm(data={'content': 'A'})  # Only 1 character
        
        self.assertFalse(form.is_valid())
        self.assertIn('content', form.errors)


class QuickTaskFormTests(TestCase):
    """Tests for the QuickTaskForm."""
    
    def test_valid_quick_task(self):
        """Test valid quick task creation."""
        form = QuickTaskForm(data={
            'title': 'Quick Task',
            'priority': 'high'
        })
        
        self.assertTrue(form.is_valid())
    
    def test_default_priority(self):
        """Test that default priority is medium."""
        form = QuickTaskForm()
        
        self.assertEqual(form.fields['priority'].initial, 'medium')
    
    def test_title_required(self):
        """Test that title is required."""
        form = QuickTaskForm(data={'priority': 'low'})
        
        self.assertFalse(form.is_valid())
        self.assertIn('title', form.errors)
