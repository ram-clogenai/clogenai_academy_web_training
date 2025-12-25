"""
Week 9: Data Visualization & Reports - URL Configuration

This module defines URL patterns for both:
1. Template views (Django templates with Chart.js)
2. API endpoints (REST API for analytics data)
"""

from django.urls import path
from . import views

app_name = 'week_nine'

urlpatterns = [
    # ==========================================================================
    # TEMPLATE VIEWS (Charts rendered in Django templates)
    # ==========================================================================
    path('', views.HomeView.as_view(), name='home'),
    path('dashboard/', views.DashboardView.as_view(), name='dashboard'),
    path('charts/activity/', views.ActivityChartsView.as_view(), name='activity_charts'),
    path('charts/categories/', views.CategoryChartsView.as_view(), name='category_charts'),
    path('charts/sales/', views.SalesChartsView.as_view(), name='sales_charts'),
    path('charts/enrollments/', views.EnrollmentChartsView.as_view(), name='enrollment_charts'),
    
    # ==========================================================================
    # EXPORT VIEWS (CSV and JSON downloads)
    # ==========================================================================
    path('export/csv/<str:report_type>/', views.ExportCSVView.as_view(), name='export_csv'),
    path('export/json/<str:report_type>/', views.ExportJSONView.as_view(), name='export_json'),
    
    # ==========================================================================
    # REST API ENDPOINTS (JSON responses for frontend consumption)
    # ==========================================================================
    
    # API Root
    path('api/', views.APIRootView.as_view(), name='api_root'),
    
    # Dashboard KPIs
    path('api/reports/dashboard/', views.DashboardKPIView.as_view(), name='api_dashboard'),
    
    # Activity Analytics
    path('api/reports/activity/summary/', views.ActivitySummaryView.as_view(), name='api_activity_summary'),
    path('api/reports/activity/by-type/', views.ActivityByTypeView.as_view(), name='api_activity_by_type'),
    path('api/reports/activity/daily/', views.DailyActivityView.as_view(), name='api_daily_activity'),
    path('api/reports/activity/monthly/', views.MonthlyActivityView.as_view(), name='api_monthly_activity'),
    
    # Category Analytics
    path('api/reports/categories/', views.CategoryDistributionView.as_view(), name='api_category_distribution'),
    path('api/reports/categories/summary/', views.CategorySummaryView.as_view(), name='api_category_summary'),
    
    # Sales Analytics
    path('api/reports/sales/summary/', views.SalesSummaryView.as_view(), name='api_sales_summary'),
    path('api/reports/sales/daily/', views.DailySalesView.as_view(), name='api_daily_sales'),
    path('api/reports/sales/monthly/', views.MonthlySalesView.as_view(), name='api_monthly_sales'),
    path('api/reports/sales/by-category/', views.SalesByCategoryView.as_view(), name='api_sales_by_category'),
    path('api/reports/sales/top-items/', views.TopSellingItemsView.as_view(), name='api_top_selling_items'),
    
    # Enrollment Analytics (using Week 3 models)
    path('api/reports/enrollments/summary/', views.EnrollmentSummaryView.as_view(), name='api_enrollment_summary'),
    path('api/reports/enrollments/by-course/', views.EnrollmentByCourseView.as_view(), name='api_enrollment_by_course'),
    path('api/reports/students/age-distribution/', views.StudentAgeDistributionView.as_view(), name='api_age_distribution'),
]
