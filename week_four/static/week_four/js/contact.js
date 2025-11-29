document.addEventListener('DOMContentLoaded', function () {
  const form = document.getElementById('contact-form');
  const submitBtn = document.getElementById('submit-btn');

  if (form && submitBtn) {
    form.addEventListener('submit', function () {
      submitBtn.disabled = true;
      submitBtn.textContent = 'Submitting...';
    });
  }

  // Auto-fade alerts
  setTimeout(function () {
    const alerts = document.querySelectorAll('.messages .alert');
    alerts.forEach(function (el) {
      el.style.transition = 'opacity 0.6s ease';
      el.style.opacity = 0;
      setTimeout(function () { el.remove(); }, 700);
    });
  }, 4000);
});
