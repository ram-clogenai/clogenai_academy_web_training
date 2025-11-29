// AJAX feedback form - Progressive enhancement demo
document.addEventListener('DOMContentLoaded', function () {
  const form = document.getElementById('ajax-form');
  const submitBtn = document.getElementById('ajax-submit');
  const messagesDiv = document.getElementById('ajax-messages');
  const historyDiv = document.getElementById('submission-history');
  const historyList = document.getElementById('history-list');

  if (!form || !submitBtn) return;

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    
    // Clear previous errors
    document.querySelectorAll('.field-error').forEach(el => {
      el.textContent = '';
      el.classList.remove('show');
    });
    
    // Clear previous messages
    messagesDiv.innerHTML = '';
    
    // Show loading state
    submitBtn.disabled = true;
    submitBtn.querySelector('.btn-text').style.display = 'none';
    submitBtn.querySelector('.btn-spinner').style.display = 'inline';
    
    // Get form data
    const formData = new FormData(form);
    
    // Get CSRF token
    const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;
    
    // Submit via AJAX
    fetch(form.action || window.location.href, {
      method: 'POST',
      body: formData,
      headers: {
        'X-Requested-With': 'XMLHttpRequest',
        'X-CSRFToken': csrfToken
      }
    })
    .then(response => {
      if (!response.ok && response.status !== 400) {
        throw new Error('Network response was not ok');
      }
      return response.json();
    })
    .then(data => {
      // Hide loading state
      submitBtn.disabled = false;
      submitBtn.querySelector('.btn-text').style.display = 'inline';
      submitBtn.querySelector('.btn-spinner').style.display = 'none';
      
      if (data.success) {
        // Show success message
        showMessage(data.message, 'success');
        
        // Reset form
        form.reset();
        
        // Add to history
        addToHistory(data.rating, data.feedback_id);
        
        // Scroll to top
        window.scrollTo({ top: 0, behavior: 'smooth' });
      } else {
        // Show errors
        if (data.errors) {
          Object.keys(data.errors).forEach(fieldName => {
            const errorDiv = document.getElementById('error-' + fieldName);
            if (errorDiv) {
              errorDiv.textContent = data.errors[fieldName].join(', ');
              errorDiv.classList.add('show');
            }
          });
          showMessage('Please correct the errors and try again.', 'error');
        }
      }
    })
    .catch(error => {
      // Hide loading state
      submitBtn.disabled = false;
      submitBtn.querySelector('.btn-text').style.display = 'inline';
      submitBtn.querySelector('.btn-spinner').style.display = 'none';
      
      showMessage('An error occurred. Please try again.', 'error');
      console.error('Error:', error);
    });
  });

  function showMessage(text, type) {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'ajax-message ' + type;
    messageDiv.textContent = text;
    messagesDiv.appendChild(messageDiv);
    
    // Auto-fade after 5 seconds
    setTimeout(() => {
      messageDiv.style.transition = 'opacity 0.5s ease';
      messageDiv.style.opacity = '0';
      setTimeout(() => messageDiv.remove(), 500);
    }, 5000);
  }

  function addToHistory(rating, feedbackId) {
    // Show history div
    historyDiv.style.display = 'block';
    
    // Create list item
    const li = document.createElement('li');
    li.textContent = `Feedback #${feedbackId}: ${rating}/5 stars - ${new Date().toLocaleString()}`;
    
    // Add to beginning of list
    historyList.insertBefore(li, historyList.firstChild);
    
    // Keep only last 5 submissions
    while (historyList.children.length > 5) {
      historyList.removeChild(historyList.lastChild);
    }
  }

  // Reset button handler
  const resetBtn = form.querySelector('[type="reset"]');
  if (resetBtn) {
    resetBtn.addEventListener('click', function () {
      // Clear all error messages
      document.querySelectorAll('.field-error').forEach(el => {
        el.textContent = '';
        el.classList.remove('show');
      });
      messagesDiv.innerHTML = '';
    });
  }
});
