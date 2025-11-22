# Week 3: Models & Database Integration (with PostgreSQL Basics)

## Django Training Session Guide - Week 3

---

## Table of Contents

1. [Introduction](#introduction)
2. [Relational Database &amp; PostgreSQL Fundamentals](#relational-database--postgresql-fundamentals)
3. [Working with Django Models](#working-with-django-models)
4. [Django Migration Lifecycle](#django-migration-lifecycle)
5. [Django ORM Querying &amp; Optimization](#django-orm-querying--optimization)
6. [Putting It All Together: Student Course Tracker (Django Edition)](#putting-it-all-together-student-course-tracker-django-edition)
7. [Hands-On Exercises](#hands-on-exercises)
8. [Summary &amp; Next Steps](#summary--next-steps)

---

## Introduction

This week focuses on translating structured data into Django models and using the ORM to work with that data. You'll explore how Django manages structured data using databases, beginning with relational database concepts and PostgreSQL fundamentals, then moving to Django's model layer.

### Week Overview

By the end of this week, you'll be able to:
- Explain the core concepts of relational databases — tables, keys, and relationships.
- Create and manage a PostgreSQL database locally using SQL commands.
- Configure Django to connect securely to a PostgreSQL instance.
- Define Django models and understand how they represent database tables.
- Apply migrations to modify database schemas safely.
- Query and optimize data access using Django's ORM.
- Use `select_related()` and `prefetch_related()` to improve performance.
- Test and explore ORM queries interactively in the Django shell.

### What We'll Build

A complete **Student Course Tracker** application that demonstrates:
- A `week_three` app with `Student`, `Course`, and `Enrollment` models
- Views and templates to list students and courses
- An analytics dashboard using ORM aggregations
- Query optimization techniques

### Session Structure

For the demo, we'll use the existing SQLite database (default for this project). During your session, you can explain how to adapt these steps to PostgreSQL; we won't configure PostgreSQL in this workspace now.

**Teaching Approach:**
- For each concept, show the raw SQL first, then the equivalent Django ORM code
- Explain what Django is doing under the hood
- Use the Django shell for interactive demonstrations
- Compare query performance with and without optimization

> **Note:** Detailed SQL ↔ Django ORM examples are provided in the [Django ORM Querying & Optimization](#django-orm-querying--optimization) section.

---

## Relational Database & PostgreSQL Fundamentals

### Learning Objectives

By the end of this section, you should be able to:
- Understand relational database concepts (tables, rows, columns, keys).
- Learn how relationships (one-to-many, many-to-many) connect data logically.
- Install and connect to PostgreSQL using psql or pgAdmin.
- Create and manage databases and tables.
- Execute SQL operations: CREATE DATABASE, CREATE TABLE, INSERT, SELECT, UPDATE, DELETE
- Write conditional queries using WHERE, ORDER BY, and LIMIT.
- Understand SQL JOINs conceptually and how Django ORM abstracts them.

### Key Concepts

#### What is a Relational Database?

A **relational database** organizes data into **tables** (also called relations). Each table has:
- **Columns** (fields) that define the type of data stored
- **Rows** (records) that contain actual data instances

**Example: Students Table**

| id | first_name | last_name | email                |
|----|-----------|-----------|---------------------|
| 1  | Alice     | Johnson   | alice@example.com   |
| 2  | Bob       | Smith     | bob@example.com     |

#### Primary and Foreign Keys

- **Primary Key (PK)**: A unique identifier for each row in a table (usually `id`)
- **Foreign Key (FK)**: A field that references the primary key of another table, establishing relationships

#### Types of Relationships

1. **One-to-Many**: One record in Table A relates to many records in Table B
   - Example: One student can have many enrollments
   
2. **Many-to-Many**: Many records in Table A relate to many records in Table B
   - Example: Students can enroll in many courses, and courses can have many students
   - Implemented using a **junction/through table** (e.g., `Enrollment`)

3. **One-to-One**: One record in Table A relates to exactly one record in Table B
   - Example: A user profile linked to a user account

### PostgreSQL Installation & Setup

#### Installing PostgreSQL

**macOS:**
```bash
brew install postgresql@15
brew services start postgresql@15
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
```

**Windows:**
Download the installer from [postgresql.org](https://www.postgresql.org/download/windows/)

#### Connecting to PostgreSQL

Using `psql` (PostgreSQL command-line interface):

```bash
psql -U postgres
```

Or connect to a specific database:
```bash
psql -U postgres -d mydatabase
```

#### Basic PostgreSQL Commands

```sql
-- List all databases
\l

-- Connect to a database
\c database_name

-- List all tables in current database
\dt

-- Describe a table structure
\d table_name

-- Quit psql
\q
```

### SQL Fundamentals for Django Developers

#### Creating a Database

```sql
CREATE DATABASE student_tracker;
```

Connect to it:
```bash
psql -U postgres -d student_tracker
```

#### Creating Tables

```sql
CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    enrollment_date DATE
);

CREATE TABLE courses (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    duration_weeks INTEGER DEFAULT 0,
    start_date DATE
);

CREATE TABLE enrollments (
    id SERIAL PRIMARY KEY,
    student_id INTEGER REFERENCES students(id) ON DELETE CASCADE,
    course_id INTEGER REFERENCES courses(id) ON DELETE CASCADE,
    enrolled_on DATE,
    grade VARCHAR(5),
    UNIQUE(student_id, course_id)
);
```

**Key SQL Concepts:**
- `SERIAL`: Auto-incrementing integer (maps to Django's `AutoField`)
- `PRIMARY KEY`: Unique identifier
- `REFERENCES`: Foreign key constraint
- `ON DELETE CASCADE`: Delete related records when parent is deleted
- `UNIQUE`: Ensure no duplicate values

#### Inserting Data

```sql
INSERT INTO students (first_name, last_name, email, enrollment_date)
VALUES ('Alice', 'Johnson', 'alice@example.com', '2024-01-15');

INSERT INTO courses (title, description, duration_weeks, start_date)
VALUES ('Python Basics', 'Introduction to Python programming', 8, '2024-02-01');

INSERT INTO enrollments (student_id, course_id, enrolled_on)
VALUES (1, 1, '2024-01-20');
```

#### Querying Data

**Basic SELECT:**
```sql
SELECT * FROM students;
SELECT first_name, last_name FROM students;
```

**Filtering with WHERE:**
```sql
SELECT * FROM students WHERE last_name = 'Johnson';
SELECT * FROM courses WHERE duration_weeks >= 8;
```

**Ordering Results:**
```sql
SELECT * FROM students ORDER BY last_name, first_name;
SELECT * FROM courses ORDER BY start_date DESC;
```

**Limiting Results:**
```sql
SELECT * FROM students LIMIT 10;
SELECT * FROM courses ORDER BY start_date DESC LIMIT 5;
```

#### Updating Data

```sql
UPDATE students SET email = 'alice.j@example.com' WHERE id = 1;
UPDATE courses SET duration_weeks = 10 WHERE title = 'Python Basics';
```

#### Deleting Data

```sql
DELETE FROM students WHERE id = 1;
DELETE FROM enrollments WHERE student_id = 1;  -- If CASCADE is set, happens automatically
```

### Understanding JOINs

JOINs combine rows from two or more tables based on a related column.

#### INNER JOIN

Returns rows that have matching values in both tables:

```sql
SELECT s.first_name, s.last_name, c.title
FROM students s
INNER JOIN enrollments e ON e.student_id = s.id
INNER JOIN courses c ON c.id = e.course_id;
```

**Result:** List of students with their enrolled courses.

#### LEFT JOIN

Returns all rows from the left table, and matching rows from the right table (or NULL if no match):

```sql
SELECT s.first_name, s.last_name, c.title
FROM students s
LEFT JOIN enrollments e ON e.student_id = s.id
LEFT JOIN courses c ON c.id = e.course_id;
```

**Result:** All students, including those not enrolled in any course.

#### Aggregation with GROUP BY

Count enrollments per course:

```sql
SELECT c.title, COUNT(e.id) AS total_enrolled
FROM courses c
LEFT JOIN enrollments e ON e.course_id = c.id
GROUP BY c.id, c.title
ORDER BY total_enrolled DESC;
```

### Django vs Raw SQL

Django's ORM abstracts SQL, but understanding SQL helps you:
- Debug complex queries
- Optimize performance
- Understand what Django is doing under the hood

**The same JOIN query in Django ORM:**
```python
from django.db.models import Count
Course.objects.annotate(total_enrolled=Count('enrollment'))
```

### Hands-On Practice: Student Course Tracker (SQL Edition)

#### Step 1: Create the Database

```bash
psql -U postgres
```

```sql
CREATE DATABASE student_tracker;
\c student_tracker
```

#### Step 2: Create Tables

Run the CREATE TABLE statements from above.

#### Step 3: Insert Sample Data

```sql
-- Insert students
INSERT INTO students (first_name, last_name, email, enrollment_date) VALUES
('Alice', 'Johnson', 'alice@example.com', '2024-01-15'),
('Bob', 'Smith', 'bob@example.com', '2024-01-20'),
('Charlie', 'Brown', 'charlie@example.com', '2024-02-01');

-- Insert courses
INSERT INTO courses (title, description, duration_weeks, start_date) VALUES
('Python Basics', 'Introduction to Python', 8, '2024-02-01'),
('Django Web Development', 'Build web apps with Django', 10, '2024-03-01'),
('PostgreSQL Fundamentals', 'Learn database design', 6, '2024-02-15');

-- Insert enrollments
INSERT INTO enrollments (student_id, course_id, enrolled_on) VALUES
(1, 1, '2024-01-20'),
(1, 2, '2024-02-25'),
(2, 1, '2024-01-22'),
(3, 3, '2024-02-10');
```

#### Step 4: Query and Explore

**List all students:**
```sql
SELECT * FROM students;
```

**Find students enrolled in "Python Basics":**
```sql
SELECT s.first_name, s.last_name
FROM students s
JOIN enrollments e ON e.student_id = s.id
JOIN courses c ON c.id = e.course_id
WHERE c.title = 'Python Basics';
```

**Count courses per student:**
```sql
SELECT s.first_name, s.last_name, COUNT(e.course_id) AS num_courses
FROM students s
LEFT JOIN enrollments e ON e.student_id = s.id
GROUP BY s.id, s.first_name, s.last_name;
```

---

## Working with Django Models

### Learning Objectives

By the end of this section, you should be able to:
- Understand how models map directly to database tables.
- Create your first model class in Django.
- Use common field types (CharField, TextField, IntegerField, DateField, ForeignKey, ManyToManyField).
- Define relationships between models and understand cascade delete behavior.
- Use the Meta inner class for model configuration (ordering, table name, verbose name).
- Implement `__str__()` for readable model output.
- Experiment with models through the Django shell (`python manage.py shell`).

### What are Django Models?

A **model** is a Python class that represents a database table. Each attribute of the model represents a database field.

Django's ORM automatically:
- Creates database tables from your model definitions
- Handles SQL generation for queries
- Manages relationships between tables

### Creating Your First Model

#### Basic Model Structure

```python
from django.db import models

class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    enrollment_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
```

**Key Points:**
- Models inherit from `models.Model`
- Each field is an instance of a Field class (CharField, EmailField, etc.)
- `__str__()` defines how the object is displayed (in admin, shell, etc.)

### Common Field Types

#### Text Fields

```python
# Short text (requires max_length)
name = models.CharField(max_length=100)

# Long text (no max_length needed)
description = models.TextField()

# Email with validation
email = models.EmailField(unique=True)

# URL with validation
website = models.URLField(blank=True)
```

#### Numeric Fields

```python
# Positive integers only
duration = models.PositiveIntegerField(default=0)

# Any integer
score = models.IntegerField()

# Floating point
price = models.FloatField()

# Decimal (better for currency)
amount = models.DecimalField(max_digits=10, decimal_places=2)
```

#### Date & Time Fields

```python
# Date only
birth_date = models.DateField()

# Date and time
created_at = models.DateTimeField(auto_now_add=True)

# Updated automatically on save
updated_at = models.DateTimeField(auto_now=True)
```

#### Boolean Fields

```python
is_active = models.BooleanField(default=True)
is_published = models.BooleanField(default=False)
```

### Field Options

Common options that apply to all field types:

```python
field_name = models.CharField(
    max_length=100,
    null=True,           # Allow NULL in database
    blank=True,          # Allow empty in forms/validation
    default='N/A',       # Default value
    unique=True,         # Enforce uniqueness
    db_index=True,       # Create database index
    verbose_name='Field Name',  # Human-readable name
    help_text='Enter your name'  # Help text for forms
)
```

**Important Distinction:**
- `null=True`: Database-level (allows NULL in DB column)
- `blank=True`: Validation-level (allows empty in Django forms)

### Defining Relationships

#### One-to-Many (ForeignKey)

One student has many enrollments:

```python
class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrolled_on = models.DateField()
```

**on_delete Options:**
- `CASCADE`: Delete related objects when parent is deleted
- `PROTECT`: Prevent deletion if related objects exist
- `SET_NULL`: Set FK to NULL (requires `null=True`)
- `SET_DEFAULT`: Set FK to default value

#### Many-to-Many

Students can enroll in many courses, courses have many students:

```python
class Course(models.Model):
    title = models.CharField(max_length=200)
    students = models.ManyToManyField('Student', through='Enrollment', related_name='courses')
```

**Key Points:**
- `through='Enrollment'`: Use a custom intermediary model
- `related_name='courses'`: Access courses from student via `student.courses.all()`

Without a `through` model:
```python
class Course(models.Model):
    students = models.ManyToManyField(Student)  # Django creates junction table automatically
```

#### One-to-One

One user has one profile:

```python
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField()
```

### The Meta Class

Configure model-level options:

```python
class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)

    class Meta:
        # Default ordering
        ordering = ['last_name', 'first_name']
        
        # Custom table name
        db_table = 'my_students'
        
        # Human-readable names
        verbose_name = 'Student'
        verbose_name_plural = 'Students'
        
        # Compound uniqueness constraint
        unique_together = [['first_name', 'last_name']]
        
        # Indexes
        indexes = [
            models.Index(fields=['last_name', 'first_name']),
        ]
```

### Demo: Week Three App Models

Let's examine the actual models from our `week_three` demo app:

#### Student Model (`week_three/models.py`)

```python
class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    enrollment_date = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
```

**Explanation:**
- `unique=True` on email prevents duplicate email addresses
- `null=True, blank=True` makes enrollment_date optional
- `ordering` ensures students are always sorted by name
- `__str__()` provides readable representation: "Alice Johnson"

#### Course Model

```python
class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    duration_weeks = models.PositiveIntegerField(default=0)
    start_date = models.DateField(null=True, blank=True)
    students = models.ManyToManyField('Student', through='Enrollment', related_name='courses')

    class Meta:
        ordering = ['title']

    def __str__(self):
        return self.title
```

**Explanation:**
- `TextField` for long descriptions (no max_length)
- `PositiveIntegerField` ensures duration is never negative
- `ManyToManyField` with `through='Enrollment'` enables extra data on the relationship
- `related_name='courses'` allows `student.courses.all()`

#### Enrollment Model (Through Table)

```python
class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrolled_on = models.DateField(null=True, blank=True)
    grade = models.CharField(max_length=5, blank=True, null=True)

    class Meta:
        unique_together = ('student', 'course')
        ordering = ['-enrolled_on']

    def __str__(self):
        return f"{self.student} → {self.course}"
```

**Explanation:**
- Two ForeignKeys establish the many-to-many relationship
- `unique_together` prevents duplicate enrollments
- Extra fields: `enrolled_on` (when enrolled) and `grade`
- `ordering = ['-enrolled_on']` shows newest enrollments first

### Working in the Django Shell

The Django shell is an interactive Python environment with access to your models.

#### Starting the Shell

```bash
python manage.py shell
```

#### Basic Operations

**Import models:**
```python
from week_three.models import Student, Course, Enrollment
```

**Create objects:**
```python
# Method 1: Create and save
student = Student(first_name='Alice', last_name='Johnson', email='alice@example.com')
student.save()

# Method 2: Create in one step
student = Student.objects.create(
    first_name='Bob',
    last_name='Smith',
    email='bob@example.com'
)
```

**Retrieve objects:**
```python
# Get all students
students = Student.objects.all()

# Get one student by pk
student = Student.objects.get(pk=1)

# Filter students
students = Student.objects.filter(last_name='Johnson')
```

**Update objects:**
```python
student = Student.objects.get(pk=1)
student.email = 'alice.new@example.com'
student.save()
```

**Delete objects:**
```python
student = Student.objects.get(pk=1)
student.delete()
```

**Work with relationships:**
```python
# Get a student's courses
student = Student.objects.get(pk=1)
courses = student.courses.all()

# Get a course's students
course = Course.objects.get(pk=1)
students = course.students.all()

# Create an enrollment (many-to-many through)
from datetime import date
enrollment = Enrollment.objects.create(
    student=student,
    course=course,
    enrolled_on=date.today()
)
```

### Hands-On Practice: Student Course Tracker (Django Edition)

#### Step 1: Create the App

```bash
python manage.py startapp week_three
```

#### Step 2: Define Models

Create the `Student`, `Course`, and `Enrollment` models as shown above in `week_three/models.py`.

#### Step 3: Register the App

In `settings.py`:
```python
INSTALLED_APPS = [
    # ...
    'week_three',
]
```

#### Step 4: Create and Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

#### Step 5: Add Data via Shell

```bash
python manage.py shell
```

```python
from week_three.models import Student, Course, Enrollment
from datetime import date

# Create students
alice = Student.objects.create(first_name='Alice', last_name='Johnson', email='alice@example.com', enrollment_date=date(2024, 1, 15))
bob = Student.objects.create(first_name='Bob', last_name='Smith', email='bob@example.com', enrollment_date=date(2024, 1, 20))

# Create courses
python_course = Course.objects.create(title='Python Basics', description='Intro to Python', duration_weeks=8, start_date=date(2024, 2, 1))
django_course = Course.objects.create(title='Django Web Dev', description='Build apps with Django', duration_weeks=10, start_date=date(2024, 3, 1))

# Create enrollments
Enrollment.objects.create(student=alice, course=python_course, enrolled_on=date(2024, 1, 20))
Enrollment.objects.create(student=alice, course=django_course, enrolled_on=date(2024, 2, 25))
Enrollment.objects.create(student=bob, course=python_course, enrolled_on=date(2024, 1, 22))
```

#### Step 6: Create Views

In `week_three/views.py`:

```python
from django.shortcuts import render, get_object_or_404
from .models import Student, Course

def student_list(request):
    students = Student.objects.all()
    return render(request, 'week_three/student_list.html', {'students': students})

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'week_three/course_list.html', {'courses': courses})
```

#### Step 7: Create Templates

`week_three/templates/week_three/student_list.html`:

```django
{% extends 'week_two/base.html' %}

{% block content %}
<h1>Students</h1>
<div class="student-list">
    {% for student in students %}
    <div class="card">
        <h3>{{ student.first_name }} {{ student.last_name }}</h3>
        <p>Email: {{ student.email }}</p>
        <p>Courses:
            {% for course in student.courses.all %}
                <span class="tag">{{ course.title }}</span>
            {% empty %}
                <span>No courses</span>
            {% endfor %}
        </p>
    </div>
    {% endfor %}
</div>
{% endblock %}
```

---

## Django Migration Lifecycle

### Learning Objectives

By the end of this section, you should be able to:
- Understand migrations as version control for your database schema.
- Learn key commands: `makemigrations`, `migrate`, `showmigrations`, `sqlmigrate`
- Understand how Django tracks schema versions per app.
- Safely rename, drop, or alter fields.
- Handle migration conflicts in team environments.
- Rollback and re-apply migrations.

### What are Migrations?

**Migrations** are Django's way of propagating model changes (adding fields, deleting models, etc.) into your database schema. They act as **version control for your database**.

Each migration is a Python file that describes:
- What changes to make
- How to apply them (forward)
- How to reverse them (backward)

### Key Migration Commands

#### 1. `makemigrations` - Create Migration Files

Detects changes in your models and generates migration files:

```bash
python manage.py makemigrations
```

Specify an app:
```bash
python manage.py makemigrations week_three
```

Create an empty migration (for custom operations):
```bash
python manage.py makemigrations --empty week_three
```

**Output:**
```
Migrations for 'week_three':
  week_three/migrations/0001_initial.py
    - Create model Student
    - Create model Course
    - Create model Enrollment
```

#### 2. `migrate` - Apply Migrations

Apply all pending migrations:

```bash
python manage.py migrate
```

Apply migrations for a specific app:
```bash
python manage.py migrate week_three
```

Migrate to a specific migration:
```bash
python manage.py migrate week_three 0001
```

**Output:**
```
Operations to perform:
  Apply all migrations: week_three
Running migrations:
  Applying week_three.0001_initial... OK
```

#### 3. `showmigrations` - Check Migration Status

List all migrations and their status:

```bash
python manage.py showmigrations
```

Show migrations for one app:
```bash
python manage.py showmigrations week_three
```

**Output:**
```
week_three
 [X] 0001_initial
 [ ] 0002_course_duration_weeks
```

`[X]` = applied, `[ ]` = pending

#### 4. `sqlmigrate` - Inspect SQL

See the SQL that a migration will execute:

```bash
python manage.py sqlmigrate week_three 0001
```

**Output:**
```sql
BEGIN;
--
-- Create model Student
--
CREATE TABLE "week_three_student" (
    "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
    "first_name" varchar(50) NOT NULL,
    "last_name" varchar(50) NOT NULL,
    "email" varchar(254) NOT NULL UNIQUE
);
...
COMMIT;
```

### Migration Workflow

#### The Standard Workflow

1. **Make model changes** in `models.py`
2. **Generate migration**: `python manage.py makemigrations`
3. **Review migration file** (optional but recommended)
4. **Inspect SQL** (optional): `python manage.py sqlmigrate app_name 0001`
5. **Apply migration**: `python manage.py migrate`

#### Example: Adding a Field

**Step 1:** Add field to model

```python
class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    # New field
    duration_weeks = models.PositiveIntegerField(default=0)
```

**Step 2:** Create migration

```bash
python manage.py makemigrations
```

**Output:**
```
Migrations for 'week_three':
  week_three/migrations/0002_course_duration_weeks.py
    - Add field duration_weeks to course
```

**Step 3:** Review the migration file

`week_three/migrations/0002_course_duration_weeks.py`:

```python
from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [
        ('week_three', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='course',
            name='duration_weeks',
            field=models.PositiveIntegerField(default=0),
        ),
    ]
```

**Step 4:** Apply migration

```bash
python manage.py migrate
```

### Common Migration Scenarios

#### Renaming a Field

Django can't automatically detect renames. You have two options:

**Option 1: Let Django handle it (creates drop + add)**
```python
# Old
class Student(models.Model):
    name = models.CharField(max_length=100)

# New
class Student(models.Model):
    full_name = models.CharField(max_length=100)
```

Run `makemigrations` - Django will drop `name` and add `full_name` (data loss!)

**Option 2: Use RenameField operation**

Manually edit the migration:
```python
operations = [
    migrations.RenameField(
        model_name='student',
        old_name='name',
        new_name='full_name',
    ),
]
```

#### Deleting a Field

```python
# Remove field from model
class Course(models.Model):
    title = models.CharField(max_length=200)
    # description = models.TextField()  # Removed
```

```bash
python manage.py makemigrations
python manage.py migrate
```

#### Changing Field Type

```python
# Old
duration = models.IntegerField()

# New
duration = models.PositiveIntegerField()
```

Django will generate an `AlterField` operation. Be cautious - some type changes may cause data loss.

#### Making a Field Required (removing null=True)

**Problem:** Existing rows have NULL values

**Solution:** Two-step migration

1. Add field with `null=True`:
```python
new_field = models.CharField(max_length=100, null=True)
```

2. Populate the field (via data migration or manually)

3. Remove `null=True`:
```python
new_field = models.CharField(max_length=100)
```

### Handling Migration Conflicts

#### Scenario: Two Developers Create Migrations

Developer A creates `0002_add_field_x.py`
Developer B creates `0002_add_field_y.py`

Both depend on `0001_initial.py` - conflict!

**Solution:**

1. Pull latest changes
2. Rename your migration file to `0003_...`
3. Update the `dependencies` to point to `0002_...`
4. Run `migrate`

Or use:
```bash
python manage.py makemigrations --merge
```

### Rolling Back Migrations

#### Revert to a Specific Migration

```bash
python manage.py migrate week_three 0001
```

This **unapplies** all migrations after `0001`.

#### Completely Undo an App's Migrations

```bash
python manage.py migrate week_three zero
```

This drops all tables for that app.

### Data Migrations

Sometimes you need to transform data, not just schema.

#### Creating a Data Migration

```bash
python manage.py makemigrations --empty week_three
```

Edit the migration file:

```python
from django.db import migrations

def populate_duration(apps, schema_editor):
    Course = apps.get_model('week_three', 'Course')
    for course in Course.objects.all():
        course.duration_weeks = 8  # Default value
        course.save()

def reverse_populate(apps, schema_editor):
    pass  # Optionally define reverse operation

class Migration(migrations.Migration):
    dependencies = [
        ('week_three', '0002_course_duration_weeks'),
    ]

    operations = [
        migrations.RunPython(populate_duration, reverse_populate),
    ]
```

### Hands-On Practice: Model Evolution Demo

#### Exercise 1: Add a New Field

1. Add `duration_weeks` to the `Course` model
2. Run `makemigrations`
3. Inspect with `sqlmigrate`
4. Apply with `migrate`
5. Verify in the Django shell

#### Exercise 2: Modify an Existing Field

1. Change `duration_weeks` from `IntegerField` to `PositiveIntegerField`
2. Generate and apply migration
3. Verify the change

#### Exercise 3: Remove a Field

1. Comment out the `description` field in `Course`
2. Generate migration
3. Review the generated SQL
4. Apply migration

#### Exercise 4: Rollback

1. Check migration history: `showmigrations`
2. Rollback to `0001`: `migrate week_three 0001`
3. Verify field is gone
4. Re-apply: `migrate week_three`

---

## Django ORM Querying & Optimization

### Learning Objectives

By the end of this section, you should be able to:
- Use Django ORM methods to perform queries: `all()`, `filter()`, `get()`, `exclude()`.
- Apply field lookups (`__icontains`, `__gte`, `__lte`, `__in`, `__isnull`).
- Order and slice results (`order_by()`, `[start:end]`).
- Combine queries using `Q` and `F` expressions.
- Perform aggregation and annotation (`aggregate()`, `annotate()`).
- Explore related object lookups (foreign key & reverse relationships).
- Optimize data fetching with `select_related()`, `prefetch_related()`, `only()`, `defer()`.
- Evaluate query performance through the Django shell and basic debug toolbar insights.

### QuerySet Basics

A **QuerySet** is a collection of database queries. QuerySets are:
- **Lazy**: No database query is executed until you evaluate the QuerySet
- **Chainable**: You can filter, order, and slice them
- **Cached**: Results are cached after first evaluation

### Basic Query Methods

#### `all()` - Get All Objects

```python
students = Student.objects.all()
```

Equivalent SQL:
```sql
SELECT * FROM week_three_student;
```

#### `filter()` - Filter Results (WHERE)

```python
students = Student.objects.filter(last_name='Johnson')
```

Equivalent SQL:
```sql
SELECT * FROM week_three_student WHERE last_name = 'Johnson';
```

Multiple conditions (AND):
```python
students = Student.objects.filter(last_name='Johnson', first_name='Alice')
```

#### `exclude()` - Exclude Results (WHERE NOT)

```python
students = Student.objects.exclude(last_name='Johnson')
```

Equivalent SQL:
```sql
SELECT * FROM week_three_student WHERE NOT (last_name = 'Johnson');
```

#### `get()` - Get Single Object

```python
student = Student.objects.get(pk=1)
# or
student = Student.objects.get(email='alice@example.com')
```

**Important:** 
- Raises `DoesNotExist` if not found
- Raises `MultipleObjectsReturned` if more than one match
- Use `get_object_or_404()` in views for user-facing queries

### Field Lookups

Field lookups allow you to specify how to compare values.

#### Exact Match

```python
Student.objects.filter(last_name='Johnson')
# or explicitly
Student.objects.filter(last_name__exact='Johnson')
```

#### Case-Insensitive Match

```python
Student.objects.filter(last_name__iexact='johnson')
```

#### Contains

```python
Student.objects.filter(email__contains='example')
Student.objects.filter(email__icontains='EXAMPLE')  # case-insensitive
```

#### Starts With / Ends With

```python
Student.objects.filter(first_name__startswith='A')
Student.objects.filter(email__endswith='example.com')
```

#### Comparisons

```python
# Greater than
Course.objects.filter(duration_weeks__gt=8)

# Greater than or equal
Course.objects.filter(duration_weeks__gte=8)

# Less than
Course.objects.filter(duration_weeks__lt=10)

# Less than or equal
Course.objects.filter(duration_weeks__lte=10)
```

#### In List

```python
Student.objects.filter(id__in=[1, 2, 3])
Student.objects.filter(last_name__in=['Johnson', 'Smith'])
```

#### Null Checks

```python
# Is null
Student.objects.filter(enrollment_date__isnull=True)

# Is not null
Student.objects.filter(enrollment_date__isnull=False)
```

#### Date Comparisons

```python
from datetime import date

Student.objects.filter(enrollment_date__year=2024)
Student.objects.filter(enrollment_date__month=1)
Student.objects.filter(enrollment_date__gte=date(2024, 1, 1))
```

### Ordering Results

#### `order_by()` - Sort Results

```python
# Ascending
Student.objects.order_by('last_name')

# Descending (add minus sign)
Student.objects.order_by('-enrollment_date')

# Multiple fields
Student.objects.order_by('last_name', 'first_name')
```

#### Random Order

```python
Student.objects.order_by('?')
```

### Limiting Results

#### Slicing QuerySets

```python
# First 5 students
Student.objects.all()[:5]

# Skip first 5, get next 5
Student.objects.all()[5:10]

# Get one student (returns object, not QuerySet)
Student.objects.all()[0]
```

### Complex Queries with Q Objects

`Q` objects allow complex queries with OR and NOT logic.

#### OR Conditions

```python
from django.db.models import Q

# Students with last name Johnson OR Smith
Student.objects.filter(Q(last_name='Johnson') | Q(last_name='Smith'))
```

Equivalent SQL:
```sql
WHERE last_name = 'Johnson' OR last_name = 'Smith'
```

#### NOT Conditions

```python
Student.objects.filter(~Q(last_name='Johnson'))
```

#### Complex Combinations

```python
# (first_name contains 'Alice' OR last_name = 'Smith') AND enrollment_date is not null
Student.objects.filter(
    (Q(first_name__icontains='alice') | Q(last_name='Smith')) &
    Q(enrollment_date__isnull=False)
)
```

### F Expressions - Reference Field Values

`F()` expressions reference model field values directly in the database.

#### Compare Two Fields

```python
from django.db.models import F

# Courses where duration >= 8 weeks
Course.objects.filter(duration_weeks__gte=8)

# Using F() to reference another field (hypothetical)
# Product.objects.filter(sale_price__lt=F('regular_price'))
```

#### Update Field Based on Current Value

```python
# Increase duration by 2 weeks for all courses
Course.objects.all().update(duration_weeks=F('duration_weeks') + 2)
```

This is atomic - avoids race conditions.

### Aggregation and Annotation

#### `aggregate()` - Compute Summary Values

Returns a dictionary with aggregate values:

```python
from django.db.models import Count, Avg, Sum, Max, Min

# Total number of students
Student.objects.aggregate(total=Count('id'))
# {'total': 3}

# Average course duration
Course.objects.aggregate(avg_duration=Avg('duration_weeks'))
# {'avg_duration': 8.0}
```

#### `annotate()` - Add Computed Fields to Each Object

```python
# Add enrollment count to each course
courses = Course.objects.annotate(total_enrolled=Count('enrollment'))

for course in courses:
    print(f"{course.title}: {course.total_enrolled} students")
```

Equivalent SQL:
```sql
SELECT c.*, COUNT(e.id) AS total_enrolled
FROM week_three_course c
LEFT JOIN week_three_enrollment e ON e.course_id = c.id
GROUP BY c.id;
```

#### Combining Annotation and Filtering

```python
# Students enrolled in more than 1 course
students = Student.objects.annotate(
    num_courses=Count('courses')
).filter(num_courses__gt=1)
```

### Related Object Queries

#### Forward Relationship (Foreign Key)

```python
# Get enrollment's student
enrollment = Enrollment.objects.get(pk=1)
student = enrollment.student  # Accesses related Student object
```

#### Reverse Relationship

```python
# Get all enrollments for a student
student = Student.objects.get(pk=1)
enrollments = student.enrollment_set.all()
```

Or if you defined `related_name`:
```python
student.enrollments.all()  # If related_name='enrollments'
```

#### Spanning Relationships in Queries

```python
# Students enrolled in "Python Basics"
Student.objects.filter(courses__title='Python Basics')

# Courses with students named Alice
Course.objects.filter(students__first_name='Alice')
```

Use `__` (double underscore) to traverse relationships.

### Query Optimization

#### The N+1 Problem

**Problem:** Inefficient querying in loops

```python
students = Student.objects.all()
for student in students:
    print(student.courses.all())  # Hits database N times!
```

Total queries: 1 (get students) + N (get courses for each student) = N+1 queries

#### Solution 1: `select_related()` (for ForeignKey / OneToOne)

Pre-fetch related objects using a SQL JOIN:

```python
enrollments = Enrollment.objects.select_related('student', 'course').all()
for enrollment in enrollments:
    print(enrollment.student.first_name, enrollment.course.title)  # No extra queries!
```

**When to use:**
- Forward FK relationships
- OneToOne relationships
- Results in a single JOIN query

#### Solution 2: `prefetch_related()` (for ManyToMany / Reverse FK)

Pre-fetch related objects using separate queries:

```python
students = Student.objects.prefetch_related('courses').all()
for student in students:
    for course in student.courses.all():  # No extra queries!
        print(course.title)
```

**When to use:**
- ManyToMany relationships
- Reverse FK relationships
- Results in 2+ queries (one for each table), joined in Python

#### Demo: Performance Comparison

```python
from django.db import connection
from django.test.utils import override_settings

# Without optimization
students = Student.objects.all()
for student in students:
    _ = list(student.courses.all())
print(f"Queries: {len(connection.queries)}")

# With prefetch_related
from django.db import reset_queries
reset_queries()

students = Student.objects.prefetch_related('courses').all()
for student in students:
    _ = list(student.courses.all())
print(f"Queries: {len(connection.queries)}")
```

#### `only()` and `defer()` - Limit Loaded Fields

**`only()`**: Load only specified fields

```python
# Load only id and title
courses = Course.objects.only('id', 'title')
```

**`defer()`**: Load all fields except specified

```python
# Load everything except description
courses = Course.objects.defer('description')
```

**Use case:** Avoid loading large text/blob fields when not needed.

### Evaluating QuerySets

QuerySets are lazy - they don't hit the database until evaluated.

#### When are QuerySets evaluated?

- **Iteration**: `for student in students:`
- **Slicing**: `students[0]`
- **len()**: `len(students)`
- **list()**: `list(students)`
- **bool()**: `if students:`

#### Inspect Generated SQL

```python
qs = Course.objects.filter(duration_weeks__gte=8).order_by('title')
print(qs.query)
```

Output:
```sql
SELECT ... FROM week_three_course WHERE duration_weeks >= 8 ORDER BY title
```

### Hands-On Practice: Enrollment Analytics Dashboard

#### Exercise 1: Total Enrollments per Course

```python
from django.db.models import Count
courses = Course.objects.annotate(total_enrolled=Count('enrollment')).order_by('-total_enrolled')

for course in courses:
    print(f"{course.title}: {course.total_enrolled} students")
```

#### Exercise 2: Students Enrolled in Multiple Courses

```python
students = Student.objects.annotate(num_courses=Count('courses')).filter(num_courses__gt=1)

for student in students:
    print(f"{student}: {student.num_courses} courses")
```

#### Exercise 3: Create an Analytics View

In `week_three/views.py`:

```python
from django.shortcuts import render
from django.db.models import Count
from .models import Student, Course

def analytics(request):
    # Total enrollments per course
    courses = Course.objects.annotate(total_enrolled=Count('enrollment'))
    
    # Students enrolled in multiple courses
    students_multi = Student.objects.annotate(
        num_courses=Count('courses')
    ).filter(num_courses__gt=1)

    context = {
        'courses': courses,
        'students_multi': students_multi,
        'page_title': 'Enrollment Analytics'
    }
    return render(request, 'week_three/enrollment_analytics.html', context)
```

In `week_three/templates/week_three/enrollment_analytics.html`:

```django
{% extends 'week_two/base.html' %}

{% block content %}
<h1>Enrollment Analytics</h1>

<h2>Total Enrollments per Course</h2>
<ul>
    {% for course in courses %}
    <li>{{ course.title }} — {{ course.total_enrolled }} students</li>
    {% endfor %}
</ul>

<h2>Students Enrolled in Multiple Courses</h2>
<ul>
    {% for student in students_multi %}
    <li>{{ student }} — {{ student.num_courses }} courses</li>
    {% endfor %}
</ul>
{% endblock %}
```

#### Exercise 4: Optimization Comparison

Create a view that compares query performance:

```python
from django.db import connection, reset_queries

def optimization_demo(request):
    # Without optimization
    reset_queries()
    students_slow = Student.objects.all()
    for student in students_slow:
        _ = list(student.courses.all())
    queries_slow = len(connection.queries)

    # With prefetch_related
    reset_queries()
    students_fast = Student.objects.prefetch_related('courses').all()
    for student in students_fast:
        _ = list(student.courses.all())
    queries_fast = len(connection.queries)

    context = {
        'queries_slow': queries_slow,
        'queries_fast': queries_fast,
        'improvement': queries_slow - queries_fast
    }
    return render(request, 'week_three/optimization_demo.html', context)
```

### Comprehensive SQL ↔ Django ORM Examples for Live Sessions

Below are concrete examples you can present step-by-step during the session. For each: (1) show the raw SQL, (2) show the equivalent ORM code, and (3) explain what Django is doing under the hood.

#### 1) Select all rows (basic list)

**Raw SQL:**
```sql
SELECT * FROM week_three_student;
```

**Django ORM:**
```python
Student.objects.all()
```

**Teaching points:**
- `all()` returns a QuerySet (lazy). No DB hit until you iterate or evaluate.
- Under the hood Django will execute a SELECT for the requested columns when the queryset is evaluated.

#### 2) Filter with WHERE (simple lookup)

**Raw SQL:**
```sql
SELECT * FROM week_three_course WHERE duration_weeks >= 4 ORDER BY title;
```

**Django ORM:**
```python
Course.objects.filter(duration_weeks__gte=4).order_by('title')
```

**Teaching points:**
- Field lookups like `__gte` map to SQL operators (`>=`).
- `order_by()` adds an `ORDER BY` clause.
- Django builds parameterised queries (safe from injection).

#### 3) Retrieve single object by PK (get)

**Raw SQL:**
```sql
SELECT * FROM week_three_student WHERE id = 1 LIMIT 1;
```

**Django ORM:**
```python
Student.objects.get(pk=1)
```

**Teaching points:**
- `get()` raises `DoesNotExist` if not found and `MultipleObjectsReturned` if more than one.
- Use `get_object_or_404()` in views for friendly 404 responses.

#### 4) Join: students enrolled in a particular course (INNER JOIN)

**Raw SQL (join students → enrollments → courses):**
```sql
SELECT s.*
FROM week_three_student s
JOIN week_three_enrollment e ON e.student_id = s.id
JOIN week_three_course c ON c.id = e.course_id
WHERE c.id = 2;
```

**Django ORM (many-to-many through Enrollment):**
```python
Student.objects.filter(courses__id=2).distinct()
```

**Teaching points:**
- The ORM automatically generates the JOINs for `courses__id` lookup.
- Use `.distinct()` to avoid duplicates when joins produce repeated rows.

#### 5) Aggregation: total enrollments per course

**Raw SQL:**
```sql
SELECT c.id, c.title, COUNT(e.id) AS total_enrolled
FROM week_three_course c
LEFT JOIN week_three_enrollment e ON e.course_id = c.id
GROUP BY c.id, c.title
ORDER BY total_enrolled DESC;
```

**Django ORM:**
```python
from django.db.models import Count
Course.objects.annotate(total_enrolled=Count('enrollment')).order_by('-total_enrolled')
```

**Teaching points:**
- `annotate()` adds calculated fields to each object.
- Behind the scenes Django adds `GROUP BY` and `COUNT()` SQL clauses.

#### 6) Annotation + filter (students with more than one course)

**Raw SQL:**
```sql
SELECT s.id, s.first_name, s.last_name, COUNT(ec.course_id) AS num_courses
FROM week_three_student s
LEFT JOIN week_three_enrollment ec ON ec.student_id = s.id
GROUP BY s.id, s.first_name, s.last_name
HAVING COUNT(ec.course_id) > 1;
```

**Django ORM:**
```python
from django.db.models import Count
Student.objects.annotate(num_courses=Count('courses')).filter(num_courses__gt=1)
```

**Teaching points:**
- `HAVING` is produced when filtering an annotated aggregate.
- Explain difference between `filter()` before/after `annotate()` (affects SQL semantics).

#### 7) Complex lookups with Q (OR conditions)

**Raw SQL:**
```sql
SELECT * FROM week_three_student
WHERE first_name ILIKE '%alice%' OR last_name ILIKE '%smith%';
```

**Django ORM:**
```python
from django.db.models import Q
Student.objects.filter(Q(first_name__icontains='alice') | Q(last_name__icontains='smith'))
```

**Teaching points:**
- `Q` objects let you compose complex boolean logic (AND/OR/NOT).
- `__icontains` maps to `ILIKE` (case-insensitive) on PostgreSQL; in SQLite it's handled differently but semantics match.

#### 8) Use of `select_related()` (optimize FK joins)

**Scenario:** Show each enrollment with its student and course.

**Naive ORM (N+1 problem):**
```python
enrollments = Enrollment.objects.all()
for e in enrollments:
    print(e.student.first_name, e.course.title)
```

**Optimized ORM:**
```python
enrollments = Enrollment.objects.select_related('student', 'course').all()
for e in enrollments:
    print(e.student.first_name, e.course.title)
```

**Equivalent SQL (single join to fetch both FKs):**
```sql
SELECT e.*, s.*, c.*
FROM week_three_enrollment e
LEFT JOIN week_three_student s ON e.student_id = s.id
LEFT JOIN week_three_course c ON e.course_id = c.id;
```

**Teaching points:**
- `select_related()` uses SQL JOINs to fetch FK/one-to-one relations in the same query (good for single-object joins).
- Demonstrate timing difference by measuring query counts in the shell or using Django Debug Toolbar.

#### 9) Use of `prefetch_related()` (optimize many-to-many / reverse lookups)

**Scenario:** List courses and their students.

**Naive ORM (N+1):**
```python
courses = Course.objects.all()
for course in courses:
    for s in course.students.all():
        pass
```

**Optimized ORM:**
```python
courses = Course.objects.prefetch_related('students').all()
for course in courses:
    for s in course.students.all():
        pass
```

**Equivalent SQL behavior:**
- Django executes one query to fetch `Course` rows and a second query to fetch all related students using `IN (..)`; then it joins results in Python.

**Teaching points:**
- `prefetch_related()` is for many-to-many and reverse FK relationships where separate queries + Python-side joining is more efficient than many small queries.

#### 10) Field updating with `F()` expressions (atomic updates)

**Raw SQL:**
```sql
UPDATE week_three_course SET duration_weeks = duration_weeks + 2 WHERE id = 1;
```

**Django ORM:**
```python
from django.db.models import F
Course.objects.filter(pk=1).update(duration_weeks=F('duration_weeks') + 2)
```

**Teaching points:**
- `F()` expressions generate SQL that performs computation in the database avoiding race conditions.

#### 11) Limiting fields with `only()` / `defer()`

**Raw SQL (select only id and title):**
```sql
SELECT id, title FROM week_three_course;
```

**Django ORM:**
```python
Course.objects.only('id', 'title')
```

**Teaching points:**
- `only()` loads specified fields immediately; accessing deferred fields triggers a new query for that object.
- Use for large text fields you don't need to load.

#### 12) Inspect SQL with `query` and `sqlmigrate`

**In the shell:**
```python
qs = Course.objects.filter(duration_weeks__gte=4).order_by('title')
print(qs.query)
```

**Or inspect migration SQL:**
```bash
python manage.py sqlmigrate week_three 0001
```

**Teaching points:**
- Show students how to read the generated SQL so they understand what the ORM is doing.

### Session Tips

- For each example: show the raw SQL first, then the ORM version, then run both (or show the ORM `.query`) so students can map concepts.
- Use the Django shell (`python manage.py shell`) for interactive demos.
- Demonstrate `select_related()` vs `prefetch_related()` with timing or query count comparisons to make the performance benefits concrete.

---

## Putting It All Together: Student Course Tracker (Django Edition)

This section walks through building the complete `week_three` demo app from scratch.

### Project Structure

```
week_three/
├── __init__.py
├── admin.py
├── apps.py
├── models.py           # Student, Course, Enrollment models
├── views.py            # List, detail, and analytics views
├── urls.py             # URL routing
├── migrations/
│   ├── __init__.py
│   └── 0001_initial.py
└── templates/
    └── week_three/
        ├── student_list.html
        ├── student_detail.html
        ├── course_list.html
        └── enrollment_analytics.html
```

### Step 1: Create the App

```bash
python manage.py startapp week_three
```

### Step 2: Define Models

`week_three/models.py`:

```python
from django.db import models


class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    enrollment_date = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    duration_weeks = models.PositiveIntegerField(default=0)
    start_date = models.DateField(null=True, blank=True)
    students = models.ManyToManyField('Student', through='Enrollment', related_name='courses')

    class Meta:
        ordering = ['title']

    def __str__(self):
        return self.title


class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrolled_on = models.DateField(null=True, blank=True)
    grade = models.CharField(max_length=5, blank=True, null=True)

    class Meta:
        unique_together = ('student', 'course')
        ordering = ['-enrolled_on']

    def __str__(self):
        return f"{self.student} → {self.course}"
```

### Step 3: Register App

In `settings.py`:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'week_two',
    'week_three',  # Add this
]
```

### Step 4: Create and Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Populate Data

```bash
python manage.py shell
```

```python
from week_three.models import Student, Course, Enrollment
from datetime import date

# Create students
alice = Student.objects.create(
    first_name='Alice',
    last_name='Johnson',
    email='alice@example.com',
    enrollment_date=date(2024, 1, 15)
)

bob = Student.objects.create(
    first_name='Bob',
    last_name='Smith',
    email='bob@example.com',
    enrollment_date=date(2024, 1, 20)
)

charlie = Student.objects.create(
    first_name='Charlie',
    last_name='Brown',
    email='charlie@example.com',
    enrollment_date=date(2024, 2, 1)
)

# Create courses
python_course = Course.objects.create(
    title='Python Basics',
    description='Introduction to Python programming',
    duration_weeks=8,
    start_date=date(2024, 2, 1)
)

django_course = Course.objects.create(
    title='Django Web Development',
    description='Build web apps with Django',
    duration_weeks=10,
    start_date=date(2024, 3, 1)
)

postgres_course = Course.objects.create(
    title='PostgreSQL Fundamentals',
    description='Learn database design',
    duration_weeks=6,
    start_date=date(2024, 2, 15)
)

# Create enrollments
Enrollment.objects.create(student=alice, course=python_course, enrolled_on=date(2024, 1, 20))
Enrollment.objects.create(student=alice, course=django_course, enrolled_on=date(2024, 2, 25))
Enrollment.objects.create(student=bob, course=python_course, enrolled_on=date(2024, 1, 22))
Enrollment.objects.create(student=charlie, course=postgres_course, enrolled_on=date(2024, 2, 10))
```

### Step 6: Create Views

`week_three/views.py`:

```python
from django.shortcuts import render, get_object_or_404
from django.db.models import Count
from .models import Student, Course, Enrollment


def student_list(request):
    students = Student.objects.all()
    return render(request, 'week_three/student_list.html', {
        'students': students,
        'page_title': 'Students'
    })


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'week_three/student_detail.html', {
        'student': student,
        'page_title': str(student)
    })


def course_list(request):
    courses = Course.objects.all()
    return render(request, 'week_three/course_list.html', {
        'courses': courses,
        'page_title': 'Courses'
    })


def analytics(request):
    # Total enrollments per course
    courses = Course.objects.annotate(total_enrolled=Count('enrollment'))
    
    # Students enrolled in multiple courses
    students_multi = Student.objects.annotate(
        num_courses=Count('courses')
    ).filter(num_courses__gt=1)

    context = {
        'courses': courses,
        'students_multi': students_multi,
        'page_title': 'Enrollment Analytics'
    }
    return render(request, 'week_three/enrollment_analytics.html', context)
```

### Step 7: Configure URLs

`week_three/urls.py`:

```python
from django.urls import path
from . import views

app_name = 'week_three'

urlpatterns = [
    path('', views.student_list, name='index'),
    path('students/', views.student_list, name='student_list'),
    path('students/<int:pk>/', views.student_detail, name='student_detail'),
    path('courses/', views.course_list, name='course_list'),
    path('analytics/', views.analytics, name='analytics'),
]
```

In main `urls.py`:

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('week-two/', include('week_two.urls')),
    path('week-three/', include('week_three.urls')),  # Add this
]
```

### Step 8: Create Templates

`week_three/templates/week_three/student_list.html`:

```django
{% extends 'week_two/base.html' %}
{% load static %}

{% block content %}
<div class="page-header">
    <h1>Students</h1>
    <p class="subtitle">List of students and their enrolled courses</p>
</div>

<div class="student-list">
    {% for student in students %}
    <div class="card">
        <h3>
            <a href="{% url 'week_three:student_detail' student.pk %}">
                {{ student.first_name }} {{ student.last_name }}
            </a>
        </h3>
        <p>Email: {{ student.email }}</p>
        <p>Enrolled on: {{ student.enrollment_date }}</p>
        <p>Courses:
            {% for course in student.courses.all %}
                <span class="tag">{{ course.title }}</span>
            {% empty %}
                <span>No courses</span>
            {% endfor %}
        </p>
    </div>
    {% empty %}
    <p>No students found.</p>
    {% endfor %}
</div>
{% endblock %}
```

`week_three/templates/week_three/student_detail.html`:

```django
{% extends 'week_two/base.html' %}

{% block content %}
<div class="page-header">
    <h1>{{ student.first_name }} {{ student.last_name }}</h1>
    <p class="subtitle">Student Details</p>
</div>

<div class="student-detail">
    <p><strong>Email:</strong> {{ student.email }}</p>
    <p><strong>Enrollment Date:</strong> {{ student.enrollment_date }}</p>
    
    <h2>Enrolled Courses</h2>
    <ul>
        {% for course in student.courses.all %}
        <li>{{ course.title }} ({{ course.duration_weeks }} weeks)</li>
        {% empty %}
        <li>Not enrolled in any courses</li>
        {% endfor %}
    </ul>
    
    <a href="{% url 'week_three:student_list' %}">← Back to Students</a>
</div>
{% endblock %}
```

`week_three/templates/week_three/course_list.html`:

```django
{% extends 'week_two/base.html' %}

{% block content %}
<div class="page-header">
    <h1>Courses</h1>
    <p class="subtitle">Available courses</p>
</div>

<div class="course-list">
    {% for course in courses %}
    <div class="card">
        <h3>{{ course.title }}</h3>
        <p>{{ course.description }}</p>
        <p><strong>Duration:</strong> {{ course.duration_weeks }} weeks</p>
        <p><strong>Start Date:</strong> {{ course.start_date }}</p>
        <p><strong>Enrolled Students:</strong>
            {% for student in course.students.all %}
                {{ student.first_name }}{% if not forloop.last %}, {% endif %}
            {% empty %}
                None
            {% endfor %}
        </p>
    </div>
    {% empty %}
    <p>No courses available.</p>
    {% endfor %}
</div>
{% endblock %}
```

`week_three/templates/week_three/enrollment_analytics.html`:

```django
{% extends 'week_two/base.html' %}

{% block content %}
<div class="page-header">
    <h1>Enrollment Analytics</h1>
    <p class="subtitle">Using ORM aggregations and annotations</p>
</div>

<div class="analytics">
    <h2>Total Enrollments per Course</h2>
    <ul>
        {% for course in courses %}
        <li>{{ course.title }} — {{ course.total_enrolled }} students</li>
        {% empty %}
        <li>No course data.</li>
        {% endfor %}
    </ul>

    <h2>Students Enrolled in Multiple Courses</h2>
    <ul>
        {% for student in students_multi %}
        <li>{{ student }} — {{ student.num_courses }} courses</li>
        {% empty %}
        <li>No students enrolled in multiple courses.</li>
        {% endfor %}
    </ul>
</div>
{% endblock %}
```

### Step 9: Run the Server

```bash
python manage.py runserver
```

Visit:
- http://localhost:8000/week-three/students/
- http://localhost:8000/week-three/courses/
- http://localhost:8000/week-three/analytics/

---

## Hands-On Exercises

### Exercise 1: Add a Teacher Model

1. Create a `Teacher` model with `name` and `email`
2. Add a `ForeignKey` from `Course` to `Teacher`
3. Create and apply migrations
4. Update templates to show the teacher name

### Exercise 2: Filter by Date Range

1. Add a form to filter students by enrollment date range
2. Use `__gte` and `__lte` lookups
3. Display filtered results

### Exercise 3: Search Functionality

1. Add a search form to search students by name or email
2. Use `Q` objects for OR logic
3. Use `__icontains` for case-insensitive matching

### Exercise 4: Course Popularity Report

1. Create a view that shows courses ordered by enrollment count
2. Use `annotate()` and `Count()`
3. Add a chart or visual representation (optional)

### Exercise 5: Student Transcript

1. Create a view that shows all enrollments for a student with grades
2. Display course name, enrolled date, and grade
3. Add average grade calculation (if grades are numeric)

### Exercise 6: Optimize a View

1. Identify a view with N+1 query problem
2. Use `select_related()` or `prefetch_related()` to optimize
3. Compare query counts before and after using `connection.queries`

---

## Summary & Next Steps

### What We Covered

This week you learned:

1. **Relational Database Fundamentals**
   - Tables, rows, columns, keys
   - Relationships: one-to-many, many-to-many
   - PostgreSQL basics and SQL operations

2. **Django Models**
   - Model definition and field types
   - Relationships: ForeignKey, ManyToManyField
   - Meta options and `__str__()` methods

3. **Migrations**
   - Creating and applying migrations
   - Migration workflow and commands
   - Handling schema changes safely

4. **Django ORM**
   - Query methods: `all()`, `filter()`, `get()`, `exclude()`
   - Field lookups and complex queries with `Q`
   - Aggregation and annotation
   - Query optimization with `select_related()` and `prefetch_related()`

5. **Complete Demo Application**
   - Student Course Tracker with models, views, and templates
   - Analytics dashboard with ORM aggregations

### Key Takeaways

- **Models are Python classes** that map to database tables
- **Migrations** provide version control for your database schema
- **The ORM** abstracts SQL, but understanding SQL helps you write efficient queries
- **Query optimization** is crucial for performance - use `select_related()` and `prefetch_related()`
- **Django shell** is your best friend for testing queries

### Next Week Preview

Week 4 will cover:
- **Django Admin**: Customizing the admin interface for content management
- **Forms**: Creating, validating, and processing user input
- **Form validation**: Custom validators and error handling
- **ModelForms**: Automatically generating forms from models

### Additional Resources

- [Django Model Documentation](https://docs.djangoproject.com/en/stable/topics/db/models/)
- [Django QuerySet API Reference](https://docs.djangoproject.com/en/stable/ref/models/querysets/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Django Database Optimization](https://docs.djangoproject.com/en/stable/topics/db/optimization/)

### Practice Challenges

1. **Extend the models**: Add a `Grade` field to track numeric grades
2. **Create reports**: Build a dashboard showing course statistics
3. **Add filtering**: Implement search and filter functionality
4. **Performance test**: Use Django Debug Toolbar to identify slow queries
5. **Data migration**: Write a data migration to populate initial data

---

**Congratulations!** You now understand how Django manages data using models and the ORM. You can create database-backed applications that are efficient, maintainable, and Pythonic.
