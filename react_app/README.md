# Week 7: React + Django API Demo

This is the React frontend application for Week 7 of the Django Training program. It demonstrates how to connect a React application to a Django REST Framework backend.

## Prerequisites

- Node.js v18 or higher
- npm v9 or higher
- Django backend running on port 8000

## Quick Start

### 1. Install Dependencies

```bash
npm install
```

### 2. Start Development Server

```bash
npm run dev
```

The app will be available at http://localhost:5173

### 3. Make Sure Django is Running

In another terminal:
```bash
cd ..  # Go to Django project root
source .venv/bin/activate
python manage.py runserver
```

## Project Structure

```
src/
├── api/
│   └── config.js          # API configuration and helpers
├── components/
│   ├── Header.jsx         # Navigation header
│   ├── Footer.jsx         # Page footer
│   ├── WelcomeMessage.jsx # Home page component
│   ├── CourseList.jsx     # List all courses
│   ├── CourseDetail.jsx   # Single course view
│   ├── StudentList.jsx    # List all students
│   └── StudentDetail.jsx  # Single student view
├── App.jsx                # Main application component
├── main.jsx               # Entry point
└── index.css              # Global styles
```

## Available Scripts

- `npm run dev` - Start development server with hot reload
- `npm run build` - Build for production
- `npm run preview` - Preview production build

## Environment Variables

Create a `.env` file:

```
VITE_API_BASE_URL=http://localhost:8000
```

## Features Demonstrated

- ✅ Functional Components
- ✅ JSX Syntax
- ✅ useState Hook for State Management
- ✅ useEffect Hook for Side Effects
- ✅ Props for Component Communication
- ✅ Conditional Rendering
- ✅ List Rendering with .map()
- ✅ Fetch API for HTTP Requests
- ✅ Loading and Error States
- ✅ CSS Styling (Global and Component-level)

## API Endpoints Used

| Endpoint | Description |
|----------|-------------|
| `GET /api/hello/` | API welcome message |
| `GET /api/courses/` | List all courses |
| `GET /api/courses/{id}/` | Get single course |
| `GET /api/students/` | List all students |
| `GET /api/students/{id}/` | Get single student |

## Troubleshooting

### CORS Errors
Make sure `django-cors-headers` is installed and configured in Django settings.

### Connection Refused
Ensure Django server is running on port 8000.

### No Data Showing
Add some students and courses via Django Admin at http://localhost:8000/admin/

## Learn More

- [React Documentation](https://react.dev/)
- [Vite Documentation](https://vitejs.dev/)
- [Django REST Framework](https://www.django-rest-framework.org/)
