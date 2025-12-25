"""
Week 9: Data Visualization & Reports - Analytics Service

This module contains helper functions for generating analytics data using
Django ORM aggregation methods. These functions demonstrate:

- aggregate() for single-value calculations
- annotate() for adding computed fields to querysets
- values() for GROUP BY operations
- TruncDay, TruncMonth, TruncYear for date-based grouping
- Case/When for conditional aggregations
- Count, Sum, Avg, Max, Min for statistical calculations
"""

from datetime import datetime, timedelta
from decimal import Decimal

from django.db.models import (
    Count, Sum, Avg, Max, Min, F, Q,
    Case, When, Value, IntegerField, DecimalField
)
from django.db.models.functions import (
    TruncDay, TruncWeek, TruncMonth, TruncYear,
    ExtractHour, ExtractWeekDay, Coalesce
)
from django.utils import timezone
from django.contrib.auth.models import User

from .models import ActivityLog, Category, Item, Sale
from week_three.models import Student, Course, Enrollment


# =============================================================================
# ACTIVITY LOG ANALYTICS
# =============================================================================

def get_activity_summary():
    """
    Get overall activity summary statistics.
    
    Demonstrates:
    - aggregate() for calculating totals
    - Count() for counting records
    - distinct=True for unique counts
    
    Returns:
        dict: Summary statistics
    """
    stats = ActivityLog.objects.aggregate(
        total_activities=Count('id'),
        unique_users=Count('user', distinct=True),
        unique_action_types=Count('action_type', distinct=True),
    )
    return stats


def get_activity_by_type():
    """
    Get activity counts grouped by action type.
    
    Demonstrates:
    - values() for GROUP BY
    - annotate() for adding counts per group
    - order_by() for sorting results
    
    Returns:
        QuerySet: Action types with counts
    """
    return (
        ActivityLog.objects
        .values('action_type')
        .annotate(count=Count('id'))
        .order_by('-count')
    )


def get_daily_activity(days=30):
    """
    Get daily activity counts for the last N days.
    
    Demonstrates:
    - TruncDay() for grouping by date
    - filter() with date ranges
    - annotate() with Count
    
    Args:
        days: Number of days to look back
        
    Returns:
        QuerySet: Daily activity counts
    """
    start_date = timezone.now() - timedelta(days=days)
    
    return (
        ActivityLog.objects
        .filter(created_at__gte=start_date)
        .annotate(date=TruncDay('created_at'))
        .values('date')
        .annotate(count=Count('id'))
        .order_by('date')
    )


def get_monthly_activity(months=12):
    """
    Get monthly activity counts.
    
    Demonstrates:
    - TruncMonth() for monthly grouping
    - Date calculations
    
    Args:
        months: Number of months to look back
        
    Returns:
        QuerySet: Monthly activity counts
    """
    start_date = timezone.now() - timedelta(days=months * 30)
    
    return (
        ActivityLog.objects
        .filter(created_at__gte=start_date)
        .annotate(month=TruncMonth('created_at'))
        .values('month')
        .annotate(count=Count('id'))
        .order_by('month')
    )


def get_hourly_activity_pattern():
    """
    Get activity patterns by hour of day.
    
    Demonstrates:
    - ExtractHour() for extracting hour from datetime
    - Pattern analysis
    
    Returns:
        QuerySet: Activity counts by hour
    """
    return (
        ActivityLog.objects
        .annotate(hour=ExtractHour('created_at'))
        .values('hour')
        .annotate(count=Count('id'))
        .order_by('hour')
    )


def get_user_activity_ranking(limit=10):
    """
    Get most active users.
    
    Demonstrates:
    - Multiple annotations
    - Ordering by computed values
    - Limiting results
    
    Args:
        limit: Number of top users to return
        
    Returns:
        QuerySet: Top users by activity count
    """
    return (
        ActivityLog.objects
        .exclude(user__isnull=True)
        .values('user__username', 'user__id')
        .annotate(
            activity_count=Count('id'),
            unique_actions=Count('action_type', distinct=True)
        )
        .order_by('-activity_count')[:limit]
    )


# =============================================================================
# CATEGORY & ITEM ANALYTICS
# =============================================================================

def get_category_distribution():
    """
    Get item distribution across categories.
    
    Demonstrates:
    - values() with related field annotations
    - Count per category
    - Including category metadata (color)
    
    Returns:
        QuerySet: Categories with item counts and total values
    """
    return (
        Category.objects
        .annotate(
            item_count=Count('items'),
            total_quantity=Coalesce(Sum('items__quantity'), 0),
            total_value=Coalesce(
                Sum(F('items__price') * F('items__quantity')),
                Decimal('0')
            ),
            avg_price=Coalesce(Avg('items__price'), Decimal('0'))
        )
        .values('id', 'name', 'color', 'item_count', 'total_quantity', 'total_value', 'avg_price')
        .order_by('-item_count')
    )


def get_category_summary():
    """
    Get overall category and item statistics.
    
    Demonstrates:
    - aggregate() for global statistics
    - Multiple aggregation functions
    
    Returns:
        dict: Summary statistics
    """
    category_stats = Category.objects.aggregate(
        total_categories=Count('id')
    )
    
    item_stats = Item.objects.aggregate(
        total_items=Count('id'),
        active_items=Count('id', filter=Q(is_active=True)),
        total_quantity=Coalesce(Sum('quantity'), 0),
        total_inventory_value=Coalesce(
            Sum(F('price') * F('quantity')),
            Decimal('0')
        ),
        avg_price=Coalesce(Avg('price'), Decimal('0')),
        max_price=Coalesce(Max('price'), Decimal('0')),
        min_price=Coalesce(Min('price'), Decimal('0')),
    )
    
    return {**category_stats, **item_stats}


def get_items_by_status():
    """
    Get item counts by active/inactive status.
    
    Demonstrates:
    - Case/When for conditional counting
    - Conditional aggregation
    
    Returns:
        dict: Status counts
    """
    return Item.objects.aggregate(
        active_count=Count(
            Case(When(is_active=True, then=1), output_field=IntegerField())
        ),
        inactive_count=Count(
            Case(When(is_active=False, then=1), output_field=IntegerField())
        ),
        total_count=Count('id')
    )


def get_price_ranges():
    """
    Get item distribution by price ranges.
    
    Demonstrates:
    - Case/When for custom grouping
    - Range-based categorization
    
    Returns:
        dict: Items grouped by price range
    """
    return Item.objects.aggregate(
        budget=Count(
            Case(When(price__lt=50, then=1), output_field=IntegerField())
        ),
        mid_range=Count(
            Case(When(price__gte=50, price__lt=200, then=1), output_field=IntegerField())
        ),
        premium=Count(
            Case(When(price__gte=200, price__lt=500, then=1), output_field=IntegerField())
        ),
        luxury=Count(
            Case(When(price__gte=500, then=1), output_field=IntegerField())
        )
    )


def get_items_created_monthly(months=12):
    """
    Get monthly item creation trend.
    
    Demonstrates:
    - TruncMonth for monthly grouping
    - Trend analysis
    
    Args:
        months: Number of months to look back
        
    Returns:
        QuerySet: Monthly item creation counts
    """
    start_date = timezone.now() - timedelta(days=months * 30)
    
    return (
        Item.objects
        .filter(created_at__gte=start_date)
        .annotate(month=TruncMonth('created_at'))
        .values('month')
        .annotate(
            count=Count('id'),
            total_value=Sum(F('price') * F('quantity'))
        )
        .order_by('month')
    )


# =============================================================================
# SALES ANALYTICS
# =============================================================================

def get_sales_summary():
    """
    Get overall sales statistics.
    
    Demonstrates:
    - aggregate() for sales totals
    - Multiple aggregation functions
    
    Returns:
        dict: Sales summary statistics
    """
    return Sale.objects.aggregate(
        total_sales=Count('id'),
        total_revenue=Coalesce(Sum('total_amount'), Decimal('0')),
        total_units_sold=Coalesce(Sum('quantity'), 0),
        avg_sale_amount=Coalesce(Avg('total_amount'), Decimal('0')),
        max_sale=Coalesce(Max('total_amount'), Decimal('0')),
    )


def get_daily_sales(days=30):
    """
    Get daily sales data.
    
    Demonstrates:
    - TruncDay for daily grouping
    - Revenue trend analysis
    
    Args:
        days: Number of days to look back
        
    Returns:
        QuerySet: Daily sales data
    """
    start_date = timezone.now() - timedelta(days=days)
    
    return (
        Sale.objects
        .filter(sold_at__gte=start_date)
        .annotate(date=TruncDay('sold_at'))
        .values('date')
        .annotate(
            transaction_count=Count('id'),
            total_revenue=Sum('total_amount'),
            units_sold=Sum('quantity')
        )
        .order_by('date')
    )


def get_monthly_sales(months=12):
    """
    Get monthly sales data.
    
    Args:
        months: Number of months to look back
        
    Returns:
        QuerySet: Monthly sales data
    """
    start_date = timezone.now() - timedelta(days=months * 30)
    
    return (
        Sale.objects
        .filter(sold_at__gte=start_date)
        .annotate(month=TruncMonth('sold_at'))
        .values('month')
        .annotate(
            transaction_count=Count('id'),
            total_revenue=Sum('total_amount'),
            units_sold=Sum('quantity')
        )
        .order_by('month')
    )


def get_sales_by_category():
    """
    Get sales data grouped by category.
    
    Demonstrates:
    - Nested relationship traversal
    - Category-based sales analysis
    
    Returns:
        QuerySet: Sales by category
    """
    return (
        Sale.objects
        .values('item__category__name', 'item__category__color')
        .annotate(
            transaction_count=Count('id'),
            total_revenue=Sum('total_amount'),
            units_sold=Sum('quantity'),
            avg_sale=Avg('total_amount')
        )
        .order_by('-total_revenue')
    )


def get_top_selling_items(limit=10):
    """
    Get top selling items by revenue.
    
    Args:
        limit: Number of items to return
        
    Returns:
        QuerySet: Top items by revenue
    """
    return (
        Sale.objects
        .values('item__id', 'item__name', 'item__category__name')
        .annotate(
            transaction_count=Count('id'),
            total_revenue=Sum('total_amount'),
            units_sold=Sum('quantity')
        )
        .order_by('-total_revenue')[:limit]
    )


# =============================================================================
# STUDENT/COURSE ANALYTICS (Using Week 3 Models)
# =============================================================================

def get_enrollment_summary():
    """
    Get enrollment statistics from Week 3 models.
    
    Demonstrates:
    - Using existing models for analytics
    - Cross-model aggregations
    
    Returns:
        dict: Enrollment summary
    """
    return {
        'total_students': Student.objects.count(),
        'total_courses': Course.objects.count(),
        'total_enrollments': Enrollment.objects.count(),
        'avg_students_per_course': Course.objects.annotate(
            student_count=Count('enrollment')
        ).aggregate(avg=Coalesce(Avg('student_count'), 0.0))['avg'],
    }


def get_enrollment_by_course():
    """
    Get enrollment counts per course.
    
    Returns:
        QuerySet: Courses with enrollment counts
    """
    return (
        Course.objects
        .annotate(enrollment_count=Count('enrollment'))
        .values('id', 'title', 'enrollment_count')
        .order_by('-enrollment_count')
    )


def get_monthly_enrollments(months=12):
    """
    Get monthly enrollment trends.
    
    Args:
        months: Number of months to look back
        
    Returns:
        QuerySet: Monthly enrollment counts
    """
    start_date = timezone.now().date() - timedelta(days=months * 30)
    
    return (
        Enrollment.objects
        .filter(enrolled_on__gte=start_date)
        .annotate(month=TruncMonth('enrolled_on'))
        .values('month')
        .annotate(count=Count('id'))
        .order_by('month')
    )


def get_student_age_distribution():
    """
    Get student distribution by age ranges.
    
    Demonstrates:
    - Case/When for age grouping
    - Statistical distribution
    
    Returns:
        dict: Age range counts
    """
    return Student.objects.aggregate(
        under_20=Count(
            Case(When(age__lt=20, then=1), output_field=IntegerField())
        ),
        age_20_25=Count(
            Case(When(age__gte=20, age__lte=25, then=1), output_field=IntegerField())
        ),
        age_26_30=Count(
            Case(When(age__gte=26, age__lte=30, then=1), output_field=IntegerField())
        ),
        over_30=Count(
            Case(When(age__gt=30, then=1), output_field=IntegerField())
        ),
        unknown=Count(
            Case(When(age__isnull=True, then=1), output_field=IntegerField())
        )
    )


# =============================================================================
# DASHBOARD KPI HELPERS
# =============================================================================

def get_dashboard_kpis():
    """
    Get all KPIs for the dashboard.
    
    Returns:
        dict: Dashboard KPI data
    """
    today = timezone.now().date()
    month_start = today.replace(day=1)
    
    # Get various statistics
    activity_today = ActivityLog.objects.filter(
        created_at__date=today
    ).count()
    
    activity_this_month = ActivityLog.objects.filter(
        created_at__date__gte=month_start
    ).count()
    
    sales_summary = get_sales_summary()
    category_summary = get_category_summary()
    enrollment_summary = get_enrollment_summary()
    
    return {
        'activity': {
            'today': activity_today,
            'this_month': activity_this_month,
            'total': ActivityLog.objects.count(),
        },
        'sales': sales_summary,
        'inventory': category_summary,
        'enrollments': enrollment_summary,
    }


def calculate_growth_rate(current, previous):
    """
    Calculate percentage growth rate.
    
    Args:
        current: Current period value
        previous: Previous period value
        
    Returns:
        float: Growth percentage
    """
    if previous == 0:
        return 100.0 if current > 0 else 0.0
    return round(((current - previous) / previous) * 100, 2)
