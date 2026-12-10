// Versão reorganizada — botão de som da animação de abertura.
// A animação começa sozinha sem som (os navegadores não permitem som automático).
(() => {
  const v = document.querySelector('#opening-film');
  const b = document.querySelector('.opening-sound');
  if (!v || !b) return;
  const sync = () => {
    b.setAttribute('aria-pressed', String(!v.muted));
    b.querySelector('b').textContent = v.muted ? 'Ligar som' : 'Som ligado';
  };
  b.addEventListener('click', () => {
    v.muted = !v.muted;
    if (!v.muted && v.paused) { if (v.ended) v.currentTime = 0; v.play().catch(() => {}); }
    sync();
  });
  v.addEventListener('volumechange', sync);
  sync();
})();
