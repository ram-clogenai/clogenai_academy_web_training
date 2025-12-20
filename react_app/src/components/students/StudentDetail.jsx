/**
 * Week 7: StudentDetail Component
 * 
 * Similar to CourseDetail but for Students.
 * Shows individual student information.
 */

import { useState, useEffect } from 'react'
import { API_ENDPOINTS, get } from '../../api/config'
import './StudentDetail.css'

function StudentDetail({ studentId, onBack }) {
  const [student, setStudent] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  // Fetch student details when studentId changes
  useEffect(() => {
    if (!studentId) return

    const fetchStudent = async () => {
      try {
        setLoading(true)
        setError(null)
        
        const data = await get(API_ENDPOINTS.studentDetail(studentId))
        setStudent(data)
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }

    fetchStudent()
  }, [studentId])

  // Loading state
  if (loading) {
    return (
      <div className="student-detail loading-state">
        <button className="back-btn" onClick={onBack}>← Back to Students</button>
        <div className="loading-container">
          <div className="spinner"></div>
          <p>Loading student details...</p>
        </div>
      </div>
    )
  }

  // Error state
  if (error) {
    return (
      <div className="student-detail error-state">
        <button className="back-btn" onClick={onBack}>← Back to Students</button>
        <div className="error-container">
          <p className="error-message">❌ {error}</p>
        </div>
      </div>
    )
  }

  // No data state
  if (!student) {
    return (
      <div className="student-detail">
        <button className="back-btn" onClick={onBack}>← Back to Students</button>
        <p>Student not found.</p>
      </div>
    )
  }

  return (
    <div className="student-detail">
      <button className="back-btn" onClick={onBack}>← Back to Students</button>
      
      <div className="detail-card">
        <div className="detail-header">
          <div className="avatar-large">
            {student.first_name?.[0]}{student.last_name?.[0]}
          </div>
          <div className="header-info">
            <h1>{student.full_name || `${student.first_name} ${student.last_name}`}</h1>
            <span className="detail-id">ID: {student.id}</span>
          </div>
        </div>

        <div className="detail-body">
          <div className="detail-grid">
            <div className="detail-item">
              <span className="label">📧 Email</span>
              <span className="value">{student.email}</span>
            </div>
            
            {student.age && (
              <div className="detail-item">
                <span className="label">🎂 Age</span>
                <span className="value">{student.age} years</span>
              </div>
            )}
            
            {student.enrollment_date && (
              <div className="detail-item">
                <span className="label">📅 Enrollment Date</span>
                <span className="value">{student.enrollment_date}</span>
              </div>
            )}
          </div>

          {/* Show enrolled courses if available */}
          {student.enrolled_courses && student.enrolled_courses.length > 0 && (
            <div className="detail-section">
              <h3>📚 Enrolled Courses</h3>
              <ul className="courses-list">
                {student.enrolled_courses.map((course, index) => (
                  <li key={index}>
                    {course.title || course.name}
                    {course.credits && <span className="credits">({course.credits} credits)</span>}
                  </li>
                ))}
              </ul>
            </div>
          )}
        </div>

        <div className="detail-footer">
          <p className="api-info">
            Data fetched from: <code>{API_ENDPOINTS.studentDetail(studentId)}</code>
          </p>
        </div>
      </div>
    </div>
  )
}

export default StudentDetail
