# Week 11: Deployment, Environment Management & Advanced Django Concepts
## Django Training Session Guide

---

## Table of Contents
1. [Introduction](#introduction)
2. [Understanding Deployment](#understanding-deployment)
3. [Gunicorn - The WSGI Server](#gunicorn---the-wsgi-server)
4. [Docker & Docker Compose Basics](#docker--docker-compose-basics)
5. [Nginx for Static File Serving](#nginx-for-static-file-serving)
6. [Environment Variables & django-environ](#environment-variables--django-environ)
7. [Essential Django Internals](#essential-django-internals)
8. [Full Stack Deployment Simulation](#full-stack-deployment-simulation)
9. [Summary & Key Takeaways](#summary--key-takeaways)
10. [Hands-On Exercises](#hands-on-exercises)

---

## Introduction

Welcome to Week 11 — the final week of Django Training! 🎉 This week focuses on **Deployment, Environment Management, and Advanced Django Concepts** — preparing your Django application for the real world.

So far, you've built features, APIs, AI integrations, dashboards, and tests. Now you'll learn how to run all of that reliably **outside your local machine**.

### What We'll Cover Today
- ✅ Understanding production deployment concepts
- ✅ Gunicorn as a WSGI application server
- ✅ Docker and Docker Compose for containerization
- ✅ Nginx for reverse proxying and static files
- ✅ Environment variables with django-environ
- ✅ Django internals: Cache, Signals, Middleware, Mixins, Decorators
- ✅ Running a full production-like stack locally

### Learning Objectives
By the end of this session, you will be able to:
- Explain how Django is deployed in real production systems
- Understand Gunicorn's role as a WSGI application server
- Containerize Django using Docker and Docker Compose
- Serve static and media files using Nginx
- Manage environment variables securely using django-environ
- Apply Django internals (cache, signals, middleware, mixins, decorators)
- Run a complete Django + PostgreSQL + Gunicorn + Nginx stack locally

### Prerequisites
- Completed Weeks 1-10 of Django Training
- Understanding of Django REST Framework
- Basic familiarity with command line
- Docker Desktop installed (for hands-on practice)

---

## Understanding Deployment

### What is Deployment?

**Deployment** is the process of making your application available to users over the internet. It involves:
- Setting up servers to host your application
- Configuring databases, web servers, and security
- Managing how code updates reach production
- Ensuring reliability, security, and performance

### Development vs Production: Key Differences

| Aspect | Development | Production |
|--------|-------------|------------|
| **Server** | `python manage.py runserver` | Gunicorn, uWSGI |
| **Web Server** | None (Django serves everything) | Nginx, Apache |
| **Database** | SQLite (file-based) | PostgreSQL, MySQL |
| **Debug Mode** | `DEBUG = True` | `DEBUG = False` |
| **Static Files** | Django serves directly | Nginx/CDN serves |
| **Security** | Relaxed (localhost only) | HTTPS, firewalls, secrets |
| **Performance** | Single-threaded | Multi-worker, caching |
| **Error Handling** | Detailed error pages | Generic error pages + logging |

### Why Django's Built-in Server is Unsafe for Production

The `runserver` command is explicitly marked as **NOT for production use**:

```
⚠️ WARNING: This is a development server. Do not use it in a production deployment.
```

**Reasons:**
1. **Single-threaded** — Can only handle one request at a time
2. **No static file optimization** — Inefficient file serving
3. **No security hardening** — No HTTPS, rate limiting, etc.
4. **Crashes on errors** — Not designed for resilience
5. **No process management** — Doesn't restart on failure
6. **Development features** — Auto-reload wastes resources

### The Production Request Flow

Understanding how requests travel through a production system is crucial:

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         Production Request Flow                          │
└─────────────────────────────────────────────────────────────────────────┘

┌────────┐      ┌────────┐      ┌──────────┐      ┌────────┐      ┌──────┐
│ Client │ ──▶  │ Nginx  │ ──▶  │ Gunicorn │ ──▶  │ Django │ ──▶  │  DB  │
│(Browser│      │        │      │          │      │        │      │      │
│  App)  │ ◀──  │        │ ◀──  │          │ ◀──  │        │ ◀──  │      │
└────────┘      └────────┘      └──────────┘      └────────┘      └──────┘
     │               │
     │               ▼
     │          ┌─────────┐
     └────────▶ │ Static  │
                │ Files   │
                └─────────┘
```

**How it works:**
1. **Client** sends HTTP request to your domain
2. **Nginx** (web server) receives the request
   - If static file → serves directly (fast!)
   - If dynamic request → forwards to Gunicorn
3. **Gunicorn** (WSGI server) manages Python workers
   - Receives request from Nginx
   - Passes to Django application
4. **Django** processes the request
   - Runs views, queries database
   - Returns response
5. **Response** flows back: Django → Gunicorn → Nginx → Client

### Types of Servers

| Server Type | Examples | Purpose |
|-------------|----------|---------|
| **Web Server** | Nginx, Apache | Handle HTTP, serve static files, SSL termination |
| **Application Server** | Gunicorn, uWSGI | Run Python code, manage workers |
| **Database Server** | PostgreSQL, MySQL | Store and retrieve data |
| **Cache Server** | Redis, Memcached | Speed up repeated operations |

### Understanding WSGI

**WSGI** (Web Server Gateway Interface) is a specification that defines how web servers communicate with Python applications.

```
┌─────────────────────────────────────────────────────────────────┐
│                      WSGI Communication                         │
└─────────────────────────────────────────────────────────────────┘

                WSGI Protocol
Web Server  ◄─────────────────────►  Python Application
 (Nginx)                                 (Django)
              
  Request:  {"method": "GET", "path": "/api/courses/", ...}
  Response: {"status": 200, "body": "[{...}]", "headers": {...}}
```

Django comes with a WSGI application file:

```python
# django_training/wsgi.py
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_training.settings')
application = get_wsgi_application()
```

This `application` object is what Gunicorn uses to communicate with Django.

---

## Gunicorn - The WSGI Server

### What is Gunicorn?

**Gunicorn** (Green Unicorn) is a Python WSGI HTTP Server for UNIX. It's:
- Production-ready application server
- Pre-fork worker model (multiple processes)
- Simple to configure
- Works seamlessly with Django

```
┌──────────────────────────────────────────────────────────────┐
│                    Gunicorn Architecture                      │
└──────────────────────────────────────────────────────────────┘

                         ┌──────────────────┐
                         │  Master Process  │
                         │   (Supervisor)   │
                         └────────┬─────────┘
                                  │
            ┌─────────────────────┼─────────────────────┐
            │                     │                     │
            ▼                     ▼                     ▼
   ┌──────────────┐     ┌──────────────┐     ┌──────────────┐
   │  Worker #1   │     │  Worker #2   │     │  Worker #3   │
   │   (Django)   │     │   (Django)   │     │   (Django)   │
   └──────────────┘     └──────────────┘     └──────────────┘
```

**Key Concepts:**
- **Master Process**: Manages workers, doesn't handle requests
- **Worker Processes**: Each runs a copy of Django, handles requests
- **Pre-fork Model**: Workers created before requests arrive (fast!)

### Installing Gunicorn

```bash
pip install gunicorn
```

### Running Django with Gunicorn

**Basic command:**
```bash
gunicorn django_training.wsgi
```

This runs Django on `127.0.0.1:8000` with 1 worker.

**With more options:**
```bash
gunicorn django_training.wsgi:application \
  --bind 0.0.0.0:8000 \
  --workers 3 \
  --timeout 120 \
  --access-logfile - \
  --error-logfile -
```

**Command breakdown:**
| Option | Description |
|--------|-------------|
| `django_training.wsgi:application` | Path to WSGI application |
| `--bind 0.0.0.0:8000` | Listen on all interfaces, port 8000 |
| `--workers 3` | Number of worker processes |
| `--timeout 120` | Request timeout in seconds |
| `--access-logfile -` | Log access to stdout |
| `--error-logfile -` | Log errors to stdout |

### How Many Workers?

The general formula:
```
workers = (2 × CPU cores) + 1
```

For a 4-core machine: `(2 × 4) + 1 = 9 workers`

**Why this formula?**
- One worker per core for CPU-bound tasks
- Extra workers handle I/O waiting (database, API calls)
- The `+1` ensures there's always a worker available

### Comparing runserver vs Gunicorn

| Feature | runserver | Gunicorn |
|---------|-----------|----------|
| **Concurrent Requests** | 1 | Multiple (per worker) |
| **Auto-reload** | Yes | No (use `--reload` for dev) |
| **Static Files** | Yes | No (use Nginx) |
| **Performance** | Low | High |
| **Production Use** | ❌ Never | ✅ Recommended |
| **Process Management** | None | Built-in |

### 🎯 Mini-Exercise: Running Django with Gunicorn

**Try it yourself:**

1. **Install Gunicorn:**
   ```bash
   pip install gunicorn
   ```

2. **Run with Gunicorn:**
   ```bash
   gunicorn django_training.wsgi --bind 127.0.0.1:8000
   ```

3. **Open browser:**
   ```
   http://127.0.0.1:8000/
   ```

4. **Compare behavior:**
   - Notice: No auto-reload on code changes
   - Notice: Static files may not load (no `--insecure` flag)
   - Notice: Better handling of concurrent requests

5. **Try multiple workers:**
   ```bash
   gunicorn django_training.wsgi --bind 127.0.0.1:8000 --workers 4
   ```

**What to observe:**
- The startup message shows worker PIDs
- Each worker is a separate process
- Requests are distributed across workers

---

## Docker & Docker Compose Basics

### What is Docker?

**Docker** is a containerization platform that packages applications with all their dependencies into standardized units called **containers**.

### Why Containers?

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    The "Works on My Machine" Problem                     │
└─────────────────────────────────────────────────────────────────────────┘

Developer's Machine          Production Server
┌─────────────────┐          ┌─────────────────┐
│ Python 3.11     │          │ Python 3.9      │  ← Version mismatch!
│ PostgreSQL 15   │          │ PostgreSQL 12   │  ← Different version!
│ macOS           │          │ Ubuntu Linux    │  ← Different OS!
│ Django 5.0      │          │ Django 4.2      │  ← Package mismatch!
└─────────────────┘          └─────────────────┘

                    Result: 💥 "It works on my machine!"
```

**Docker solves this:**

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         Docker Container Solution                        │
└─────────────────────────────────────────────────────────────────────────┘

Developer's Machine          Production Server
┌─────────────────┐          ┌─────────────────┐
│   Docker        │          │   Docker        │
│ ┌─────────────┐ │          │ ┌─────────────┐ │
│ │ Container   │ │    ==    │ │ Container   │ │
│ │ Python 3.11 │ │          │ │ Python 3.11 │ │  ← Same everywhere!
│ │ PostgreSQL  │ │          │ │ PostgreSQL  │ │
│ │ Django 5.0  │ │          │ │ Django 5.0  │ │
│ └─────────────┘ │          │ └─────────────┘ │
└─────────────────┘          └─────────────────┘

                    Result: ✅ Identical environments!
```

### Core Docker Concepts

```
┌─────────────────────────────────────────────────────────────────────────┐
│                          Docker Terminology                              │
└─────────────────────────────────────────────────────────────────────────┘

┌──────────────┐     build      ┌──────────────┐      run       ┌──────────────┐
│  Dockerfile  │ ─────────────▶ │    Image     │ ─────────────▶ │  Container   │
│  (Recipe)    │                │  (Template)  │                │  (Running)   │
└──────────────┘                └──────────────┘                └──────────────┘
```

| Concept | Description | Analogy |
|---------|-------------|---------|
| **Dockerfile** | Text file with build instructions | Recipe for a cake |
| **Image** | Read-only template for containers | Cake mold |
| **Container** | Running instance of an image | The actual cake |
| **Volume** | Persistent data storage | Storage cabinet |
| **Network** | Communication between containers | Phone network |
| **Registry** | Storage for images (Docker Hub) | Library of recipes |

### Understanding a Dockerfile

A Dockerfile is a recipe that tells Docker how to build an image:

```dockerfile
# Base image - starting point
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set working directory inside container
WORKDIR /app

# Copy requirements first (for caching)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Collect static files
RUN python manage.py collectstatic --noinput

# Expose port
EXPOSE 8000

# Command to run the application
CMD ["gunicorn", "django_training.wsgi:application", "--bind", "0.0.0.0:8000"]
```

**Line-by-line explanation:**

| Instruction | Purpose |
|-------------|---------|
| `FROM python:3.11-slim` | Start with Python 3.11 base image |
| `ENV PYTHONDONTWRITEBYTECODE=1` | Don't create `.pyc` files |
| `ENV PYTHONUNBUFFERED=1` | Show Python output immediately |
| `WORKDIR /app` | Set `/app` as working directory |
| `COPY requirements.txt .` | Copy requirements file |
| `RUN pip install...` | Install Python dependencies |
| `COPY . .` | Copy all application code |
| `RUN python manage.py collectstatic` | Gather static files |
| `EXPOSE 8000` | Document that container uses port 8000 |
| `CMD [...]` | Default command when container starts |

### The .dockerignore File

Just like `.gitignore`, this file tells Docker what NOT to copy:

```
# .dockerignore
.git
.gitignore
__pycache__
*.pyc
*.pyo
.env
.venv
venv/
*.sqlite3
.DS_Store
node_modules/
react_app/
*.md
.coverage
htmlcov/
```

**Why ignore files?**
- Smaller images (faster builds, deploys)
- Security (don't include `.env` files)
- Cleaner containers (no unnecessary files)

### Basic Docker Commands

```bash
# Build an image from Dockerfile
docker build -t my-django-app .

# List images
docker images

# Run a container
docker run -p 8000:8000 my-django-app

# Run in background (detached)
docker run -d -p 8000:8000 my-django-app

# List running containers
docker ps

# List all containers (including stopped)
docker ps -a

# Stop a container
docker stop <container_id>

# Remove a container
docker rm <container_id>

# Remove an image
docker rmi <image_id>

# View container logs
docker logs <container_id>

# Execute command in running container
docker exec -it <container_id> bash
```

### Docker Compose

**Docker Compose** orchestrates multiple containers together. Instead of running several `docker run` commands, you define everything in one file.

```yaml
# docker-compose.yml
version: '3.8'

services:
  # Django application
  web:
    build: .
    command: gunicorn django_training.wsgi:application --bind 0.0.0.0:8000
    volumes:
      - .:/app
      - static_volume:/app/staticfiles
    ports:
      - "8000:8000"
    environment:
      - DEBUG=0
      - DATABASE_URL=postgres://postgres:postgres@db:5432/django_db
    depends_on:
      - db

  # PostgreSQL database
  db:
    image: postgres:15
    volumes:
      - postgres_data:/var/lib/postgresql/data
    environment:
      - POSTGRES_DB=django_db
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=postgres

volumes:
  postgres_data:
  static_volume:
```

**Understanding the structure:**

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      Docker Compose Architecture                         │
└─────────────────────────────────────────────────────────────────────────┘

                    docker-compose.yml
                           │
       ┌───────────────────┼───────────────────┐
       │                   │                   │
       ▼                   ▼                   ▼
  ┌─────────┐        ┌─────────┐        ┌─────────┐
  │   web   │  ───▶  │   db    │        │ volumes │
  │ (Django)│        │(Postgres│        │         │
  │         │        │         │        │         │
  └─────────┘        └─────────┘        └─────────┘
       │                   │                   │
       ▼                   ▼                   ▼
  Port 8000            Port 5432          Persistent
  exposed              internal             data
```

### Docker Compose Commands

```bash
# Build and start all services
docker compose up

# Build and start in background
docker compose up -d

# Build images without starting
docker compose build

# Stop all services
docker compose down

# Stop and remove volumes (⚠️ deletes data!)
docker compose down -v

# View logs
docker compose logs

# View logs for specific service
docker compose logs web

# Execute command in service
docker compose exec web python manage.py migrate

# Restart a service
docker compose restart web
```

### Environment Variables in Docker Compose

There are multiple ways to pass environment variables:

**1. Inline in docker-compose.yml:**
```yaml
environment:
  - DEBUG=0
  - SECRET_KEY=your-secret-key
```

**2. Using .env file:**
```yaml
# docker-compose.yml
services:
  web:
    env_file:
      - .env
```

```bash
# .env
DEBUG=0
SECRET_KEY=your-secret-key
DATABASE_URL=postgres://user:pass@db:5432/dbname
```

**3. Variable substitution:**
```yaml
# docker-compose.yml
services:
  web:
    environment:
      - DEBUG=${DEBUG:-0}
      - SECRET_KEY=${SECRET_KEY}
```

### 🎯 Mini-Exercise: Understanding Docker Compose

**Analyze this docker-compose.yml:**

```yaml
version: '3.8'

services:
  web:
    build: .
    command: gunicorn django_training.wsgi:application --bind 0.0.0.0:8000 --workers 3
    volumes:
      - static_volume:/app/staticfiles
      - media_volume:/app/media
    expose:
      - "8000"
    environment:
      - DEBUG=0
      - DATABASE_URL=postgres://postgres:postgres@db:5432/django_db
    depends_on:
      - db

  db:
    image: postgres:15-alpine
    volumes:
      - postgres_data:/var/lib/postgresql/data
    environment:
      - POSTGRES_DB=django_db
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=postgres

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
    volumes:
      - static_volume:/app/staticfiles:ro
      - media_volume:/app/media:ro
      - ./nginx.conf:/etc/nginx/conf.d/default.conf:ro
    depends_on:
      - web

volumes:
  postgres_data:
  static_volume:
  media_volume:
```

**Questions to answer:**
1. How many services are defined?
2. Which service is exposed to the outside world?
3. What's the difference between `ports` and `expose`?
4. What does `:ro` mean in volume mounts?
5. Why does `nginx` depend on `web`?
6. What's the startup order of services?

**Answers:**
1. Three services: web, db, nginx
2. Only nginx exposes port 80 to the host
3. `ports` maps to host; `expose` only internal
4. `:ro` = read-only mount
5. Nginx needs web to be running to proxy requests
6. db → web → nginx (based on depends_on)

---

## Nginx for Static File Serving

### What is Nginx?

**Nginx** (pronounced "engine-x") is a high-performance web server used for:
- **Reverse proxying** — forwarding requests to application servers
- **Static file serving** — efficiently serving CSS, JavaScript, images
- **Load balancing** — distributing requests across multiple servers
- **SSL termination** — handling HTTPS encryption

### Why Use Nginx with Django?

```
┌─────────────────────────────────────────────────────────────────────────┐
│                     Without Nginx (Inefficient)                          │
└─────────────────────────────────────────────────────────────────────────┘

Client  ───▶  Gunicorn/Django  ───▶  Database
                  │
                  ├── /api/courses/     ← Dynamic ✅
                  ├── /static/style.css ← Wasteful! Python serves CSS 🐌
                  └── /media/image.jpg  ← Wasteful! Python serves images 🐌


┌─────────────────────────────────────────────────────────────────────────┐
│                       With Nginx (Efficient)                             │
└─────────────────────────────────────────────────────────────────────────┘

                              ┌── /static/*  ──▶ Static Files (Direct) ⚡
                              │
Client  ───▶  Nginx  ─────────┼── /media/*   ──▶ Media Files (Direct) ⚡
                              │
                              └── /* (other) ──▶ Gunicorn/Django ──▶ Database
```

**Benefits:**
- **10-100x faster** static file serving
- **Frees up Django** to handle business logic
- **Caching** for static content
- **Compression** (gzip) built-in
- **Security** layer in front of application

### Reverse Proxy vs Application Server

| Concept | Nginx (Reverse Proxy) | Gunicorn (App Server) |
|---------|----------------------|----------------------|
| **Purpose** | Route requests, serve static files | Run Python code |
| **Language** | C | Python |
| **Static Files** | Excellent | Not designed for this |
| **Dynamic Content** | Cannot process | Processes Django views |
| **Concurrency** | Very high (thousands) | Limited by workers |
| **Role** | Front door / traffic cop | Backend worker |

### Django Static Files in Production

In development, Django's `runserver` serves static files automatically. In production, you need to:

1. **Collect all static files:**
   ```bash
   python manage.py collectstatic
   ```
   
   This copies all static files from apps to `STATIC_ROOT`.

2. **Configure settings.py:**
   ```python
   # settings.py
   STATIC_URL = '/static/'
   STATIC_ROOT = BASE_DIR / 'staticfiles'
   
   MEDIA_URL = '/media/'
   MEDIA_ROOT = BASE_DIR / 'media'
   ```

3. **Configure Nginx to serve them.**

### Understanding collectstatic

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        collectstatic Process                             │
└─────────────────────────────────────────────────────────────────────────┘

Before collectstatic:
├── week_two/static/week_two/css/style.css
├── week_four/static/week_four/js/forms.js
├── week_eight/static/week_eight/css/chat.css
└── admin/static/admin/css/base.css (Django admin)

                    python manage.py collectstatic
                              │
                              ▼

After collectstatic (in STATIC_ROOT):
staticfiles/
├── week_two/css/style.css
├── week_four/js/forms.js
├── week_eight/css/chat.css
├── admin/css/base.css
└── admin/js/...
```

### Basic Nginx Configuration

```nginx
# nginx.conf

# Upstream definition - where to proxy requests
upstream django {
    server web:8000;  # 'web' is the Docker service name
}

server {
    listen 80;
    server_name localhost;

    # Maximum upload size
    client_max_body_size 10M;

    # Static files - served directly by Nginx
    location /static/ {
        alias /app/staticfiles/;
        expires 30d;  # Cache for 30 days
        add_header Cache-Control "public, immutable";
    }

    # Media files - served directly by Nginx
    location /media/ {
        alias /app/media/;
        expires 7d;
    }

    # All other requests go to Django
    location / {
        proxy_pass http://django;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

**Configuration breakdown:**

| Directive | Purpose |
|-----------|---------|
| `upstream django` | Defines backend server(s) |
| `listen 80` | Listen on port 80 |
| `location /static/` | Match URLs starting with /static/ |
| `alias /app/staticfiles/` | Serve files from this directory |
| `expires 30d` | Browser cache for 30 days |
| `proxy_pass http://django` | Forward to upstream |
| `proxy_set_header` | Pass client info to Django |

### Request Flow Visualization

```
┌─────────────────────────────────────────────────────────────────────────┐
│                     Complete Request Flow with Nginx                     │
└─────────────────────────────────────────────────────────────────────────┘

1. Static File Request: GET /static/css/style.css
   ┌────────┐     ┌────────┐     ┌──────────────┐
   │ Client │ ──▶ │ Nginx  │ ──▶ │ Static Files │
   │        │ ◀── │        │ ◀── │  (on disk)   │
   └────────┘     └────────┘     └──────────────┘
   Total time: ~5ms ⚡

2. Dynamic Request: GET /api/courses/
   ┌────────┐     ┌────────┐     ┌──────────┐     ┌────────┐     ┌────┐
   │ Client │ ──▶ │ Nginx  │ ──▶ │ Gunicorn │ ──▶ │ Django │ ──▶ │ DB │
   │        │ ◀── │        │ ◀── │          │ ◀── │        │ ◀── │    │
   └────────┘     └────────┘     └──────────┘     └────────┘     └────┘
   Total time: ~50-200ms (depends on query)

3. Media Upload: POST /upload/
   ┌────────┐     ┌────────┐     ┌──────────┐     ┌────────┐
   │ Client │ ──▶ │ Nginx  │ ──▶ │ Gunicorn │ ──▶ │ Django │
   │(upload)│     │(buffer)│     │          │     │(save)  │
   └────────┘     └────────┘     └──────────┘     └────────┘
                       │
                       ▼
                 ┌───────────┐
                 │Media Files│
                 │  (disk)   │
                 └───────────┘
```

### 🎯 Mini-Exercise: Nginx Configuration Analysis

**Given this Nginx configuration, answer the questions:**

```nginx
upstream django {
    server web:8000;
}

server {
    listen 80;
    server_name myapp.example.com;

    location /static/ {
        alias /var/www/staticfiles/;
        expires 30d;
    }

    location /media/ {
        alias /var/www/media/;
        expires 7d;
    }

    location /api/ {
        proxy_pass http://django;
        proxy_set_header Host $host;
    }

    location / {
        proxy_pass http://django;
        proxy_set_header Host $host;
    }
}
```

**Questions:**
1. Where would `/static/css/main.css` be served from?
2. What happens when someone requests `/api/courses/`?
3. Why is there a separate `location /api/` block?
4. What's the difference between `alias` and `root` directives?
5. How long are static files cached in the browser?

**Answers:**
1. `/var/www/staticfiles/css/main.css`
2. Proxied to `web:8000/api/courses/` (Gunicorn/Django)
3. Could apply different rules (rate limiting, auth) to API routes
4. `alias` replaces the location; `root` appends to it
5. 30 days (from `expires 30d`)

---

## Environment Variables & django-environ

### Why Environment Variables?

Hardcoding secrets in your code is dangerous:

```python
# ❌ NEVER DO THIS!
DATABASES = {
    'default': {
        'PASSWORD': 'super_secret_password_123',  # 💀 In version control!
    }
}

SECRET_KEY = 'django-insecure-abc123xyz789'  # 💀 Exposed to everyone!
```

**Problems:**
- Secrets end up in Git history (even if deleted later)
- Different environments need different values
- Security audit failures
- Compliance violations (PCI-DSS, HIPAA, etc.)

### What Should Be in Environment Variables?

| Category | Examples |
|----------|----------|
| **Secrets** | SECRET_KEY, API keys, passwords |
| **Database** | Host, port, username, password, database name |
| **Feature Flags** | DEBUG, testing modes |
| **Service URLs** | API endpoints, CDN URLs |
| **Email Settings** | SMTP credentials |

### django-environ

**django-environ** makes it easy to configure Django from environment variables and `.env` files.

**Installation:**
```bash
pip install django-environ
```

### Configuring django-environ

```python
# settings.py
import environ
from pathlib import Path

# Initialize environ
env = environ.Env(
    # Set default values and types
    DEBUG=(bool, False),
    ALLOWED_HOSTS=(list, ['localhost']),
)

# Build paths
BASE_DIR = Path(__file__).resolve().parent.parent

# Read .env file if it exists
environ.Env.read_env(BASE_DIR / '.env')

# Now use env() to get values
SECRET_KEY = env('SECRET_KEY')
DEBUG = env('DEBUG')
ALLOWED_HOSTS = env.list('ALLOWED_HOSTS')

# Database configuration
DATABASES = {
    'default': env.db('DATABASE_URL', default='sqlite:///db.sqlite3')
}
```

### The .env File

```bash
# .env (Development)
DEBUG=True
SECRET_KEY=django-insecure-dev-key-not-for-production
DATABASE_URL=sqlite:///db.sqlite3
ALLOWED_HOSTS=localhost,127.0.0.1

# API Keys
OPENAI_API_KEY=sk-dev-key-here
STRIPE_SECRET_KEY=sk_test_xxx
```

```bash
# .env.production (Production - NEVER commit this!)
DEBUG=False
SECRET_KEY=your-very-long-random-production-secret-key
DATABASE_URL=postgres://user:pass@prod-db.example.com:5432/myapp
ALLOWED_HOSTS=myapp.example.com,www.myapp.example.com

# API Keys
OPENAI_API_KEY=sk-prod-key-here
STRIPE_SECRET_KEY=sk_live_xxx
```

### .env File Safety

**IMPORTANT:** Never commit `.env` files with real secrets!

```bash
# .gitignore
.env
.env.*
!.env.example
```

Create a `.env.example` as a template:
```bash
# .env.example (Safe to commit - no real values!)
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///db.sqlite3
ALLOWED_HOSTS=localhost
OPENAI_API_KEY=your-openai-key-here
```

### Common django-environ Patterns

```python
# Boolean with default
DEBUG = env.bool('DEBUG', default=False)

# Integer with default
CACHE_TIMEOUT = env.int('CACHE_TIMEOUT', default=300)

# List (comma-separated in env)
ALLOWED_HOSTS = env.list('ALLOWED_HOSTS', default=['localhost'])

# Database URL
DATABASES = {
    'default': env.db('DATABASE_URL', default='sqlite:///db.sqlite3')
}

# Cache URL
CACHES = {
    'default': env.cache('CACHE_URL', default='locmemcache://')
}

# Email URL
EMAIL_CONFIG = env.email_url('EMAIL_URL', default='consolemail://')

# JSON parsing
FEATURE_FLAGS = env.json('FEATURE_FLAGS', default={'new_ui': False})
```

### Environment-Specific Configuration

```python
# settings.py
import environ

env = environ.Env()
environ.Env.read_env()

# Base settings for all environments
INSTALLED_APPS = [
    'django.contrib.admin',
    # ... base apps
]

# Environment-specific settings
DEBUG = env.bool('DEBUG', default=False)

if DEBUG:
    # Development-only settings
    INSTALLED_APPS += ['debug_toolbar']
    INTERNAL_IPS = ['127.0.0.1']
else:
    # Production-only settings
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_HSTS_SECONDS = 31536000
```

### Database URL Format

django-environ supports URL-style database configuration:

| Database | URL Format |
|----------|------------|
| PostgreSQL | `postgres://USER:PASSWORD@HOST:PORT/NAME` |
| MySQL | `mysql://USER:PASSWORD@HOST:PORT/NAME` |
| SQLite | `sqlite:///path/to/db.sqlite3` |
| Oracle | `oracle://USER:PASSWORD@HOST:PORT/NAME` |

**Examples:**
```bash
# Local PostgreSQL
DATABASE_URL=postgres://postgres:password@localhost:5432/myapp

# Docker PostgreSQL
DATABASE_URL=postgres://postgres:postgres@db:5432/django_db

# SQLite (local file)
DATABASE_URL=sqlite:///db.sqlite3

# Heroku PostgreSQL (they provide this)
DATABASE_URL=postgres://user:pass@ec2-xxx.compute-1.amazonaws.com:5432/dbname
```

### 🎯 Mini-Exercise: Environment Configuration

**Convert this hardcoded settings.py to use django-environ:**

```python
# Before (hardcoded - BAD!)
SECRET_KEY = 'django-insecure-hardcoded-secret-key'
DEBUG = True
ALLOWED_HOSTS = ['localhost', '127.0.0.1']

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'myapp',
        'USER': 'postgres',
        'PASSWORD': 'mypassword',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

OPENAI_API_KEY = 'sk-xxxxxxxxxxxx'
```

**After (using django-environ - GOOD!):**

```python
import environ

env = environ.Env(
    DEBUG=(bool, False),
)
environ.Env.read_env()

SECRET_KEY = env('SECRET_KEY')
DEBUG = env('DEBUG')
ALLOWED_HOSTS = env.list('ALLOWED_HOSTS')

DATABASES = {
    'default': env.db('DATABASE_URL')
}

OPENAI_API_KEY = env('OPENAI_API_KEY')
```

**Corresponding .env file:**
```bash
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=postgres://postgres:mypassword@localhost:5432/myapp
OPENAI_API_KEY=sk-xxxxxxxxxxxx
```

---

## Essential Django Internals

Now let's explore powerful Django features that experienced developers use to keep large codebases clean, fast, and maintainable.

### Django Cache

#### What is Caching?

**Caching** stores the results of expensive operations so they can be reused without recomputing.

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        Without Caching (Slow)                            │
└─────────────────────────────────────────────────────────────────────────┘

Request #1: "Show me the analytics dashboard"
  → Query 50 tables → Calculate aggregates → 500ms ⏱️

Request #2: "Show me the analytics dashboard" (same data!)
  → Query 50 tables → Calculate aggregates → 500ms ⏱️  (wasted work!)

Request #3: "Show me the analytics dashboard" (same data!)
  → Query 50 tables → Calculate aggregates → 500ms ⏱️  (wasted work!)


┌─────────────────────────────────────────────────────────────────────────┐
│                         With Caching (Fast)                              │
└─────────────────────────────────────────────────────────────────────────┘

Request #1: "Show me the analytics dashboard"
  → Query 50 tables → Calculate aggregates → 500ms ⏱️
  → Store result in cache ✅

Request #2: "Show me the analytics dashboard"
  → Check cache → Found! → Return cached result → 5ms ⚡

Request #3: "Show me the analytics dashboard"
  → Check cache → Found! → Return cached result → 5ms ⚡
```

#### Cache Backends

Django supports multiple cache backends:

| Backend | Use Case | Setup |
|---------|----------|-------|
| **Local Memory** | Development, single server | Simplest, default |
| **File-based** | Development, simple caching | Stores in files |
| **Database** | When you can't use Redis | Uses a DB table |
| **Memcached** | Production, high performance | Requires Memcached server |
| **Redis** | Production, feature-rich | Requires Redis server |

**Configuration examples:**

```python
# settings.py

# Local memory cache (good for development)
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
        'LOCATION': 'unique-snowflake',
    }
}

# File-based cache
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.filebased.FileBasedCache',
        'LOCATION': '/var/tmp/django_cache',
    }
}

# Redis cache (production)
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379',
    }
}
```

#### Using the Cache API

```python
from django.core.cache import cache

# Basic set and get
cache.set('my_key', 'my_value', timeout=300)  # 5 minutes
value = cache.get('my_key')  # Returns 'my_value' or None

# Get with default
value = cache.get('my_key', 'default_value')

# Delete
cache.delete('my_key')

# Check if key exists
if 'my_key' in cache:
    print("Key exists!")

# Get or set pattern
def get_expensive_data():
    # Expensive computation here
    return data

value = cache.get_or_set('my_key', get_expensive_data, timeout=300)
```

#### Caching in Views

```python
from django.views.decorators.cache import cache_page
from django.core.cache import cache

# Cache entire view for 15 minutes
@cache_page(60 * 15)
def analytics_dashboard(request):
    # This entire response will be cached
    data = calculate_expensive_analytics()
    return render(request, 'dashboard.html', {'data': data})

# Manual caching for more control
def analytics_view(request):
    cache_key = f'analytics_{request.user.id}'
    
    data = cache.get(cache_key)
    if data is None:
        # Cache miss - compute data
        data = calculate_expensive_analytics()
        cache.set(cache_key, data, timeout=600)  # 10 minutes
    
    return render(request, 'analytics.html', {'data': data})
```

#### Cache Invalidation

The hardest problem in caching is knowing when to clear the cache:

```python
from django.core.cache import cache

def update_course(course_id, new_data):
    # Update the database
    course = Course.objects.get(id=course_id)
    course.name = new_data['name']
    course.save()
    
    # Invalidate related caches
    cache.delete(f'course_{course_id}')
    cache.delete('course_list')
    cache.delete('analytics_dashboard')
```

### Django Signals

#### What are Signals?

**Signals** allow certain senders to notify a set of receivers when some action takes place — decoupled event handling.

```
┌─────────────────────────────────────────────────────────────────────────┐
│                          Signal Flow                                     │
└─────────────────────────────────────────────────────────────────────────┘

          Action                    Signal                    Receiver(s)
    ┌──────────────┐         ┌──────────────┐         ┌──────────────────┐
    │ User.save()  │ ──────▶ │  post_save   │ ──────▶ │ send_welcome_email│
    │              │         │              │         │ create_profile    │
    │              │         │              │         │ log_user_creation │
    └──────────────┘         └──────────────┘         └──────────────────┘
```

#### Built-in Django Signals

| Signal | Fires When |
|--------|------------|
| `pre_save` | Before model's `save()` method |
| `post_save` | After model's `save()` method |
| `pre_delete` | Before model's `delete()` method |
| `post_delete` | After model's `delete()` method |
| `request_started` | When HTTP request begins |
| `request_finished` | When HTTP request completes |
| `user_logged_in` | When user logs in |
| `user_logged_out` | When user logs out |

#### Creating Signal Receivers

```python
# signals.py
from django.db.models.signals import post_save, pre_delete
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import UserProfile
import logging

logger = logging.getLogger(__name__)

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """
    Automatically create a UserProfile when a new User is created.
    """
    if created:
        UserProfile.objects.create(user=instance)
        logger.info(f"Created profile for user: {instance.username}")

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """
    Save the UserProfile whenever the User is saved.
    """
    if hasattr(instance, 'profile'):
        instance.profile.save()
```

#### Registering Signals

```python
# apps.py
from django.apps import AppConfig

class MyAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'myapp'

    def ready(self):
        # Import signals when app is ready
        import myapp.signals
```

#### Signal Use Cases

| Use Case | Signal | Example |
|----------|--------|---------|
| **Audit Trail** | post_save, post_delete | Log all model changes |
| **Auto Profile** | post_save (User) | Create profile on user creation |
| **Cache Invalidation** | post_save, post_delete | Clear cache when data changes |
| **Notifications** | post_save | Send email when order placed |
| **Analytics** | request_finished | Track page views |

#### Signal Example: Audit Trail

```python
# signals.py
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.contrib.contenttypes.models import ContentType
from .models import Course, AuditLog
import logging

logger = logging.getLogger(__name__)

@receiver(post_save, sender=Course)
def log_course_save(sender, instance, created, **kwargs):
    action = 'created' if created else 'updated'
    AuditLog.objects.create(
        content_type=ContentType.objects.get_for_model(instance),
        object_id=instance.id,
        action=action,
        data={'name': instance.name}
    )
    logger.info(f"Course {action}: {instance.name}")

@receiver(post_delete, sender=Course)
def log_course_delete(sender, instance, **kwargs):
    logger.info(f"Course deleted: {instance.name}")
```

### Middleware

#### What is Middleware?

**Middleware** is a framework of hooks into Django's request/response processing. It's a way to process requests globally before they reach views, and responses before they return to clients.

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        Middleware Flow                                   │
└─────────────────────────────────────────────────────────────────────────┘

             Request                                    Response
                │                                          ▲
                ▼                                          │
        ┌───────────────┐                          ┌───────────────┐
        │ Middleware 1  │──────────────────────────│ Middleware 1  │
        │ (Security)    │                          │ (Headers)     │
        └───────┬───────┘                          └───────▲───────┘
                │                                          │
        ┌───────▼───────┐                          ┌───────┴───────┐
        │ Middleware 2  │──────────────────────────│ Middleware 2  │
        │ (Session)     │                          │ (Session)     │
        └───────┬───────┘                          └───────▲───────┘
                │                                          │
        ┌───────▼───────┐                          ┌───────┴───────┐
        │ Middleware 3  │──────────────────────────│ Middleware 3  │
        │ (Auth)        │                          │               │
        └───────┬───────┘                          └───────▲───────┘
                │                                          │
                ▼                                          │
        ┌─────────────────────────────────────────────────────────┐
        │                         View                             │
        │              (Your Django view function)                 │
        └─────────────────────────────────────────────────────────┘
```

#### Django's Default Middleware

```python
# settings.py
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',       # Security headers
    'django.contrib.sessions.middleware.SessionMiddleware', # Session handling
    'django.middleware.common.CommonMiddleware',            # URL normalization
    'django.middleware.csrf.CsrfViewMiddleware',            # CSRF protection
    'django.contrib.auth.middleware.AuthenticationMiddleware', # User auth
    'django.contrib.messages.middleware.MessageMiddleware', # Flash messages
    'django.middleware.clickjacking.XFrameOptionsMiddleware', # Clickjacking protection
]
```

**⚠️ Order Matters!** Middleware is processed top-to-bottom for requests, bottom-to-top for responses.

#### Writing Custom Middleware

```python
# middleware.py
import logging
import time

logger = logging.getLogger(__name__)

class RequestLoggingMiddleware:
    """
    Logs all incoming requests with timing information.
    """
    
    def __init__(self, get_response):
        # One-time configuration and initialization
        self.get_response = get_response
    
    def __call__(self, request):
        # Code executed before the view
        start_time = time.time()
        
        # Log the incoming request
        logger.info(f"Request: {request.method} {request.path}")
        
        # Call the view (or next middleware)
        response = self.get_response(request)
        
        # Code executed after the view
        duration = time.time() - start_time
        logger.info(f"Response: {response.status_code} ({duration:.2f}s)")
        
        return response
```

**Register the middleware:**
```python
# settings.py
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'myapp.middleware.RequestLoggingMiddleware',  # Add custom middleware
    # ... rest of middleware
]
```

#### Middleware Examples

**1. Simple Request Timer:**
```python
class TimingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        start = time.time()
        response = self.get_response(request)
        duration = time.time() - start
        response['X-Request-Duration'] = f"{duration:.4f}s"
        return response
```

**2. Maintenance Mode:**
```python
from django.http import HttpResponse
from django.conf import settings

class MaintenanceModeMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        if getattr(settings, 'MAINTENANCE_MODE', False):
            return HttpResponse(
                "Site is under maintenance. Please try again later.",
                status=503
            )
        return self.get_response(request)
```

**3. Force HTTPS:**
```python
from django.http import HttpResponsePermanentRedirect

class ForceHTTPSMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        if not request.is_secure() and not settings.DEBUG:
            url = request.build_absolute_uri().replace('http://', 'https://')
            return HttpResponsePermanentRedirect(url)
        return self.get_response(request)
```

### Mixins & Decorators

#### What are Mixins?

**Mixins** are classes that provide methods to other classes through inheritance. They help keep class-based views clean by separating concerns.

```python
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView, DetailView

# Without mixins (repetitive)
class CourseListView(ListView):
    model = Course
    
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        return super().dispatch(request, *args, **kwargs)

# With mixins (clean!)
class CourseListView(LoginRequiredMixin, ListView):
    model = Course
    login_url = '/login/'
```

#### Common Django Mixins

| Mixin | Purpose |
|-------|---------|
| `LoginRequiredMixin` | Require user to be logged in |
| `PermissionRequiredMixin` | Require specific permissions |
| `UserPassesTestMixin` | Custom permission logic |
| `FormMixin` | Add form handling to views |
| `SingleObjectMixin` | Add single object retrieval |

#### Using Built-in Mixins

```python
from django.contrib.auth.mixins import (
    LoginRequiredMixin,
    PermissionRequiredMixin,
    UserPassesTestMixin
)
from django.views.generic import ListView, CreateView, UpdateView

# Require login
class CourseListView(LoginRequiredMixin, ListView):
    model = Course
    login_url = '/login/'
    redirect_field_name = 'next'

# Require specific permission
class CourseCreateView(PermissionRequiredMixin, CreateView):
    model = Course
    permission_required = 'courses.add_course'
    # Or multiple: permission_required = ('courses.add_course', 'courses.change_course')

# Custom test
class InstructorOnlyView(UserPassesTestMixin, UpdateView):
    model = Course
    
    def test_func(self):
        # Only allow the course instructor to edit
        course = self.get_object()
        return self.request.user == course.instructor
```

#### Creating Custom Mixins

```python
# mixins.py
from django.contrib import messages
from django.shortcuts import redirect

class StaffRequiredMixin:
    """Require user to be staff member."""
    
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_staff:
            messages.error(request, "You must be a staff member to access this page.")
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)

class AjaxRequiredMixin:
    """Only allow AJAX requests."""
    
    def dispatch(self, request, *args, **kwargs):
        if not request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return HttpResponseBadRequest("AJAX requests only")
        return super().dispatch(request, *args, **kwargs)

class TitleMixin:
    """Add page title to context."""
    title = None
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = self.title
        return context

# Usage
class CourseListView(LoginRequiredMixin, StaffRequiredMixin, TitleMixin, ListView):
    model = Course
    title = "Course Management"
```

#### What are Decorators?

**Decorators** are functions that wrap other functions to add functionality. They're commonly used with function-based views.

```python
from django.contrib.auth.decorators import login_required, permission_required
from django.views.decorators.http import require_http_methods
from django.views.decorators.cache import cache_page

# Require login
@login_required
def dashboard(request):
    return render(request, 'dashboard.html')

# Require permission
@permission_required('courses.add_course', raise_exception=True)
def create_course(request):
    # ...

# Limit HTTP methods
@require_http_methods(["GET", "POST"])
def contact_form(request):
    # Only GET and POST allowed

# Cache the view
@cache_page(60 * 15)  # 15 minutes
def expensive_view(request):
    # ...

# Stack decorators
@login_required
@permission_required('courses.view_course')
@cache_page(60 * 5)
def course_list(request):
    # User must be logged in, have permission, and result is cached
    pass
```

#### Writing Custom Decorators

```python
# decorators.py
from functools import wraps
from django.http import HttpResponseForbidden
from django.shortcuts import redirect

def staff_required(view_func):
    """
    Decorator that requires the user to be a staff member.
    """
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_staff:
            return HttpResponseForbidden("Staff access required")
        return view_func(request, *args, **kwargs)
    return wrapper

def ajax_required(view_func):
    """
    Decorator that requires the request to be AJAX.
    """
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return HttpResponseBadRequest("AJAX requests only")
        return view_func(request, *args, **kwargs)
    return wrapper

# Usage
@staff_required
def admin_dashboard(request):
    return render(request, 'admin/dashboard.html')

@ajax_required
def api_endpoint(request):
    return JsonResponse({'status': 'ok'})
```

#### Mixins vs Decorators

| Aspect | Mixins | Decorators |
|--------|--------|------------|
| **Use with** | Class-based views | Function-based views |
| **Syntax** | Multiple inheritance | `@decorator` |
| **Composability** | Easy (list classes) | Stack with `@` |
| **Access to `self`** | Yes | No |
| **Best for** | Complex view logic | Simple wrapping |

**Converting between them:**

```python
# Function view with decorator
@login_required
def my_view(request):
    pass

# Class view with mixin (equivalent)
class MyView(LoginRequiredMixin, View):
    pass

# Using decorator on class view method
from django.utils.decorators import method_decorator

@method_decorator(login_required, name='dispatch')
class MyView(View):
    pass
```

---

## Full Stack Deployment Simulation

### The Complete Architecture

Now let's put everything together into a production-like stack:

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    Complete Production Architecture                      │
└─────────────────────────────────────────────────────────────────────────┘

                              Internet
                                  │
                                  ▼
                          ┌──────────────┐
                          │    Nginx     │  ← Port 80/443
                          │  (Reverse    │
                          │   Proxy)     │
                          └──────┬───────┘
                                 │
            ┌────────────────────┼────────────────────┐
            │                    │                    │
            ▼                    ▼                    ▼
     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
     │   Static    │     │  Gunicorn   │     │   Media     │
     │   Files     │     │  (Django)   │     │   Files     │
     │ /static/*   │     │  Port 8000  │     │ /media/*    │
     └─────────────┘     └──────┬──────┘     └─────────────┘
                                │
                    ┌───────────┼───────────┐
                    │           │           │
                    ▼           ▼           ▼
              ┌─────────┐ ┌─────────┐ ┌─────────┐
              │ Worker  │ │ Worker  │ │ Worker  │
              │   #1    │ │   #2    │ │   #3    │
              └────┬────┘ └────┬────┘ └────┬────┘
                   │           │           │
                   └───────────┼───────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │     PostgreSQL      │
                    │     (Database)      │
                    │     Port 5432       │
                    └─────────────────────┘
```

### Full Docker Compose Configuration

Here's a complete `docker-compose.yml` for a production-like setup:

```yaml
# docker-compose.yml
version: '3.8'

services:
  # PostgreSQL Database
  db:
    image: postgres:15-alpine
    volumes:
      - postgres_data:/var/lib/postgresql/data
    environment:
      - POSTGRES_DB=django_db
      - POSTGRES_USER=django_user
      - POSTGRES_PASSWORD=secure_password
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U django_user -d django_db"]
      interval: 5s
      timeout: 5s
      retries: 5

  # Django Application with Gunicorn
  web:
    build:
      context: .
      dockerfile: Dockerfile
    command: >
      sh -c "python manage.py migrate &&
             python manage.py collectstatic --noinput &&
             gunicorn django_training.wsgi:application --bind 0.0.0.0:8000 --workers 3"
    volumes:
      - static_volume:/app/staticfiles
      - media_volume:/app/media
    expose:
      - "8000"
    env_file:
      - .env
    depends_on:
      db:
        condition: service_healthy

  # Nginx Reverse Proxy
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
    volumes:
      - static_volume:/app/staticfiles:ro
      - media_volume:/app/media:ro
      - ./nginx/nginx.conf:/etc/nginx/conf.d/default.conf:ro
    depends_on:
      - web

volumes:
  postgres_data:
  static_volume:
  media_volume:
```

### Dockerfile for Django

```dockerfile
# Dockerfile
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    libpq-dev \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Create directories for static and media files
RUN mkdir -p /app/staticfiles /app/media

# Expose port
EXPOSE 8000

# Run gunicorn
CMD ["gunicorn", "django_training.wsgi:application", "--bind", "0.0.0.0:8000"]
```

### Nginx Configuration

```nginx
# nginx/nginx.conf
upstream django {
    server web:8000;
}

server {
    listen 80;
    server_name localhost;
    
    client_max_body_size 10M;

    # Static files
    location /static/ {
        alias /app/staticfiles/;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    # Media files
    location /media/ {
        alias /app/media/;
        expires 7d;
    }

    # Django application
    location / {
        proxy_pass http://django;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_redirect off;
    }
}
```

### Environment File

```bash
# .env
DEBUG=False
SECRET_KEY=your-production-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1

DATABASE_URL=postgres://django_user:secure_password@db:5432/django_db

# For Week 8 AI features
OPENAI_API_KEY=sk-your-key-here
```

### Running the Full Stack

```bash
# Build and start all services
docker compose up --build

# Run in background
docker compose up -d --build

# View logs
docker compose logs -f

# View specific service logs
docker compose logs -f web

# Stop all services
docker compose down

# Stop and remove volumes (⚠️ deletes data!)
docker compose down -v

# Restart a specific service
docker compose restart web

# Execute command in running container
docker compose exec web python manage.py createsuperuser
```

### Verifying the Deployment

After running `docker compose up`, verify:

1. **Application loads:** `http://localhost/`
2. **Static files work:** CSS and images load correctly
3. **Admin works:** `http://localhost/admin/`
4. **API endpoints work:** `http://localhost/api/courses/`
5. **Database connectivity:** Create/read data successfully

### Common Deployment Issues

| Issue | Symptom | Solution |
|-------|---------|----------|
| **Static files 404** | CSS/JS not loading | Run `collectstatic`, check Nginx config |
| **502 Bad Gateway** | Nginx can't reach Gunicorn | Check `depends_on`, service names |
| **Database connection refused** | Can't connect to PostgreSQL | Wait for DB healthcheck, check credentials |
| **Permission denied** | Can't write to volumes | Check volume permissions |
| **Container keeps restarting** | Startup errors | Check `docker compose logs` |

### 🎯 Mini-Exercise: Deployment Verification Checklist

When your stack is running, go through this checklist:

**1. Service Health:**
```bash
# All containers running?
docker compose ps

# Any errors in logs?
docker compose logs --tail=50
```

**2. Application Access:**
- [ ] Homepage loads at `http://localhost/`
- [ ] CSS styles are applied (static files working)
- [ ] Images load correctly
- [ ] Admin panel accessible at `/admin/`

**3. Database:**
```bash
# Run Django shell
docker compose exec web python manage.py shell

# Test database
>>> from django.contrib.auth.models import User
>>> User.objects.count()
```

**4. API (if applicable):**
- [ ] `/api/courses/` returns JSON
- [ ] CRUD operations work

**5. Logs:**
```bash
# Check Nginx access logs
docker compose exec nginx cat /var/log/nginx/access.log

# Check Gunicorn logs
docker compose logs web
```

---

## Summary & Key Takeaways

### What We Covered

#### 1. Understanding Deployment
- Development vs Production differences
- Why `runserver` is unsafe for production
- Production request flow: Client → Nginx → Gunicorn → Django → Database

#### 2. Gunicorn
- WSGI server that runs Django in production
- Multi-worker architecture for handling concurrent requests
- Formula: `workers = (2 × CPU cores) + 1`

#### 3. Docker & Docker Compose
- Containerization solves "works on my machine" problem
- Dockerfile = recipe for building images
- Docker Compose orchestrates multiple services
- Volumes persist data, networks enable communication

#### 4. Nginx
- Reverse proxy that sits in front of Django
- Serves static and media files efficiently
- Handles SSL termination and load balancing

#### 5. Environment Variables (django-environ)
- Never hardcode secrets in code
- Use `.env` files for configuration
- Different values for dev/staging/production

#### 6. Django Internals

| Feature | Purpose |
|---------|---------|
| **Cache** | Speed up expensive operations |
| **Signals** | React to events (post_save, etc.) |
| **Middleware** | Process all requests/responses |
| **Mixins** | Reusable class-based view logic |
| **Decorators** | Wrap function-based views |

### Architecture Diagram Reference

```
┌─────────────────────────────────────────────────────────────────────────┐
│                     Production Django Architecture                       │
└─────────────────────────────────────────────────────────────────────────┘

    Client Request
          │
          ▼
    ┌─────────────┐     Static/Media      ┌─────────────┐
    │    Nginx    │ ────────────────────▶ │   Files     │
    │ (Port 80)   │                       │             │
    └──────┬──────┘                       └─────────────┘
           │
           │ Dynamic Requests
           ▼
    ┌─────────────┐
    │  Gunicorn   │
    │ (Port 8000) │
    └──────┬──────┘
           │
           │ WSGI
           ▼
    ┌─────────────────────────────────────────────────────────────────┐
    │                           Django                                 │
    │  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐  │
    │  │ Middleware  │─▶│    Views    │─▶│ Templates/Serializers   │  │
    │  └─────────────┘  └──────┬──────┘  └─────────────────────────┘  │
    │                          │                                       │
    │                          ▼                                       │
    │                   ┌─────────────┐                                │
    │                   │    ORM      │                                │
    │                   └──────┬──────┘                                │
    │                          │                                       │
    └──────────────────────────┼───────────────────────────────────────┘
                               │
                               ▼
                        ┌─────────────┐
                        │ PostgreSQL  │
                        └─────────────┘
```

### Quick Reference Commands

```bash
# Gunicorn
gunicorn django_training.wsgi --bind 0.0.0.0:8000 --workers 3

# Docker
docker build -t myapp .
docker run -p 8000:8000 myapp
docker compose up -d --build
docker compose logs -f
docker compose exec web python manage.py migrate

# Django Static Files
python manage.py collectstatic --noinput

# Cache (in Django shell)
from django.core.cache import cache
cache.set('key', 'value', timeout=300)
cache.get('key')
```

---

## Hands-On Exercises

### Exercise 1: Run Gunicorn Locally ⭐
**Difficulty:** Beginner

1. Install Gunicorn: `pip install gunicorn`
2. Run Django with Gunicorn: `gunicorn django_training.wsgi --bind 127.0.0.1:8000`
3. Compare behavior with `python manage.py runserver`
4. Try with multiple workers: `--workers 4`

**What to observe:**
- Static files behavior
- Auto-reload behavior
- Process management

---

### Exercise 2: Explore Docker Commands ⭐
**Difficulty:** Beginner

1. List all running containers: `docker ps`
2. List all images: `docker images`
3. Pull an image: `docker pull nginx:alpine`
4. Run a container: `docker run -d -p 8080:80 nginx:alpine`
5. View logs: `docker logs <container_id>`
6. Stop and remove: `docker stop <id>` and `docker rm <id>`

---

### Exercise 3: Environment Variable Refactor ⭐⭐
**Difficulty:** Intermediate

1. Install django-environ: `pip install django-environ`
2. Create a `.env` file with:
   - DEBUG
   - SECRET_KEY
   - DATABASE_URL
3. Modify `settings.py` to use `env()`
4. Test the application still works

---

### Exercise 4: Implement a Signal ⭐⭐
**Difficulty:** Intermediate

1. Create a signal that logs when any Course is created/updated
2. Register the signal in your app's `apps.py`
3. Test by creating a course in Django admin
4. Verify the log output

---

### Exercise 5: Write Custom Middleware ⭐⭐
**Difficulty:** Intermediate

1. Create a `TimingMiddleware` that logs request duration
2. Add the middleware to `settings.py`
3. Make some requests and observe the logs
4. Add the timing as a response header

---

### Exercise 6: Add View Caching ⭐⭐⭐
**Difficulty:** Advanced

1. Configure local memory cache in settings
2. Add `@cache_page(60)` to an analytics view
3. Test the caching by timing requests
4. Implement manual cache invalidation

---

### Exercise 7: Docker Compose Exploration ⭐⭐⭐
**Difficulty:** Advanced

1. Write a `Dockerfile` for the Django app
2. Create a `docker-compose.yml` with Django + PostgreSQL
3. Run `docker compose up`
4. Verify the app works
5. Run migrations: `docker compose exec web python manage.py migrate`

---

### Exercise 8: Full Stack Verification ⭐⭐⭐⭐
**Difficulty:** Expert

Deploy the full stack and verify:
1. All services start correctly
2. Static files serve through Nginx
3. API endpoints work
4. Database operations succeed
5. Logs show proper request flow

---

## Resources for Further Learning

### Official Documentation
- [Django Deployment Checklist](https://docs.djangoproject.com/en/stable/howto/deployment/checklist/)
- [Gunicorn Documentation](https://docs.gunicorn.org/)
- [Docker Documentation](https://docs.docker.com/)
- [Nginx Documentation](https://nginx.org/en/docs/)
- [django-environ](https://django-environ.readthedocs.io/)

### Django Internals
- [Django Cache Framework](https://docs.djangoproject.com/en/stable/topics/cache/)
- [Django Signals](https://docs.djangoproject.com/en/stable/topics/signals/)
- [Django Middleware](https://docs.djangoproject.com/en/stable/topics/http/middleware/)

### Deployment Platforms
- [Heroku Django Guide](https://devcenter.heroku.com/articles/django-app-configuration)
- [AWS Elastic Beanstalk](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/create-deploy-python-django.html)
- [DigitalOcean Django](https://www.digitalocean.com/community/tutorials/how-to-set-up-django-with-postgres-nginx-and-gunicorn-on-ubuntu)
- [Railway](https://railway.app/)
- [Render](https://render.com/docs/deploy-django)

---

## Conclusion

Congratulations! 🎉 You've completed the final week of Django Training!

Throughout this 11-week journey, you've learned:
- Django fundamentals (views, templates, models, forms)
- User authentication and authorization
- REST API development with Django REST Framework
- React integration for modern frontends
- AI features with OpenAI
- Data visualization and dashboards
- Testing and debugging
- And now — deployment and production concepts!

You're now equipped to build, test, and deploy Django applications in the real world. The skills you've learned form the foundation for a career in web development.

### What's Next?

- Build your own project from scratch
- Explore advanced topics (WebSockets, Celery, GraphQL)
- Contribute to open-source Django projects
- Deploy a real application to the cloud
- Keep learning and building! 🚀

---

**Keep building, keep learning!** 🚀🐍

---

*This session guide is part of Clogenai Academy Django Training - Week 11*
