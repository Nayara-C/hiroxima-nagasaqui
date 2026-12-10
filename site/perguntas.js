// Perguntas para o leitor: «Testa-te» e «Qual escolherias?».
(() => {
  // «Testa-te»: cada resposta mostra logo a explicação. Pode tentar-se de novo.
  document.querySelectorAll('.quiz-q').forEach(q => {
    const right = q.dataset.answer;
    const feedback = q.querySelector('.quiz-feedback');
    const buttons = q.querySelectorAll('[data-option]');
    buttons.forEach(b => b.addEventListener('click', () => {
      const ok = b.dataset.option === right;
      buttons.forEach(x => x.setAttribute('aria-pressed', String(x === b)));
      b.classList.add(ok ? 'is-right' : 'is-wrong');
      if (ok) buttons.forEach(x => { x.disabled = x !== b; });
      q.classList.toggle('answered', ok);
      feedback.textContent = b.dataset.why;
      feedback.className = 'quiz-feedback ' + (ok ? 'ok' : 'not-yet');
    }));
  });

  // «Qual escolherias?»: as dúvidas de cada opção só aparecem depois de escolher.
  const box = document.querySelector('.decision-options');
  const grid = box && box.querySelector('.option-grid');
  if (!grid) return;
  const cards = [...grid.querySelectorAll('.option-card')];
  const prompt = document.createElement('p');
  prompt.className = 'option-prompt';
  prompt.textContent = 'Antes de leres as dúvidas: se estivesses no lugar de quem decidia, qual destas opções escolherias?';
  grid.before(prompt);
  const result = document.createElement('p');
  result.className = 'option-result';
  result.setAttribute('aria-live', 'polite');
  grid.after(result);
  grid.classList.add('is-choosing');
  // O texto que conta a decisão de Truman só aparece depois de o leitor escolher.
  const title = document.querySelector('.decision-title');
  const lead = title && title.nextElementSibling && title.nextElementSibling.matches('p.lead') ? title.nextElementSibling : null;
  if (lead) lead.hidden = true;
  cards.forEach(card => {
    const name = card.querySelector('h3').textContent;
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'option-pick';
    b.textContent = 'Escolher esta';
    b.setAttribute('aria-label', 'Escolher: ' + name);
    card.append(b);
    b.addEventListener('click', () => {
      grid.classList.remove('is-choosing');
      cards.forEach(c => c.classList.toggle('picked', c === card));
      grid.querySelectorAll('.option-pick').forEach(x => x.remove());
      const truman = card.classList.contains('chosen');
      result.textContent = (truman
        ? 'Escolheste o mesmo que o Governo de Truman. '
        : `Escolheste «${name}». O Governo de Truman escolheu a opção 5. `)
        + 'Lê agora a dúvida de cada opção: nenhuma era simples, e os historiadores ainda discutem se a bomba era necessária.';
      if (lead) { result.after(lead); lead.hidden = false; lead.classList.add('decision-reveal'); }
    });
  });
})();
