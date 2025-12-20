/**
 * Week 7: Main App Component with React Router
 * 
 * This is the root component of our React application.
 * It uses React Router for proper URL-based navigation.
 * 
 * Layout Structure:
 * - Header and Footer are part of a Layout component
 * - Content area renders different pages based on URL
 * - URLs update in browser, enabling refresh and bookmarking
 */

import { BrowserRouter, Routes, Route } from 'react-router-dom'
import './App.css'

// Import Layout and Pages
import { Layout } from './components'
import HomePage from './pages/HomePage'
import CoursesPage from './pages/CoursesPage'
import CourseDetailPage from './pages/CourseDetailPage'
import StudentsPage from './pages/StudentsPage'
import StudentDetailPage from './pages/StudentDetailPage'

function App() {
  return (
    // BrowserRouter provides routing context to the entire app
    <BrowserRouter>
      <Routes>
        {/* Layout wraps all routes - Header/Footer stay constant */}
        <Route path="/" element={<Layout />}>
          {/* Index route - renders at "/" */}
          <Route index element={<HomePage />} />
          
          {/* Courses routes */}
          <Route path="courses" element={<CoursesPage />} />
          <Route path="courses/:id" element={<CourseDetailPage />} />
          
          {/* Students routes */}
          <Route path="students" element={<StudentsPage />} />
          <Route path="students/:id" element={<StudentDetailPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}

export default App
