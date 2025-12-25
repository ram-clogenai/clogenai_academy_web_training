"""
Week 9: Data Visualization & Reports - Models

This module defines models for analytics and reporting demonstrations:
- ActivityLog: Tracks user activities for time-based analytics
- Category: Groups items for category-based reporting
- Item: Individual items with pricing for sales analytics
"""

from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class ActivityLog(models.Model):
    """
    Model to track user activities for analytics.
    
    Used for demonstrating:
    - Date-based aggregations (TruncDay, TruncMonth, TruncYear)
    - Action type grouping and counting
    - User activity patterns
    """
    
    ACTION_TYPES = [
        ('LOGIN', 'User Login'),
        ('LOGOUT', 'User Logout'),
        ('VIEW', 'Page View'),
        ('CREATE', 'Create Record'),
        ('UPDATE', 'Update Record'),
        ('DELETE', 'Delete Record'),
        ('DOWNLOAD', 'File Download'),
        ('UPLOAD', 'File Upload'),
        ('SEARCH', 'Search Query'),
        ('EXPORT', 'Data Export'),
    ]
    
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='activity_logs',
        null=True,
        blank=True,
        help_text='User who performed the action'
    )
    action_type = models.CharField(
        max_length=20, 
        choices=ACTION_TYPES,
        db_index=True,
        help_text='Type of action performed'
    )
    description = models.TextField(
        blank=True,
        help_text='Detailed description of the activity'
    )
    ip_address = models.GenericIPAddressField(
        null=True, 
        blank=True,
        help_text='IP address of the user'
    )
    created_at = models.DateTimeField(
        default=timezone.now,
        db_index=True,
        help_text='When the activity occurred'
    )
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Activity Log'
        verbose_name_plural = 'Activity Logs'
        indexes = [
            models.Index(fields=['action_type', 'created_at']),
            models.Index(fields=['user', 'created_at']),
        ]
    
    def __str__(self):
        user_str = self.user.username if self.user else 'Anonymous'
        return f"{user_str} - {self.get_action_type_display()} at {self.created_at}"


class Category(models.Model):
    """
    Model for item categories.
    
    Used for demonstrating:
    - Category-based aggregations
    - Group by operations
    - Distribution charts (pie/bar)
    """
    
    name = models.CharField(
        max_length=100, 
        unique=True,
        help_text='Category name'
    )
    description = models.TextField(
        blank=True,
        help_text='Category description'
    )
    color = models.CharField(
        max_length=7, 
        default='#3498db',
        help_text='Hex color code for charts (e.g., #3498db)'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Categories'
    
    def __str__(self):
        return self.name


class Item(models.Model):
    """
    Model for items/products.
    
    Used for demonstrating:
    - Sales and inventory analytics
    - Price aggregations (sum, avg, max, min)
    - Category distribution
    """
    
    name = models.CharField(
        max_length=200,
        help_text='Item name'
    )
    description = models.TextField(
        blank=True,
        help_text='Item description'
    )
    category = models.ForeignKey(
        Category, 
        on_delete=models.CASCADE, 
        related_name='items',
        help_text='Item category'
    )
    price = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        help_text='Item price'
    )
    quantity = models.PositiveIntegerField(
        default=0,
        help_text='Available quantity'
    )
    is_active = models.BooleanField(
        default=True,
        help_text='Is item available for sale?'
    )
    created_at = models.DateTimeField(
        default=timezone.now,
        db_index=True
    )
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['category', 'created_at']),
            models.Index(fields=['is_active', 'created_at']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.category.name})"
    
    @property
    def total_value(self):
        """Calculate total inventory value for this item."""
        return self.price * self.quantity


class Sale(models.Model):
    """
    Model for sales transactions.
    
    Used for demonstrating:
    - Revenue analytics
    - Daily/Monthly sales trends
    - Top products and categories
    """
    
    item = models.ForeignKey(
        Item,
        on_delete=models.CASCADE,
        related_name='sales',
        help_text='Item sold'
    )
    quantity = models.PositiveIntegerField(
        default=1,
        help_text='Quantity sold'
    )
    unit_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text='Price per unit at time of sale'
    )
    total_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        help_text='Total sale amount'
    )
    sold_at = models.DateTimeField(
        default=timezone.now,
        db_index=True,
        help_text='When the sale occurred'
    )
    
    class Meta:
        ordering = ['-sold_at']
        indexes = [
            models.Index(fields=['item', 'sold_at']),
            models.Index(fields=['sold_at']),
        ]
    
    def __str__(self):
        return f"Sale: {self.item.name} x{self.quantity} - ${self.total_amount}"
    
    def save(self, *args, **kwargs):
        """Auto-calculate total amount before saving."""
        if not self.total_amount:
            self.total_amount = self.unit_price * self.quantity
        super().save(*args, **kwargs)
