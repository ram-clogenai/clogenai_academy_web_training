/**
 * Week 7: React Entry Point
 * 
 * This is where React "mounts" to the DOM.
 * We import React, ReactDOM, and our main App component,
 * then render it inside the #root div in index.html.
 * 
 * Note: StrictMode is removed to prevent double API calls in development.
 * StrictMode intentionally double-invokes effects to help find bugs,
 * but this can be confusing when learning. You can re-enable it later.
 */

import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.jsx'

createRoot(document.getElementById('root')).render(<App />)
