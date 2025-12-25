"""
Week 10: Serializers for Testing & Debugging Demo

These serializers are used for API testing demonstrations.
"""

from rest_framework import serializers
from .models import Task, TaskComment


class TaskSerializer(serializers.ModelSerializer):
    """
    Full Task serializer for create/update operations.
    """
    is_overdue = serializers.ReadOnlyField()
    created_by_name = serializers.CharField(
        source='created_by.username', 
        read_only=True,
        default='Anonymous'
    )
    assigned_to_name = serializers.CharField(
        source='assigned_to.username', 
        read_only=True,
        default=None
    )
    
    class Meta:
        model = Task
        fields = [
            'id', 'title', 'description', 'priority', 'status',
            'due_date', 'assigned_to', 'assigned_to_name',
            'created_by', 'created_by_name', 'is_overdue',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'created_by']
    
    def validate_title(self, value):
        """Validate title is not empty and meets length requirements."""
        value = value.strip()
        if not value:
            raise serializers.ValidationError('Title is required.')
        if len(value) < 3:
            raise serializers.ValidationError('Title must be at least 3 characters.')
        return value
    
    def validate(self, data):
        """Cross-field validation."""
        # Urgent tasks should have a due date
        if data.get('priority') == 'urgent' and not data.get('due_date'):
            raise serializers.ValidationError({
                'due_date': 'Urgent tasks should have a due date.'
            })
        return data


class TaskListSerializer(serializers.ModelSerializer):
    """
    Simplified Task serializer for list views.
    """
    is_overdue = serializers.ReadOnlyField()
    
    class Meta:
        model = Task
        fields = ['id', 'title', 'priority', 'status', 'due_date', 'is_overdue', 'created_at']


class TaskCommentSerializer(serializers.ModelSerializer):
    """
    Serializer for TaskComment model.
    """
    author_name = serializers.CharField(
        source='author.username',
        read_only=True,
        default='Anonymous'
    )
    
    class Meta:
        model = TaskComment
        fields = ['id', 'task', 'author', 'author_name', 'content', 'created_at']
        read_only_fields = ['id', 'created_at', 'author']
    
    def validate_content(self, value):
        """Validate comment content."""
        value = value.strip()
        if not value:
            raise serializers.ValidationError('Comment cannot be empty.')
        if len(value) < 2:
            raise serializers.ValidationError('Comment must be at least 2 characters.')
        return value
