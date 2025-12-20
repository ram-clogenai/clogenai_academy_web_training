/**
 * Week 7: Header Component with React Router
 * 
 * A functional component that demonstrates:
 * - Using NavLink for navigation with active state
 * - React Router for URL-based navigation
 * - Automatic active class based on current route
 */

import { NavLink } from 'react-router-dom'
import './Header.css'

function Header() {
  // Navigation items configuration with routes
  const navItems = [
    { to: '/', label: '🏠 Home' },
    { to: '/courses', label: '📚 Courses' },
    { to: '/students', label: '👥 Students' },
  ]

  return (
    <header className="header">
      <div className="header-container">
        {/* Logo/Brand - links to home */}
        <NavLink to="/" className="logo">
          <span className="logo-icon">⚛️</span>
          <span className="logo-text">React + Django</span>
        </NavLink>

        {/* Navigation */}
        <nav className="nav">
          {/* Using NavLink for automatic active state */}
          {navItems.map((item) => (
            <NavLink
              key={item.to}
              to={item.to}
              className={({ isActive }) => 
                `nav-item ${isActive ? 'active' : ''}`
              }
              end={item.to === '/'}  // Exact match for home route
            >
              {item.label}
            </NavLink>
          ))}
        </nav>

        {/* Week Badge */}
        <div className="week-badge">
          Week 7 Demo
        </div>
      </div>
    </header>
  )
}

export default Header
