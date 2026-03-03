// ===== INTERSECTION OBSERVER — scroll animations =====
const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        observer.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.1, rootMargin: '0px 0px -40px 0px' }
);

document.querySelectorAll('.fade-in-up').forEach((el) => observer.observe(el));

// ===== STICKY HEADER =====
const header = document.getElementById('header');
window.addEventListener('scroll', () => {
  header.classList.toggle('scrolled', window.scrollY > 50);
});

// ===== SMOOTH SCROLL (anchor links) =====
document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
  anchor.addEventListener('click', function (e) {
    const href = this.getAttribute('href');
    if (href === '#') return;
    const target = document.querySelector(href);
    if (!target) return;
    e.preventDefault();
    const offset = header.offsetHeight + 8;
    const top = target.getBoundingClientRect().top + window.pageYOffset - offset;
    window.scrollTo({ top, behavior: 'smooth' });
    closeMobileMenu();
  });
});

// ===== MOBILE MENU =====
const mobileMenu   = document.getElementById('mobile-menu');
const burgerBtn    = document.getElementById('burger-btn');
const closeMenuBtn = document.getElementById('close-menu-btn');

function openMobileMenu() {
  mobileMenu.classList.add('open');
  document.body.style.overflow = 'hidden';
}
function closeMobileMenu() {
  mobileMenu.classList.remove('open');
  document.body.style.overflow = '';
}

burgerBtn.addEventListener('click', openMobileMenu);
closeMenuBtn.addEventListener('click', closeMobileMenu);

// Close on Escape
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') closeMobileMenu();
});

// ===== FAQ ACCORDION =====
document.querySelectorAll('.faq-button').forEach((button) => {
  button.addEventListener('click', function () {
    const item    = this.closest('.faq-item');
    const content = item.querySelector('.faq-content');
    const isOpen  = item.classList.contains('open');

    // Close all open items
    document.querySelectorAll('.faq-item.open').forEach((openItem) => {
      openItem.classList.remove('open');
      openItem.querySelector('.faq-content').classList.remove('open');
    });

    // Open clicked item if it was closed
    if (!isOpen) {
      item.classList.add('open');
      content.classList.add('open');
    }
  });
});

// ===== FORM — disable submit until all required fields filled =====
const nameInput    = document.getElementById('name-input');
const contactInput = document.getElementById('contact-input');
const agreeCheck   = document.getElementById('agree-checkbox');
const submitBtn    = document.getElementById('submit-btn');

if (nameInput && contactInput && agreeCheck && submitBtn) {
  function updateSubmit() {
    const ok =
      nameInput.value.trim().length > 0 &&
      contactInput.value.trim().length > 0 &&
      agreeCheck.checked;
    submitBtn.disabled = !ok;
  }

  [nameInput, contactInput, agreeCheck].forEach((el) => {
    el.addEventListener('input',  updateSubmit);
    el.addEventListener('change', updateSubmit);
  });

  updateSubmit(); // initial state
}

// ===== INIT LUCIDE ICONS =====
lucide.createIcons();
