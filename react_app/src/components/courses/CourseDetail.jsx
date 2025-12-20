/**
 * Week 7: CourseDetail Component
 * 
 * Demonstrates:
 * - Fetching a single record by ID
 * - Dynamic API endpoint construction
 * - Passing props for navigation (back button)
 */

import { useState, useEffect } from 'react'
import { API_ENDPOINTS, get } from '../../api/config'
import './CourseDetail.css'

function CourseDetail({ courseId, onBack }) {
  const [course, setCourse] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  // Fetch course details when courseId changes
  useEffect(() => {
    if (!courseId) return

    const fetchCourse = async () => {
      try {
        setLoading(true)
        setError(null)
        
        // Use the detail endpoint with the ID
        const data = await get(API_ENDPOINTS.courseDetail(courseId))
        setCourse(data)
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }

    fetchCourse()
  }, [courseId])  // Re-run when courseId changes

  // Loading state
  if (loading) {
    return (
      <div className="course-detail loading-state">
        <button className="back-btn" onClick={onBack}>← Back to Courses</button>
        <div className="loading-container">
          <div className="spinner"></div>
          <p>Loading course details...</p>
        </div>
      </div>
    )
  }

  // Error state
  if (error) {
    return (
      <div className="course-detail error-state">
        <button className="back-btn" onClick={onBack}>← Back to Courses</button>
        <div className="error-container">
          <p className="error-message">❌ {error}</p>
        </div>
      </div>
    )
  }

  // No data state
  if (!course) {
    return (
      <div className="course-detail">
        <button className="back-btn" onClick={onBack}>← Back to Courses</button>
        <p>Course not found.</p>
      </div>
    )
  }

  return (
    <div className="course-detail">
      <button className="back-btn" onClick={onBack}>← Back to Courses</button>
      
      <div className="detail-card">
        <div className="detail-header">
          <h1>{course.title || course.name}</h1>
          <span className="detail-id">ID: {course.id}</span>
        </div>

        <div className="detail-body">
          <div className="detail-section">
            <h3>📝 Description</h3>
            <p>{course.description || 'No description available.'}</p>
          </div>

          <div className="detail-grid">
            <div className="detail-item">
              <span className="label">Credits</span>
              <span className="value">{course.credits || 3}</span>
            </div>
            
            {course.instructor && (
              <div className="detail-item">
                <span className="label">Instructor</span>
                <span className="value">{course.instructor}</span>
              </div>
            )}
            
            {course.enrollment_count !== undefined && (
              <div className="detail-item">
                <span className="label">Enrolled Students</span>
                <span className="value">{course.enrollment_count}</span>
              </div>
            )}
          </div>

          {/* Show enrolled students if available */}
          {course.enrolled_students && course.enrolled_students.length > 0 && (
            <div className="detail-section">
              <h3>👥 Enrolled Students</h3>
              <ul className="enrolled-list">
                {course.enrolled_students.map((student, index) => (
                  <li key={index}>
                    {student.full_name || `${student.first_name} ${student.last_name}`}
                  </li>
                ))}
              </ul>
            </div>
          )}
        </div>

        <div className="detail-footer">
          <p className="api-info">
            Data fetched from: <code>{API_ENDPOINTS.courseDetail(courseId)}</code>
          </p>
        </div>
      </div>
    </div>
  )
}

export default CourseDetail
