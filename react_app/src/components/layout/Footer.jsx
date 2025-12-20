/**
 * Week 7: Footer Component
 * 
 * A simple functional component with no props or state.
 * Demonstrates basic JSX structure.
 */

import './Footer.css'

function Footer() {
  // Get current year dynamically
  const currentYear = new Date().getFullYear()

  return (
    <footer className="footer">
      <div className="footer-container">
        <p className="footer-text">
          Django Training Academy &copy; {currentYear}
        </p>
        <p className="footer-subtitle">
          Week 7: React Basics & API Integration
        </p>
      </div>
    </footer>
  )
}

export default Footer
