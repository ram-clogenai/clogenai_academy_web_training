from django.contrib import admin
from .models import ChatHistory, AIUsageLog


@admin.register(ChatHistory)
class ChatHistoryAdmin(admin.ModelAdmin):
    """Admin configuration for ChatHistory model."""
    list_display = ('id', 'user', 'short_message', 'created_at')
    list_filter = ('created_at', 'user')
    search_fields = ('user_message', 'ai_response')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)

    def short_message(self, obj):
        """Display truncated user message."""
        return obj.user_message[:50] + '...' if len(obj.user_message) > 50 else obj.user_message
    short_message.short_description = 'User Message'


@admin.register(AIUsageLog)
class AIUsageLogAdmin(admin.ModelAdmin):
    """Admin configuration for AIUsageLog model."""
    list_display = ('id', 'endpoint', 'user', 'status', 'tokens_used', 'response_time_ms', 'created_at')
    list_filter = ('endpoint', 'status', 'created_at')
    search_fields = ('endpoint', 'error_message')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)
