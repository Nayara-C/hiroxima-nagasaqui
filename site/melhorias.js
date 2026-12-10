(function(){
  // Cronologia médica: botões para avançar e recuar.
  document.querySelectorAll('.med-timeline').forEach(function(box){
    var track = box.querySelector('.mt-track');
    function step(dir){
      var item = track.querySelector('.mt-item');
      var w = item ? item.getBoundingClientRect().width + 20 : 300;
      track.scrollBy({left: dir * w, behavior: 'smooth'});
    }
    var prev = box.querySelector('.mt-prev'), next = box.querySelector('.mt-next');
    if (prev) prev.addEventListener('click', function(){ step(-1); });
    if (next) next.addEventListener('click', function(){ step(1); });
    track.addEventListener('keydown', function(e){
      if (e.key === 'ArrowRight') { e.preventDefault(); step(1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); step(-1); }
    });
  });

  // Teste rápido.
  var quiz = document.querySelector('.quick-check');
  if (quiz) {
    var total = quiz.querySelectorAll('.quiz-q').length, answered = 0, right = 0;
    var score = quiz.querySelector('.quiz-score');
    quiz.querySelectorAll('.quiz-q').forEach(function(q){
      q.querySelectorAll('.quiz-opts button').forEach(function(b){
        b.addEventListener('click', function(){
          var ok = b.getAttribute('data-ok') === '1';
          q.querySelectorAll('.quiz-opts button').forEach(function(o){
            o.disabled = true;
            if (o.getAttribute('data-ok') === '1') o.classList.add('right');
          });
          if (!ok) b.classList.add('wrong');
          var why = q.querySelector('.quiz-why');
          if (why) { why.hidden = false; why.insertAdjacentText('afterbegin', ok ? 'Certo. ' : 'Não exatamente. '); }
          answered++; if (ok) right++;
          if (answered === total && score) {
            score.textContent = right + ' de ' + total + ' certas. ' + (right === total ? 'Estás pronto para os estudos dos sobreviventes.' : 'Podes voltar atrás e rever — ou seguir em frente.');
          }
        });
      });
    });
  }

  // Gráfico dose‑resposta: as barras crescem quando aparecem.
  var charts = document.querySelectorAll('.dose-response');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function(entries){
      entries.forEach(function(e){ if (e.isIntersecting) { e.target.classList.add('shown'); io.unobserve(e.target); } });
    }, {threshold: 0.3});
    charts.forEach(function(c){ io.observe(c); });
  } else {
    charts.forEach(function(c){ c.classList.add('shown'); });
  }
})();

// Hiroxima, quilómetro a quilómetro: a fase muda com a leitura.
(function(){
  var sec = document.querySelector('.km-scrolly');
  if (!sec) return;
  sec.classList.add('js-km');
  var steps = [].slice.call(sec.querySelectorAll('.km-step'));
  var clock = sec.querySelector('.km-time');
  var times = ['8h15 · 0 s', '+ 0,3 s', '+ 2 s · 1 km', 'Hipocentro', '1 km', '2 km', '3 km'];
  var current = -1;
  function set(n){
    if (n === current) return;
    current = n;
    sec.setAttribute('data-stage', String(n));
    steps.forEach(function(s, i){ s.classList.toggle('on', i === n); });
    if (clock) clock.textContent = times[n] || '';
  }
  function update(){
    var mid = innerHeight * (innerWidth <= 860 ? 0.85 : 0.55), n = 0;
    steps.forEach(function(s, i){ if (s.getBoundingClientRect().top < mid) n = i; });
    set(n);
  }
  addEventListener('scroll', function(){ requestAnimationFrame(update); }, {passive: true});
  addEventListener('resize', update);
  update();
})();

// Animação do bombardeamento: reproduz com som ao clicar.
(function(){
  var sec = document.querySelector('.bomb-film'); if (!sec) return;
  var v = sec.querySelector('video'), b = sec.querySelector('.bomb-film-play');
  function show(){ sec.classList.toggle('playing', !v.paused && !v.ended); }
  if (b) b.addEventListener('click', function(){ v.muted = false; v.currentTime = v.ended ? 0 : v.currentTime; var p = v.play(); if (p && p.catch) p.catch(function(){}); });
  ['play','pause','ended'].forEach(function(e){ v.addEventListener(e, show); });
  v.addEventListener('click', function(){ if (v.paused) { v.muted = false; v.play(); } else v.pause(); });
})();

// Curva da melhoria enganadora: desenha-se quando aparece.
(function(){
  var f = document.querySelector('.curve-fig'); if (!f) return;
  f.classList.add('js-curve');
  if (!('IntersectionObserver' in window)) { f.classList.add('shown'); return; }
  var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting) { f.classList.add('shown'); io.disconnect(); } }); }, {threshold: 0.4});
  io.observe(f);
})();

// Fábrica do sangue: o que se esgota primeiro quando a medula para.
(function(){
  var box = document.querySelector('.blood-factory'); if (!box) return;
  var range = box.querySelector('#bf-range'), out = box.querySelector('#bf-day'), msg = box.querySelector('.bf-msg'), btn = box.querySelector('.bf-play');
  var rows = [].slice.call(box.querySelectorAll('.bf-row')), timer = null;
  function level(life, d){ return life >= 100 ? Math.max(0, 1 - d / life) : Math.exp(-d / life); }
  function update(){
    var d = +range.value; out.textContent = d;
    var low = [];
    rows.forEach(function(r){
      var v = level(+r.dataset.life, d), p = Math.round(v * 100);
      r.querySelector('i').style.width = p + '%'; r.querySelector('.bf-pct').textContent = p + '%';
      var isLow = v < 0.25; r.classList.toggle('low', isLow); if (isLow) low.push(r.dataset.kind);
    });
    var t;
    if (d === 0) t = 'Dia ' + d + ': tudo parece normal.';
    else if (!low.length) t = 'Dia ' + d + ': o sangue ainda tem reservas. A pessoa pode sentir-se melhor — mas nada está a ser reposto.';
    else if (low.indexOf('vermelhos') < 0) t = 'Dia ' + d + ': faltam ' + (low.indexOf('plaquetas') > -1 ? 'defesas e plaquetas' : 'defesas') + '. Uma infeção ou uma hemorragia pode tornar-se fatal — mesmo depois de a pessoa ter parecido melhorar.';
    else t = 'Dia ' + d + ': também os glóbulos vermelhos já se esgotaram — mas isto só aconteceria muito depois.';
    msg.textContent = t;
  }
  range.addEventListener('input', update);
  btn.addEventListener('click', function(){
    if (timer) { clearInterval(timer); timer = null; btn.textContent = '▶ Avançar o tempo'; return; }
    if (+range.value >= 60) range.value = 0;
    btn.textContent = '❚❚ Pausa';
    timer = setInterval(function(){ range.value = +range.value + 1; update(); if (+range.value >= 60) { clearInterval(timer); timer = null; btn.textContent = '▶ Recomeçar'; } }, 140);
  });
  update();
})();
