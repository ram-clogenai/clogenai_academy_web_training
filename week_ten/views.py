"""
Week 10: Views for Testing & Debugging Demo

This module contains views for the Task Management CRUD application.
These views demonstrate various Django patterns and are designed to be tested.
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse, reverse_lazy
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
)
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.db.models import Q, Count
from django.core.paginator import Paginator

from .models import Task, TaskComment
from .forms import TaskForm, TaskFilterForm, TaskCommentForm, QuickTaskForm


class HomeView(TemplateView):
    """Week 10 landing page - overview of testing concepts."""
    template_name = 'week_ten/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Week 10: Testing & Debugging'
        
        # Get task statistics for the dashboard
        context['total_tasks'] = Task.objects.filter(is_archived=False).count()
        context['completed_tasks'] = Task.objects.filter(status='done', is_archived=False).count()
        context['pending_tasks'] = Task.objects.exclude(status='done').filter(is_archived=False).count()
        
        # Task breakdown by status
        context['status_breakdown'] = Task.objects.filter(is_archived=False).values('status').annotate(
            count=Count('id')
        ).order_by('status')
        
        return context


class TaskListView(ListView):
    """
    List view for tasks with filtering and pagination.
    
    GET /week10/tasks/
    
    Features:
    - Pagination (10 items per page)
    - Filtering by status, priority, search
    - Sorting options
    """
    model = Task
    template_name = 'week_ten/task_list.html'
    context_object_name = 'tasks'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = Task.objects.filter(is_archived=False)
        
        # Apply filters from GET parameters
        search = self.request.GET.get('search', '').strip()
        priority = self.request.GET.get('priority', '')
        status = self.request.GET.get('status', '')
        show_archived = self.request.GET.get('show_archived', '')
        
        if show_archived:
            queryset = Task.objects.all()
        
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) | Q(description__icontains=search)
            )
        
        if priority:
            queryset = queryset.filter(priority=priority)
        
        if status:
            queryset = queryset.filter(status=status)
        
        return queryset.order_by('-created_at')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filter_form'] = TaskFilterForm(self.request.GET)
        context['page_title'] = 'Task List'
        return context


class TaskDetailView(DetailView):
    """
    Detail view for a single task.
    
    GET /week10/tasks/<pk>/
    """
    model = Task
    template_name = 'week_ten/task_detail.html'
    context_object_name = 'task'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comment_form'] = TaskCommentForm()
        context['comments'] = self.object.comments.all()
        context['page_title'] = f'Task: {self.object.title}'
        return context


class TaskCreateView(CreateView):
    """
    Create view for new tasks.
    
    GET /week10/tasks/create/ - Display form
    POST /week10/tasks/create/ - Process form submission
    """
    model = Task
    form_class = TaskForm
    template_name = 'week_ten/task_form.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Create Task'
        context['submit_text'] = 'Create Task'
        return context
    
    def form_valid(self, form):
        # Set the creator if user is authenticated
        if self.request.user.is_authenticated:
            form.instance.created_by = self.request.user
        
        messages.success(self.request, f'Task "{form.instance.title}" created successfully!')
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(self.request, 'Please correct the errors below.')
        return super().form_invalid(form)
    
    def get_success_url(self):
        return reverse('week_ten:task_list')


class TaskUpdateView(UpdateView):
    """
    Update view for existing tasks.
    
    GET /week10/tasks/<pk>/edit/ - Display form with existing data
    POST /week10/tasks/<pk>/edit/ - Process form submission
    """
    model = Task
    form_class = TaskForm
    template_name = 'week_ten/task_form.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = f'Edit Task: {self.object.title}'
        context['submit_text'] = 'Update Task'
        return context
    
    def form_valid(self, form):
        messages.success(self.request, f'Task "{form.instance.title}" updated successfully!')
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(self.request, 'Please correct the errors below.')
        return super().form_invalid(form)
    
    def get_success_url(self):
        return reverse('week_ten:task_detail', kwargs={'pk': self.object.pk})


class TaskDeleteView(DeleteView):
    """
    Delete view for tasks (soft delete - archives the task).
    
    GET /week10/tasks/<pk>/delete/ - Display confirmation
    POST /week10/tasks/<pk>/delete/ - Process deletion
    """
    model = Task
    template_name = 'week_ten/task_confirm_delete.html'
    success_url = reverse_lazy('week_ten:task_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = f'Delete Task: {self.object.title}'
        return context
    
    def form_valid(self, form):
        # Soft delete - archive instead of actual deletion
        task = self.get_object()
        task.is_archived = True
        task.save()
        messages.success(self.request, f'Task "{task.title}" has been archived.')
        return redirect(self.success_url)


def add_comment(request, pk):
    """
    Add a comment to a task.
    
    POST /week10/tasks/<pk>/comment/
    """
    task = get_object_or_404(Task, pk=pk)
    
    if request.method == 'POST':
        form = TaskCommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.task = task
            if request.user.is_authenticated:
                comment.author = request.user
            comment.save()
            messages.success(request, 'Comment added successfully!')
        else:
            messages.error(request, 'Failed to add comment.')
    
    return redirect('week_ten:task_detail', pk=pk)


@require_http_methods(["POST"])
def quick_create_task(request):
    """
    AJAX endpoint for quick task creation.
    
    POST /week10/tasks/quick-create/
    
    Returns JSON response.
    """
    form = QuickTaskForm(request.POST)
    
    if form.is_valid():
        task = Task.objects.create(
            title=form.cleaned_data['title'],
            priority=form.cleaned_data['priority'],
            created_by=request.user if request.user.is_authenticated else None
        )
        return JsonResponse({
            'success': True,
            'message': f'Task "{task.title}" created!',
            'task': {
                'id': task.pk,
                'title': task.title,
                'priority': task.priority,
            }
        })
    else:
        return JsonResponse({
            'success': False,
            'errors': form.errors
        }, status=400)


@require_http_methods(["POST"])
def toggle_task_status(request, pk):
    """
    Toggle task status (mark as done/undone).
    
    POST /week10/tasks/<pk>/toggle/
    """
    task = get_object_or_404(Task, pk=pk)
    
    if task.status == 'done':
        task.status = 'todo'
        message = f'Task "{task.title}" marked as To Do.'
    else:
        task.status = 'done'
        message = f'Task "{task.title}" marked as Done!'
    
    task.save()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'message': message,
            'new_status': task.status
        })
    
    messages.success(request, message)
    return redirect('week_ten:task_list')


# =============================================================================
# API Views for Testing DRF
# =============================================================================

from rest_framework import viewsets, status
from rest_framework.decorators import api_view, action
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import TaskSerializer, TaskListSerializer, TaskCommentSerializer


class TaskViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Task CRUD operations via API.
    
    Endpoints:
    - GET /week10/api/tasks/ - List tasks
    - POST /week10/api/tasks/ - Create task
    - GET /week10/api/tasks/<pk>/ - Get task details
    - PUT /week10/api/tasks/<pk>/ - Update task
    - DELETE /week10/api/tasks/<pk>/ - Delete task
    """
    queryset = Task.objects.filter(is_archived=False)
    
    def get_serializer_class(self):
        if self.action == 'list':
            return TaskListSerializer
        return TaskSerializer
    
    def perform_create(self, serializer):
        if self.request.user.is_authenticated:
            serializer.save(created_by=self.request.user)
        else:
            serializer.save()
    
    def perform_destroy(self, instance):
        # Soft delete
        instance.is_archived = True
        instance.save()
    
    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        """Mark task as complete."""
        task = self.get_object()
        task.mark_complete()
        return Response({'status': 'task marked as complete'})
    
    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Get task summary statistics."""
        total = Task.objects.filter(is_archived=False).count()
        by_status = Task.objects.filter(is_archived=False).values('status').annotate(
            count=Count('id')
        )
        by_priority = Task.objects.filter(is_archived=False).values('priority').annotate(
            count=Count('id')
        )
        
        return Response({
            'total_tasks': total,
            'by_status': list(by_status),
            'by_priority': list(by_priority)
        })


@api_view(['GET'])
def api_task_stats(request):
    """
    API endpoint for task statistics.
    
    GET /week10/api/stats/
    """
    stats = {
        'total': Task.objects.filter(is_archived=False).count(),
        'completed': Task.objects.filter(status='done', is_archived=False).count(),
        'pending': Task.objects.exclude(status='done').filter(is_archived=False).count(),
        'overdue': sum(1 for t in Task.objects.filter(is_archived=False) if t.is_overdue),
    }
    return Response(stats)


# =============================================================================
# Debugging Demo Views (Intentionally Buggy for Learning)
# =============================================================================

def debugging_demo(request):
    """
    Landing page for debugging exercises.
    """
    return render(request, 'week_ten/debugging_demo.html', {
        'page_title': 'Debugging Lab'
    })
