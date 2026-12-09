// Apply the saved or system theme before the first paint.
(() => {
  let saved;
  try { saved = localStorage.getItem('ferarte-theme'); } catch {}
  const dark = saved === 'dark' || (saved !== 'light' && window.matchMedia('(prefers-color-scheme: dark)').matches);
  document.documentElement.dataset.theme = dark ? 'dark' : 'light';
})();
