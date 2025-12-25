"""
Week 10: View Tests

This module demonstrates testing Django views using TestClient.
Tests verify HTTP responses, templates, context, and user flows.
"""

from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from django.contrib.messages import get_messages
from datetime import date, timedelta

from week_ten.models import Task, TaskComment


class TaskViewTests(TestCase):
    """
    Tests for Task views.
    
    These tests demonstrate:
    - Testing GET requests (form rendering)
    - Testing POST requests (form submission)
    - Testing redirects (PRG pattern)
    - Testing template usage
    - Testing context data
    - Testing Django messages
    """
    
    @classmethod
    def setUpTestData(cls):
        """Set up test data for the entire test class."""
        cls.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        # Create some tasks for testing
        cls.task1 = Task.objects.create(
            title='First Test Task',
            description='Description for first task',
            priority='high',
            status='todo'
        )
        cls.task2 = Task.objects.create(
            title='Second Test Task',
            priority='low',
            status='done'
        )
    
    def setUp(self):
        """Set up for each test method."""
        self.client = Client()
    
    # =========================================================================
    # Home View Tests
    # =========================================================================
    
    def test_home_view_status_code(self):
        """Test that home page returns 200 status code."""
        response = self.client.get(reverse('week_ten:home'))
        
        self.assertEqual(response.status_code, 200)
    
    def test_home_view_template(self):
        """Test that home view uses correct template."""
        response = self.client.get(reverse('week_ten:home'))
        
        self.assertTemplateUsed(response, 'week_ten/home.html')
    
    def test_home_view_context(self):
        """Test that home view provides correct context data."""
        response = self.client.get(reverse('week_ten:home'))
        
        self.assertIn('total_tasks', response.context)
        self.assertIn('completed_tasks', response.context)
        self.assertIn('pending_tasks', response.context)
    
    # =========================================================================
    # Task List View Tests
    # =========================================================================
    
    def test_task_list_view_status_code(self):
        """Test that task list returns 200 status code."""
        response = self.client.get(reverse('week_ten:task_list'))
        
        self.assertEqual(response.status_code, 200)
    
    def test_task_list_view_template(self):
        """Test that task list uses correct template."""
        response = self.client.get(reverse('week_ten:task_list'))
        
        self.assertTemplateUsed(response, 'week_ten/task_list.html')
    
    def test_task_list_shows_tasks(self):
        """Test that task list displays tasks."""
        response = self.client.get(reverse('week_ten:task_list'))
        
        self.assertContains(response, 'First Test Task')
        self.assertContains(response, 'Second Test Task')
    
    def test_task_list_filter_by_priority(self):
        """Test filtering tasks by priority."""
        response = self.client.get(
            reverse('week_ten:task_list'),
            {'priority': 'high'}
        )
        
        self.assertContains(response, 'First Test Task')
        self.assertNotContains(response, 'Second Test Task')
    
    def test_task_list_filter_by_status(self):
        """Test filtering tasks by status."""
        response = self.client.get(
            reverse('week_ten:task_list'),
            {'status': 'done'}
        )
        
        self.assertNotContains(response, 'First Test Task')
        self.assertContains(response, 'Second Test Task')
    
    def test_task_list_search(self):
        """Test searching tasks by title."""
        response = self.client.get(
            reverse('week_ten:task_list'),
            {'search': 'First'}
        )
        
        self.assertContains(response, 'First Test Task')
        self.assertNotContains(response, 'Second Test Task')
    
    def test_task_list_excludes_archived(self):
        """Test that archived tasks are excluded by default."""
        archived_task = Task.objects.create(
            title='Archived Task',
            is_archived=True
        )
        
        response = self.client.get(reverse('week_ten:task_list'))
        
        self.assertNotContains(response, 'Archived Task')
    
    # =========================================================================
    # Task Create View Tests
    # =========================================================================
    
    def test_task_create_get_renders_form(self):
        """Test that GET request renders the create form."""
        response = self.client.get(reverse('week_ten:task_create'))
        
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'week_ten/task_form.html')
        self.assertIn('form', response.context)
    
    def test_task_create_post_valid_data(self):
        """Test creating a task with valid data."""
        task_count_before = Task.objects.count()
        
        response = self.client.post(
            reverse('week_ten:task_create'),
            {
                'title': 'New Task from Test',
                'description': 'Test description',
                'priority': 'medium',
                'status': 'todo',
            }
        )
        
        # Check redirect (PRG pattern)
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('week_ten:task_list'))
        
        # Check task was created
        self.assertEqual(Task.objects.count(), task_count_before + 1)
        self.assertTrue(
            Task.objects.filter(title='New Task from Test').exists()
        )
    
    def test_task_create_post_valid_shows_success_message(self):
        """Test that success message is shown after creation."""
        response = self.client.post(
            reverse('week_ten:task_create'),
            {
                'title': 'Task with Message',
                'priority': 'medium',
                'status': 'todo',
            },
            follow=True  # Follow the redirect
        )
        
        messages = list(get_messages(response.wsgi_request))
        self.assertEqual(len(messages), 1)
        self.assertIn('successfully', str(messages[0]))
    
    def test_task_create_post_invalid_data(self):
        """Test creating a task with invalid data."""
        task_count_before = Task.objects.count()
        
        response = self.client.post(
            reverse('week_ten:task_create'),
            {
                'title': 'AB',  # Too short
                'priority': 'medium',
                'status': 'todo',
            }
        )
        
        # Should stay on form page
        self.assertEqual(response.status_code, 200)
        
        # Task should not be created
        self.assertEqual(Task.objects.count(), task_count_before)
        
        # Form should have errors
        self.assertFormError(response.context['form'], 'title', 'Title must be at least 3 characters long.')
    
    def test_task_create_post_invalid_shows_error_message(self):
        """Test that error message is shown for invalid data."""
        response = self.client.post(
            reverse('week_ten:task_create'),
            {
                'title': '',
                'priority': 'medium',
                'status': 'todo',
            }
        )
        
        messages = list(get_messages(response.wsgi_request))
        self.assertEqual(len(messages), 1)
        self.assertIn('error', str(messages[0]).lower())
    
    # =========================================================================
    # Task Detail View Tests
    # =========================================================================
    
    def test_task_detail_view(self):
        """Test viewing task details."""
        response = self.client.get(
            reverse('week_ten:task_detail', kwargs={'pk': self.task1.pk})
        )
        
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'week_ten/task_detail.html')
        self.assertContains(response, 'First Test Task')
    
    def test_task_detail_404_for_nonexistent(self):
        """Test that 404 is returned for nonexistent task."""
        response = self.client.get(
            reverse('week_ten:task_detail', kwargs={'pk': 99999})
        )
        
        self.assertEqual(response.status_code, 404)
    
    def test_task_detail_shows_comments(self):
        """Test that task detail shows comments."""
        comment = TaskComment.objects.create(
            task=self.task1,
            content='Test comment content'
        )
        
        response = self.client.get(
            reverse('week_ten:task_detail', kwargs={'pk': self.task1.pk})
        )
        
        self.assertContains(response, 'Test comment content')
    
    # =========================================================================
    # Task Update View Tests
    # =========================================================================
    
    def test_task_update_get_renders_form_with_data(self):
        """Test that update form is pre-filled with existing data."""
        response = self.client.get(
            reverse('week_ten:task_edit', kwargs={'pk': self.task1.pk})
        )
        
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'First Test Task')
    
    def test_task_update_post_valid_data(self):
        """Test updating a task with valid data."""
        from datetime import date, timedelta
        tomorrow = date.today() + timedelta(days=1)
        
        response = self.client.post(
            reverse('week_ten:task_edit', kwargs={'pk': self.task1.pk}),
            {
                'title': 'Updated Task Title',
                'description': 'Updated description',
                'priority': 'urgent',
                'status': 'in_progress',
                'due_date': tomorrow,  # Required for urgent priority
            }
        )
        
        # Check redirect
        self.assertEqual(response.status_code, 302)
        
        # Check task was updated
        self.task1.refresh_from_db()
        self.assertEqual(self.task1.title, 'Updated Task Title')
        self.assertEqual(self.task1.priority, 'urgent')
    
    # =========================================================================
    # Task Delete View Tests
    # =========================================================================
    
    def test_task_delete_get_shows_confirmation(self):
        """Test that delete GET shows confirmation page."""
        response = self.client.get(
            reverse('week_ten:task_delete', kwargs={'pk': self.task1.pk})
        )
        
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'week_ten/task_confirm_delete.html')
        self.assertContains(response, 'First Test Task')
    
    def test_task_delete_post_archives_task(self):
        """Test that delete POST archives the task (soft delete)."""
        response = self.client.post(
            reverse('week_ten:task_delete', kwargs={'pk': self.task1.pk})
        )
        
        # Check redirect
        self.assertEqual(response.status_code, 302)
        
        # Check task was archived (not deleted)
        self.task1.refresh_from_db()
        self.assertTrue(self.task1.is_archived)
    
    # =========================================================================
    # Toggle Status View Tests
    # =========================================================================
    
    def test_toggle_status_marks_complete(self):
        """Test toggling status from todo to done."""
        task = Task.objects.create(title='Toggle Test', status='todo')
        
        response = self.client.post(
            reverse('week_ten:toggle_status', kwargs={'pk': task.pk})
        )
        
        task.refresh_from_db()
        self.assertEqual(task.status, 'done')
    
    def test_toggle_status_marks_incomplete(self):
        """Test toggling status from done to todo."""
        task = Task.objects.create(title='Toggle Test', status='done')
        
        response = self.client.post(
            reverse('week_ten:toggle_status', kwargs={'pk': task.pk})
        )
        
        task.refresh_from_db()
        self.assertEqual(task.status, 'todo')
    
    # =========================================================================
    # Add Comment View Tests
    # =========================================================================
    
    def test_add_comment_success(self):
        """Test adding a comment successfully."""
        comment_count_before = TaskComment.objects.count()
        
        response = self.client.post(
            reverse('week_ten:add_comment', kwargs={'pk': self.task1.pk}),
            {'content': 'This is a new comment'}
        )
        
        # Check redirect back to task detail
        self.assertEqual(response.status_code, 302)
        
        # Check comment was created
        self.assertEqual(TaskComment.objects.count(), comment_count_before + 1)
    
    def test_add_comment_invalid(self):
        """Test adding an invalid comment."""
        comment_count_before = TaskComment.objects.count()
        
        response = self.client.post(
            reverse('week_ten:add_comment', kwargs={'pk': self.task1.pk}),
            {'content': ''}  # Empty content
        )
        
        # Comment should not be created
        self.assertEqual(TaskComment.objects.count(), comment_count_before)


class TaskViewPaginationTests(TestCase):
    """Tests for pagination in task list view."""
    
    @classmethod
    def setUpTestData(cls):
        """Create many tasks for pagination testing."""
        for i in range(25):
            Task.objects.create(title=f'Task {i}')
    
    def test_pagination_first_page(self):
        """Test that first page shows correct number of items."""
        response = self.client.get(reverse('week_ten:task_list'))
        
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['tasks']), 10)  # paginate_by = 10
    
    def test_pagination_second_page(self):
        """Test accessing second page."""
        response = self.client.get(
            reverse('week_ten:task_list'),
            {'page': 2}
        )
        
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['tasks']), 10)
    
    def test_pagination_last_page(self):
        """Test that last page shows remaining items."""
        response = self.client.get(
            reverse('week_ten:task_list'),
            {'page': 3}
        )
        
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['tasks']), 5)  # 25 total, 10+10+5


class QuickCreateViewTests(TestCase):
    """Tests for the AJAX quick create endpoint."""
    
    def test_quick_create_success(self):
        """Test successful quick task creation."""
        response = self.client.post(
            reverse('week_ten:quick_create'),
            {
                'title': 'Quick Task',
                'priority': 'high'
            }
        )
        
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data['success'])
        self.assertIn('Quick Task', data['message'])
    
    def test_quick_create_invalid(self):
        """Test quick create with invalid data."""
        response = self.client.post(
            reverse('week_ten:quick_create'),
            {
                'title': '',  # Empty title
                'priority': 'high'
            }
        )
        
        self.assertEqual(response.status_code, 400)
        data = response.json()
        self.assertFalse(data['success'])
        self.assertIn('errors', data)
    
    def test_quick_create_get_not_allowed(self):
        """Test that GET method is not allowed."""
        response = self.client.get(reverse('week_ten:quick_create'))
        
        self.assertEqual(response.status_code, 405)  # Method Not Allowed
