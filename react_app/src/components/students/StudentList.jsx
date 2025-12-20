/**
 * Week 7: StudentList Component
 * 
 * Similar to CourseList but for Students.
 * Demonstrates consistent patterns across components.
 */

import { useState, useEffect } from 'react'
import { API_ENDPOINTS, get } from '../../api/config'
import './StudentList.css'

// StudentCard - Reusable component for displaying a single student
function StudentCard({ student, onSelect }) {
  return (
    <div className="student-card" onClick={() => onSelect(student.id)}>
      <div className="student-avatar">
        {/* Get initials from name */}
        {student.first_name?.[0]}{student.last_name?.[0]}
      </div>
      <div className="student-info">
        <h3 className="student-name">
          {student.full_name || `${student.first_name} ${student.last_name}`}
        </h3>
        <p className="student-email">{student.email}</p>
        {student.age && <span className="student-age">Age: {student.age}</span>}
      </div>
      <button className="view-btn">View →</button>
    </div>
  )
}

function StudentList({ onStudentSelect }) {
  // State management
  const [students, setStudents] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  // Fetch students on component mount
  useEffect(() => {
    const fetchStudents = async () => {
      try {
        setLoading(true)
        setError(null)
        
        const data = await get(API_ENDPOINTS.students)
        
        // Handle paginated response or direct array
        const studentList = data.results || data
        setStudents(studentList)
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }

    fetchStudents()
  }, [])

  // Loading state
  if (loading) {
    return (
      <div className="student-list loading-state">
        <h2>👥 Students</h2>
        <div className="loading-container">
          <div className="spinner"></div>
          <p>Loading students from Django API...</p>
        </div>
      </div>
    )
  }

  // Error state
  if (error) {
    return (
      <div className="student-list error-state">
        <h2>👥 Students</h2>
        <div className="error-container">
          <p className="error-message">❌ {error}</p>
          <button onClick={() => window.location.reload()}>
            Try Again
          </button>
        </div>
      </div>
    )
  }

  // Empty state
  if (students.length === 0) {
    return (
      <div className="student-list empty-state">
        <h2>👥 Students</h2>
        <div className="empty-container">
          <p>📭 No students found.</p>
          <p className="hint">Add some students via Django Admin or API!</p>
        </div>
      </div>
    )
  }

  // Success state
  return (
    <div className="student-list">
      <div className="list-header">
        <h2>👥 Students</h2>
        <span className="count-badge">{students.length} students</span>
      </div>
      
      <p className="list-description">
        Click on a student to view their details. Data is fetched from{' '}
        <code>{API_ENDPOINTS.students}</code>
      </p>

      {/* Render list using .map() */}
      <div className="student-grid">
        {students.map((student) => (
          <StudentCard 
            key={student.id}
            student={student}
            onSelect={onStudentSelect}
          />
        ))}
      </div>
    </div>
  )
}

export default StudentList
