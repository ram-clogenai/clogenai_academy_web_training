# Week 9: Data Visualization & Reports - Complete Session Guide

## Table of Contents
1. [Overview & Learning Objectives](#overview)
2. [Django ORM Aggregations & Analytics](#section-1)
3. [Date-Based Aggregations](#section-2)
4. [Conditional Aggregations with Case/When](#section-3)
5. [Building Analytics REST API Endpoints](#section-4)
6. [Frontend Integration with Chart.js](#section-5)
7. [Building the Reporting Dashboard](#section-6)
8. [Data Export (CSV/JSON)](#section-7)
9. [Demo Application Structure](#demo-structure)
10. [Running the Demo](#running)
11. [Hands-On Exercises](#exercises)

---

## Overview & Learning Objectives {#overview}

Welcome to Week 9! This week focuses on **Data Visualization & Reports** — a critical skill for building dashboards, admin panels, and analytics features. You'll learn how to transform raw database data into meaningful visualizations using Django ORM aggregations and Chart.js.

### What You'll Build
By the end of this week, you'll have:
- A comprehensive analytics dashboard with multiple chart types
- REST API endpoints that return formatted reporting data
- Line charts showing trends over time
- Bar and pie charts for category distributions
- KPI cards displaying key metrics
- CSV and JSON export functionality

### Learning Outcomes
By the end of this week, you'll be able to:
- ✅ Use Django ORM aggregations (`annotate`, `aggregate`, `values`) to compute statistics
- ✅ Perform date-based grouping with `TruncDay`, `TruncMonth`, `TruncYear`
- ✅ Apply conditional expressions (`Case`, `When`) for custom grouping
- ✅ Build REST API analytics endpoints with DRF
- ✅ Integrate Chart.js to render dynamic charts
- ✅ Create responsive dashboards with multiple visualizations
- ✅ Implement data export functionality (CSV, JSON)

---

## Section 1: Django ORM Aggregations & Analytics {#section-1}

### 1.1 Why Aggregations?

**Aggregations** allow you to compute summary statistics directly in the database — much more efficient than loading all records into Python and calculating there.

**Common Use Cases:**
- 📊 Counting records (total users, orders per day)
- 💰 Summing values (total revenue, inventory value)
- 📈 Calculating averages (average order value, rating)
- 🔢 Finding min/max (highest sale, oldest record)

### 1.2 aggregate() - Single Result

`aggregate()` computes values across the entire queryset and returns a **dictionary** with the results.

```python
from django.db.models import Count, Sum, Avg, Max, Min
from week_nine.models import Item, Sale

# Single aggregation
total = Item.objects.aggregate(total_items=Count('id'))
# {'total_items': 31}

# Multiple aggregations
stats = Item.objects.aggregate(
    total_items=Count('id'),
    total_value=Sum('price'),
    avg_price=Avg('price'),
    max_price=Max('price'),
    min_price=Min('price'),
)
# {
#     'total_items': 31,
#     'total_value': Decimal('3456.78'),
#     'avg_price': Decimal('111.51'),
#     'max_price': Decimal('999.99'),
#     'min_price': Decimal('2.99')
# }
```

### 1.3 annotate() - Per-Object Computation

`annotate()` adds computed fields to each object in the queryset. Think of it as adding a new column.

```python
from django.db.models import Count, Sum
from week_nine.models import Category

# Count items per category
categories = Category.objects.annotate(
    item_count=Count('items')  # 'items' is the related_name
)

for cat in categories:
    print(f"{cat.name}: {cat.item_count} items")
# Electronics: 5 items
# Clothing: 5 items
# Books: 4 items
```

### 1.4 values() - GROUP BY Operations

`values()` combined with `annotate()` creates GROUP BY queries.

```python
from django.db.models import Count
from week_nine.models import ActivityLog

# Count activities by type (GROUP BY action_type)
activity_counts = (
    ActivityLog.objects
    .values('action_type')  # GROUP BY action_type
    .annotate(count=Count('id'))  # COUNT per group
    .order_by('-count')  # ORDER BY count DESC
)

# Returns QuerySet of dicts:
# [
#     {'action_type': 'VIEW', 'count': 245},
#     {'action_type': 'LOGIN', 'count': 123},
#     {'action_type': 'CREATE', 'count': 89},
#     ...
# ]
```

### 1.5 Aggregation Functions Reference

| Function | Description | Example |
|----------|-------------|---------|
| `Count(field)` | Count non-null values | `Count('id')` |
| `Count(field, distinct=True)` | Count unique values | `Count('user', distinct=True)` |
| `Sum(field)` | Sum all values | `Sum('price')` |
| `Avg(field)` | Average value | `Avg('rating')` |
| `Max(field)` | Maximum value | `Max('price')` |
| `Min(field)` | Minimum value | `Min('created_at')` |
| `StdDev(field)` | Standard deviation | `StdDev('score')` |
| `Variance(field)` | Variance | `Variance('score')` |

### 1.6 Using F() for Field References

`F()` references model fields in expressions:

```python
from django.db.models import F, Sum

# Calculate total inventory value (price × quantity)
Category.objects.annotate(
    total_value=Sum(F('items__price') * F('items__quantity'))
)
```

### 1.7 Handling NULL Values with Coalesce

`Coalesce` returns the first non-null value:

```python
from django.db.models.functions import Coalesce
from decimal import Decimal

# Return 0 instead of NULL for categories with no items
Category.objects.annotate(
    item_count=Coalesce(Count('items'), 0),
    total_value=Coalesce(Sum('items__price'), Decimal('0'))
)
```

### 1.8 Filtering Aggregations

Use `filter` parameter to aggregate conditionally:

```python
from django.db.models import Count, Q

# Count active vs inactive items in one query
Item.objects.aggregate(
    total=Count('id'),
    active=Count('id', filter=Q(is_active=True)),
    inactive=Count('id', filter=Q(is_active=False)),
)
# {'total': 31, 'active': 28, 'inactive': 3}
```

---

## Section 2: Date-Based Aggregations {#section-2}

### 2.1 Why Date-Based Analytics?

Most business questions involve time:
- "How many users signed up last month?"
- "What's our daily revenue trend?"
- "Which hour has the most activity?"

Django provides **Trunc** functions to group datetime fields.

### 2.2 Truncation Functions

| Function | Truncates To | Example Output |
|----------|--------------|----------------|
| `TruncYear` | Year | 2025-01-01 00:00:00 |
| `TruncMonth` | Month | 2025-06-01 00:00:00 |
| `TruncWeek` | Week start | 2025-06-16 00:00:00 |
| `TruncDay` | Day | 2025-06-20 00:00:00 |
| `TruncHour` | Hour | 2025-06-20 14:00:00 |
| `TruncMinute` | Minute | 2025-06-20 14:30:00 |

### 2.3 Daily Activity Example

```python
from django.db.models import Count
from django.db.models.functions import TruncDay
from django.utils import timezone
from datetime import timedelta

from week_nine.models import ActivityLog

# Get daily activity for last 30 days
start_date = timezone.now() - timedelta(days=30)

daily_activity = (
    ActivityLog.objects
    .filter(created_at__gte=start_date)
    .annotate(date=TruncDay('created_at'))  # Truncate to day
    .values('date')  # GROUP BY date
    .annotate(count=Count('id'))  # COUNT per day
    .order_by('date')  # Sort chronologically
)

# Results:
# [
#     {'date': datetime(2025, 5, 26, 0, 0), 'count': 45},
#     {'date': datetime(2025, 5, 27, 0, 0), 'count': 52},
#     {'date': datetime(2025, 5, 28, 0, 0), 'count': 38},
#     ...
# ]
```

### 2.4 Monthly Revenue Example

```python
from django.db.models import Sum, Count
from django.db.models.functions import TruncMonth

monthly_sales = (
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
```

### 2.5 Extract Functions

For more granular control, use **Extract** functions:

```python
from django.db.models.functions import ExtractHour, ExtractWeekDay, ExtractMonth

# Activity by hour of day (pattern analysis)
hourly_pattern = (
    ActivityLog.objects
    .annotate(hour=ExtractHour('created_at'))
    .values('hour')
    .annotate(count=Count('id'))
    .order_by('hour')
)
# Useful for: "When are users most active?"

# Activity by day of week (1=Sunday in some DBs)
weekly_pattern = (
    ActivityLog.objects
    .annotate(weekday=ExtractWeekDay('created_at'))
    .values('weekday')
    .annotate(count=Count('id'))
    .order_by('weekday')
)
```

### 2.6 Combining Date Grouping with Other Fields

```python
# Monthly activity breakdown by action type
(
    ActivityLog.objects
    .annotate(month=TruncMonth('created_at'))
    .values('month', 'action_type')
    .annotate(count=Count('id'))
    .order_by('month', '-count')
)
```

---

## Section 3: Conditional Aggregations with Case/When {#section-3}

### 3.1 Why Conditional Aggregations?

Sometimes you need to count or sum based on conditions:
- Count items by price range (budget, mid, premium)
- Sum orders by status (pending, completed, cancelled)
- Calculate percentages within groups

### 3.2 Case/When Syntax

```python
from django.db.models import Case, When, Value, IntegerField, Count

# Basic syntax
Case(
    When(condition, then=value),
    When(another_condition, then=another_value),
    default=default_value,
    output_field=FieldType()
)
```

### 3.3 Price Range Distribution

```python
from django.db.models import Case, When, Count, IntegerField
from week_nine.models import Item

price_ranges = Item.objects.aggregate(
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
# {'budget': 12, 'mid_range': 10, 'premium': 6, 'luxury': 3}
```

### 3.4 Age Distribution Example

```python
from week_three.models import Student

age_distribution = Student.objects.aggregate(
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
```

### 3.5 Conditional Sum

```python
from django.db.models import Sum, DecimalField

# Sum sales by status
Order.objects.aggregate(
    pending_total=Sum(
        Case(
            When(status='pending', then='total_amount'),
            output_field=DecimalField()
        )
    ),
    completed_total=Sum(
        Case(
            When(status='completed', then='total_amount'),
            output_field=DecimalField()
        )
    )
)
```

---

## Section 4: Building Analytics REST API Endpoints {#section-4}

### 4.1 API Design for Analytics

Analytics endpoints differ from typical CRUD APIs:
- Return **computed data**, not model instances
- Accept **query parameters** for filtering (date ranges, limits)
- Return **chart-ready** JSON structures

**Endpoint Examples:**
```
GET /api/reports/dashboard/         → All KPIs
GET /api/reports/activity/daily/?days=30   → Daily activity
GET /api/reports/sales/monthly/?months=12  → Monthly sales
GET /api/reports/categories/        → Category distribution
```

### 4.2 Simple Analytics View

```python
# week_nine/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

class ActivitySummaryView(APIView):
    """
    GET /api/reports/activity/summary/
    
    Returns overall activity statistics.
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        from week_nine.analytics import get_activity_summary
        data = get_activity_summary()
        return Response(data)
```

### 4.3 Parameterized Analytics View

```python
class DailyActivityView(APIView):
    """
    GET /api/reports/activity/daily/?days=30
    
    Returns daily activity counts.
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        # Get query parameter with default
        days = int(request.query_params.get('days', 30))
        
        # Validate parameter
        if days < 1 or days > 365:
            return Response(
                {'error': 'days must be between 1 and 365'},
                status=400
            )
        
        data = list(get_daily_activity(days))
        return Response(data)
```

### 4.4 Handling Decimal Conversion

Decimal values need conversion for JSON:

```python
class SalesSummaryView(APIView):
    def get(self, request):
        data = get_sales_summary()
        
        # Convert Decimals to floats for JSON serialization
        for key in ['total_revenue', 'avg_sale_amount', 'max_sale']:
            if data.get(key):
                data[key] = float(data[key])
        
        return Response(data)
```

### 4.5 Using Serializers for Analytics

For complex responses, create analytics serializers:

```python
# week_nine/serializers.py
from rest_framework import serializers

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
```

### 4.6 URL Configuration

```python
# week_nine/urls.py
from django.urls import path
from . import views

app_name = 'week_nine'

urlpatterns = [
    # API Endpoints
    path('api/reports/dashboard/', views.DashboardKPIView.as_view(), name='api_dashboard'),
    path('api/reports/activity/summary/', views.ActivitySummaryView.as_view(), name='api_activity_summary'),
    path('api/reports/activity/daily/', views.DailyActivityView.as_view(), name='api_daily_activity'),
    path('api/reports/activity/monthly/', views.MonthlyActivityView.as_view(), name='api_monthly_activity'),
    path('api/reports/categories/', views.CategoryDistributionView.as_view(), name='api_category_distribution'),
    path('api/reports/sales/summary/', views.SalesSummaryView.as_view(), name='api_sales_summary'),
    path('api/reports/sales/daily/', views.DailySalesView.as_view(), name='api_daily_sales'),
]
```

---

## Section 5: Frontend Integration with Chart.js {#section-5}

### 5.1 What is Chart.js?

**Chart.js** is a popular, open-source JavaScript charting library that provides:
- 8 chart types (line, bar, pie, doughnut, radar, polar, bubble, scatter)
- Responsive and mobile-friendly
- Animations and tooltips
- Extensive customization options
- No dependencies

**CDN Include:**
```html
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>
```

### 5.2 Basic Chart Structure

```javascript
// Get canvas element
const ctx = document.getElementById('myChart');

// Create chart
new Chart(ctx, {
    type: 'bar',  // Chart type
    data: {
        labels: ['Jan', 'Feb', 'Mar'],  // X-axis labels
        datasets: [{
            label: 'Sales',
            data: [12, 19, 8],  // Data points
            backgroundColor: '#3498db'
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: { position: 'top' }
        }
    }
});
```

### 5.3 Chart Types Comparison

| Type | Best For | Example Use |
|------|----------|-------------|
| `line` | Trends over time | Daily/monthly metrics |
| `bar` | Comparing categories | Category counts |
| `pie` | Part-to-whole | Market share |
| `doughnut` | Part-to-whole (hollow) | Budget allocation |
| `polarArea` | Cyclical patterns | Hourly activity |
| `radar` | Multi-dimensional | Performance metrics |

### 5.4 Passing Django Data to JavaScript

**In Django View:**
```python
import json

class DashboardView(TemplateView):
    template_name = 'week_nine/dashboard.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get data from analytics
        daily_activity = list(get_daily_activity(30))
        
        # Convert dates to strings for JSON
        for item in daily_activity:
            if item['date']:
                item['date'] = item['date'].strftime('%Y-%m-%d')
        
        # Pass as JSON string
        context['daily_activity'] = json.dumps(daily_activity)
        return context
```

**In Template:**
```html
{% block extra_js %}
<script>
// Parse JSON from Django context
const dailyActivity = JSON.parse('{{ daily_activity|escapejs }}');

// Create chart
new Chart(document.getElementById('dailyActivityChart'), {
    type: 'line',
    data: {
        labels: dailyActivity.map(d => d.date),
        datasets: [{
            label: 'Activities',
            data: dailyActivity.map(d => d.count),
            borderColor: '#3498db',
            fill: false
        }]
    }
});
</script>
{% endblock %}
```

### 5.5 Line Chart Example (Daily Trends)

```javascript
new Chart(ctx, {
    type: 'line',
    data: {
        labels: dailySales.map(d => d.date),
        datasets: [{
            label: 'Revenue ($)',
            data: dailySales.map(d => d.total_revenue),
            borderColor: '#2ecc71',
            backgroundColor: 'rgba(46, 204, 113, 0.1)',
            fill: true,  // Fill area under line
            tension: 0.4  // Curve smoothing
        }]
    },
    options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
            y: {
                beginAtZero: true,
                ticks: {
                    callback: value => '$' + value.toLocaleString()
                }
            }
        }
    }
});
```

### 5.6 Bar Chart Example (Category Distribution)

```javascript
new Chart(ctx, {
    type: 'bar',
    data: {
        labels: categories.map(d => d.name),
        datasets: [{
            label: 'Items',
            data: categories.map(d => d.item_count),
            backgroundColor: categories.map(d => d.color)
        }]
    },
    options: {
        responsive: true,
        indexAxis: 'y',  // Horizontal bars
        plugins: {
            legend: { display: false }
        }
    }
});
```

### 5.7 Pie/Doughnut Chart Example

```javascript
new Chart(ctx, {
    type: 'doughnut',  // or 'pie'
    data: {
        labels: activityByType.map(d => d.action_type),
        datasets: [{
            data: activityByType.map(d => d.count),
            backgroundColor: [
                '#3498db', '#e74c3c', '#2ecc71', 
                '#f39c12', '#9b59b6', '#1abc9c'
            ]
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: { position: 'right' }
        }
    }
});
```

### 5.8 Multiple Y-Axes

```javascript
new Chart(ctx, {
    type: 'line',
    data: {
        labels: dailySales.map(d => d.date),
        datasets: [
            {
                label: 'Revenue',
                data: dailySales.map(d => d.total_revenue),
                borderColor: '#2ecc71',
                yAxisID: 'y'  // Left axis
            },
            {
                label: 'Units',
                data: dailySales.map(d => d.units_sold),
                borderColor: '#3498db',
                yAxisID: 'y1'  // Right axis
            }
        ]
    },
    options: {
        scales: {
            y: {
                type: 'linear',
                position: 'left'
            },
            y1: {
                type: 'linear',
                position: 'right',
                grid: { drawOnChartArea: false }
            }
        }
    }
});
```

### 5.9 Handling Empty Data

```javascript
if (data.length > 0) {
    new Chart(ctx, { /* chart config */ });
} else {
    ctx.parentElement.innerHTML = '<p class="no-data">No data available</p>';
}
```

---

## Section 6: Building the Reporting Dashboard {#section-6}

### 6.1 Dashboard Components

A typical analytics dashboard includes:

1. **KPI Cards** - Summary metrics at a glance
2. **Time-Series Charts** - Trends over time
3. **Distribution Charts** - Breakdowns by category
4. **Tables** - Detailed data views
5. **Filters** - Date range, category selectors
6. **Export Buttons** - Download data

### 6.2 KPI Card HTML Structure

```html
<div class="kpi-card">
    <div class="kpi-icon">💰</div>
    <div class="kpi-content">
        <h3>Total Revenue</h3>
        <p class="kpi-value">${{ kpis.sales.total_revenue|floatformat:2 }}</p>
        <span class="kpi-label">{{ kpis.sales.total_sales }} transactions</span>
    </div>
</div>
```

### 6.3 KPI Card CSS

```css
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 1rem;
}

.kpi-card {
    background: var(--white);
    border-radius: 8px;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
    padding: 1.5rem;
    display: flex;
    align-items: center;
    gap: 1rem;
    transition: transform 0.3s ease;
}

.kpi-card:hover {
    transform: translateY(-3px);
}

.kpi-value {
    font-size: 1.8rem;
    font-weight: 700;
}
```

### 6.4 Responsive Chart Grid

```css
.charts-row {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(450px, 1fr));
    gap: 1.5rem;
}

.chart-card.full-width {
    grid-column: 1 / -1;
}

@media (max-width: 768px) {
    .charts-row {
        grid-template-columns: 1fr;
    }
}
```

### 6.5 Dashboard View

```python
class DashboardView(TemplateView):
    template_name = 'week_nine/dashboard.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # KPIs
        context['kpis'] = get_dashboard_kpis()
        
        # Chart data (all converted to JSON)
        context['activity_by_type'] = json.dumps(list(get_activity_by_type()))
        context['daily_activity'] = self._prepare_daily_activity()
        context['category_distribution'] = self._prepare_category_dist()
        context['monthly_sales'] = self._prepare_monthly_sales()
        
        return context
    
    def _prepare_daily_activity(self):
        data = list(get_daily_activity(30))
        for item in data:
            if item['date']:
                item['date'] = item['date'].strftime('%Y-%m-%d')
        return json.dumps(data)
```

---

## Section 7: Data Export (CSV/JSON) {#section-7}

### 7.1 CSV Export View

```python
import csv
from django.http import HttpResponse
from django.utils import timezone

class ExportCSVView(View):
    """Export analytics data as CSV."""
    
    def get(self, request, report_type):
        # Create response with CSV content type
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="{report_type}_report_{timezone.now().strftime("%Y%m%d")}.csv"'
        
        writer = csv.writer(response)
        
        if report_type == 'activity':
            # Write header
            writer.writerow(['Action Type', 'Count'])
            # Write data
            for item in get_activity_by_type():
                writer.writerow([item['action_type'], item['count']])
                
        elif report_type == 'categories':
            writer.writerow(['Category', 'Item Count', 'Total Quantity', 'Total Value'])
            for item in get_category_distribution():
                writer.writerow([
                    item['name'],
                    item['item_count'],
                    item['total_quantity'],
                    item['total_value']
                ])
        
        return response
```

### 7.2 JSON Export View

```python
import json
from django.http import HttpResponse

class ExportJSONView(View):
    """Export analytics data as JSON."""
    
    def get(self, request, report_type):
        if report_type == 'activity':
            data = {
                'summary': get_activity_summary(),
                'by_type': list(get_activity_by_type()),
            }
        elif report_type == 'dashboard':
            data = get_dashboard_kpis()
        
        response = HttpResponse(
            json.dumps(data, indent=2, default=str),
            content_type='application/json'
        )
        response['Content-Disposition'] = f'attachment; filename="{report_type}_report.json"'
        return response
```

### 7.3 Export URLs

```python
urlpatterns = [
    path('export/csv/<str:report_type>/', views.ExportCSVView.as_view(), name='export_csv'),
    path('export/json/<str:report_type>/', views.ExportJSONView.as_view(), name='export_json'),
]
```

### 7.4 Export Buttons in Template

```html
<div class="header-actions">
    <a href="{% url 'week_nine:export_csv' 'activity' %}" class="btn btn-secondary">
        📥 Export CSV
    </a>
    <a href="{% url 'week_nine:export_json' 'dashboard' %}" class="btn btn-outline">
        📋 Export JSON
    </a>
</div>
```

---

## Demo Application Structure {#demo-structure}

```
week_nine/
├── __init__.py
├── admin.py                # Admin configuration
├── apps.py                 # App configuration
├── models.py               # ActivityLog, Category, Item, Sale
├── analytics.py            # ORM aggregation functions
├── serializers.py          # DRF serializers for API responses
├── views.py                # Template and API views
├── urls.py                 # URL routing
├── management/
│   └── commands/
│       └── generate_week9_data.py  # Sample data generator
├── static/
│   └── week_nine/
│       └── css/
│           └── style.css   # Dashboard styles
└── templates/
    └── week_nine/
        ├── base.html               # Base template with Chart.js
        ├── home.html               # Landing page
        ├── dashboard.html          # Main dashboard
        ├── activity_charts.html    # Activity analytics
        ├── category_charts.html    # Category analytics
        ├── sales_charts.html       # Sales analytics
        └── enrollment_charts.html  # Enrollment analytics
```

### Models Overview

| Model | Purpose | Key Fields |
|-------|---------|------------|
| `ActivityLog` | User activity tracking | user, action_type, created_at |
| `Category` | Item categories | name, color |
| `Item` | Products/inventory | name, category, price, quantity |
| `Sale` | Sales transactions | item, quantity, total_amount, sold_at |

### Analytics Functions (analytics.py)

| Function | Returns |
|----------|---------|
| `get_activity_summary()` | Total activities, unique users |
| `get_activity_by_type()` | Activity counts per action type |
| `get_daily_activity(days)` | Daily activity for N days |
| `get_monthly_activity(months)` | Monthly activity |
| `get_category_distribution()` | Items per category with totals |
| `get_sales_summary()` | Revenue, transactions, avg sale |
| `get_daily_sales(days)` | Daily sales trend |
| `get_monthly_sales(months)` | Monthly sales trend |
| `get_dashboard_kpis()` | All KPIs for dashboard |

---

## Running the Demo {#running}

### Quick Start

```bash
# 1. Install dependencies (if not already done)
pip install -r requirements.txt

# 2. Run migrations
python manage.py makemigrations week_nine
python manage.py migrate

# 3. Generate sample data
python manage.py generate_week9_data

# 4. Start development server
python manage.py runserver
```

### Access Points

| URL | Description |
|-----|-------------|
| `/week9/` | Week 9 home page |
| `/week9/dashboard/` | Main analytics dashboard |
| `/week9/charts/activity/` | Activity analytics charts |
| `/week9/charts/categories/` | Category distribution charts |
| `/week9/charts/sales/` | Sales analytics charts |
| `/week9/charts/enrollments/` | Enrollment charts (Week 3 data) |
| `/week9/api/` | API endpoints list |
| `/week9/export/csv/activity/` | Download activity CSV |
| `/week9/export/json/dashboard/` | Download dashboard JSON |

### Testing in Django Shell

```bash
python manage.py shell
```

```python
from week_nine.analytics import *

# Test aggregations
print(get_activity_summary())
print(get_category_distribution())
print(get_sales_summary())

# Test date-based analytics
for item in get_daily_activity(7):
    print(item)

for item in get_monthly_sales(6):
    print(item)
```

### Testing API Endpoints

```bash
# Activity Summary
curl http://127.0.0.1:8000/week9/api/reports/activity/summary/

# Daily Activity (last 7 days)
curl "http://127.0.0.1:8000/week9/api/reports/activity/daily/?days=7"

# Category Distribution
curl http://127.0.0.1:8000/week9/api/reports/categories/

# Dashboard KPIs
curl http://127.0.0.1:8000/week9/api/reports/dashboard/
```

---

## Hands-On Exercises {#exercises}

### Exercise 1: Django Shell Analytics ⭐
**Objective**: Practice ORM aggregations in the shell

1. Open Django shell: `python manage.py shell`
2. Write queries to answer:
   - How many total activities are there?
   - What's the most common action type?
   - What's the total inventory value?
   - Which category has the most items?

```python
# Hints:
from django.db.models import Count, Sum, F
from week_nine.models import ActivityLog, Category, Item

# Your queries here...
```

### Exercise 2: Date-Based Analytics ⭐⭐
**Objective**: Create time-series aggregations

1. Get weekly activity counts (use TruncWeek)
2. Find the busiest hour of each day
3. Calculate month-over-month growth

```python
from django.db.models.functions import TruncWeek, ExtractHour

# Weekly activity
weekly = ActivityLog.objects.annotate(
    week=TruncWeek('created_at')
).values('week').annotate(count=Count('id')).order_by('week')
```

### Exercise 3: Custom Analytics API Endpoint ⭐⭐
**Objective**: Create a new API endpoint

Create an endpoint that returns:
- Top 5 active users
- Their activity count
- Most common action type per user

**Steps:**
1. Create function in `analytics.py`
2. Create view in `views.py`
3. Add URL pattern in `urls.py`
4. Test with curl or browser

### Exercise 4: New Chart Type ⭐⭐⭐
**Objective**: Add a radar chart

1. Research Chart.js radar chart
2. Create data for a "user performance" radar:
   - Activity count
   - Unique actions
   - Days active
   - Avg activities per day
3. Add to dashboard template

### Exercise 5: Date Range Filter ⭐⭐⭐
**Objective**: Add date range filtering to dashboard

1. Add date picker inputs to dashboard
2. Make charts update based on selected dates
3. Fetch data via API with date parameters

```javascript
// Example:
fetch(`/week9/api/reports/activity/daily/?start=${startDate}&end=${endDate}`)
```

### Exercise 6: Full Reporting Page ⭐⭐⭐⭐
**Objective**: Build a complete custom report

Create a "User Activity Report" page with:
- Summary metrics for a specific user
- Their activity timeline chart
- Activity breakdown by type
- Download as CSV button

---

## Summary

### Key Takeaways

1. **aggregate()** → Single result dictionary (totals, averages)
2. **annotate()** → Add computed fields to each object
3. **values() + annotate()** → GROUP BY operations
4. **TruncDay/Month/Year** → Date-based grouping
5. **Case/When** → Conditional counting/summing
6. **Chart.js** → Client-side charting library
7. **JSON serialization** → Pass data from Django to JavaScript

### Best Practices

✅ Compute aggregations in the database, not Python
✅ Use `Coalesce` to handle NULL values
✅ Convert Decimals before JSON serialization
✅ Validate query parameters in API views
✅ Handle empty datasets gracefully in charts
✅ Use responsive CSS for mobile-friendly dashboards
✅ Provide data export options (CSV, JSON)

### Common Mistakes

❌ Loading all records into Python for counting
❌ Forgetting `output_field` in Case/When
❌ Not handling NULL values from aggregations
❌ Ignoring timezone awareness in date queries
❌ Hardcoding chart data instead of using API

---

## Additional Resources

- [Django Aggregation Documentation](https://docs.djangoproject.com/en/5.0/topics/db/aggregation/)
- [Django Database Functions](https://docs.djangoproject.com/en/5.0/ref/models/database-functions/)
- [Chart.js Documentation](https://www.chartjs.org/docs/latest/)
- [Chart.js Examples](https://www.chartjs.org/docs/latest/samples/)
- [DRF Serializers](https://www.django-rest-framework.org/api-guide/serializers/)

---

Happy Learning! 🚀

Remember: Good analytics help users make better decisions. Design your visualizations with the user's questions in mind, not just the data you have available.
