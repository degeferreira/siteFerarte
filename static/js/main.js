const themeButton = document.querySelector('.theme-toggle');
const systemTheme = window.matchMedia('(prefers-color-scheme: dark)');
let explicitTheme;
try { explicitTheme = localStorage.getItem('ferarte-theme'); } catch {}
function setTheme(dark) {
  document.documentElement.dataset.theme = dark ? 'dark' : 'light';
  themeButton.setAttribute('aria-pressed', String(dark));
}
setTheme(document.documentElement.dataset.theme === 'dark');
themeButton.addEventListener('click', () => {
  const dark = document.documentElement.dataset.theme !== 'dark';
  explicitTheme = dark ? 'dark' : 'light';
  setTheme(dark);
  try { localStorage.setItem('ferarte-theme', explicitTheme); } catch {}
});
systemTheme.addEventListener('change', event => {
  if (explicitTheme !== 'dark' && explicitTheme !== 'light') setTheme(event.matches);
});
const toggle = document.querySelector('.menu-toggle');
const nav = document.querySelector('#navigation');
const closeMenu = () => { toggle.setAttribute('aria-expanded', 'false'); nav.classList.remove('open'); };
toggle.addEventListener('click', () => { const open = toggle.getAttribute('aria-expanded') !== 'true'; toggle.setAttribute('aria-expanded', String(open)); nav.classList.toggle('open', open); });
nav.addEventListener('click', e => { if (e.target.closest('a')) closeMenu(); });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') { closeMenu(); toggle.focus(); } });
const links = [...document.querySelectorAll('.gallery-item')];
const dialog = document.querySelector('.lightbox');
let current = 0;
function showImage(index) { current = (index + links.length) % links.length; const link = links[current]; const img = dialog.querySelector('img'); img.src = link.href; img.alt = link.querySelector('img').alt; dialog.querySelector('.lightbox-caption').textContent = link.closest('figure').querySelector('figcaption').innerText; }
links.forEach((link, index) => link.addEventListener('click', e => { e.preventDefault(); showImage(index); dialog.showModal(); }));
dialog.querySelector('.lightbox-close').addEventListener('click', () => dialog.close());
dialog.querySelector('.lightbox-prev').addEventListener('click', () => showImage(current - 1));
dialog.querySelector('.lightbox-next').addEventListener('click', () => showImage(current + 1));
dialog.addEventListener('keydown', e => { if (!links.length) return; if (e.key === 'ArrowLeft') { e.preventDefault(); showImage(current - 1); } if (e.key === 'ArrowRight') { e.preventDefault(); showImage(current + 1); } });
dialog.addEventListener('click', e => { if (e.target === dialog) { const r = dialog.getBoundingClientRect(); if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) dialog.close(); } });
dialog.addEventListener('close', () => links[current]?.focus());
