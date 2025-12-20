/**
 * Week 7: Course Detail Page
 * 
 * This page displays details for a single course.
 * Uses useParams hook to get the course ID from the URL.
 * Uses useNavigate hook to go back to the courses list.
 */

import { useParams, useNavigate } from 'react-router-dom'
import { CourseDetail } from '../components'

function CourseDetailPage() {
  // Get the 'id' parameter from the URL (e.g., /courses/1 → id = "1")
  const { id } = useParams()
  const navigate = useNavigate()

  // Navigate back to courses list
  const handleBack = () => {
    navigate('/courses')
  }

  return <CourseDetail courseId={id} onBack={handleBack} />
}

export default CourseDetailPage
