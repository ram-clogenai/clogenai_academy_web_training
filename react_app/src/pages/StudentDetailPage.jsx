/**
 * Week 7: Student Detail Page
 * 
 * This page displays details for a single student.
 * Uses useParams hook to get the student ID from the URL.
 * Uses useNavigate hook to go back to the students list.
 */

import { useParams, useNavigate } from 'react-router-dom'
import { StudentDetail } from '../components'

function StudentDetailPage() {
  // Get the 'id' parameter from the URL (e.g., /students/1 → id = "1")
  const { id } = useParams()
  const navigate = useNavigate()

  // Navigate back to students list
  const handleBack = () => {
    navigate('/students')
  }

  return <StudentDetail studentId={id} onBack={handleBack} />
}

export default StudentDetailPage
