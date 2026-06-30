// Mobile nav toggle
document.addEventListener('DOMContentLoaded', () => {
  const toggle = document.querySelector('.mobile-toggle');
  const nav = document.querySelector('.main-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', () => nav.classList.toggle('open'));
  }

  // Newsletter (visual only)
  const form = document.querySelector('.editorial-banner-form');
  if (form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const input = form.querySelector('input');
      const btn = form.querySelector('button');
      if (input && input.value && input.value.includes('@')) {
        btn.textContent = 'Subscribed!';
        btn.style.background = '#10B981';
        btn.style.color = '#fff';
        input.value = '';
        setTimeout(() => { btn.textContent = 'Subscribe'; btn.style.background = ''; btn.style.color = ''; }, 2500);
      } else if (input) {
        input.style.borderColor = '#F43F5E';
        setTimeout(() => { input.style.borderColor = ''; }, 1500);
      }
    });
  }

  // Year stamp
  document.querySelectorAll('[data-year]').forEach(el => el.textContent = new Date().getFullYear());

  // Coupon copy-to-clipboard
  document.querySelectorAll('.coupon-code').forEach(box => {
    box.addEventListener('click', () => {
      const code = box.getAttribute('data-code');
      if (!code) return;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(code).catch(() => {});
      } else {
        const ta = document.createElement('textarea');
        ta.value = code; document.body.appendChild(ta);
        ta.select(); try { document.execCommand('copy'); } catch (e) {}
        document.body.removeChild(ta);
      }
      const label = box.querySelector('.coupon-code-copy');
      const orig = label ? label.textContent : '';
      box.classList.add('copied');
      if (label) label.textContent = 'Copied!';
      setTimeout(() => {
        box.classList.remove('copied');
        if (label) label.textContent = orig;
      }, 1800);
    });
  });
});
