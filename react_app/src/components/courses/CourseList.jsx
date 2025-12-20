/**
 * Week 7: CourseList Component
 * 
 * Demonstrates:
 * - Fetching a list of data from API
 * - Rendering lists with .map()
 * - Passing callbacks to child components via props
 * - Loading, error, and empty states
 */

import { useState, useEffect } from 'react'
import { API_ENDPOINTS, get } from '../../api/config'
import './CourseList.css'

// CourseCard - A reusable component for displaying a single course
function CourseCard({ course, onSelect }) {
  return (
    <div className="course-card" onClick={() => onSelect(course.id)}>
      <div className="course-header">
        <h3 className="course-title">{course.title || course.name}</h3>
        <span className="course-credits">{course.credits || 3} Credits</span>
      </div>
      <p className="course-description">
        {course.description || 'No description available.'}
      </p>
      <div className="course-footer">
        <span className="course-id">ID: {course.id}</span>
        <button className="view-btn">View Details →</button>
      </div>
    </div>
  )
}

function CourseList({ onCourseSelect }) {
  // State management
  const [courses, setCourses] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  // Fetch courses on component mount
  useEffect(() => {
    const fetchCourses = async () => {
      try {
        setLoading(true)
        setError(null)
        
        const data = await get(API_ENDPOINTS.courses)
        
        // Handle paginated response (DRF returns { results: [...] })
        // or direct array response
        const courseList = data.results || data
        setCourses(courseList)
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }

    fetchCourses()
  }, [])

  // Loading state
  if (loading) {
    return (
      <div className="course-list loading-state">
        <h2>📚 Courses</h2>
        <div className="loading-container">
          <div className="spinner"></div>
          <p>Loading courses from Django API...</p>
        </div>
      </div>
    )
  }

  // Error state
  if (error) {
    return (
      <div className="course-list error-state">
        <h2>📚 Courses</h2>
        <div className="error-container">
          <p className="error-message">❌ {error}</p>
          <button onClick={() => window.location.reload()}>
            Try Again
          </button>
        </div>
      </div>
    )
  }

  // Empty state - conditional rendering with &&
  if (courses.length === 0) {
    return (
      <div className="course-list empty-state">
        <h2>📚 Courses</h2>
        <div className="empty-container">
          <p>📭 No courses found.</p>
          <p className="hint">Add some courses via Django Admin or API!</p>
        </div>
      </div>
    )
  }

  // Success state - render the list
  return (
    <div className="course-list">
      <div className="list-header">
        <h2>📚 Courses</h2>
        <span className="count-badge">{courses.length} courses</span>
      </div>
      
      <p className="list-description">
        Click on a course to view its details. Data is fetched from{' '}
        <code>{API_ENDPOINTS.courses}</code>
      </p>

      {/* Using .map() to render list items */}
      <div className="course-grid">
        {courses.map((course) => (
          <CourseCard 
            key={course.id}  // Always provide unique key for list items
            course={course}
            onSelect={onCourseSelect}
          />
        ))}
      </div>
    </div>
  )
}

export default CourseList
