/* Progressive enhancement only: every essential link and translation is static HTML. */
'use strict';
(() => {
  const menu = document.querySelector('.menu-toggle');
  const nav = document.querySelector('#mobile-nav');
  function closeMenu() {
    if (!menu || !nav) return;
    menu.setAttribute('aria-expanded', 'false');
    nav.classList.remove('open');
  }
  if (menu && nav) {
    menu.addEventListener('click', () => {
      const open = menu.getAttribute('aria-expanded') !== 'true';
      menu.setAttribute('aria-expanded', String(open));
      nav.classList.toggle('open', open);
    });
    nav.querySelectorAll('a').forEach(link => link.addEventListener('click', closeMenu));
    document.documentElement.classList.add('enhanced');
    document.addEventListener('keydown', event => {
      if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
        closeMenu();
        menu.focus();
      }
    });
  }
  // Keep the current section when changing languages; no browser storage is needed.
  document.querySelectorAll('[data-language]').forEach(link => {
    link.addEventListener('click', () => {
      const hash = window.location.hash;
      link.hash = /^#[a-z-]+$/.test(hash) ? hash : '';
    });
  });
  const filters = document.querySelector('.filters');
  const cards = Array.from(document.querySelectorAll('.project'));
  const status = document.querySelector('#filter-status');
  if (filters && cards.length) {
    filters.hidden = false;
    filters.querySelectorAll('button').forEach(button => {
      button.addEventListener('click', () => {
        const value = button.dataset.filter;
        let count = 0;
        cards.forEach(card => {
          card.hidden = value !== 'all' && card.dataset.category !== value;
          if (!card.hidden) count++;
        });
        filters.querySelectorAll('button').forEach(item => item.setAttribute('aria-pressed', String(item === button)));
        if (status) status.textContent = `${count} ${status.dataset.suffix}`;
      });
    });
  }
})();
