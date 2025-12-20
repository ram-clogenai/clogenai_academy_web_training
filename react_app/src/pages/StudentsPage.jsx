/**
 * Week 7: Students Page
 * 
 * This page displays the list of students.
 * Uses useNavigate hook for programmatic navigation to detail pages.
 */

import { useNavigate } from 'react-router-dom'
import { StudentList } from '../components'

function StudentsPage() {
  const navigate = useNavigate()

  // Navigate to student detail page when a student is selected
  const handleStudentSelect = (studentId) => {
    navigate(`/students/${studentId}`)
  }

  return <StudentList onStudentSelect={handleStudentSelect} />
}

export default StudentsPage
