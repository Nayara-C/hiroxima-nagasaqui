// Animações ao lado do texto: tocam quando entram no ecrã.
// «anim-once» toca uma vez (há um botão para repetir); «anim-loop» repete enquanto está visível.
// Com o botão «Movimento» desligado ou «reduzir movimento» no sistema, o CSS mostra logo o estado final.
(() => {
  const figs = document.querySelectorAll('.anim-fig');
  if (!figs.length) return;
  const play = f => { f.classList.remove('is-playing'); void f.offsetWidth; f.classList.add('is-playing'); };
  figs.forEach(f => f.classList.add('anim-ready'));
  const io = new IntersectionObserver(entries => entries.forEach(e => {
    const f = e.target;
    if (f.classList.contains('anim-loop')) { f.classList.toggle('in-view', e.isIntersecting); return; }
    if (e.isIntersecting && !f.dataset.played) { f.dataset.played = '1'; play(f); }
  }), { threshold: 0.35 });
  figs.forEach(f => io.observe(f));
  document.querySelectorAll('.anim-replay').forEach(b => b.addEventListener('click', () => play(b.closest('.anim-fig'))));
})();

// Abertura: quando a animação acaba, a página desce sozinha — «Como chegámos aqui?»,
// os anos a recuar de 1945 a 1931 — até «Antes de agosto, 1931».
// Pára logo que o leitor mexe na página (roda, toque, teclado ou clique).
(() => {
  const film = document.querySelector('#opening-film');
  const opening = document.querySelector('.film-opening');
  const question = document.querySelector('#pergunta');
  const target = document.querySelector('#contexto');
  if (!film || !opening || !question || !target) return;
  const reduced = () => document.documentElement.classList.contains('reduce-motion') ||
    matchMedia('(prefers-reduced-motion: reduce)').matches;
  let running = false, cancelled = false;
  const stop = () => { cancelled = true; running = false; };
  ['wheel', 'touchstart', 'keydown', 'mousedown'].forEach(ev =>
    addEventListener(ev, () => { if (running) stop(); }, { passive: true }));
  const top = el => el.getBoundingClientRect().top + scrollY;
  const ease = t => t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;

  function glide(from, to, ms, done) {
    const t0 = performance.now();
    running = true;
    (function step(now) {
      if (cancelled) return;
      const t = Math.min(1, (now - t0) / ms);
      scrollTo({ top: from + (to - from) * ease(t), behavior: 'instant' });
      if (t < 1) requestAnimationFrame(step); else { running = false; done && done(); }
    })(t0);
  }

  film.addEventListener('ended', () => {
    const b = opening.getBoundingClientRect();
    // Só se o leitor ainda estiver a ver a abertura (a mesma regra que já leva a «Como chegámos aqui?»).
    if (!(b.top <= 0 && b.bottom > Math.min(innerHeight, b.height) * .55)) return;
    cancelled = false;
    const end = top(target);
    if (reduced()) { setTimeout(() => { if (!cancelled) scrollTo({ top: end, behavior: 'instant' }); }, 1500); return; }
    // 1) até à pergunta; 2) pausa para a ler; 3) desce pelos anos até 1931.
    setTimeout(() => {
      if (cancelled) return;
      glide(scrollY, top(question), 1200, () => setTimeout(() => {
        if (cancelled) return;
        const from = scrollY, dist = top(target) - from;
        glide(from, top(target), Math.min(14000, Math.max(5000, dist * 2.2)));
      }, 1800));
    }, 700);
  });
})();

// A animação de abertura começa sozinha (sem som) quando chega ao ecrã, uma vez.
(() => {
  const film = document.querySelector('#opening-film');
  if (!film) return;
  const reduced = () => document.documentElement.classList.contains('reduce-motion') ||
    matchMedia('(prefers-reduced-motion: reduce)').matches;
  let started = false;
  new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting && !started && !reduced()) { started = true; film.play().catch(() => {}); }
  }), { threshold: 0.6 }).observe(film);
  // Ao carregar o vídeo de introdução, a animação de abertura pára.
  const intro = document.querySelector('#introducao video');
  if (intro) intro.addEventListener('play', () => film.pause());
})();
