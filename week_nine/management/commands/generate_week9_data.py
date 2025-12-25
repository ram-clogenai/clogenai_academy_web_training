"""
Management command to generate sample data for Week 9 demo.

Usage:
    python manage.py generate_week9_data

This creates sample:
- Categories
- Items
- Sales
- Activity Logs
"""

import random
from datetime import timedelta
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone

from week_nine.models import ActivityLog, Category, Item, Sale


class Command(BaseCommand):
    help = 'Generate sample data for Week 9 Data Visualization demo'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Clear existing Week 9 data before generating new data',
        )

    def handle(self, *args, **options):
        if options['clear']:
            self.stdout.write('Clearing existing data...')
            ActivityLog.objects.all().delete()
            Sale.objects.all().delete()
            Item.objects.all().delete()
            Category.objects.all().delete()
            self.stdout.write(self.style.SUCCESS('Cleared existing Week 9 data'))

        self.stdout.write('Generating sample data for Week 9...')
        
        # Create or get admin user
        admin_user, _ = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@example.com',
                'is_staff': True,
                'is_superuser': True,
            }
        )
        
        # Create sample users
        users = [admin_user]
        for i in range(5):
            user, created = User.objects.get_or_create(
                username=f'user{i+1}',
                defaults={'email': f'user{i+1}@example.com'}
            )
            users.append(user)
        
        self.stdout.write(f'  Created/found {len(users)} users')
        
        # Create categories
        categories_data = [
            {'name': 'Electronics', 'color': '#3498db', 'description': 'Electronic devices and gadgets'},
            {'name': 'Clothing', 'color': '#e74c3c', 'description': 'Apparel and fashion items'},
            {'name': 'Books', 'color': '#2ecc71', 'description': 'Books and publications'},
            {'name': 'Home & Garden', 'color': '#f39c12', 'description': 'Home improvement and garden items'},
            {'name': 'Sports', 'color': '#9b59b6', 'description': 'Sports equipment and accessories'},
            {'name': 'Food & Beverages', 'color': '#1abc9c', 'description': 'Food items and drinks'},
            {'name': 'Toys', 'color': '#e67e22', 'description': 'Toys and games'},
            {'name': 'Beauty', 'color': '#fd79a8', 'description': 'Beauty and personal care'},
        ]
        
        categories = []
        for cat_data in categories_data:
            cat, _ = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={
                    'color': cat_data['color'],
                    'description': cat_data['description']
                }
            )
            categories.append(cat)
        
        self.stdout.write(f'  Created {len(categories)} categories')
        
        # Create items
        items_data = [
            # Electronics
            ('Laptop', 'Electronics', 999.99, 25),
            ('Smartphone', 'Electronics', 699.99, 50),
            ('Headphones', 'Electronics', 149.99, 100),
            ('Tablet', 'Electronics', 449.99, 30),
            ('Smart Watch', 'Electronics', 299.99, 45),
            # Clothing
            ('T-Shirt', 'Clothing', 29.99, 200),
            ('Jeans', 'Clothing', 59.99, 150),
            ('Sneakers', 'Clothing', 89.99, 80),
            ('Jacket', 'Clothing', 129.99, 60),
            ('Dress', 'Clothing', 79.99, 90),
            # Books
            ('Python Programming', 'Books', 49.99, 75),
            ('Django for Beginners', 'Books', 39.99, 100),
            ('Data Science Handbook', 'Books', 59.99, 50),
            ('JavaScript Guide', 'Books', 44.99, 65),
            # Home & Garden
            ('Garden Tools Set', 'Home & Garden', 79.99, 40),
            ('Plant Pot', 'Home & Garden', 19.99, 150),
            ('LED Lamp', 'Home & Garden', 34.99, 80),
            ('Wall Clock', 'Home & Garden', 24.99, 100),
            # Sports
            ('Yoga Mat', 'Sports', 29.99, 120),
            ('Dumbbells', 'Sports', 49.99, 70),
            ('Tennis Racket', 'Sports', 89.99, 35),
            ('Basketball', 'Sports', 34.99, 60),
            # Food & Beverages
            ('Coffee Beans', 'Food & Beverages', 14.99, 200),
            ('Green Tea', 'Food & Beverages', 9.99, 180),
            ('Protein Bar', 'Food & Beverages', 2.99, 500),
            # Toys
            ('Board Game', 'Toys', 34.99, 85),
            ('Puzzle', 'Toys', 19.99, 120),
            ('Action Figure', 'Toys', 24.99, 90),
            # Beauty
            ('Face Cream', 'Beauty', 29.99, 110),
            ('Shampoo', 'Beauty', 12.99, 200),
            ('Perfume', 'Beauty', 79.99, 60),
        ]
        
        items = []
        category_map = {cat.name: cat for cat in categories}
        
        for item_name, cat_name, price, qty in items_data:
            # Randomize creation date over last 6 months
            created_date = timezone.now() - timedelta(days=random.randint(1, 180))
            item, _ = Item.objects.get_or_create(
                name=item_name,
                category=category_map[cat_name],
                defaults={
                    'price': Decimal(str(price)),
                    'quantity': qty,
                    'description': f'{item_name} - Quality {cat_name.lower()} product',
                    'is_active': random.random() > 0.1,  # 90% active
                    'created_at': created_date,
                }
            )
            items.append(item)
        
        self.stdout.write(f'  Created {len(items)} items')
        
        # Create sales (over last 12 months)
        sales_count = 0
        for _ in range(500):
            item = random.choice(items)
            qty = random.randint(1, 5)
            sold_at = timezone.now() - timedelta(
                days=random.randint(0, 365),
                hours=random.randint(0, 23),
                minutes=random.randint(0, 59)
            )
            
            Sale.objects.create(
                item=item,
                quantity=qty,
                unit_price=item.price,
                total_amount=item.price * qty,
                sold_at=sold_at,
            )
            sales_count += 1
        
        self.stdout.write(f'  Created {sales_count} sales records')
        
        # Create activity logs (over last 90 days)
        action_types = [at[0] for at in ActivityLog.ACTION_TYPES]
        activities_count = 0
        
        for _ in range(1000):
            user = random.choice(users) if random.random() > 0.1 else None
            action = random.choice(action_types)
            created_at = timezone.now() - timedelta(
                days=random.randint(0, 90),
                hours=random.randint(0, 23),
                minutes=random.randint(0, 59)
            )
            
            ActivityLog.objects.create(
                user=user,
                action_type=action,
                description=f'{action} action performed',
                ip_address=f'192.168.1.{random.randint(1, 255)}',
                created_at=created_at,
            )
            activities_count += 1
        
        self.stdout.write(f'  Created {activities_count} activity logs')
        
        self.stdout.write(self.style.SUCCESS(
            f'\n✅ Successfully generated Week 9 demo data:\n'
            f'   - {len(users)} users\n'
            f'   - {len(categories)} categories\n'
            f'   - {len(items)} items\n'
            f'   - {sales_count} sales\n'
            f'   - {activities_count} activity logs\n'
            f'\nVisit http://127.0.0.1:8000/week9/ to see the visualizations!'
        ))
