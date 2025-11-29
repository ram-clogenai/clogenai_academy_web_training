// Messages demo JavaScript - Auto-fade and interactions
document.addEventListener('DOMContentLoaded', function () {
  // Auto-fade messages after 6 seconds
  setTimeout(function () {
    const messages = document.querySelectorAll('.message');
    messages.forEach(function (message) {
      message.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
      message.style.opacity = '0';
      message.style.transform = 'translateX(50px)';
      setTimeout(function () {
        message.remove();
      }, 500);
    });
  }, 6000);

  // Manual close button functionality
  const closeButtons = document.querySelectorAll('.message-close');
  closeButtons.forEach(function (btn) {
    btn.addEventListener('click', function () {
      const message = this.parentElement;
      message.style.transition = 'opacity 0.3s ease, transform 0.3s ease';
      message.style.opacity = '0';
      message.style.transform = 'scale(0.8)';
      setTimeout(function () {
        message.remove();
      }, 300);
    });
  });

  // Add hover effects to message buttons
  const messageButtons = document.querySelectorAll('.message-btn');
  messageButtons.forEach(function (btn) {
    btn.addEventListener('mouseenter', function () {
      this.querySelector('.btn-icon').style.transform = 'scale(1.2)';
      this.querySelector('.btn-icon').style.transition = 'transform 0.2s ease';
    });
    
    btn.addEventListener('mouseleave', function () {
      this.querySelector('.btn-icon').style.transform = 'scale(1)';
    });
  });

  // Syntax highlighting for code blocks (basic)
  const codeBlocks = document.querySelectorAll('pre code');
  codeBlocks.forEach(function (block) {
    // Add copy button to code blocks
    const copyBtn = document.createElement('button');
    copyBtn.textContent = 'Copy';
    copyBtn.className = 'copy-code-btn';
    copyBtn.style.cssText = 'position:absolute;top:10px;right:10px;background:#667eea;color:white;border:none;padding:5px 12px;border-radius:4px;cursor:pointer;font-size:0.8rem';
    
    const pre = block.parentElement;
    pre.style.position = 'relative';
    pre.appendChild(copyBtn);
    
    copyBtn.addEventListener('click', function () {
      const text = block.textContent;
      navigator.clipboard.writeText(text).then(function () {
        copyBtn.textContent = 'Copied!';
        setTimeout(function () {
          copyBtn.textContent = 'Copy';
        }, 2000);
      });
    });
  });
});
