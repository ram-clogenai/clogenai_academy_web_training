from django.shortcuts import render
from django.http import Http404


# Mini-Project 1: Dynamic Greeting Page
def hello(request):
    """Basic hello page without username"""
    context = {
        'message': 'Welcome to Django Week 2 Training!',
        'page_title': 'Hello Page'
    }
    return render(request, 'week_two/hello.html', context)


def hello_username(request, username):
    """Personalized greeting with username from URL parameter"""
    context = {
        'username': username,
        'message': f'Hello, {username}! Welcome to Django Training.',
        'page_title': f'Hello {username}'
    }
    return render(request, 'week_two/hello_username.html', context)


# Exercise: Poll Results Summary
def poll_results(request):
    """Display poll results with dynamic data"""
    # Sample poll data (in real app, this would come from database)
    polls = [
        {
            'id': 1,
            'question': 'What is your favorite Python framework?',
            'options': [
                {'name': 'Django', 'votes': 45},
                {'name': 'Flask', 'votes': 30},
                {'name': 'FastAPI', 'votes': 25},
            ]
        },
        {
            'id': 2,
            'question': 'How many years of Python experience do you have?',
            'options': [
                {'name': '0-1 years', 'votes': 20},
                {'name': '1-3 years', 'votes': 35},
                {'name': '3-5 years', 'votes': 28},
                {'name': '5+ years', 'votes': 17},
            ]
        }
    ]
    
    # Calculate total votes for each poll
    for poll in polls:
        poll['total_votes'] = sum(option['votes'] for option in poll['options'])
    
    context = {
        'polls': polls,
        'page_title': 'Poll Results'
    }
    return render(request, 'week_two/poll_results.html', context)


# Mini-Project 2: Blog Layout System
def blog_home(request):
    """Blog homepage with list of posts"""
    # Sample blog posts (in real app, this would come from database)
    posts = [
        {
            'id': 1,
            'title': 'Getting Started with Django',
            'author': 'John Doe',
            'date': '2025-11-10',
            'excerpt': 'Learn the basics of Django framework and how to build your first web application.',
            'image': 'blog1.jpg'
        },
        {
            'id': 2,
            'title': 'Understanding Django Templates',
            'author': 'Jane Smith',
            'date': '2025-11-12',
            'excerpt': 'Deep dive into Django template language, inheritance, and best practices.',
            'image': 'blog2.jpg'
        },
        {
            'id': 3,
            'title': 'Managing Static Files in Django',
            'author': 'Bob Johnson',
            'date': '2025-11-14',
            'excerpt': 'Complete guide to handling CSS, JavaScript, and images in Django projects.',
            'image': 'blog3.jpg'
        },
        {
            'id': 4,
            'title': 'Advanced Django Querysets',
            'author': 'Alice Williams',
            'date': '2025-11-16',
            'excerpt': 'Explore advanced techniques for querying databases using Django ORM.',
        }
    ]
    
    context = {
        'posts': posts,
        'page_title': 'Blog Home'
    }
    return render(request, 'week_two/blog_home.html', context)


def blog_post(request, post_id):
    """Single blog post detail page"""
    # Sample blog posts data
    posts = {
        1: {
            'id': 1,
            'title': 'Getting Started with Django',
            'author': 'John Doe',
            'date': '2025-11-10',
            'content': '''
                <p>Django is a high-level Python web framework that encourages rapid development 
                and clean, pragmatic design. Built by experienced developers, it takes care of 
                much of the hassle of web development, so you can focus on writing your app 
                without needing to reinvent the wheel.</p>
                
                <h3>Why Django?</h3>
                <p>Django follows the "batteries included" philosophy and provides almost 
                everything developers might want to do "out of the box". Because everything 
                you need is part of the one "product", it all works seamlessly together, 
                follows consistent design principles, and has extensive and up-to-date documentation.</p>
                
                <h3>Getting Started</h3>
                <p>To start with Django, you need Python installed on your computer. Django 
                supports Python 3.10 and above. Once you have Python, you can install Django 
                using pip: <code>pip install django</code></p>
            ''',
            'image': 'blog1.jpg'
        },
        2: {
            'id': 2,
            'title': 'Understanding Django Templates',
            'author': 'Jane Smith',
            'date': '2025-11-12',
            'content': '''
                <p>Django's template language is designed to strike a balance between power 
                and ease. It's designed to feel comfortable to those used to working with HTML.</p>
                
                <h3>Template Inheritance</h3>
                <p>The most powerful part of Django's template engine is template inheritance. 
                Template inheritance allows you to build a base "skeleton" template that 
                contains all the common elements of your site and defines blocks that child 
                templates can override.</p>
                
                <h3>Template Tags and Filters</h3>
                <p>Django templates come with a variety of built-in tags and filters that 
                allow you to perform operations on variables before displaying them.</p>
            ''',
            'image': 'blog2.jpg'
        },
        3: {
            'id': 3,
            'title': 'Managing Static Files in Django',
            'author': 'Bob Johnson',
            'date': '2025-11-14',
            'content': '''
                <p>Static files are files that don't change dynamically - your CSS, JavaScript, 
                images, fonts, etc. Django provides a flexible framework for handling these files.</p>
                
                <h3>Development vs Production</h3>
                <p>In development, Django can serve static files automatically. However, in 
                production, you'll need to collect all static files into a single directory 
                using the collectstatic management command.</p>
                
                <h3>Best Practices</h3>
                <p>Organize your static files by type (css/, js/, images/) and keep 
                app-specific static files within each app's static directory.</p>
            ''',
            'image': 'blog3.jpg'
        },
        4: {
            'id': 4,
            'title': 'Advanced Django Querysets',
            'author': 'Alice Williams',
            'date': '2025-11-16',
            'content': '''
                <p>Django's ORM provides a powerful way to interact with your database using 
                Python code instead of SQL. This article explores some advanced techniques 
                for querying databases using Django ORM.</p>
                
                <h3>Chaining Querysets</h3>
                <p>Django allows you to chain querysets together to build complex queries 
                in a readable way.</p>
                
                <h3>Annotations and Aggregations</h3>
                <p>Use annotations to add calculated fields to your querysets and aggregations 
                to compute summary values like counts, averages, etc.</p>
            ''',
        }
    }
    
    # Get the post or raise 404
    post = posts.get(post_id)
    if not post:
        raise Http404("Blog post not found")
    
    context = {
        'post': post,
        'page_title': post['title']
    }
    return render(request, 'week_two/blog_post.html', context)


def about(request):
    """About page"""
    context = {
        'page_title': 'About Us',
        'team_members': [
            {'name': 'John Doe', 'role': 'Lead Instructor'},
            {'name': 'Jane Smith', 'role': 'Teaching Assistant'},
            {'name': 'Bob Johnson', 'role': 'Mentor'}
        ]
    }
    return render(request, 'week_two/about.html', context)

