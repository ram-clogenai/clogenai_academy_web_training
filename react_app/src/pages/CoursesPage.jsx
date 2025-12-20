/**
 * Week 7: Courses Page
 * 
 * This page displays the list of courses.
 * Uses useNavigate hook for programmatic navigation to detail pages.
 */

import { useNavigate } from 'react-router-dom'
import { CourseList } from '../components'

function CoursesPage() {
  const navigate = useNavigate()

  // Navigate to course detail page when a course is selected
  const handleCourseSelect = (courseId) => {
    navigate(`/courses/${courseId}`)
  }

  return <CourseList onCourseSelect={handleCourseSelect} />
}

export default CoursesPage
