/**
 * Week 7: API Configuration
 * 
 * Centralized configuration for API calls.
 * Using environment variables for the base URL makes it easy
 * to switch between development and production environments.
 */

// Get the API base URL from environment variables
// In Vite, environment variables are accessed via import.meta.env
// Variables must be prefixed with VITE_ to be exposed to the client
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'

// API endpoints
export const API_ENDPOINTS = {
  // Course endpoints
  courses: `${API_BASE_URL}/api/courses/`,
  courseDetail: (id) => `${API_BASE_URL}/api/courses/${id}/`,
  
  // Student endpoints  
  students: `${API_BASE_URL}/api/students/`,
  studentDetail: (id) => `${API_BASE_URL}/api/students/${id}/`,
  
  // Enrollment endpoints
  enrollments: `${API_BASE_URL}/api/enrollments/`,
  
  // Hello/Welcome endpoint
  hello: `${API_BASE_URL}/api/hello/`,
}

/**
 * Generic fetch wrapper with error handling
 * 
 * @param {string} url - The URL to fetch
 * @param {object} options - Fetch options (method, headers, body, etc.)
 * @returns {Promise<object>} - The parsed JSON response
 */
export async function fetchAPI(url, options = {}) {
  // Default headers
  const defaultHeaders = {
    'Content-Type': 'application/json',
    'Accept': 'application/json',
  }

  // Merge default options with provided options
  const config = {
    ...options,
    headers: {
      ...defaultHeaders,
      ...options.headers,
    },
  }

  try {
    const response = await fetch(url, config)
    
    // Check if the response is OK (status 200-299)
    if (!response.ok) {
      // Try to parse error message from response
      const errorData = await response.json().catch(() => ({}))
      throw new Error(
        errorData.detail || errorData.message || `HTTP error! Status: ${response.status}`
      )
    }
    
    // Handle 204 No Content responses
    if (response.status === 204) {
      return null
    }
    
    // Parse and return JSON response
    return await response.json()
  } catch (error) {
    // Re-throw with more context
    if (error.name === 'TypeError' && error.message === 'Failed to fetch') {
      throw new Error('Unable to connect to the server. Make sure Django is running on port 8000.')
    }
    throw error
  }
}

/**
 * GET request helper
 */
export const get = (url) => fetchAPI(url, { method: 'GET' })

/**
 * POST request helper
 */
export const post = (url, data) => fetchAPI(url, {
  method: 'POST',
  body: JSON.stringify(data),
})

/**
 * PUT request helper
 */
export const put = (url, data) => fetchAPI(url, {
  method: 'PUT',
  body: JSON.stringify(data),
})

/**
 * DELETE request helper
 */
export const del = (url) => fetchAPI(url, { method: 'DELETE' })

export default API_BASE_URL
