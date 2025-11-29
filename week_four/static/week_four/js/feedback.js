// Feedback form JavaScript enhancements
document.addEventListener('DOMContentLoaded', function () {
  const form = document.getElementById('feedback-form');
  const submitBtn = document.getElementById('submit-btn');

  if (form && submitBtn) {
    // Disable submit button on form submission
    form.addEventListener('submit', function () {
      submitBtn.disabled = true;
      submitBtn.textContent = 'Submitting...';
    });
  }

  // Auto-fade alerts after 5 seconds
  setTimeout(function () {
    const alerts = document.querySelectorAll('.messages .alert');
    alerts.forEach(function (el) {
      el.style.transition = 'opacity 0.6s ease';
      el.style.opacity = 0;
      setTimeout(function () {
        el.remove();
      }, 700);
    });
  }, 5000);

  // Add visual feedback for rating selection
  const ratingOptions = document.querySelectorAll('.rating-option');
  ratingOptions.forEach(function (option) {
    option.addEventListener('click', function () {
      // Remove selected class from all options
      ratingOptions.forEach(opt => opt.classList.remove('selected'));
      // Add selected class to clicked option
      this.classList.add('selected');
    });
  });
});
