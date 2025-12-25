"""
Week 9: Data Visualization & Reports - Serializers

These serializers convert analytics data to JSON format for the API endpoints.
Unlike typical ModelSerializers, these primarily use regular Serializers
since analytics often return computed values rather than model instances.
"""

from rest_framework import serializers
from .models import ActivityLog, Category, Item, Sale


# =============================================================================
# MODEL SERIALIZERS
# =============================================================================

class ActivityLogSerializer(serializers.ModelSerializer):
    """Serializer for ActivityLog model instances."""
    user_name = serializers.CharField(source='user.username', read_only=True, default='Anonymous')
    action_display = serializers.CharField(source='get_action_type_display', read_only=True)
    
    class Meta:
        model = ActivityLog
        fields = ['id', 'user', 'user_name', 'action_type', 'action_display', 
                  'description', 'ip_address', 'created_at']
        read_only_fields = ['id', 'created_at']


class CategorySerializer(serializers.ModelSerializer):
    """Serializer for Category model with computed fields."""
    item_count = serializers.IntegerField(read_only=True, required=False)
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'color', 'created_at', 'item_count']
        read_only_fields = ['id', 'created_at']


class ItemSerializer(serializers.ModelSerializer):
    """Serializer for Item model with category details."""
    category_name = serializers.CharField(source='category.name', read_only=True)
    total_value = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)
    
    class Meta:
        model = Item
        fields = ['id', 'name', 'description', 'category', 'category_name',
                  'price', 'quantity', 'is_active', 'total_value', 'created_at']
        read_only_fields = ['id', 'created_at']


class SaleSerializer(serializers.ModelSerializer):
    """Serializer for Sale model with item details."""
    item_name = serializers.CharField(source='item.name', read_only=True)
    category_name = serializers.CharField(source='item.category.name', read_only=True)
    
    class Meta:
        model = Sale
        fields = ['id', 'item', 'item_name', 'category_name', 'quantity',
                  'unit_price', 'total_amount', 'sold_at']
        read_only_fields = ['id', 'total_amount', 'sold_at']


# =============================================================================
# ANALYTICS SERIALIZERS (For computed data)
# =============================================================================

class ActivitySummarySerializer(serializers.Serializer):
    """Serializer for activity summary statistics."""
    total_activities = serializers.IntegerField()
    unique_users = serializers.IntegerField()
    unique_action_types = serializers.IntegerField()


class ActivityByTypeSerializer(serializers.Serializer):
    """Serializer for activity counts by type."""
    action_type = serializers.CharField()
    count = serializers.IntegerField()


class DailyActivitySerializer(serializers.Serializer):
    """Serializer for daily activity data."""
    date = serializers.DateTimeField()
    count = serializers.IntegerField()


class MonthlyActivitySerializer(serializers.Serializer):
    """Serializer for monthly activity data."""
    month = serializers.DateTimeField()
    count = serializers.IntegerField()


class HourlyActivitySerializer(serializers.Serializer):
    """Serializer for hourly activity patterns."""
    hour = serializers.IntegerField()
    count = serializers.IntegerField()


class UserActivityRankingSerializer(serializers.Serializer):
    """Serializer for user activity ranking."""
    user__id = serializers.IntegerField()
    user__username = serializers.CharField()
    activity_count = serializers.IntegerField()
    unique_actions = serializers.IntegerField()


class CategoryDistributionSerializer(serializers.Serializer):
    """Serializer for category distribution data."""
    id = serializers.IntegerField()
    name = serializers.CharField()
    color = serializers.CharField()
    item_count = serializers.IntegerField()
    total_quantity = serializers.IntegerField()
    total_value = serializers.DecimalField(max_digits=12, decimal_places=2)
    avg_price = serializers.DecimalField(max_digits=10, decimal_places=2)


class CategorySummarySerializer(serializers.Serializer):
    """Serializer for category and item summary statistics."""
    total_categories = serializers.IntegerField()
    total_items = serializers.IntegerField()
    active_items = serializers.IntegerField()
    total_quantity = serializers.IntegerField()
    total_inventory_value = serializers.DecimalField(max_digits=14, decimal_places=2)
    avg_price = serializers.DecimalField(max_digits=10, decimal_places=2)
    max_price = serializers.DecimalField(max_digits=10, decimal_places=2)
    min_price = serializers.DecimalField(max_digits=10, decimal_places=2)


class ItemStatusSerializer(serializers.Serializer):
    """Serializer for item status breakdown."""
    active_count = serializers.IntegerField()
    inactive_count = serializers.IntegerField()
    total_count = serializers.IntegerField()


class PriceRangeSerializer(serializers.Serializer):
    """Serializer for price range distribution."""
    budget = serializers.IntegerField(help_text="Items under $50")
    mid_range = serializers.IntegerField(help_text="Items $50-$200")
    premium = serializers.IntegerField(help_text="Items $200-$500")
    luxury = serializers.IntegerField(help_text="Items over $500")


class SalesSummarySerializer(serializers.Serializer):
    """Serializer for sales summary statistics."""
    total_sales = serializers.IntegerField()
    total_revenue = serializers.DecimalField(max_digits=14, decimal_places=2)
    total_units_sold = serializers.IntegerField()
    avg_sale_amount = serializers.DecimalField(max_digits=10, decimal_places=2)
    max_sale = serializers.DecimalField(max_digits=10, decimal_places=2)


class DailySalesSerializer(serializers.Serializer):
    """Serializer for daily sales data."""
    date = serializers.DateTimeField()
    transaction_count = serializers.IntegerField()
    total_revenue = serializers.DecimalField(max_digits=14, decimal_places=2)
    units_sold = serializers.IntegerField()


class MonthlySalesSerializer(serializers.Serializer):
    """Serializer for monthly sales data."""
    month = serializers.DateTimeField()
    transaction_count = serializers.IntegerField()
    total_revenue = serializers.DecimalField(max_digits=14, decimal_places=2)
    units_sold = serializers.IntegerField()


class SalesByCategorySerializer(serializers.Serializer):
    """Serializer for sales by category."""
    item__category__name = serializers.CharField()
    item__category__color = serializers.CharField()
    transaction_count = serializers.IntegerField()
    total_revenue = serializers.DecimalField(max_digits=14, decimal_places=2)
    units_sold = serializers.IntegerField()
    avg_sale = serializers.DecimalField(max_digits=10, decimal_places=2)


class TopSellingItemSerializer(serializers.Serializer):
    """Serializer for top selling items."""
    item__id = serializers.IntegerField()
    item__name = serializers.CharField()
    item__category__name = serializers.CharField()
    transaction_count = serializers.IntegerField()
    total_revenue = serializers.DecimalField(max_digits=14, decimal_places=2)
    units_sold = serializers.IntegerField()


class EnrollmentSummarySerializer(serializers.Serializer):
    """Serializer for enrollment statistics."""
    total_students = serializers.IntegerField()
    total_courses = serializers.IntegerField()
    total_enrollments = serializers.IntegerField()
    avg_students_per_course = serializers.DecimalField(max_digits=5, decimal_places=2)


class EnrollmentByCourseSerializer(serializers.Serializer):
    """Serializer for enrollment by course."""
    id = serializers.IntegerField()
    title = serializers.CharField()
    enrollment_count = serializers.IntegerField()


class StudentAgeDistributionSerializer(serializers.Serializer):
    """Serializer for student age distribution."""
    under_20 = serializers.IntegerField()
    age_20_25 = serializers.IntegerField()
    age_26_30 = serializers.IntegerField()
    over_30 = serializers.IntegerField()
    unknown = serializers.IntegerField()


# =============================================================================
# DASHBOARD SERIALIZERS
# =============================================================================

class ActivityKPISerializer(serializers.Serializer):
    """Serializer for activity KPIs."""
    today = serializers.IntegerField()
    this_month = serializers.IntegerField()
    total = serializers.IntegerField()


class DashboardKPISerializer(serializers.Serializer):
    """Serializer for complete dashboard KPIs."""
    activity = ActivityKPISerializer()
    sales = SalesSummarySerializer()
    inventory = CategorySummarySerializer()
    enrollments = EnrollmentSummarySerializer()
