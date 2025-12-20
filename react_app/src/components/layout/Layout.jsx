/**
 * Week 7: Layout Component
 * 
 * This component serves as the wrapper for all pages.
 * It renders:
 * - Header (stays constant across all routes)
 * - Main content area with <Outlet /> (renders child routes)
 * - Footer (stays constant across all routes)
 * 
 * The <Outlet /> component is a placeholder where child routes render.
 */

import { Outlet } from 'react-router-dom'
import Header from './Header'
import Footer from './Footer'

function Layout() {
  return (
    <div className="app">
      {/* Header stays constant - no re-render on navigation */}
      <Header />
      
      {/* Main content area - Outlet renders the matched child route */}
      <main className="main-content">
        <div className="container">
          <Outlet />
        </div>
      </main>
      
      {/* Footer stays constant - no re-render on navigation */}
      <Footer />
    </div>
  )
}

export default Layout
