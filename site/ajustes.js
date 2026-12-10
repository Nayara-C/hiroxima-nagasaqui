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
