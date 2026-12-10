// Versão redesenhada — movimento com propósito.
// 1. Títulos de capítulo entram uma vez (máscara que sobe).
// 2. Fotografias de arquivo «revelam-se» uma vez ao chegarem ao ecrã.
// Com o botão «Movimento» desligado ou prefers-reduced-motion, o CSS mostra tudo no estado final.
(() => {
  const skipTitle = '.chapter-transition, .rewind, .film-opening, .opening-question, .radiation-entry, .km-scrolly, .reveal, .sr-only';
  const titles = [...document.querySelectorAll('main h2')]
    .filter(h => !h.closest(skipTitle) && !h.classList.contains('sr-only'));

  const skipPhoto = '.sensitive-photo, .photo-reveal, .film-opening, .bomb-film, .chapter-transition, .rewind';
  const photos = [...document.querySelectorAll('main figure img')]
    .filter(img => !img.closest(skipPhoto));

  titles.forEach(h => h.classList.add('rd-title'));
  photos.forEach(img => img.classList.add('rd-photo'));

  if (!('IntersectionObserver' in window)) {
    [...titles, ...photos].forEach(el => el.classList.add('rd-in'));
    return;
  }

  const io = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (!e.isIntersecting) return;
      e.target.classList.add('rd-in');
      io.unobserve(e.target);
    });
  }, { threshold: 0.18, rootMargin: '0px 0px -6% 0px' });

  // Um título com máscara tem altura visível zero: observa-se o elemento que o contém.
  const proxy = new Map();
  titles.forEach(h => { const box = h.parentElement || h; proxy.set(box, [...(proxy.get(box) || []), h]); });
  const io2 = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (!e.isIntersecting) return;
      proxy.get(e.target).forEach(h => h.classList.add('rd-in'));
      io2.unobserve(e.target);
    });
  }, { threshold: 0, rootMargin: '0px 0px -12% 0px' });
  proxy.forEach((_, box) => io2.observe(box));
  photos.forEach(el => io.observe(el));

  // Ao imprimir ou ao saltar por ligação, nada deve ficar por revelar.
  addEventListener('beforeprint', () => [...titles, ...photos].forEach(el => el.classList.add('rd-in')));
})();
