"""
Week 10: API Tests

This module demonstrates testing Django REST Framework API endpoints.
Tests verify JSON responses, status codes, and API behavior.
"""

from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from datetime import date, timedelta
import json

from week_ten.models import Task, TaskComment


class TaskAPITests(APITestCase):
    """
    Tests for Task API endpoints.
    
    These tests demonstrate:
    - Testing list endpoints
    - Testing create endpoints
    - Testing retrieve endpoints
    - Testing update endpoints
    - Testing delete endpoints
    - Validating JSON response structure
    - Testing error responses
    """
    
    @classmethod
    def setUpTestData(cls):
        """Set up test data for the entire test class."""
        cls.user = User.objects.create_user(
            username='apiuser',
            password='testpass123'
        )
    
    def setUp(self):
        """Set up for each test - runs before each test method."""
        self.client = APIClient()
        # Authenticate for tests that need it
        self.client.force_authenticate(user=self.user)
        # Create fresh tasks for each test to avoid interference
        self.task1 = Task.objects.create(
            title='API Test Task 1',
            description='First test task for API',
            priority='high',
            status='todo'
        )
        self.task2 = Task.objects.create(
            title='API Test Task 2',
            priority='low',
            status='done'
        )
    
    def tearDown(self):
        """Clean up after each test."""
        Task.objects.all().delete()
    
    # =========================================================================
    # List Endpoint Tests
    # =========================================================================
    
    def test_list_tasks(self):
        """Test GET /week10/api/tasks/ returns task list."""
        url = reverse('week_ten:api-task-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Handle paginated response
        results = response.data.get('results', response.data)
        self.assertEqual(len(results), 2)
    
    def test_list_tasks_json_structure(self):
        """Test that list response has correct JSON structure."""
        url = reverse('week_ten:api-task-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Handle paginated response
        results = response.data.get('results', response.data)
        self.assertGreater(len(results), 0)
        
        # Check first task has expected fields
        task_data = results[0]
        expected_fields = ['id', 'title', 'priority', 'status', 'due_date', 'is_overdue', 'created_at']
        
        for field in expected_fields:
            self.assertIn(field, task_data)
    
    def test_list_excludes_archived_tasks(self):
        """Test that archived tasks are excluded from list."""
        Task.objects.create(title='Archived', is_archived=True)
        
        url = reverse('week_ten:api-task-list')
        response = self.client.get(url)
        
        # Handle paginated response
        results = response.data.get('results', response.data)
        titles = [task['title'] for task in results]
        self.assertNotIn('Archived', titles)
    
    # =========================================================================
    # Create Endpoint Tests
    # =========================================================================
    
    def test_create_task_valid_data(self):
        """Test POST /week10/api/tasks/ creates a new task."""
        url = reverse('week_ten:api-task-list')
        data = {
            'title': 'New API Task',
            'description': 'Created via API',
            'priority': 'medium',
            'status': 'todo'
        }
        
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['title'], 'New API Task')
        self.assertTrue(Task.objects.filter(title='New API Task').exists())
    
    def test_create_task_missing_title(self):
        """Test that missing title returns 400 error."""
        url = reverse('week_ten:api-task-list')
        data = {
            'description': 'No title provided',
            'priority': 'medium',
            'status': 'todo'
        }
        
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('title', response.data)
    
    def test_create_task_title_too_short(self):
        """Test that short title returns validation error."""
        url = reverse('week_ten:api-task-list')
        data = {
            'title': 'AB',  # Too short
            'priority': 'medium',
            'status': 'todo'
        }
        
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('title', response.data)
    
    def test_create_urgent_task_without_due_date(self):
        """Test that urgent task without due date returns validation error."""
        url = reverse('week_ten:api-task-list')
        data = {
            'title': 'Urgent Task No Date',
            'priority': 'urgent',
            'status': 'todo'
            # No due_date
        }
        
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('due_date', response.data)
    
    def test_create_task_with_all_fields(self):
        """Test creating task with all fields."""
        url = reverse('week_ten:api-task-list')
        tomorrow = (date.today() + timedelta(days=1)).isoformat()
        data = {
            'title': 'Complete Task',
            'description': 'Full description here',
            'priority': 'urgent',
            'status': 'in_progress',
            'due_date': tomorrow
        }
        
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['priority'], 'urgent')
        self.assertEqual(response.data['due_date'], tomorrow)
    
    # =========================================================================
    # Retrieve Endpoint Tests
    # =========================================================================
    
    def test_retrieve_task(self):
        """Test GET /week10/api/tasks/<id>/ returns task details."""
        url = reverse('week_ten:api-task-detail', kwargs={'pk': self.task1.pk})
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'API Test Task 1')
        self.assertEqual(response.data['priority'], 'high')
    
    def test_retrieve_task_json_structure(self):
        """Test that detail response has correct JSON structure."""
        url = reverse('week_ten:api-task-detail', kwargs={'pk': self.task1.pk})
        response = self.client.get(url)
        
        expected_fields = [
            'id', 'title', 'description', 'priority', 'status',
            'due_date', 'is_overdue', 'created_at', 'updated_at'
        ]
        
        for field in expected_fields:
            self.assertIn(field, response.data)
    
    def test_retrieve_nonexistent_task(self):
        """Test that retrieving nonexistent task returns 404."""
        url = reverse('week_ten:api-task-detail', kwargs={'pk': 99999})
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
    
    # =========================================================================
    # Update Endpoint Tests
    # =========================================================================
    
    def test_update_task_put(self):
        """Test PUT /week10/api/tasks/<id>/ updates task."""
        url = reverse('week_ten:api-task-detail', kwargs={'pk': self.task1.pk})
        data = {
            'title': 'Updated Title',
            'description': 'Updated description',
            'priority': 'low',
            'status': 'done'
        }
        
        response = self.client.put(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Updated Title')
        
        self.task1.refresh_from_db()
        self.assertEqual(self.task1.title, 'Updated Title')
    
    def test_update_task_patch(self):
        """Test PATCH /week10/api/tasks/<id>/ partially updates task."""
        url = reverse('week_ten:api-task-detail', kwargs={'pk': self.task1.pk})
        data = {
            'priority': 'urgent',
            'due_date': (date.today() + timedelta(days=1)).isoformat()
        }
        
        response = self.client.patch(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['priority'], 'urgent')
        
        # Title should remain unchanged
        self.assertEqual(response.data['title'], 'API Test Task 1')
    
    # =========================================================================
    # Delete Endpoint Tests
    # =========================================================================
    
    def test_delete_task_soft_deletes(self):
        """Test DELETE /week10/api/tasks/<id>/ soft deletes (archives) task."""
        task = Task.objects.create(title='To Delete')
        url = reverse('week_ten:api-task-detail', kwargs={'pk': task.pk})
        
        response = self.client.delete(url)
        
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        
        # Task should still exist but be archived
        task.refresh_from_db()
        self.assertTrue(task.is_archived)
    
    # =========================================================================
    # Custom Action Tests
    # =========================================================================
    
    def test_complete_action(self):
        """Test POST /week10/api/tasks/<id>/complete/ marks task complete."""
        task = Task.objects.create(title='To Complete', status='in_progress')
        url = reverse('week_ten:api-task-complete', kwargs={'pk': task.pk})
        
        response = self.client.post(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        task.refresh_from_db()
        self.assertEqual(task.status, 'done')
    
    def test_summary_action(self):
        """Test GET /week10/api/tasks/summary/ returns statistics."""
        url = reverse('week_ten:api-task-summary')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('total_tasks', response.data)
        self.assertIn('by_status', response.data)
        self.assertIn('by_priority', response.data)


class TaskStatsAPITests(APITestCase):
    """Tests for the task stats API endpoint."""
    
    @classmethod
    def setUpTestData(cls):
        # Create tasks with different statuses
        Task.objects.create(title='Task 1', status='todo')
        Task.objects.create(title='Task 2', status='todo')
        Task.objects.create(title='Task 3', status='done')
        Task.objects.create(
            title='Overdue Task',
            status='todo',
            due_date=date.today() - timedelta(days=1)
        )
    
    def test_stats_endpoint(self):
        """Test GET /week10/api/stats/ returns correct statistics."""
        url = reverse('week_ten:api_stats')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['total'], 4)
        self.assertEqual(response.data['completed'], 1)
        self.assertEqual(response.data['pending'], 3)
        self.assertEqual(response.data['overdue'], 1)
    
    def test_stats_json_structure(self):
        """Test that stats response has correct JSON structure."""
        url = reverse('week_ten:api_stats')
        response = self.client.get(url)
        
        expected_keys = ['total', 'completed', 'pending', 'overdue']
        
        for key in expected_keys:
            self.assertIn(key, response.data)
            self.assertIsInstance(response.data[key], int)


class APIErrorHandlingTests(APITestCase):
    """Tests for API error handling."""
    
    def setUp(self):
        """Set up for each test."""
        self.user = User.objects.create_user(
            username='erroruser',
            password='testpass123'
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
    
    def test_invalid_json_returns_400(self):
        """Test that invalid JSON returns 400 error."""
        url = reverse('week_ten:api-task-list')
        
        # Send invalid JSON
        response = self.client.post(
            url,
            'not valid json',
            content_type='application/json'
        )
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_method_not_allowed(self):
        """Test that unsupported methods return 405."""
        url = reverse('week_ten:api_stats')
        
        # Stats endpoint only supports GET
        response = self.client.post(url, {})
        
        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)
