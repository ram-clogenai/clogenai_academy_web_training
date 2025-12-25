"""
Week 9: Data Visualization & Reports - Views

This module contains both:
1. Template views for rendering charts with Chart.js
2. API views for providing analytics data endpoints

The template views demonstrate how to integrate Chart.js directly
in Django templates, while API views show how to structure analytics
endpoints for frontend consumption.
"""

import csv
import json
from datetime import datetime, timedelta
from decimal import Decimal

from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.views import View
from django.views.generic import TemplateView
from django.utils import timezone
from django.db.models import Count, Sum, Avg

from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

from .models import ActivityLog, Category, Item, Sale
from .analytics import (
    get_activity_summary,
    get_activity_by_type,
    get_daily_activity,
    get_monthly_activity,
    get_hourly_activity_pattern,
    get_user_activity_ranking,
    get_category_distribution,
    get_category_summary,
    get_items_by_status,
    get_price_ranges,
    get_items_created_monthly,
    get_sales_summary,
    get_daily_sales,
    get_monthly_sales,
    get_sales_by_category,
    get_top_selling_items,
    get_enrollment_summary,
    get_enrollment_by_course,
    get_monthly_enrollments,
    get_student_age_distribution,
    get_dashboard_kpis,
)
from .serializers import (
    ActivitySummarySerializer,
    ActivityByTypeSerializer,
    DailyActivitySerializer,
    MonthlyActivitySerializer,
    CategoryDistributionSerializer,
    CategorySummarySerializer,
    SalesSummarySerializer,
    DailySalesSerializer,
    MonthlySalesSerializer,
    SalesByCategorySerializer,
    TopSellingItemSerializer,
    EnrollmentSummarySerializer,
    EnrollmentByCourseSerializer,
    StudentAgeDistributionSerializer,
    DashboardKPISerializer,
)


# =============================================================================
# TEMPLATE VIEWS (Django Templates with Chart.js)
# =============================================================================

class HomeView(TemplateView):
    """Week 9 landing page."""
    template_name = 'week_nine/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Week 9: Data Visualization & Reports'
        return context


class DashboardView(TemplateView):
    """
    Main dashboard with multiple charts and KPIs.
    
    This view demonstrates:
    - Passing analytics data to templates
    - Preparing data for Chart.js
    - KPI cards with statistics
    """
    template_name = 'week_nine/dashboard.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get KPIs
        kpis = get_dashboard_kpis()
        context['kpis'] = kpis
        
        # Activity by type (for pie chart)
        activity_by_type = list(get_activity_by_type())
        context['activity_by_type'] = json.dumps(activity_by_type)
        
        # Daily activity (for line chart)
        daily_activity = list(get_daily_activity(30))
        # Convert dates to strings for JSON
        for item in daily_activity:
            if item['date']:
                item['date'] = item['date'].strftime('%Y-%m-%d')
        context['daily_activity'] = json.dumps(daily_activity)
        
        # Category distribution (for bar chart)
        category_dist = list(get_category_distribution())
        # Convert Decimals to floats for JSON
        for item in category_dist:
            item['total_value'] = float(item['total_value']) if item['total_value'] else 0
            item['avg_price'] = float(item['avg_price']) if item['avg_price'] else 0
        context['category_distribution'] = json.dumps(category_dist)
        
        # Monthly sales (for line chart)
        monthly_sales = list(get_monthly_sales(12))
        for item in monthly_sales:
            if item['month']:
                item['month'] = item['month'].strftime('%Y-%m')
            item['total_revenue'] = float(item['total_revenue']) if item['total_revenue'] else 0
        context['monthly_sales'] = json.dumps(monthly_sales)
        
        # Sales by category (for doughnut chart)
        sales_by_category = list(get_sales_by_category())
        for item in sales_by_category:
            item['total_revenue'] = float(item['total_revenue']) if item['total_revenue'] else 0
            item['avg_sale'] = float(item['avg_sale']) if item['avg_sale'] else 0
        context['sales_by_category'] = json.dumps(sales_by_category)
        
        return context


class ActivityChartsView(TemplateView):
    """
    Activity analytics charts page.
    
    Demonstrates:
    - Line chart for daily activity
    - Bar chart for activity by type
    - Polar area chart for hourly patterns
    """
    template_name = 'week_nine/activity_charts.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Activity summary
        context['summary'] = get_activity_summary()
        
        # Activity by type
        activity_by_type = list(get_activity_by_type())
        context['activity_by_type'] = json.dumps(activity_by_type)
        
        # Daily activity (30 days)
        daily_activity = list(get_daily_activity(30))
        for item in daily_activity:
            if item['date']:
                item['date'] = item['date'].strftime('%Y-%m-%d')
        context['daily_activity'] = json.dumps(daily_activity)
        
        # Monthly activity (12 months)
        monthly_activity = list(get_monthly_activity(12))
        for item in monthly_activity:
            if item['month']:
                item['month'] = item['month'].strftime('%Y-%m')
        context['monthly_activity'] = json.dumps(monthly_activity)
        
        # Hourly patterns
        hourly_activity = list(get_hourly_activity_pattern())
        context['hourly_activity'] = json.dumps(hourly_activity)
        
        # Top users
        context['top_users'] = list(get_user_activity_ranking(5))
        
        return context


class CategoryChartsView(TemplateView):
    """
    Category and item analytics charts page.
    
    Demonstrates:
    - Doughnut/pie chart for distribution
    - Bar chart for item counts
    - Price range visualization
    """
    template_name = 'week_nine/category_charts.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Category summary
        context['summary'] = get_category_summary()
        
        # Category distribution
        category_dist = list(get_category_distribution())
        for item in category_dist:
            item['total_value'] = float(item['total_value']) if item['total_value'] else 0
            item['avg_price'] = float(item['avg_price']) if item['avg_price'] else 0
        context['category_distribution'] = json.dumps(category_dist)
        
        # Item status
        context['item_status'] = get_items_by_status()
        
        # Price ranges
        context['price_ranges'] = get_price_ranges()
        
        # Monthly items created
        monthly_items = list(get_items_created_monthly(12))
        for item in monthly_items:
            if item['month']:
                item['month'] = item['month'].strftime('%Y-%m')
            item['total_value'] = float(item['total_value']) if item['total_value'] else 0
        context['monthly_items'] = json.dumps(monthly_items)
        
        return context


class SalesChartsView(TemplateView):
    """
    Sales analytics charts page.
    
    Demonstrates:
    - Line chart for sales trends
    - Bar chart for top products
    - Category breakdown
    """
    template_name = 'week_nine/sales_charts.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Sales summary
        summary = get_sales_summary()
        # Convert Decimals for template
        context['summary'] = {
            'total_sales': summary['total_sales'],
            'total_revenue': float(summary['total_revenue']) if summary['total_revenue'] else 0,
            'total_units_sold': summary['total_units_sold'],
            'avg_sale_amount': float(summary['avg_sale_amount']) if summary['avg_sale_amount'] else 0,
            'max_sale': float(summary['max_sale']) if summary['max_sale'] else 0,
        }
        
        # Daily sales
        daily_sales = list(get_daily_sales(30))
        for item in daily_sales:
            if item['date']:
                item['date'] = item['date'].strftime('%Y-%m-%d')
            item['total_revenue'] = float(item['total_revenue']) if item['total_revenue'] else 0
        context['daily_sales'] = json.dumps(daily_sales)
        
        # Monthly sales
        monthly_sales = list(get_monthly_sales(12))
        for item in monthly_sales:
            if item['month']:
                item['month'] = item['month'].strftime('%Y-%m')
            item['total_revenue'] = float(item['total_revenue']) if item['total_revenue'] else 0
        context['monthly_sales'] = json.dumps(monthly_sales)
        
        # Sales by category
        sales_by_cat = list(get_sales_by_category())
        for item in sales_by_cat:
            item['total_revenue'] = float(item['total_revenue']) if item['total_revenue'] else 0
            item['avg_sale'] = float(item['avg_sale']) if item['avg_sale'] else 0
        context['sales_by_category'] = json.dumps(sales_by_cat)
        
        # Top selling items
        top_items = list(get_top_selling_items(10))
        for item in top_items:
            item['total_revenue'] = float(item['total_revenue']) if item['total_revenue'] else 0
        context['top_items'] = json.dumps(top_items)
        
        return context


class EnrollmentChartsView(TemplateView):
    """
    Student/Course enrollment analytics.
    
    Demonstrates analytics from Week 3 models.
    """
    template_name = 'week_nine/enrollment_charts.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Enrollment summary
        context['summary'] = get_enrollment_summary()
        
        # Enrollment by course
        enrollment_by_course = list(get_enrollment_by_course())
        context['enrollment_by_course'] = json.dumps(enrollment_by_course)
        
        # Monthly enrollments
        monthly_enrollments = list(get_monthly_enrollments(12))
        for item in monthly_enrollments:
            if item['month']:
                item['month'] = item['month'].strftime('%Y-%m')
        context['monthly_enrollments'] = json.dumps(monthly_enrollments)
        
        # Age distribution
        context['age_distribution'] = get_student_age_distribution()
        
        return context


# =============================================================================
# EXPORT VIEWS
# =============================================================================

class ExportCSVView(View):
    """
    Export analytics data as CSV.
    
    Demonstrates:
    - CSV generation in Django
    - Content-Disposition header for downloads
    """
    
    def get(self, request, report_type):
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="{report_type}_report_{timezone.now().strftime("%Y%m%d")}.csv"'
        
        writer = csv.writer(response)
        
        if report_type == 'activity':
            writer.writerow(['Action Type', 'Count'])
            for item in get_activity_by_type():
                writer.writerow([item['action_type'], item['count']])
                
        elif report_type == 'categories':
            writer.writerow(['Category', 'Item Count', 'Total Quantity', 'Total Value', 'Avg Price'])
            for item in get_category_distribution():
                writer.writerow([
                    item['name'],
                    item['item_count'],
                    item['total_quantity'],
                    item['total_value'],
                    item['avg_price']
                ])
                
        elif report_type == 'sales':
            writer.writerow(['Category', 'Transactions', 'Revenue', 'Units Sold', 'Avg Sale'])
            for item in get_sales_by_category():
                writer.writerow([
                    item['item__category__name'],
                    item['transaction_count'],
                    item['total_revenue'],
                    item['units_sold'],
                    item['avg_sale']
                ])
                
        elif report_type == 'daily_activity':
            writer.writerow(['Date', 'Activity Count'])
            for item in get_daily_activity(30):
                date_str = item['date'].strftime('%Y-%m-%d') if item['date'] else ''
                writer.writerow([date_str, item['count']])
        
        return response


class ExportJSONView(View):
    """
    Export analytics data as JSON.
    
    Demonstrates:
    - JSON export functionality
    - Content-Type for JSON downloads
    """
    
    def get(self, request, report_type):
        data = {}
        
        if report_type == 'activity':
            data = {
                'summary': get_activity_summary(),
                'by_type': list(get_activity_by_type()),
            }
        elif report_type == 'categories':
            category_dist = list(get_category_distribution())
            for item in category_dist:
                item['total_value'] = str(item['total_value'])
                item['avg_price'] = str(item['avg_price'])
            data = {
                'summary': get_category_summary(),
                'distribution': category_dist,
            }
        elif report_type == 'sales':
            sales_summary = get_sales_summary()
            # Convert Decimals to strings for JSON
            for key in ['total_revenue', 'avg_sale_amount', 'max_sale']:
                if sales_summary.get(key):
                    sales_summary[key] = str(sales_summary[key])
            data = {
                'summary': sales_summary,
                'by_category': list(get_sales_by_category()),
            }
        elif report_type == 'dashboard':
            data = get_dashboard_kpis()
            
        response = HttpResponse(
            json.dumps(data, indent=2, default=str),
            content_type='application/json'
        )
        response['Content-Disposition'] = f'attachment; filename="{report_type}_report_{timezone.now().strftime("%Y%m%d")}.json"'
        return response


# =============================================================================
# REST API VIEWS
# =============================================================================

class APIRootView(APIView):
    """
    API root listing all available analytics endpoints.
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        return Response({
            'message': 'Week 9 Analytics API',
            'endpoints': {
                'dashboard_kpis': '/api/reports/dashboard/',
                'activity_summary': '/api/reports/activity/summary/',
                'activity_by_type': '/api/reports/activity/by-type/',
                'daily_activity': '/api/reports/activity/daily/',
                'monthly_activity': '/api/reports/activity/monthly/',
                'category_distribution': '/api/reports/categories/',
                'category_summary': '/api/reports/categories/summary/',
                'sales_summary': '/api/reports/sales/summary/',
                'daily_sales': '/api/reports/sales/daily/',
                'monthly_sales': '/api/reports/sales/monthly/',
                'sales_by_category': '/api/reports/sales/by-category/',
                'top_selling_items': '/api/reports/sales/top-items/',
                'enrollment_summary': '/api/reports/enrollments/summary/',
                'enrollment_by_course': '/api/reports/enrollments/by-course/',
            }
        })


class DashboardKPIView(APIView):
    """
    GET /api/reports/dashboard/
    
    Returns all KPIs for dashboard display.
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        data = get_dashboard_kpis()
        # Convert Decimals for JSON
        if 'sales' in data:
            for key in ['total_revenue', 'avg_sale_amount', 'max_sale']:
                if data['sales'].get(key):
                    data['sales'][key] = float(data['sales'][key])
        if 'inventory' in data:
            for key in ['total_inventory_value', 'avg_price', 'max_price', 'min_price']:
                if data['inventory'].get(key):
                    data['inventory'][key] = float(data['inventory'][key])
        if 'enrollments' in data and data['enrollments'].get('avg_students_per_course'):
            data['enrollments']['avg_students_per_course'] = float(
                data['enrollments']['avg_students_per_course']
            )
        return Response(data)


class ActivitySummaryView(APIView):
    """
    GET /api/reports/activity/summary/
    
    Returns overall activity statistics.
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        data = get_activity_summary()
        return Response(data)


class ActivityByTypeView(APIView):
    """
    GET /api/reports/activity/by-type/
    
    Returns activity counts grouped by action type.
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        data = list(get_activity_by_type())
        return Response(data)


class DailyActivityView(APIView):
    """
    GET /api/reports/activity/daily/?days=30
    
    Returns daily activity counts.
    Query params:
    - days: Number of days to look back (default 30)
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        days = int(request.query_params.get('days', 30))
        data = list(get_daily_activity(days))
        return Response(data)


class MonthlyActivityView(APIView):
    """
    GET /api/reports/activity/monthly/?months=12
    
    Returns monthly activity counts.
    Query params:
    - months: Number of months to look back (default 12)
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        months = int(request.query_params.get('months', 12))
        data = list(get_monthly_activity(months))
        return Response(data)


class CategoryDistributionView(APIView):
    """
    GET /api/reports/categories/
    
    Returns item distribution across categories.
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        data = list(get_category_distribution())
        # Convert Decimals for JSON
        for item in data:
            item['total_value'] = float(item['total_value']) if item['total_value'] else 0
            item['avg_price'] = float(item['avg_price']) if item['avg_price'] else 0
        return Response(data)


class CategorySummaryView(APIView):
    """
    GET /api/reports/categories/summary/
    
    Returns category and item summary statistics.
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        data = get_category_summary()
        # Convert Decimals for JSON
        for key in ['total_inventory_value', 'avg_price', 'max_price', 'min_price']:
            if data.get(key):
                data[key] = float(data[key])
        return Response(data)


class SalesSummaryView(APIView):
    """
    GET /api/reports/sales/summary/
    
    Returns overall sales statistics.
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        data = get_sales_summary()
        # Convert Decimals for JSON
        for key in ['total_revenue', 'avg_sale_amount', 'max_sale']:
            if data.get(key):
                data[key] = float(data[key])
        return Response(data)


class DailySalesView(APIView):
    """
    GET /api/reports/sales/daily/?days=30
    
    Returns daily sales data.
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        days = int(request.query_params.get('days', 30))
        data = list(get_daily_sales(days))
        for item in data:
            item['total_revenue'] = float(item['total_revenue']) if item['total_revenue'] else 0
        return Response(data)


class MonthlySalesView(APIView):
    """
    GET /api/reports/sales/monthly/?months=12
    
    Returns monthly sales data.
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        months = int(request.query_params.get('months', 12))
        data = list(get_monthly_sales(months))
        for item in data:
            item['total_revenue'] = float(item['total_revenue']) if item['total_revenue'] else 0
        return Response(data)


class SalesByCategoryView(APIView):
    """
    GET /api/reports/sales/by-category/
    
    Returns sales data grouped by category.
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        data = list(get_sales_by_category())
        for item in data:
            item['total_revenue'] = float(item['total_revenue']) if item['total_revenue'] else 0
            item['avg_sale'] = float(item['avg_sale']) if item['avg_sale'] else 0
        return Response(data)


class TopSellingItemsView(APIView):
    """
    GET /api/reports/sales/top-items/?limit=10
    
    Returns top selling items by revenue.
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        limit = int(request.query_params.get('limit', 10))
        data = list(get_top_selling_items(limit))
        for item in data:
            item['total_revenue'] = float(item['total_revenue']) if item['total_revenue'] else 0
        return Response(data)


class EnrollmentSummaryView(APIView):
    """
    GET /api/reports/enrollments/summary/
    
    Returns enrollment statistics.
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        data = get_enrollment_summary()
        if data.get('avg_students_per_course'):
            data['avg_students_per_course'] = float(data['avg_students_per_course'])
        return Response(data)


class EnrollmentByCourseView(APIView):
    """
    GET /api/reports/enrollments/by-course/
    
    Returns enrollment counts per course.
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        data = list(get_enrollment_by_course())
        return Response(data)


class StudentAgeDistributionView(APIView):
    """
    GET /api/reports/students/age-distribution/
    
    Returns student age distribution.
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        data = get_student_age_distribution()
        return Response(data)
