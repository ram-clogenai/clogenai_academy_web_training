/**
 * Week 7: WelcomeMessage Component
 * 
 * A welcoming component for the home page.
 * Demonstrates JSX basics and simple component structure.
 */

import './WelcomeMessage.css'

function WelcomeMessage() {
  return (
    <section className="welcome-message">
      <div className="welcome-content">
        <h1>🎉 Welcome to Week 7!</h1>
        <h2>React Basics & Django API Integration</h2>
        
        <p className="welcome-description">
          This React application demonstrates how to build a modern frontend 
          that communicates with your Django REST API.
        </p>

        <div className="features-grid">
          <div className="feature-card">
            <span className="feature-icon">⚛️</span>
            <h3>React 18</h3>
            <p>Modern React with hooks (useState, useEffect)</p>
          </div>

          <div className="feature-card">
            <span className="feature-icon">🚀</span>
            <h3>Vite</h3>
            <p>Lightning-fast development build tool</p>
          </div>

          <div className="feature-card">
            <span className="feature-icon">🔗</span>
            <h3>REST API</h3>
            <p>Fetch data from Django with fetch()</p>
          </div>

          <div className="feature-card">
            <span className="feature-icon">🛣️</span>
            <h3>React Router</h3>
            <p>Client-side routing with URL navigation</p>
          </div>
        </div>

        <div className="learning-topics">
          <h3>📚 What You'll Learn:</h3>
          <ul>
            <li>JSX syntax and component structure</li>
            <li>State management with <code>useState</code></li>
            <li>Side effects with <code>useEffect</code></li>
            <li>Fetching data from APIs</li>
            <li>Conditional rendering</li>
            <li>Rendering lists with <code>.map()</code></li>
            <li>Handling loading & error states</li>
            <li>React Router for navigation</li>
          </ul>
        </div>

        <div className="get-started">
          <p>👆 Use the navigation above to explore Courses and Students!</p>
        </div>
      </div>
    </section>
  )
}

export default WelcomeMessage
