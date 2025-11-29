// Styled contact form JavaScript - Frontend basics demo
document.addEventListener('DOMContentLoaded', function () {
  const form = document.getElementById('styled-form');
  const submitBtn = document.getElementById('submit-button');
  const messageTextarea = document.querySelector('[name="message"]');
  const charCountSpan = document.getElementById('char-count');

  // Character counter for message field
  if (messageTextarea && charCountSpan) {
    messageTextarea.addEventListener('input', function () {
      const count = this.value.length;
      charCountSpan.textContent = count;
      
      // Change color when approaching limit
      if (count > 450) {
        charCountSpan.style.color = '#dc3545';
      } else if (count > 400) {
        charCountSpan.style.color = '#ffc107';
      } else {
        charCountSpan.style.color = '#666';
      }
    });
    
    // Trigger on page load if there's existing content
    messageTextarea.dispatchEvent(new Event('input'));
  }

  // Form submission handler
  if (form && submitBtn) {
    form.addEventListener('submit', function (e) {
      // Show loading state
      submitBtn.disabled = true;
      submitBtn.querySelector('.btn-text').style.display = 'none';
      submitBtn.querySelector('.btn-loader').style.display = 'inline';
      
      // Note: Form will submit normally, this just provides visual feedback
    });
  }

  // Auto-fade alerts after 4 seconds
  setTimeout(function () {
    const alerts = document.querySelectorAll('.styled-alert');
    alerts.forEach(function (alert) {
      alert.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
      alert.style.opacity = '0';
      alert.style.transform = 'translateY(-20px)';
      setTimeout(function () {
        alert.remove();
      }, 700);
    });
  }, 4000);

  // Add focus/blur effects for better UX
  const inputs = document.querySelectorAll('.styled-input, .styled-textarea');
  inputs.forEach(function (input) {
    input.addEventListener('focus', function () {
      this.parentElement.classList.add('focused');
    });
    
    input.addEventListener('blur', function () {
      this.parentElement.classList.remove('focused');
    });
  });

  // Phone number formatting (simple example)
  const phoneInput = document.querySelector('[name="phone"]');
  if (phoneInput) {
    phoneInput.addEventListener('input', function (e) {
      // Remove non-numeric characters except spaces, parentheses, hyphens, and plus
      let value = e.target.value.replace(/[^\d\s\(\)\-\+]/g, '');
      e.target.value = value;
    });
  }

  // Smooth scroll to first error if validation fails
  window.addEventListener('load', function () {
    const firstError = document.querySelector('.has-error');
    if (firstError) {
      firstError.scrollIntoView({ behavior: 'smooth', block: 'center' });
    }
  });
});
