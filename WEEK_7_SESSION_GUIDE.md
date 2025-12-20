# Week 7: React Basics & API Integration - Complete Session Guide

## Table of Contents
1. [Overview & Learning Objectives](#overview)
2. [Introduction to React](#section-1)
3. [Setting Up React with Vite](#section-2)
4. [Core React Concepts](#section-3)
5. [Fetching Data from Django REST API](#section-4)
6. [Basic Styling & Component Structure](#section-5)
7. [Running React & Django Together (CORS)](#section-6)
8. [React Router & Navigation](#section-7)
9. [Demo Application Structure](#demo-structure)
10. [Running the Demo](#running)
11. [Hands-On Exercises](#exercises)

---

## Overview & Learning Objectives {#overview}

Welcome to Week 7! This week focuses on **React Basics & API Integration** — connecting a modern frontend framework to your Django REST Framework backend to create a complete full-stack application.

### What You'll Build
By the end of this week, you'll have:
- A React application built with Vite
- Components that fetch and display data from Django APIs
- Understanding of functional components, JSX, and hooks
- A working full-stack flow: Django → REST API → React → UI

### Learning Outcomes
By the end of this week, you'll be able to:
- ✅ Set up a minimal React project using Vite
- ✅ Understand functional components, JSX, and the rendering cycle
- ✅ Manage dynamic data with state (useState) and props
- ✅ Fetch data from Django REST APIs using Fetch API
- ✅ Display lists, details, and loading/error states in the UI
- ✅ Add basic CSS styling and organize components effectively
- ✅ Run Django and React together during development using CORS
- ✅ Implement React Router for URL-based navigation

### Prerequisites
- Completed Week 6 (REST APIs with Django REST Framework)
- Node.js installed (v18 or higher recommended)
- Basic understanding of JavaScript

---

## Section 1: Introduction to React {#section-1}

### 1.1 What is React?

**React** is a JavaScript library for building user interfaces, developed by Facebook (now Meta). It's the most popular frontend framework in the industry.

**Key Characteristics:**
- **Component-Based**: Build encapsulated components that manage their own state
- **Declarative**: Describe what the UI should look like, React handles the updates
- **Virtual DOM**: Efficiently updates only what needs to change
- **One-Way Data Flow**: Data flows down from parent to child components

### 1.2 React vs Traditional DOM Manipulation

**Traditional JavaScript (Imperative):**
```javascript
// You tell the browser HOW to do things step by step
const element = document.getElementById('counter');
let count = 0;

function increment() {
    count++;
    element.textContent = count;  // Manually update DOM
}

document.getElementById('btn').addEventListener('click', increment);
```

**React (Declarative):**
```jsx
// You tell React WHAT you want, it figures out HOW
function Counter() {
    const [count, setCount] = useState(0);
    
    return (
        <div>
            <p>{count}</p>
            <button onClick={() => setCount(count + 1)}>
                Increment
            </button>
        </div>
    );
}
```

### 1.3 The Component Mental Model

Think of React components like LEGO blocks:
- Each component is a self-contained piece
- Components can be nested inside other components
- Components can be reused throughout your application
- Each component manages its own appearance and behavior

```
┌─────────────────────────────────────────┐
│                  App                     │
│  ┌─────────────────────────────────┐    │
│  │            Header               │    │
│  │  ┌─────┐  ┌─────┐  ┌─────┐     │    │
│  │  │Logo │  │ Nav │  │Badge│     │    │
│  │  └─────┘  └─────┘  └─────┘     │    │
│  └─────────────────────────────────┘    │
│  ┌─────────────────────────────────┐    │
│  │           Content               │    │
│  │  ┌───────────┐  ┌───────────┐  │    │
│  │  │ CourseCard│  │ CourseCard│  │    │
│  │  └───────────┘  └───────────┘  │    │
│  └─────────────────────────────────┘    │
│  ┌─────────────────────────────────┐    │
│  │            Footer               │    │
│  └─────────────────────────────────┘    │
└─────────────────────────────────────────┘
```

### 1.4 Why React for Django Developers?

| Traditional Django | Django + React |
|-------------------|----------------|
| Server-side rendering | Client-side rendering |
| Full page reloads | Smooth, instant updates |
| Django templates | React components |
| Limited interactivity | Rich, dynamic UIs |
| Single application | Decoupled frontend/backend |

**When to use React with Django:**
- Building interactive dashboards
- Real-time features (chat, notifications)
- Complex forms with instant validation
- Mobile app development (React Native)
- When you need a responsive, modern UX

---

## Section 2: Setting Up React with Vite {#section-2}

### 2.1 What is Vite?

**Vite** (French for "fast") is a modern build tool that provides:
- ⚡ Instant server start
- 🔥 Hot Module Replacement (HMR)
- 📦 Optimized builds for production
- 🛠️ Out-of-the-box TypeScript support

**Why Vite over Create React App (CRA)?**
- Much faster development server
- Smaller bundle sizes
- Better developer experience
- CRA is no longer actively maintained

### 2.2 Node.js and npm Basics

**Node.js** is a JavaScript runtime that allows you to run JavaScript outside the browser.

**npm** (Node Package Manager) is used to install JavaScript packages.

**Check your installation:**
```bash
# Check Node.js version
node --version
# Should be v18.x or higher

# Check npm version
npm --version
# Should be v9.x or higher
```

### 2.3 Creating a New React Project with Vite

```bash
# Navigate to your Django project root
cd /path/to/django_training

# Create new React project with Vite
npm create vite@latest react_app -- --template react

# Navigate to the React project
cd react_app

# Install dependencies
npm install

# Start development server
npm run dev
```

**The `npm create vite@latest` command:**
- `npm create` - Run a package's create command
- `vite@latest` - Use the latest version of Vite
- `react_app` - Name of the project folder
- `--template react` - Use the React template

### 2.4 Understanding the Project Structure

```
react_app/
├── public/              # Static assets (favicon, etc.)
│   └── vite.svg
├── src/                 # Source code
│   ├── App.jsx          # Main App component
│   ├── App.css          # App-specific styles
│   ├── main.jsx         # Entry point (mounts React)
│   └── index.css        # Global styles
├── index.html           # HTML template
├── package.json         # Dependencies and scripts
├── vite.config.js       # Vite configuration
└── .env                 # Environment variables
```

**Key Files Explained:**

**`package.json`** - Project metadata and dependencies:
```json
{
  "name": "django-react-demo",
  "scripts": {
    "dev": "vite",           // Start development server
    "build": "vite build",   // Build for production
    "preview": "vite preview" // Preview production build
  },
  "dependencies": {
    "react": "^18.3.1",      // React library
    "react-dom": "^18.3.1"   // React DOM rendering
  }
}
```

**`vite.config.js`** - Vite configuration:
```javascript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,  // Development server port
  }
})
```

**`index.html`** - The HTML template:
```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>React App</title>
  </head>
  <body>
    <div id="root"></div>  <!-- React mounts here -->
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
```

**`main.jsx`** - Entry point:
```jsx
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'

// Mount the App component to the #root div
ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
```

### 2.5 Development Commands

```bash
# Start development server (hot reload enabled)
npm run dev

# Build for production
npm run build

# Preview production build locally
npm run preview

# Install a new package
npm install package-name
```

### 2.6 Hands-On: Hello React

**Exercise:** Create your first React component

1. Open `src/App.jsx`
2. Replace the content with:

```jsx
function App() {
  const name = "Django Developer"
  
  return (
    <div>
      <h1>Hello, {name}!</h1>
      <p>Welcome to React + Django integration.</p>
    </div>
  )
}

export default App
```

3. Save and see instant updates in browser!

---

## Section 3: Core React Concepts {#section-3}

### 3.1 JSX - JavaScript XML

**JSX** lets you write HTML-like syntax in JavaScript. It's not HTML, it's JavaScript!

```jsx
// JSX (what you write)
const element = <h1 className="title">Hello, World!</h1>

// What it compiles to (behind the scenes)
const element = React.createElement('h1', { className: 'title' }, 'Hello, World!')
```

**JSX Rules:**
1. **Must return a single parent element**
```jsx
// ❌ Wrong - multiple elements at root
return (
  <h1>Title</h1>
  <p>Paragraph</p>
)

// ✅ Correct - wrapped in single element or fragment
return (
  <div>
    <h1>Title</h1>
    <p>Paragraph</p>
  </div>
)

// ✅ Also correct - using React Fragment
return (
  <>
    <h1>Title</h1>
    <p>Paragraph</p>
  </>
)
```

2. **Use `className` instead of `class`**
```jsx
// ❌ Wrong
<div class="container">

// ✅ Correct
<div className="container">
```

3. **All tags must be closed**
```jsx
// ❌ Wrong
<img src="image.jpg">
<input type="text">

// ✅ Correct
<img src="image.jpg" />
<input type="text" />
```

4. **JavaScript expressions in curly braces**
```jsx
const name = "John"
const items = [1, 2, 3]

return (
  <div>
    <h1>Hello, {name}!</h1>           {/* Variables */}
    <p>Sum: {1 + 1}</p>               {/* Expressions */}
    <p>Items: {items.length}</p>       {/* Properties */}
    <p>Upper: {name.toUpperCase()}</p> {/* Methods */}
  </div>
)
```

### 3.2 Functional Components

Components are JavaScript functions that return JSX:

```jsx
// Simple component
function Greeting() {
  return <h1>Hello!</h1>
}

// Arrow function syntax (also valid)
const Greeting = () => {
  return <h1>Hello!</h1>
}

// Using the component
function App() {
  return (
    <div>
      <Greeting />
      <Greeting />
    </div>
  )
}
```

**Component Naming Rules:**
- Must start with uppercase letter (`Greeting`, not `greeting`)
- Use PascalCase for multi-word names (`UserProfile`, not `userProfile`)

### 3.3 Props - Passing Data to Components

**Props** (short for properties) are how you pass data from parent to child components:

```jsx
// Child component receives props
function Greeting({ name, age }) {
  return (
    <div>
      <h1>Hello, {name}!</h1>
      <p>Age: {age}</p>
    </div>
  )
}

// Parent component passes props
function App() {
  return (
    <div>
      <Greeting name="John" age={25} />
      <Greeting name="Jane" age={30} />
    </div>
  )
}
```

**Props with Default Values:**
```jsx
function Button({ text = "Click me", color = "blue" }) {
  return (
    <button style={{ backgroundColor: color }}>
      {text}
    </button>
  )
}

// Usage
<Button />                    // Uses defaults
<Button text="Submit" />      // Custom text, default color
<Button text="Delete" color="red" />  // Custom both
```

**Passing Functions as Props:**
```jsx
function Button({ onClick, children }) {
  return <button onClick={onClick}>{children}</button>
}

function App() {
  const handleClick = () => alert('Clicked!')
  
  return <Button onClick={handleClick}>Click Me</Button>
}
```

### 3.4 State with useState Hook

**State** is data that can change over time. When state changes, React re-renders the component.

```jsx
import { useState } from 'react'

function Counter() {
  // Declare state variable 'count' with initial value 0
  // setCount is the function to update it
  const [count, setCount] = useState(0)

  return (
    <div>
      <p>Count: {count}</p>
      <button onClick={() => setCount(count + 1)}>
        Increment
      </button>
    </div>
  )
}
```

**useState Rules:**
1. Call at the top level of the component (not inside loops/conditions)
2. Returns an array: `[currentValue, setterFunction]`
3. Initial value is set only on first render

**State with Objects:**
```jsx
function UserForm() {
  const [user, setUser] = useState({
    name: '',
    email: ''
  })

  const updateName = (e) => {
    // Create new object with spread operator (immutability!)
    setUser({ ...user, name: e.target.value })
  }

  return (
    <input 
      value={user.name} 
      onChange={updateName}
      placeholder="Name"
    />
  )
}
```

**State with Arrays:**
```jsx
function TodoList() {
  const [todos, setTodos] = useState(['Learn React', 'Build App'])

  const addTodo = (newTodo) => {
    // Create new array (immutability!)
    setTodos([...todos, newTodo])
  }

  return (
    <ul>
      {todos.map((todo, index) => (
        <li key={index}>{todo}</li>
      ))}
    </ul>
  )
}
```

### 3.5 Rendering Lists with .map()

The `.map()` method is how you render lists in React:

```jsx
function CourseList() {
  const courses = [
    { id: 1, name: 'React Basics' },
    { id: 2, name: 'Django REST' },
    { id: 3, name: 'Database Design' }
  ]

  return (
    <ul>
      {courses.map((course) => (
        <li key={course.id}>{course.name}</li>
      ))}
    </ul>
  )
}
```

**The `key` prop is REQUIRED:**
- Keys help React identify which items changed
- Must be unique among siblings
- Usually use item's ID from database
- Avoid using array index if items can be reordered

### 3.6 Conditional Rendering

**Using && (AND) operator:**
```jsx
function Notification({ count }) {
  return (
    <div>
      {count > 0 && <span>You have {count} messages</span>}
    </div>
  )
}
```

**Using Ternary Operator:**
```jsx
function UserStatus({ isLoggedIn }) {
  return (
    <div>
      {isLoggedIn ? (
        <p>Welcome back!</p>
      ) : (
        <p>Please log in</p>
      )}
    </div>
  )
}
```

**Using Early Return:**
```jsx
function LoadingScreen({ isLoading, data }) {
  if (isLoading) {
    return <p>Loading...</p>
  }

  return <div>{data}</div>
}
```

### 3.7 Hands-On: Local Item List Viewer

**Exercise:** Build a component that manages a list locally

```jsx
import { useState } from 'react'

function ItemListViewer() {
  const [items, setItems] = useState([
    { id: 1, name: 'React', completed: false },
    { id: 2, name: 'Django', completed: true },
    { id: 3, name: 'APIs', completed: false }
  ])

  const toggleItem = (id) => {
    setItems(items.map(item =>
      item.id === id ? { ...item, completed: !item.completed } : item
    ))
  }

  return (
    <div>
      <h2>Learning Items</h2>
      
      {items.length === 0 ? (
        <p>No items found</p>
      ) : (
        <ul>
          {items.map(item => (
            <li 
              key={item.id}
              onClick={() => toggleItem(item.id)}
              style={{ 
                textDecoration: item.completed ? 'line-through' : 'none',
                cursor: 'pointer'
              }}
            >
              {item.name}
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}

export default ItemListViewer
```

---

## Section 4: Fetching Data from Django REST API {#section-4}

### 4.1 Understanding Asynchronous JavaScript

**Why Async?**
- API calls take time (network latency)
- JavaScript is single-threaded
- We don't want to "freeze" the UI while waiting

**Promises:**
```javascript
// A Promise represents a future value
fetch('http://localhost:8000/api/courses/')
  .then(response => response.json())  // When response arrives
  .then(data => console.log(data))    // When JSON is parsed
  .catch(error => console.error(error))  // If something goes wrong
```

**Async/Await (cleaner syntax):**
```javascript
async function fetchCourses() {
  try {
    const response = await fetch('http://localhost:8000/api/courses/')
    const data = await response.json()
    console.log(data)
  } catch (error) {
    console.error(error)
  }
}
```

### 4.2 The useEffect Hook

`useEffect` is for side effects in functional components (data fetching, subscriptions, etc.):

```jsx
import { useState, useEffect } from 'react'

function CourseList() {
  const [courses, setCourses] = useState([])
  const [loading, setLoading] = useState(true)

  // useEffect runs after render
  useEffect(() => {
    // Fetch data when component mounts
    fetch('http://localhost:8000/api/courses/')
      .then(response => response.json())
      .then(data => {
        setCourses(data.results || data)
        setLoading(false)
      })
  }, [])  // Empty array = run once on mount

  if (loading) return <p>Loading...</p>

  return (
    <ul>
      {courses.map(course => (
        <li key={course.id}>{course.name}</li>
      ))}
    </ul>
  )
}
```

**useEffect Dependency Array:**
```jsx
// Run once on mount
useEffect(() => { /* ... */ }, [])

// Run when 'id' changes
useEffect(() => { /* ... */ }, [id])

// Run on every render (usually not what you want)
useEffect(() => { /* ... */ })
```

### 4.3 Complete Fetch Pattern with Error Handling

```jsx
import { useState, useEffect } from 'react'

function CourseList() {
  // State for data, loading, and errors
  const [courses, setCourses] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    // Define async function inside useEffect
    const fetchCourses = async () => {
      try {
        setLoading(true)
        setError(null)

        const response = await fetch('http://localhost:8000/api/courses/')
        
        // Check if response is OK
        if (!response.ok) {
          throw new Error(`HTTP error! Status: ${response.status}`)
        }

        const data = await response.json()
        
        // Handle DRF paginated response
        setCourses(data.results || data)
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }

    fetchCourses()
  }, [])

  // Render based on state
  if (loading) {
    return <div className="loading">Loading courses...</div>
  }

  if (error) {
    return <div className="error">Error: {error}</div>
  }

  if (courses.length === 0) {
    return <div className="empty">No courses found.</div>
  }

  return (
    <div>
      <h2>Courses ({courses.length})</h2>
      <ul>
        {courses.map(course => (
          <li key={course.id}>
            <h3>{course.name}</h3>
            <p>{course.description}</p>
          </li>
        ))}
      </ul>
    </div>
  )
}
```

### 4.4 Fetching Single Records

```jsx
function CourseDetail({ courseId }) {
  const [course, setCourse] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  // Re-fetch when courseId changes
  useEffect(() => {
    if (!courseId) return

    const fetchCourse = async () => {
      try {
        setLoading(true)
        const response = await fetch(
          `http://localhost:8000/api/courses/${courseId}/`
        )
        
        if (!response.ok) {
          throw new Error('Course not found')
        }

        const data = await response.json()
        setCourse(data)
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }

    fetchCourse()
  }, [courseId])  // Dependency: re-run when courseId changes

  if (loading) return <p>Loading course details...</p>
  if (error) return <p>Error: {error}</p>
  if (!course) return <p>Course not found</p>

  return (
    <div>
      <h1>{course.name}</h1>
      <p>{course.description}</p>
      <p>Credits: {course.credits}</p>
    </div>
  )
}
```

### 4.5 Creating an API Configuration File

**Best Practice:** Centralize API configuration:

```javascript
// src/api/config.js
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'

export const API_ENDPOINTS = {
  courses: `${API_BASE_URL}/api/courses/`,
  courseDetail: (id) => `${API_BASE_URL}/api/courses/${id}/`,
  students: `${API_BASE_URL}/api/students/`,
  studentDetail: (id) => `${API_BASE_URL}/api/students/${id}/`,
}

// Reusable fetch wrapper
export async function fetchAPI(url) {
  const response = await fetch(url, {
    headers: {
      'Content-Type': 'application/json',
      'Accept': 'application/json',
    },
  })

  if (!response.ok) {
    throw new Error(`HTTP error! Status: ${response.status}`)
  }

  return response.json()
}
```

**Usage:**
```jsx
import { API_ENDPOINTS, fetchAPI } from './api/config'

function CourseList() {
  useEffect(() => {
    fetchAPI(API_ENDPOINTS.courses)
      .then(data => setCourses(data.results || data))
      .catch(err => setError(err.message))
  }, [])
}
```

### 4.6 Hands-On: React + Django API Integration

**Exercise:** Build a component that fetches real data from your Django API

See the demo application in `react_app/src/components/CourseList.jsx` for a complete implementation.

---

## Section 5: Basic Styling & Component Structure {#section-5}

### 5.1 CSS in React - Three Approaches

**1. Global CSS (Traditional):**
```jsx
// Import in main.jsx or App.jsx
import './index.css'

// Use classes normally
function App() {
  return <div className="container">Hello</div>
}
```

**2. Component-Level CSS:**
```jsx
// CourseList.jsx
import './CourseList.css'  // Import component-specific CSS

function CourseList() {
  return <div className="course-list">...</div>
}
```

```css
/* CourseList.css */
.course-list {
  padding: 20px;
  background: #f5f5f5;
}
```

**3. Inline Styles:**
```jsx
function Button({ primary }) {
  const style = {
    backgroundColor: primary ? 'blue' : 'gray',
    color: 'white',
    padding: '10px 20px',
    border: 'none',
    borderRadius: '4px',
    // Note: camelCase for CSS properties
  }

  return <button style={style}>Click Me</button>
}
```

### 5.2 CSS Variables for Theming

```css
/* index.css */
:root {
  --primary-color: #646cff;
  --text-color: #213547;
  --bg-color: #ffffff;
  --spacing-md: 1rem;
  --border-radius: 8px;
}

.button {
  background-color: var(--primary-color);
  color: white;
  padding: var(--spacing-md);
  border-radius: var(--border-radius);
}
```

### 5.3 Organizing Components

**Recommended Structure:**
```
src/
├── components/
│   ├── Header/
│   │   ├── Header.jsx
│   │   └── Header.css
│   ├── Footer/
│   │   ├── Footer.jsx
│   │   └── Footer.css
│   ├── CourseList/
│   │   ├── CourseList.jsx
│   │   ├── CourseList.css
│   │   └── CourseCard.jsx
│   └── common/
│       ├── Button.jsx
│       └── Loading.jsx
├── api/
│   └── config.js
├── App.jsx
└── main.jsx
```

### 5.4 Environment Variables

**Create `.env` file:**
```bash
# .env
VITE_API_BASE_URL=http://localhost:8000
```

**Access in code:**
```javascript
// Note: Must prefix with VITE_ to be exposed to client
const apiUrl = import.meta.env.VITE_API_BASE_URL
```

**Important:**
- Never commit `.env` files with secrets to git
- Add `.env.local` to `.gitignore`
- Use different `.env` files for different environments

---

## Section 6: Running React & Django Together (CORS) {#section-6}

### 6.1 Understanding CORS

**CORS (Cross-Origin Resource Sharing)** is a security feature that restricts web pages from making requests to a different domain than the one that served the page.

**The Problem:**
```
React (localhost:5173) → Django (localhost:8000)
       ↓
Browser blocks this by default!
```

**Why?**
- Security feature to prevent malicious sites from accessing your APIs
- Same-Origin Policy: requests must go to the same domain, port, and protocol

### 6.2 Installing django-cors-headers

```bash
# Activate your virtual environment
source .venv/bin/activate

# Install the package
pip install django-cors-headers
```

### 6.3 Configuring CORS in Django

**In `settings.py`:**

```python
# Add to INSTALLED_APPS
INSTALLED_APPS = [
    # ... other apps
    'corsheaders',  # Add this
]

# Add middleware (must be high in the list)
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',  # Add this BEFORE CommonMiddleware
    'django.middleware.common.CommonMiddleware',
    # ... other middleware
]

# Configure allowed origins
CORS_ALLOWED_ORIGINS = [
    "http://localhost:5173",      # Vite default
    "http://127.0.0.1:5173",
    "http://localhost:3000",       # CRA default
    "http://127.0.0.1:3000",
]

# Optional: Allow credentials (cookies, auth headers)
CORS_ALLOW_CREDENTIALS = True

# For development only (allows all origins - NOT for production!)
# CORS_ALLOW_ALL_ORIGINS = True
```

### 6.4 Alternative: Vite Proxy Configuration

Instead of CORS, you can proxy API requests through Vite:

**In `vite.config.js`:**
```javascript
export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      }
    }
  }
})
```

**Then in React:**
```javascript
// No need to specify full URL
fetch('/api/courses/')  // Proxied to localhost:8000
```

### 6.5 Running Both Servers

**Terminal 1 - Django:**
```bash
cd /path/to/django_training
source .venv/bin/activate
python manage.py runserver
# Running on http://localhost:8000
```

**Terminal 2 - React:**
```bash
cd /path/to/django_training/react_app
npm run dev
# Running on http://localhost:5173
```

### 6.6 Debugging CORS Issues

**Check Browser Dev Tools:**
1. Open DevTools (F12)
2. Go to Network tab
3. Look for failed requests with CORS errors

**Common Errors:**
```
Access to fetch at 'http://localhost:8000/api/' from origin 
'http://localhost:5173' has been blocked by CORS policy
```

**Solutions:**
1. Ensure `corsheaders` is installed and in `INSTALLED_APPS`
2. Check middleware order (CorsMiddleware before CommonMiddleware)
3. Verify the origin is in `CORS_ALLOWED_ORIGINS`
4. Make sure Django server is running

---

## Section 7: React Router & Navigation {#section-7}

React Router enables client-side routing - URLs change and different components render without full page reloads. This provides a traditional multi-page experience while keeping React's SPA benefits.

### 7.1 Why React Router?

**Without React Router:**
- Single URL (`/`) for entire app
- State-based "page" switching
- Browser back/forward doesn't work
- Can't bookmark or share specific pages
- Refreshing loses current view

**With React Router:**
- Real URL paths (`/courses`, `/students/1`)
- Browser navigation works naturally
- Bookmarkable and shareable URLs
- Refreshing preserves current view

### 7.2 Installation

```bash
cd react_app
npm install react-router-dom
```

### 7.3 Core Concepts

**Key Components from `react-router-dom`:**

| Component | Purpose |
|-----------|---------|
| `BrowserRouter` | Wraps app, enables routing |
| `Routes` | Container for route definitions |
| `Route` | Maps URL path to component |
| `NavLink` | Link with active state styling |
| `Link` | Basic navigation link |
| `Outlet` | Renders nested routes (child content) |

**Key Hooks:**

| Hook | Purpose | Example |
|------|---------|---------|
| `useParams` | Get URL parameters | `const { id } = useParams()` |
| `useNavigate` | Programmatic navigation | `navigate('/courses')` |
| `useLocation` | Get current URL info | `const location = useLocation()` |

### 7.4 Basic Setup

**In `main.jsx`:**
```jsx
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')).render(
  <App />
)
```

**In `App.jsx`:**
```jsx
import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Layout from './components/layout/Layout'
import HomePage from './pages/HomePage'
import CoursesPage from './pages/CoursesPage'
import CourseDetailPage from './pages/CourseDetailPage'

function App() {
  return (
    <BrowserRouter>
      <Routes>
        {/* Layout wraps all routes */}
        <Route path="/" element={<Layout />}>
          {/* Index route - renders at "/" */}
          <Route index element={<HomePage />} />
          
          {/* Nested routes */}
          <Route path="courses" element={<CoursesPage />} />
          <Route path="courses/:id" element={<CourseDetailPage />} />
          <Route path="students" element={<StudentsPage />} />
          <Route path="students/:id" element={<StudentDetailPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}

export default App
```

### 7.5 Layout Component with Outlet

The `Outlet` component renders the matched child route:

```jsx
// components/layout/Layout.jsx
import { Outlet } from 'react-router-dom'
import Header from './Header'
import Footer from './Footer'

function Layout() {
  return (
    <div className="app-layout">
      <Header />
      <main className="main-content">
        {/* Child routes render here */}
        <Outlet />
      </main>
      <Footer />
    </div>
  )
}

export default Layout
```

### 7.6 Navigation with NavLink

`NavLink` provides active state for styling current route:

```jsx
// components/layout/Header.jsx
import { NavLink } from 'react-router-dom'

function Header() {
  return (
    <header className="header">
      <nav className="nav">
        <NavLink 
          to="/" 
          className={({ isActive }) => isActive ? 'nav-link active' : 'nav-link'}
        >
          Home
        </NavLink>
        <NavLink 
          to="/courses" 
          className={({ isActive }) => isActive ? 'nav-link active' : 'nav-link'}
        >
          Courses
        </NavLink>
        <NavLink 
          to="/students" 
          className={({ isActive }) => isActive ? 'nav-link active' : 'nav-link'}
        >
          Students
        </NavLink>
      </nav>
    </header>
  )
}

export default Header
```

### 7.7 URL Parameters with useParams

Extract dynamic segments from URLs:

```jsx
// pages/CourseDetailPage.jsx
import { useParams, useNavigate } from 'react-router-dom'
import { CourseDetail } from '../components'

function CourseDetailPage() {
  // URL: /courses/5 → id = "5"
  const { id } = useParams()
  const navigate = useNavigate()

  const handleBack = () => {
    navigate('/courses')
  }

  return <CourseDetail courseId={id} onBack={handleBack} />
}

export default CourseDetailPage
```

### 7.8 Programmatic Navigation with useNavigate

Navigate from event handlers or after actions:

```jsx
// pages/CoursesPage.jsx
import { useNavigate } from 'react-router-dom'
import { CourseList } from '../components'

function CoursesPage() {
  const navigate = useNavigate()

  // Navigate to detail page when course is clicked
  const handleCourseSelect = (courseId) => {
    navigate(`/courses/${courseId}`)
  }

  return <CourseList onCourseSelect={handleCourseSelect} />
}

export default CoursesPage
```

### 7.9 Pages vs Components

**Pages (Route Handlers):**
- Thin wrappers that correspond to routes
- Handle routing logic (params, navigation)
- Located in `src/pages/`

**Components (Reusable UI):**
- Actual UI and business logic
- Receive props, manage state
- Can be used in multiple pages
- Located in `src/components/`

```
src/
├── pages/           # Route handlers
│   ├── HomePage.jsx
│   ├── CoursesPage.jsx
│   └── CourseDetailPage.jsx
└── components/      # Reusable UI
    ├── layout/
    ├── courses/
    ├── students/
    └── home/
```

### 7.10 React StrictMode Note

React's `StrictMode` intentionally double-invokes effects in development to help find bugs:

```jsx
// This causes double API calls in development:
<StrictMode>
  <App />
</StrictMode>
```

**Options:**
1. Remove `StrictMode` to avoid double calls (simpler for learning)
2. Keep it and understand it's expected in development
3. Production builds are NOT affected

---

## Demo Application Structure {#demo-structure}

### React App Location
```
django_training/
├── react_app/                  # React frontend
│   ├── public/
│   ├── src/
│   │   ├── api/
│   │   │   └── config.js       # API configuration
│   │   ├── components/         # Reusable UI components
│   │   │   ├── index.js        # Main export file
│   │   │   ├── layout/         # Layout components
│   │   │   │   ├── Header.jsx
│   │   │   │   ├── Header.css
│   │   │   │   ├── Footer.jsx
│   │   │   │   ├── Footer.css
│   │   │   │   ├── Layout.jsx
│   │   │   │   └── index.js
│   │   │   ├── courses/        # Course components
│   │   │   │   ├── CourseList.jsx
│   │   │   │   ├── CourseList.css
│   │   │   │   ├── CourseDetail.jsx
│   │   │   │   ├── CourseDetail.css
│   │   │   │   └── index.js
│   │   │   ├── students/       # Student components
│   │   │   │   ├── StudentList.jsx
│   │   │   │   ├── StudentList.css
│   │   │   │   ├── StudentDetail.jsx
│   │   │   │   ├── StudentDetail.css
│   │   │   │   └── index.js
│   │   │   └── home/           # Home components
│   │   │       ├── WelcomeMessage.jsx
│   │   │       ├── WelcomeMessage.css
│   │   │       └── index.js
│   │   ├── pages/              # Route page components
│   │   │   ├── HomePage.jsx
│   │   │   ├── CoursesPage.jsx
│   │   │   ├── CourseDetailPage.jsx
│   │   │   ├── StudentsPage.jsx
│   │   │   └── StudentDetailPage.jsx
│   │   ├── App.jsx             # Main app with Router
│   │   ├── App.css
│   │   ├── main.jsx            # Entry point
│   │   └── index.css           # Global styles
│   ├── .env                    # Environment variables
│   ├── package.json
│   └── vite.config.js
```

### Folder Organization Benefits

| Folder | Purpose |
|--------|---------|
| `api/` | API configuration and fetch helpers |
| `components/layout/` | Header, Footer, Layout (used on all pages) |
| `components/courses/` | Course-related components |
| `components/students/` | Student-related components |
| `components/home/` | Home page components |
| `pages/` | Thin wrappers that handle routing logic |

### Import Pattern

```jsx
// Clean imports using barrel exports (index.js files)
import { Layout } from './components'
import { CourseList, CourseDetail } from './components'
import { StudentList, StudentDetail } from './components'
import { WelcomeMessage } from './components'
```

### Components Overview

| Component | Purpose | API Endpoint |
|-----------|---------|--------------|
| `WelcomeMessage` | Home page, shows learning topics | - |
| `CourseList` | Display all courses | GET `/api/courses/` |
| `CourseDetail` | Single course details | GET `/api/courses/{id}/` |
| `StudentList` | Display all students | GET `/api/students/` |
| `StudentDetail` | Single student details | GET `/api/students/{id}/` |

### Routes Overview

| Path | Page | Component |
|------|------|-----------|
| `/` | HomePage | WelcomeMessage |
| `/courses` | CoursesPage | CourseList |
| `/courses/:id` | CourseDetailPage | CourseDetail |
| `/students` | StudentsPage | StudentList |
| `/students/:id` | StudentDetailPage | StudentDetail |

---

## Running the Demo {#running}

### Prerequisites

1. **Ensure Django is set up:**
```bash
cd /path/to/django_training
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
```

2. **Create sample data (if needed):**
```bash
python manage.py createsuperuser
# Then add students and courses via admin at /admin/
```

### Step-by-Step Instructions

**Step 1: Start Django Server**
```bash
cd /path/to/django_training
source .venv/bin/activate
python manage.py runserver
```

**Step 2: Install React Dependencies (first time only)**
```bash
cd react_app
npm install
```

**Step 3: Start React Development Server**
```bash
npm run dev
```

**Step 4: Open the Application**
- React App: http://localhost:5173
- Django API: http://localhost:8000/api/
- Django Admin: http://localhost:8000/admin/

### Testing the Integration

1. Open React app at http://localhost:5173
2. You should see "Connected" status on home page
3. Click "Courses" to fetch from `/api/courses/`
4. Click "Students" to fetch from `/api/students/`
5. Click on individual items for detail views

### Troubleshooting

**React says "Unable to connect to server":**
- Make sure Django is running on port 8000
- Check terminal for Django errors

**CORS errors in browser console:**
- Verify `django-cors-headers` is installed
- Check middleware order in settings.py
- Ensure origin is in `CORS_ALLOWED_ORIGINS`

**No data showing:**
- Add some students/courses via Django admin
- Check API directly at http://localhost:8000/api/courses/

---

## Hands-On Exercises {#exercises}

### Exercise 1: Hello React App ⭐
**Difficulty:** Beginner

1. Modify `WelcomeMessage.jsx` to display a personalized greeting
2. Add a text input that lets users enter their name
3. Display "Hello, {name}!" as they type

**Hints:**
- Use `useState` for the name
- Use `onChange` event on input
- Use `e.target.value` to get input value

### Exercise 2: Local Item List ⭐⭐
**Difficulty:** Intermediate

1. Create a new component `TodoList.jsx`
2. Add state for a list of todo items
3. Display the list with checkboxes
4. Add ability to mark items as complete
5. Add conditional rendering for empty state

**Hints:**
- Each todo: `{ id, text, completed }`
- Use `.map()` to render items
- Toggle `completed` on click

### Exercise 3: Enrollment List from API ⭐⭐
**Difficulty:** Intermediate

1. Create `EnrollmentList.jsx` component
2. Fetch data from `/api/enrollments/`
3. Display student name, course name, and enrollment date
4. Handle loading and error states

**Hints:**
- Look at `CourseList.jsx` for reference
- Enrollment includes nested student and course data

### Exercise 4: Search/Filter Courses ⭐⭐⭐
**Difficulty:** Advanced

1. Add a search input to `CourseList.jsx`
2. Filter courses by name as user types
3. Use local filtering (client-side) first
4. Bonus: Use Django's search API parameter

**Hints:**
- Add state for search term
- Use `.filter()` on courses array
- For API search: `/api/courses/?search=term`

### Exercise 5: Add New Course Form ⭐⭐⭐
**Difficulty:** Advanced

1. Create `CourseForm.jsx` component
2. Add form fields for course name, description, credits
3. POST to `/api/courses/` on submit
4. Show success/error messages
5. Redirect to course list after success

**Hints:**
- Use `POST` method in fetch
- Send JSON body with course data
- Handle authentication if required

---

## Quick Reference

### React Hooks Summary

| Hook | Purpose | Example |
|------|---------|---------|
| `useState` | Manage component state | `const [count, setCount] = useState(0)` |
| `useEffect` | Side effects (API calls, subscriptions) | `useEffect(() => { fetch() }, [])` |
| `useParams` | Get URL parameters (React Router) | `const { id } = useParams()` |
| `useNavigate` | Programmatic navigation (React Router) | `navigate('/courses')` |

### Common Patterns

**Conditional Rendering:**
```jsx
{loading && <Spinner />}
{error && <Error message={error} />}
{data && <DataDisplay data={data} />}
```

**List Rendering:**
```jsx
{items.map(item => (
  <Item key={item.id} {...item} />
))}
```

**Event Handling:**
```jsx
<button onClick={() => handleClick(id)}>Click</button>
<input onChange={(e) => setValue(e.target.value)} />
```

### Environment Variables

```bash
# .env file
VITE_API_BASE_URL=http://localhost:8000
```

```javascript
// Access in code
const url = import.meta.env.VITE_API_BASE_URL
```

---

## Summary

### Key Takeaways

1. **React Basics:**
   - Components are reusable UI building blocks
   - JSX lets you write HTML-like syntax in JavaScript
   - Props pass data down, events pass data up

2. **State Management:**
   - `useState` for component-level state
   - `useEffect` for side effects like API calls
   - State changes trigger re-renders

3. **API Integration:**
   - Use `fetch` or Axios for HTTP requests
   - Handle loading, error, and empty states
   - Centralize API configuration

4. **CORS:**
   - Required for cross-origin requests
   - Configure `django-cors-headers` in Django
   - Or use Vite proxy during development

### Next Steps

After completing Week 7, you can explore:
- Advanced React Router (nested routes, protected routes, loaders)
- Context API for global state
- Custom hooks for reusable logic
- TypeScript for type safety
- State management libraries (Redux, Zustand)
- React Query for server state management

---

Happy Learning! 🚀⚛️🐍
