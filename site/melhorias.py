# -*- coding: utf-8 -*-
"""Versão melhorada: seleção, ritmo, evidência e bibliografia.

Corre depois de reading_revision e antes/depois de organize_sources:
  page = apply_before_sources(page)
  page = organize_sources(page)
  page = apply_after_sources(page)
O original (pasta acima) não é alterado.
"""
import re
from html import escape, unescape
from hashlib import sha1
from editorial import block

SECTION_OF_URL = {}
PHOTO_SOURCES = set()  # fichas das fotografias de sobreviventes (preenchido pela versão reorganizada)


def rep(page, old, new, count=1):
    n = page.count(old)
    if n != count:
        raise ValueError(f'Âncora encontrada {n} vezes (esperado {count}): {old[:100]}')
    return page.replace(old, new)


def cite(url, label):
    return f'<a data-cite="true" href="{escape(url, quote=True)}">{label}</a>'


def badge(kind):
    labels = {
        'obs': 'Observado nos sobreviventes',
        'mec': 'Mecanismo biológico',
        'ger': 'Descrição clínica geral',
        'nao': 'Não demonstrado nos estudos',
    }
    return f'<span class="ev ev-{kind}">{labels[kind]}</span>'


# ---------------------------------------------------------------------------
# 1. Abertura: identificar o vídeo e anunciar o centro do trabalho
# ---------------------------------------------------------------------------
def opening(page):
    page = rep(page, 'O navegador não suporta vídeo. Continua para o contexto histórico.</video>',
        'O navegador não suporta vídeo. Continua para o contexto histórico.</video>'
        '<p class="film-caption"><span>Imagens ilustrativas</span>Teste nuclear Grable, Nevada, 25 de maio de 1953. '
        'Não são imagens de Hiroxima nem de Nagasáqui.</p>')
    old = block(page, page.index('<nav class="chapter-guide"'), 'nav')
    route = '''<section class="work-map" aria-labelledby="work-map-title"><div class="work-map-inner">
<p class="eyebrow">O QUE VAIS ENCONTRAR</p>
<h2 id="work-map-title">O que fizeram as bombas atómicas<br><em>ao corpo humano?</em></h2>
<p class="work-map-lead">Esta é a pergunta central do trabalho. Para lhe responder, o percurso tem três partes: primeiro, como se chegou a agosto de 1945; depois, o que a explosão e a radiação fizeram aos corpos — e como os cientistas o sabem; por fim, as vidas de quem sobreviveu.</p>
<ol class="work-map-parts">
<li><a href="#contexto"><span class="wm-n">01</span><strong>História</strong><span>Porque foram lançadas as bombas?</span><small>Contexto · decisão · Projeto Manhattan</small></a></li>
<li><a href="#efeitos"><span class="wm-n">02</span><strong>Corpo</strong><span>O que acontece a quem é atingido — hoje, em semanas, em décadas?</span><small>Queimaduras · SAR · ADN · cancro · estudos</small></a></li>
<li><a href="#hiroko-nagaki"><span class="wm-n">03</span><strong>Vidas</strong><span>Como se vive depois?</span><small>Testemunhos · hibakusha · memória</small></a></li>
</ol>
<a class="work-map-skip" href="#efeitos">Ir diretamente para os efeitos no corpo ↓</a>
</div></section>'''
    return page.replace(old, route, 1)


# ---------------------------------------------------------------------------
# 4. A decisão americana: as opções em discussão
# ---------------------------------------------------------------------------
def decision(page):
    options = [
        ('Invasão terrestre', 'Desembarcar nas ilhas principais do Japão.', 'Okinawa fez temer um número muito elevado de baixas dos dois lados.'),
        ('Bloqueio e bombardeamentos', 'Continuar a cercar o Japão e a bombardear cidades com bombas convencionais.', 'Ninguém sabia quanto tempo levaria até à rendição.'),
        ('Uma demonstração', 'Mostrar a bomba num local desabitado antes de a usar.', 'Havia receio de que falhasse ou de que não convencesse os dirigentes japoneses.'),
        ('Via diplomática', 'Negociar — por exemplo, clarificando o futuro do imperador.', 'A liderança japonesa estava dividida quanto às condições.'),
        ('Usar a bomba contra cidades', 'A opção escolhida pelo Governo de Truman.', 'Os historiadores continuam a discutir se era necessária e qual foi o seu peso na rendição.'),
    ]
    cards = ''.join(
        f'<article class="option-card{" chosen" if i == 4 else ""}"><span class="option-n">{i+1:02d}</span><h3>{t}</h3><p>{d}</p><p class="option-doubt"><b>{"O debate" if i == 4 else "A dúvida"}</b> {q}</p></article>'
        for i, (t, d, q) in enumerate(options))
    block_html = ('<div class="decision-options"><p class="eyebrow">VERÃO DE 1945 · AS OPÇÕES EM DISCUSSÃO</p>'
                  f'<div class="option-grid">{cards}</div>'
                  '<p class="decision-question">Pergunta para debate: <em>a decisão era inevitável, ou houve uma escolha entre caminhos possíveis?</em></p></div>')
    return rep(page, 'arma contra cidades.</p>', 'arma contra cidades.</p>' + block_html)


# ---------------------------------------------------------------------------
# 5. Números das vítimas: mesmo período, mesmas ressalvas, lado a lado
# ---------------------------------------------------------------------------
def victims(page):
    page = rep(page,
        'tenham morrido até ao final de 1945, com uma margem de incerteza de cerca de 10 mil.</p>',
        'tenham morrido até ao final de 1945, com uma margem de incerteza de cerca de 10 mil. É uma estimativa de mortes por <strong>todas as causas</strong> da explosão — não apenas por radiação.</p>')
    old = re.search(r'<p class="mortality-note">.*?</p>', page, re.S).group(0)
    compare = '''<figure class="toll-compare" aria-labelledby="toll-title"><figcaption><p class="eyebrow">DUAS CIDADES, O MESMO PERÍODO</p><h3 id="toll-title">Mortes estimadas até ao final de 1945</h3></figcaption>
<div class="toll-row"><span class="toll-city">Hiroxima</span><div class="toll-bar"><i style="--w:100%"></i><i class="toll-range" style="--l:93%;--w:7%"></i></div><strong>≈ 140 mil <small>(± 10 mil)</small></strong></div>
<div class="toll-row"><span class="toll-city">Nagasáqui</span><div class="toll-bar"><i style="--w:52.8%"></i></div><strong>≈ 74 mil <small>(73 884 no relatório de 1950)</small></strong></div>
<ul class="toll-notes"><li><b>Mesmo intervalo:</b> as duas estimativas referem-se a mortes até ao fim de dezembro de 1945.</li><li><b>Todas as causas:</b> calor, onda de choque, radiação, incêndios e complicações. Não são contagens de mortes exclusivamente por radiação.</li><li><b>Não incluem</b> as mortes das décadas seguintes, estudadas mais à frente.</li></ul></figure>'''
    return page.replace(old, compare, 1)


# ---------------------------------------------------------------------------
# 8. Cronologia médica precisa (e 10: tipo de evidência em cada etapa)
# ---------------------------------------------------------------------------
TIMELINE = [
    ('0 s', 'O instante', 'Clarão, calor e onda de choque', 'A luz e o calor chegam primeiro: queimaduras na pele exposta e incêndios. Segundos depois, a onda de choque derruba edifícios e projeta vidros. A radiação inicial atravessa o corpo sem se ver nem sentir.', 'obs',
     'https://www.rerf.or.jp/uploads/2017/09/briefdescript_e.pdf', 'RERF — calor, onda de choque e radiação inicial'),
    ('Horas', 'Primeiras horas', 'Náuseas e vómitos', 'Depois de doses elevadas, surgem náuseas, vómitos e falta de apetite. Em geral, quanto mais cedo aparecem, maior terá sido a dose.', 'ger',
     'https://www.cdc.gov/radiation-emergencies/hcp/clinical-guidance/ars.html', 'CDC — síndrome aguda da radiação'),
    ('1–3 sem.', 'Semanas 1 a 3', 'Queda de cabelo e hemorragias', 'Em Nagasáqui, alguns sobreviventes perderam cabelo logo na primeira semana, mas a maioria na terceira, muitas vezes com hemorragias sob a pele. Eram mais frequentes perto do hipocentro. Na maioria, o cabelo voltou a crescer 12 a 14 semanas depois.', 'obs',
     'https://www.genken.nagasaki-u.ac.jp/abomb/epilation_e.html', 'Universidade de Nagasáqui — queda de cabelo'),
    ('≈ 1 mês', 'Cerca de 4 semanas', 'O pico das mortes tardias', 'A medula óssea deixa de repor glóbulos brancos e plaquetas: chegam as infeções e as hemorragias. As mortes por radiação da fase aguda concentraram-se nos dois primeiros meses, com um pico cerca de um mês após a exposição. Quem recuperava a medula a tempo podia sobreviver.', 'obs',
     'https://www.rerf.or.jp/en/programs/roadmap_e/health_effects-en/early-en/death_en/', 'RERF — mortes agudas por radiação'),
    ('4–14 meses', '1945–1946', 'Queloides', 'Sobre as queimaduras já fechadas formaram-se cicatrizes elevadas e espessas, cerca de quatro meses depois. Foram mais marcadas entre os 6 e os 14 meses e, na maioria, diminuíram ao fim de cerca de dois anos. Eram frequentes em pessoas a cerca de 2 km do hipocentro.', 'obs',
     'https://www.genken.nagasaki-u.ac.jp/abomb/keloid_e.html', 'Universidade de Nagasáqui — queloides'),
    ('1–2 anos', 'A partir de 1946–1947', 'Cataratas', 'Após doses elevadas, a lente do olho pode perder transparência um ou dois anos depois; após doses menores, só muitos anos mais tarde.', 'obs',
     'https://www.rerf.or.jp/en/programs/roadmap_e/health_effects-en/early-en/cataract_en/', 'RERF — cataratas'),
    ('≈ 2 anos', '1947 → 1951–1953', 'Leucemia', 'O excesso de leucemia começou a aparecer cerca de dois anos depois e atingiu um máximo seis a oito anos após a exposição.', 'obs',
     'https://www.rerf.or.jp/en/programs/roadmap_e/health_effects-en/late-en/leukemia/', 'RERF — leucemia'),
    ('Décadas', 'Até hoje', 'Outros cancros', 'O excesso de tumores sólidos (estômago, pulmão, mama, tiroide…) tornou-se aparente mais tarde do que a leucemia e manteve-se ao longo da vida dos sobreviventes.', 'obs',
     'https://www.rerf.or.jp/en/programs/roadmap_e/health_effects-en/late-en/cancrisk/', 'RERF — tumores sólidos'),
]


def effects_timeline(page):
    start = page.index('<div class="effects-clock clinical-clock">')
    clock = block(page, start, 'div')
    items = ''.join(
        f'<li class="mt-item"><span class="mt-time">{t}</span><span class="mt-when">{w}</span><h3>{h}</h3><p>{d}</p>{badge(k)}{cite(u, l)}</li>'
        for t, w, h, d, k, u, l in TIMELINE)
    legend = ('<div class="ev-legend"><p>Ao longo desta parte, cada afirmação médica indica o tipo de evidência:</p>'
              + badge('obs') + '<span>registado em Hiroxima e Nagasáqui</span>'
              + badge('mec') + '<span>explica como pode acontecer; não diz quantas vítimas</span>'
              + badge('ger') + '<span>descrição médica atual, não específica de 1945</span>'
              + badge('nao') + '<span>procurado nos estudos, mas não encontrado</span></div>')
    new = (legend + '<div class="med-timeline"><p class="mt-hint">Desliza para a direita para avançar no tempo →</p>'
           f'<ol class="mt-track" tabindex="0" aria-label="Cronologia médica, do instante da explosão às décadas seguintes">{items}</ol>'
           '<div class="mt-controls"><button type="button" class="mt-prev" aria-label="Recuar">←</button><button type="button" class="mt-next" aria-label="Avançar">→</button></div></div>')
    page = page.replace(clock, new, 1)
    page = rep(page, '<p class="rad-note">Os dois primeiros intervalos descrevem a evolução possível das lesões. Os seguintes descrevem tendências observadas em grupos: não são um calendário de doença para cada sobrevivente.</p>',
        '<p class="rad-note">As datas observadas descrevem tendências em grupos de sobreviventes: não são um calendário de doença para cada pessoa.</p>')
    # As fontes passam a estar em cada etapa da cronologia.
    notes = re.search(r'<div class="chapter-source-notes"><a data-cite="true" href="https://www.cdc.gov/radiation-emergencies/hcp/clinical-guidance/ars.html">.*?</div>', page, re.S).group(0)
    return page.replace(notes, '', 1)


def evidence_badges(page):
    page = rep(page, '<h3>Síndrome aguda<br>da radiação — SAR</h3><div>', '<h3>Síndrome aguda<br>da radiação — SAR</h3><div>' + badge('obs'))
    page = rep(page, '<h4>Medula óssea</h4>', badge('obs') + '<h4>Medula óssea</h4>')
    page = rep(page, '<h4>Intestino</h4>', badge('mec') + '<h4>Intestino</h4>')
    page = rep(page, '<h4>Pele e cabelo</h4>', badge('obs') + '<h4>Pele e cabelo</h4>')
    page = rep(page, '<h4>O limite extremo da exposição</h4>', badge('ger') + '<h4>O limite extremo da exposição</h4>')
    page = rep(page, '<h3>Nos homens</h3>', '<h3>Nos homens</h3>' + badge('mec'))
    page = rep(page, '<h3>Nas mulheres</h3>', '<h3>Nas mulheres</h3>' + badge('mec'))
    page = rep(page, '<h3>Os danos passam para os filhos?</h3>', '<h3>Os danos passam para os filhos?</h3>' + badge('nao'))
    page = rep(page, '<h3>E se a exposição acontecer<br>durante a gravidez?</h3>', '<h3>E se a exposição acontecer<br>durante a gravidez?</h3>' + badge('ger'))
    page = rep(page, '<h4>O que foi observado em Hiroxima e Nagasáqui?</h4>', badge('obs') + '<h4>O que foi observado em Hiroxima e Nagasáqui?</h4>')
    page = rep(page, '<h4>Leucemia e outros cancros</h4>', badge('obs') + '<h4>Leucemia e outros cancros</h4>')
    page = rep(page, '<h4>Cataratas e lesões persistentes</h4>', badge('obs') + '<h4>Cataratas e lesões persistentes</h4>')
    # Fertilidade: dizer com clareza o que não se sabe.
    i = page.index('<h3>Nas mulheres</h3>')
    end = page.index('</article>', i) + len('</article>')
    end = page.index('</div>', end) + len('</div>')
    gap = ('<aside class="unknown-note"><p class="eyebrow">O QUE ESTE TRABALHO NÃO CONSEGUE AFIRMAR</p>'
           '<p>As fontes consultadas explicam <strong>como</strong> a radiação pode afetar a fertilidade, mas nenhuma indica <strong>quantos</strong> sobreviventes de Hiroxima e Nagasáqui ficaram inférteis, nem durante quanto tempo. Por isso, estes dois quadros descrevem um mecanismo — não um resultado medido nas vítimas de 1945.</p></aside>')
    return page[:end] + gap + page[end:]


# ---------------------------------------------------------------------------
# 9. Como se sabe: dose reconstruída e relação dose‑resposta
# ---------------------------------------------------------------------------
LEUK = [('0,005–0,1', 30387, 69, 4, 6), ('0,1–0,2', 5841, 14, 5, 36), ('0,2–0,5', 6304, 27, 10, 37),
        ('0,5–1', 3963, 30, 19, 63), ('1–2', 1972, 39, 28, 72), ('> 2', 737, 25, 28, 100)]


def research_method(page):
    dose = '''<section class="dose-detective" aria-labelledby="dose-detective-title"><p class="rad-kicker">COMO SE MEDE UMA DOSE, ANOS DEPOIS?</p><h3 id="dose-detective-title">Ninguém usava um dosímetro.<br>Foi preciso reconstruir cada exposição.</h3>
<ol class="detective-steps">
<li><span>1</span><h4>Onde estava?</h4><p>No fim dos anos 1950 e início dos anos 1960, sobreviventes que estavam a menos de cerca de 2 km foram entrevistados em detalhe sobre a sua posição e o que os protegia. Os restantes responderam a questionários mais simples.</p></li>
<li><span>2</span><h4>O que o protegia?</h4><p>Paredes, telhados e o próprio corpo reduziam a radiação. O sistema de cálculo estima a dose em 15 órgãos diferentes, tendo em conta a posição e a orientação da pessoa.</p></li>
<li><span>3</span><h4>Confirmar com materiais</h4><p>O modelo físico atual, o DS02, foi comparado com medições em tijolos e telhas expostos às explosões.</p></li>
<li><span>4</span><h4>O corpo como testemunha</h4><p>Alterações nos cromossomas das células do sangue e sinais registados no <strong>esmalte dos dentes</strong> permitem verificar, de forma independente, algumas estimativas.</p></li>
</ol>
<p class="evidence-context"><strong>Mesmo assim, há incerteza.</strong> A RERF estima que os erros aleatórios típicos das doses individuais possam rondar ±35%. Por isso, os resultados descrevem grupos, não destinos individuais.</p>''' + cite('https://www.rerf.or.jp/en/programs/general_research_e/raditiondose_e/', 'RERF — estimativa das doses: entrevistas, DS02 e dosimetria biológica') + '</section>'
    page = rep(page, '<figure class="evidence-count">', dose + '<figure class="evidence-count">')

    rows = ''.join(
        f'<div class="dr-row" style="--p:{p}%"><span class="dr-dose">{d} Gy</span><div class="dr-bar"><i></i></div><span class="dr-val"><b>{p}%</b><small>{x} de {m} mortes · {s:,} pessoas</small></span></div>'.replace(f'{s:,}', f'{s:,}'.replace(',', '\u202f'))
        for d, s, m, x, p in LEUK)
    leuk = f'''<figure class="dose-response" aria-labelledby="dr-title"><figcaption><span class="rad-kicker">O SINAL MAIS FORTE · LEUCEMIA, 1950–2000</span><h3 id="dr-title">Quanto maior a dose,<br>maior a parte explicada pela radiação.</h3><p>Percentagem das mortes por leucemia que os investigadores estimam como excesso causado pela radiação, por grupo de dose na medula óssea.</p></figcaption>
<div class="dr-chart">{rows}</div>
<div class="dr-summary"><p><strong>46%</strong><span>das 204 mortes por leucemia entre 49 204 sobreviventes com dose acima de 0,005 Gy</span></p><p><strong>11%</strong><span>dos casos de tumores sólidos, no exemplo acima</span></p></div>
<p>É este padrão — mais dose, mais excesso — que permite atribuir um aumento do risco à radiação, e não a outra causa. Também mostra porque é que a leucemia foi o primeiro sinal claro: nas doses mais altas, quase todos os casos estimados se devem à radiação.</p>
<p class="rad-note">No grupo acima de 2 Gy, o excesso estimado (28) ultrapassa ligeiramente as mortes observadas (25): é uma estimativa estatística com incerteza, apresentada pela RERF como 100%. Na dose mais baixa, apenas cerca de 6% das mortes por leucemia são atribuídas à radiação.</p>''' + cite('https://www.rerf.or.jp/en/programs/roadmap_e/health_effects-en/late-en/leukemia/', 'RERF — mortes por leucemia por grupo de dose, 1950–2000') + '</figure>'
    i = page.index('<figure class="evidence-count">')
    fig = block(page, i, 'figure')
    return page.replace(fig, fig + leuk, 1)


# ---------------------------------------------------------------------------
# 6. Ciência mais cativante: perguntas‑gancho, ligação às vítimas, teste rápido
# ---------------------------------------------------------------------------
def hook(q, link):
    return (f'<div class="hook-card"><p class="hook-q"><span>A pergunta</span>{q}</p>'
            f'<p class="hook-link"><span>Porque importa para as vítimas</span>{link}</p></div>')


def science(page):
    page = rep(page, '<h2>Quatro letras.<br>Como ajudam a manter-nos vivos?</h2>',
        '<h2>Quatro letras.<br>Como ajudam a manter-nos vivos?</h2>' + hook(
            'Porque é que a medula óssea, o intestino e a pele estiveram entre os primeiros tecidos a falhar?',
            'São tecidos que fabricam células novas sem parar — e, para isso, precisam de ler e copiar ADN. Perceber o ADN é perceber porque eram tão vulneráveis.'))
    page = rep(page, 'Já conhecemos as instruções; agora vemos como podem ser danificadas e reparadas.</p></header>',
        'Já conhecemos as instruções; agora vemos como podem ser danificadas e reparadas.</p>' + hook(
            'Como pode uma radiação que não se vê nem se sente partir uma molécula?',
            'Muitas quebras na medula → menos glóbulos brancos e plaquetas → as infeções e hemorragias que matavam semanas depois.') + '</header>')
    page = rep(page, '<h2>Como é que a radiação<br>danifica o ADN?</h2>', '<h2>Dois caminhos<br>até ao ADN.</h2>' + hook(
        'Porque é que algumas lesões matam a célula e outras a deixam viver… alterada?',
        'Células que morrem ajudam a explicar os efeitos das primeiras semanas. Células que sobrevivem com erros ajudam a explicar os cancros dos anos seguintes.'))
    page = rep(page, '<h2 id="cancer-story-title">Como pode<br>surgir cancro?</h2>', '<h2 id="cancer-story-title">Como pode<br>surgir cancro?</h2>' + hook(
        'Porque é que a leucemia surgiu cerca de dois anos depois e outros cancros só décadas mais tarde?',
        'Um cancro costuma exigir várias alterações acumuladas e tempo para as células se multiplicarem. Esse tempo varia com o tipo de célula.'))

    quiz = [
        ('Uma pessoa irradiada em 1945 tornava-se radioativa e podia contaminar a família?',
         ['Sim, a radiação ficava no corpo', 'Não: recebia energia, mas não ficava radioativa', 'Só se tivesse queimaduras'], 1,
         'Irradiação não é contaminação. Esta ideia errada alimentou a discriminação contra os hibakusha.'),
        ('Porque morriam pessoas semanas depois, quando pareciam estar a melhorar?',
         ['A medula deixava de produzir glóbulos brancos e plaquetas', 'O calor continuava a atuar no corpo', 'A radiação aumentava com o tempo'], 0,
         'Sem novas células do sangue, surgiam infeções e hemorragias — o pico destas mortes foi cerca de um mês depois.'),
        ('Uma mutação no ADN significa que a pessoa vai ter cancro?',
         ['Sim, sempre', 'Não: muitas não têm efeito e o cancro exige várias alterações', 'Só se acontecer na pele'], 1,
         'A maioria das mutações não causa cancro. O risco aumenta quando se acumulam alterações nos controlos da divisão.'),
        ('Como souberam os investigadores que a radiação aumentou a leucemia?',
         ['Perguntaram a cada doente', 'Compararam grupos com doses diferentes ao longo de décadas', 'Mediram a radiação dos tumores'], 1,
         'Com mais dose, aumentava a parte das mortes por leucemia atribuída à radiação: de cerca de 6% a quase 100%.'),
    ]
    qs = ''
    for n, (q, opts, ok, why) in enumerate(quiz):
        b = ''.join(f'<button type="button" data-ok="{1 if i == ok else 0}">{o}</button>' for i, o in enumerate(opts))
        qs += f'<div class="quiz-q"><p><span>{n+1}/{len(quiz)}</span>{q}</p><div class="quiz-opts">{b}</div><p class="quiz-why" hidden>{why}</p></div>'
    quiz_html = ('<section class="rad-wrap quick-check" id="teste-rapido" aria-labelledby="quick-check-title"><p class="rad-kicker">PAUSA · ANTES DOS ESTUDOS</p>'
                 '<h2 id="quick-check-title">Quatro perguntas<br>para confirmar o percurso.</h2>'
                 f'<p class="rad-intro">Escolhe uma resposta. A explicação aparece logo a seguir.</p>{qs}'
                 '<p class="quiz-score" aria-live="polite"></p></section>')
    return rep(page, '<section class="rad-wrap rad-block late-chapter" id="efeitos-tardios">',
               quiz_html + '<section class="rad-wrap rad-block late-chapter" id="efeitos-tardios">')


# ---------------------------------------------------------------------------
# 7. Repetições
# ---------------------------------------------------------------------------
def repetitions(page):
    # Vídeo da síntese proteica: depois da animação, como revisão opcional.
    i = page.index('<article class="science-video">')
    video = block(page, i, 'article')
    page = page.replace(video, '', 1)
    video = video.replace('Complemento opcional: depois de acompanhares os passos abaixo, podes rever o processo na animação da yourgenome.',
                          'Já acompanhaste os passos. Se quiseres rever tudo de seguida, a animação da yourgenome mostra o processo em três dimensões.')
    video = video.replace('<p class="rad-kicker">VÊ TAMBÉM EM VÍDEO</p>', '<p class="rad-kicker">REVER · OPCIONAL</p>')
    j = page.index('<section class="synthesis-extra rad-detail">')
    extra = block(page, j, 'section')
    page = page.replace(extra, extra + video, 1)

    page = rep(page, '<p>Agora que sabemos como o ADN transmite informação, vamos perceber como a radiação o pode prejudicar. A radiação ionizante tem energia suficiente para retirar eletrões dos átomos das moléculas da célula. Essa interação pode alterar as moléculas e iniciar reações que causam danos.</p>',
        '<p>Ao atravessar a célula, a radiação ionizante arranca eletrões às moléculas. Basta isso para alterar moléculas e desencadear reações que causam danos.</p>')
    page = rep(page, '<p>Na comparação do ADN com uma escada de corda, as duas cordas laterais são as cadeias de açúcar e fosfato, e os degraus são os pares de bases. Para copiar o ADN, a célula separa os pares de bases, como se abrisse um fecho éclair, mantendo as laterais inteiras.</p><p>Aqui acontece algo diferente: é como cortar as duas cordas laterais em pontos próximos.',
        '<p>Recordas a escada? Ler o ADN é abrir os degraus, como um fecho éclair. Uma quebra dupla é outra coisa: é como cortar as duas cordas laterais em pontos próximos.')
    page = rep(page, '<p>Com as duas laterais da escada cortadas, o ADN fica interrompido. A célula tem de restabelecer a ligação entre as partes do ADN. Proteínas reconhecem a lesão',
        '<p>Proteínas reconhecem a lesão')
    page = rep(page, '<h3 id="damage-title">Imagina uma escada de corda.</h3>', '<h3 id="damage-title">De volta à escada de corda.</h3>')
    page = rep(page, ' A célula separa normalmente as cadeias para ler ou copiar o ADN: essa abertura, por si só, não é uma quebra das cadeias nem uma lesão.</p>', '</p>')
    page = rep(page, ' Se a célula sobreviver e essa alteração ficar na sequência do ADN, passa a ter uma mutação. Isso, por si só, não significa que tenha surgido cancro.</p>',
        ' Se a célula sobreviver e essa alteração ficar na sequência do ADN, passa a ter uma mutação — o primeiro passo, não o último.</p>')
    page = rep(page, '<p class="rad-note">Os tecidos que precisam de substituir muitas células são especialmente vulneráveis. A SAR pode evoluir para recuperação ou morte; não aparece em qualquer exposição.</p>',
        '<p class="rad-note">Os tecidos que precisam de substituir muitas células são especialmente vulneráveis.</p>')
    page = rep(page, ' As cicatrizes das queimaduras pelo calor também podem dificultar movimentos quando limitam articulações.</p>', '</p>')
    page = rep(page, '<p class="life-closing">Uma ferida pode deixar de ser visível e o sofrimento continuar.</p>', '')
    page = rep(page, 'a cerca de quatro quilómetros do hipocentro — o ponto no solo diretamente abaixo da explosão.</p>', 'a cerca de quatro quilómetros do hipocentro.</p>')
    page = rep(page, '<p>No seu testemunho, recorda o clarão, a nuvem que viu ao sair do escritório e o percurso entre incêndios à procura de refúgio. Ao ouvir, acompanha três momentos:',
        '<p>Ao ouvir, acompanha três momentos:')
    return page


# ---------------------------------------------------------------------------
# 11. Testemunho analisado como fonte
# ---------------------------------------------------------------------------
def witness(page):
    page = rep(page, '<p class="witness-summary"><strong>Se não conseguires ouvir o vídeo:</strong> na síntese publicada pelo museu, Hiroko recorda o clarão quando estava no escritório, a nuvem que viu ao sair e a procura de refúgio por uma cidade em chamas. Esta é uma paráfrase da ficha do museu, não uma transcrição nem uma tradução das legendas automáticas.</p>',
        '<p class="witness-summary"><strong>O que conta, segundo a ficha do museu:</strong> estava sentada à secretária quando surgiu um clarão tão intenso que pensou que o sol tinha explodido. Saiu e viu a nuvem em forma de cogumelo. Dirigiu-se depois para Midorii, onde havia um abrigo, passando por incêndios e por pessoas em grande sofrimento — uma cena que descreve como um inferno. <small>Paráfrase em português da síntese inglesa do museu; não é uma transcrição do vídeo.</small></p>')
    table = '''<div class="source-reading"><h5>Ler o relato com o que aprendemos.</h5><div class="sr-table" role="table" aria-label="Relação entre o testemunho, a ciência do trabalho e os limites da fonte">
<div class="sr-row sr-head" role="row"><span role="columnheader">O que Hiroko descreve</span><span role="columnheader">O que o trabalho explica</span><span role="columnheader">O que não podemos concluir</span></div>
<div class="sr-row" role="row"><span role="cell"><b>Um clarão</b> «como se o sol tivesse explodido»</span><span role="cell">A luz e o calor chegam antes da onda de choque. <a href="#explorador-perigos">Calor e distância ↑</a></span><span role="cell">O clarão não mede a dose de radiação que recebeu.</span></div>
<div class="sr-row" role="row"><span role="cell"><b>A nuvem</b> vista ao sair do escritório</span><span role="cell">A energia libertada pela fissão em cadeia. <a href="#fissao">A fissão ↑</a></span><span role="cell">Ver a nuvem não indica o que aconteceu ao seu corpo.</span></div>
<div class="sr-row" role="row"><span role="cell"><b>O caminho entre incêndios</b> até Midorii</span><span role="cell">Sobreviver ao primeiro impacto não acabava com o perigo: fogo, fumo, feridos sem socorro. <a href="#celula">O fumo e as vias respiratórias ↑</a></span><span role="cell">A ficha não diz se Hiroko ficou ferida nem se esteve exposta a radiação residual nesse percurso.</span></div>
<div class="sr-row" role="row"><span role="cell"><b>A cerca de 4 km</b> do hipocentro</span><span role="cell">Para quem estava entre 2,5 e 10 km em Hiroxima, a RERF estima uma dose de radiação inicial inferior a 0,005 Gy — muito abaixo das doses de alguns gray associadas às mortes por SAR.</span><span role="cell">Uma estimativa por distância não substitui a história individual de exposição.</span></div>
</div>''' + cite('https://www.rerf.or.jp/en/glossary/distal-en/', 'RERF — «Distally exposed»: 2,5 a 10 km, dose inferior a 0,005 Gy') + '</div>'
    i = page.index('<div class="witness-observations">')
    obs = block(page, i, 'div')
    page = page.replace(obs, obs + table, 1)
    return page


# ---------------------------------------------------------------------------
# Mapa url -> partes do trabalho (para a bibliografia)
# ---------------------------------------------------------------------------
PARTS = [('inicio', 'Abertura'), ('contexto', 'Contexto histórico'), ('manhattan', 'Projeto Manhattan'), ('hiroxima', 'Hiroxima'),
         ('nagasaki', 'Nagasáqui'), ('end-title', 'Fim da guerra'), ('efeitos', 'Da explosão ao corpo'), ('quilometros', 'A distância ao hipocentro'), ('tempo', 'Cronologia dos efeitos'),
         ('celula', 'Da ferida à célula'), ('adn', 'ADN e proteínas'), ('viagem-radiacao', 'Danos no ADN'), ('danos', 'Danos e reparação'),
         ('cancro', 'Cancro'), ('teste-rapido', 'Cancro'), ('efeitos-tardios', 'Estudos dos sobreviventes'), ('fertilidade-familia', 'Fertilidade e gravidez'),
         ('consequencias-psicologicas', 'Consequências psicológicas'), ('hiroko-nagaki', 'Hiroko Nagaki'), ('memoria', 'Sobreviventes e memória'),
         ('conclusao', 'Conclusão')]


def map_sources(page):
    body = page.split('<footer id="fontes"', 1)[0]
    marks = sorted((m.start(), label) for pid, label in PARTS for m in re.finditer(f'id="{pid}"', body))
    for m in re.finditer(r'<a\b[^>]*?href="(https?://[^"]+)"', body):
        url = unescape(m.group(1))
        where = [lbl for pos, lbl in marks if pos < m.start()]
        part = where[-1] if where else 'Abertura'
        SECTION_OF_URL.setdefault(url, [])
        if part not in SECTION_OF_URL[url]:
            SECTION_OF_URL[url].append(part)


def apply_before_sources(page):
    for f in (opening, decision, victims, effects_timeline, evidence_badges, research_method, science, repetitions, witness, round2, fission_steps, round4, round5):
        page = f(page)
    page = page.replace('</head>', '<link rel="stylesheet" href="site/melhorias.css?v=7"><link rel="stylesheet" href="site/hierarquia.css?v=1"><script src="site/melhorias.js?v=7" defer></script></head>', 1)
    map_sources(page)
    return page


# ---------------------------------------------------------------------------
# 14. Bibliografia uniforme, numerada e ligada às partes do trabalho
# ---------------------------------------------------------------------------
# url: (autor/instituição, título em português, título original ou None, data, língua)
REFS = {
 'https://www.nps.gov/articles/trumanatomicbomb.htm': ('National Park Service', 'A decisão de Truman de usar a bomba atómica', None, 's.d.', 'inglês'),
 'https://www.osti.gov/opennet/manhattan-project-history/Events/1945/debate.htm': ('U.S. Department of Energy', 'O debate sobre o uso da bomba (História do Projeto Manhattan)', None, 's.d.', 'inglês'),
 'https://www.nps.gov/mapr/learn/manhattan-project.htm': ('National Park Service', 'O Projeto Manhattan', None, 's.d.', 'inglês'),
 'https://www.nps.gov/mapr/learn/historyculture/timeline.htm/index.htm': ('National Park Service', 'Cronologia do Projeto Manhattan, incluindo o teste Trinity', None, 's.d.', 'inglês'),
 'https://www.city.hiroshima.lg.jp/faq/hibakushaengo/1001593/1002276.html': ('Cidade de Hiroxima', 'Número de mortos causados pela bomba atómica (perguntas frequentes)', None, 's.d.', 'japonês'),
 'https://www.atomicarchive.com/resources/documents/med/med_chp16.html': ('Manhattan Engineer District', 'Os bombardeamentos atómicos de Hiroxima e Nagasáqui — efeitos do relevo em Nagasáqui', None, '1946; reprodução em Atomic Archive', 'inglês'),
 'https://www.city.nagasaki.lg.jp/page/2257.html': ('Cidade de Nagasáqui', 'Cronologia histórica de Nagasáqui — período Shōwa', None, 'atualizado em 11 nov. 2024', 'japonês'),
 'https://home.nps.gov/mapr/learn/historyculture/atomic-bomb-survivors.htm': ('National Park Service', 'Os sobreviventes das bombas atómicas (hibakusha)', None, 's.d.', 'inglês'),
 'https://www.pcf.city.hiroshima.jp/virtual/map-e/irei/tour_26_e.html': ('Hiroshima Peace Culture Foundation', 'Parque Memorial da Paz de Hiroxima', None, 's.d.', 'inglês'),
 'https://www.osti.gov/opennet/manhattan-project-history/Events/1945/retrospect.htm': ('U.S. Department of Energy', 'A decisão de usar a bomba: uma retrospetiva (História do Projeto Manhattan)', None, 's.d.', 'inglês'),
 'https://history.state.gov/milestones/1937-1945/pearl-harbor': ('U.S. Department of State, Office of the Historian', 'Japão, China, Estados Unidos e o caminho para Pearl Harbor, 1937–41', None, 's.d.', 'inglês'),
 'https://docsteach.org/document/proclamation-us-uk-china-for-japan-surrender/': ('U.S. National Archives (DocsTeach)', 'Declaração de Potsdam: proclamação dos EUA, Reino Unido e China exigindo a rendição do Japão', None, '26 jul. 1945', 'inglês'),
 'https://www.cdc.gov/radiation-emergencies/faq/index.html': ('Centers for Disease Control and Prevention (CDC)', 'Emergências radiológicas: perguntas frequentes — exposição e contaminação', None, 's.d.', 'inglês'),
 'https://www.rerf.or.jp/uploads/2017/09/residualrad_ps_e.pdf': ('Radiation Effects Research Foundation (RERF)', 'Radiação residual e chuva negra', None, 's.d.', 'inglês'),
 'https://www.rerf.or.jp/uploads/2017/09/briefdescript_e.pdf': ('Radiation Effects Research Foundation (RERF)', 'Descrição breve: calor, onda de choque e radiação inicial', None, 's.d.', 'inglês'),
 'https://www.rerf.or.jp/en/programs/general_research_e/raditiondose_e/': ('Radiation Effects Research Foundation (RERF)', 'Estimativa das doses de radiação', 'Estimate of Radiation Exposure Dose', 's.d.', 'inglês'),
 'https://remm.hhs.gov/nuclearexplosion.htm': ('U.S. Department of Health and Human Services (REMM)', 'Lesões causadas por uma detonação nuclear', None, 's.d.', 'inglês'),
 'https://www.cdc.gov/radiation-emergencies/hcp/clinical-guidance/ars.html': ('Centers for Disease Control and Prevention (CDC)', 'Síndrome aguda da radiação: informação para clínicos', 'Acute Radiation Syndrome: Information for Clinicians', 's.d.', 'inglês'),
 'https://www.rerf.or.jp/en/programs/roadmap_e/health_effects-en/late-en/leukemia/': ('Radiation Effects Research Foundation (RERF)', 'Risco de leucemia nos sobreviventes', 'Leukemia Risks among Atomic-bomb Survivors', 's.d.', 'inglês'),
 'https://www.rerf.or.jp/en/programs/roadmap_e/health_effects-en/late-en/cancrisk/': ('Radiation Effects Research Foundation (RERF)', 'Risco de tumores sólidos nos sobreviventes', 'Solid Cancer Risks among Atomic-bomb Survivors', 's.d.', 'inglês'),
 'https://remm.hhs.gov/radtrauma.htm': ('U.S. Department of Health and Human Services (REMM)', 'Lesões combinadas: radiação e traumatismos', None, 's.d.', 'inglês'),
 'https://www.icrc.org/fr/document/le-desastre-dhiroshima-recit-dun-medecin': ('JUNOD, Marcel / Comité Internacional da Cruz Vermelha', 'O desastre de Hiroxima: relato de um médico', 'Le désastre d’Hiroshima : récit d’un médecin', 's.d.', 'francês'),
 'https://www.yourgenome.org/theme/from-dna-to-protein/': ('yourgenome (Wellcome Connecting Science)', 'Do ADN à proteína', 'From DNA to protein', 's.d.', 'inglês'),
 'https://www.cancer.gov/about-cancer/understanding/what-is-cancer': ('National Cancer Institute (NCI)', 'O que é o cancro?', 'What Is Cancer?', 's.d.', 'inglês'),
 'https://www.env.go.jp/en/chemi/rhm/basic-info/2024/03-02-02.html': ('Ministério do Ambiente do Japão', 'Informação de base sobre radiação: danos e reparação do ADN', None, '2024', 'inglês'),
 'https://www.cancer.gov/about-cancer/causes-prevention/genetics': ('National Cancer Institute (NCI)', 'Genética do cancro', 'The Genetics of Cancer', 's.d.', 'inglês'),
 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9636213/': ('Artigo de revisão científica (PubMed Central)', 'A guanina oxidada (8-oxoguanina) e os erros na cópia do ADN', None, 's.d.', 'inglês'),
 'https://www.rerf.or.jp/en/programs/research_activities_e/outline_e/proglss-en/': ('Radiation Effects Research Foundation (RERF)', 'Estudo da Duração de Vida', 'Life Span Study (LSS)', 's.d.', 'inglês'),
 'https://www.rerf.or.jp/en/faq/': ('Radiation Effects Research Foundation (RERF)', 'Perguntas frequentes sobre o acompanhamento dos sobreviventes', 'FAQ', 's.d.', 'inglês'),
 'https://www.rerf.or.jp/en/programs/roadmap_e/health_effects-en/geneefx-en/': ('Radiation Effects Research Foundation (RERF)', 'Efeitos genéticos nos descendentes', 'Genetic Effects in Offspring', 's.d.', 'inglês'),
 'https://www.cdc.gov/radiation-emergencies/hcp/clinical-guidance/pregnancy.html': ('Centers for Disease Control and Prevention (CDC)', 'Radiação e gravidez: informação para clínicos', None, 's.d.', 'inglês'),
 'https://www.cancer.gov/about-cancer/treatment/side-effects/fertility-men': ('National Cancer Institute (NCI)', 'Fertilidade masculina e tratamento do cancro', 'Male Fertility and Cancer Treatment', 's.d.', 'inglês'),
 'https://www.cancer.gov/about-cancer/treatment/side-effects/fertility-women': ('National Cancer Institute (NCI)', 'Fertilidade feminina e tratamento do cancro', 'Female Fertility and Cancer Treatment', 's.d.', 'inglês'),
 'https://www.rerf.or.jp/library/scidata/tr_all/TR1987-16.pdf': ('OTAKE, M.; SCHULL, W. J.; YOSHIMARU, H. / RERF', 'Relatório técnico 16-87: lesão cerebral após exposição intrauterina', None, '1987', 'inglês'),
 'https://blogs.icrc.org/law-and-policy/2016/08/09/hiroshima-nagasaki-atomic-bomb-survivors/': ('Comité Internacional da Cruz Vermelha', 'Hiroxima e Nagasáqui: os sobreviventes das bombas atómicas', None, '9 ago. 2016', 'inglês'),
 'https://www.rerf.or.jp/en/programs/roadmap_e/health_effects-en/late-en/': ('Radiation Effects Research Foundation (RERF)', 'Efeitos tardios nos sobreviventes', 'Late Effects on Survivors', 's.d.', 'inglês'),
 'https://hpmm-db.jp/list/detail/?cate=testify_en&data_id=14286&search_type=detail': ('Museu Memorial da Paz de Hiroxima', 'Testemunho de Hiroko Nagaki (VS00606)', 'NAGAKI Hiroko — Survivor Testimonies', '31 mar. 1999', 'japonês, com síntese em inglês'),
 'https://www.youtube.com/watch?v=gG7uCskUOrA': ('yourgenome (YouTube)', 'Do ADN à proteína — animação 3D', 'From DNA to protein — 3D', 's.d.', 'inglês'),
 'https://www.youtube.com/watch?v=s75T5g0TSFM': ('Museu Memorial da Paz de Hiroxima (YouTube)', 'Testemunho em vídeo de Hiroko Nagaki', None, 's.d.', 'japonês'),
 'https://www.icanw.org/a_survivor_and_advocate': ('International Campaign to Abolish Nuclear Weapons (ICAN)', 'Sumiteru Taniguchi: sobrevivente e ativista', None, 's.d.', 'inglês'),
 'https://nagasakipeace.jp/content/files/education/download/heiwa_nagasaki_c28.pdf': ('Cidade de Nagasáqui (portal Nagasaki Peace)', 'Monumentos e vestígios do bombardeamento, p. 12 — estimativa de mortos até dezembro de 1945', None, 's.d.', 'japonês'),
 'https://commons.wikimedia.org/wiki/File:Sumiteru_Taniguchi_back.jpg': ('Wikimedia Commons', 'Sumiteru Taniguchi, queimaduras nas costas, janeiro de 1946 — ficha e licença', None, '1946', 'inglês'),
 'https://qrkaisetsu.nagasakipeace.jp/index.php?lid=2&pid=18': ('Museu da Bomba Atómica de Nagasáqui', 'A história de Sumiteru Taniguchi', None, 's.d.', 'japonês'),
 'https://catalog.archives.gov/id/519686': ('U.S. National Archives', 'Pele queimada com o padrão do quimono — registo NARA 519686', None, '1945', 'inglês'),
 'https://commons.wikimedia.org/wiki/File:The_patient%27s_skin_is_burned_in_a_pattern_corresponding_to_the_dark_portions_of_a_kimono_-_NARA_-_519686.jpg': ('Wikimedia Commons', 'Queimaduras com o padrão do quimono (NARA 519686) — ficha e licença', None, '1945', 'inglês'),
 'https://www.genken.nagasaki-u.ac.jp/abomb/epilation_e.html': ('Universidade de Nagasáqui, Instituto de Doenças da Bomba Atómica', 'Os efeitos médicos do bombardeamento de Nagasáqui: queda de cabelo', 'The Medical Effects of the Nagasaki Atomic Bombing — Epilation', 's.d.', 'inglês'),
 'https://www.genken.nagasaki-u.ac.jp/abomb/keloid_e.html': ('Universidade de Nagasáqui, Instituto de Doenças da Bomba Atómica', 'Os efeitos médicos do bombardeamento de Nagasáqui: queloides', 'The Medical Effects of the Nagasaki Atomic Bombing — Keloid', 's.d.', 'inglês'),
 'https://www.rerf.or.jp/en/programs/roadmap_e/health_effects-en/early-en/death_en/': ('Radiation Effects Research Foundation (RERF)', 'Mortes agudas devidas à radiação', 'Acute Death Due to Radiation', 's.d.', 'inglês'),
 'https://www.rerf.or.jp/en/programs/roadmap_e/health_effects-en/early-en/cataract_en/': ('Radiation Effects Research Foundation (RERF)', 'Catarata por radiação (opacidade do cristalino)', 'Radiation Cataract (Lens Opacity)', 's.d.', 'inglês'),
 'https://www.rerf.or.jp/en/glossary/distal-en/': ('Radiation Effects Research Foundation (RERF)', 'Glossário: expostos a longa distância', 'Distally exposed', 's.d.', 'inglês'),
}

GROUP_OF = {
 'Contexto histórico': ['nps.gov', 'osti.gov', 'history.state.gov', 'docsteach.org/document/proclamation', 'atomicarchive.com', 'city.hiroshima.lg.jp', 'city.nagasaki.lg.jp', 'nagasakipeace.jp/content', 'pcf.city.hiroshima.jp'],
}

CREDIT_FIXES = [
    ('Credit Line: Photograph by Emilio Segrè, courtesy AIP Emilio Segrè Visual Archives, Segrè Collection', 'Fotografia de Emilio Segrè, cortesia AIP Emilio Segrè Visual Archives, Segrè Collection'),
    ('Harold "Buster" Campbell according to USS Missouri Memorial Association or Len Schmidt according to Naval and Heritage Command', 'Harold «Buster» Campbell (segundo a USS Missouri Memorial Association) ou Len Schmidt (segundo o Naval History and Heritage Command)'),
    ('Harold &quot;Buster&quot; Campbell according to USS Missouri Memorial Association or Len Schmidt according to Naval and Heritage Command', 'Harold «Buster» Campbell (segundo a USS Missouri Memorial Association) ou Len Schmidt (segundo o Naval History and Heritage Command)'),
    ('British official photographer', 'Fotógrafo oficial britânico'),
    ('Osaka Mainichi war cameramen', 'Repórteres fotográficos de guerra do jornal Osaka Mainichi'),
    ('doe-oakridge', 'U.S. Department of Energy, Oak Ridge'),
    ('United States Army', 'Exército dos Estados Unidos'),
    ('US Army Corps of Engineers', 'Corpo de Engenheiros do Exército dos EUA'),
    ('U.S. Department of Defense', 'Departamento de Defesa dos EUA'),
    ('U.S. War Department. Office of the Chief of Engineers. Manhattan Engineer District.', 'Departamento da Guerra dos EUA, Manhattan Engineer District'),
    (' · Attribution.', ' · Uso livre com atribuição obrigatória.'),
    ('Public Domain Mark 1.0', 'Marca de Domínio Público 1.0'),
    ('Public Domain', 'Domínio público'),
    ('Public domain', 'Domínio público'),
    ('Registo original ↗', 'Ver registo original ↗'),
]


def apply_after_sources(page):
    body, footer = page.split('<footer id="fontes"', 1)
    footer = '<footer id="fontes"' + footer
    entries = re.findall(r'<li id="(ref-[0-9a-f]+)"><a href="([^"]+)"[^>]*>(.*?)</a><span class="reference-meta">(.*?)</span><small>(.*?)</small>(?:<p class="reference-use">(.*?)</p>)?</li>', footer, re.S)
    by_url = {unescape(u): (rid, lab, meta, dom, use) for rid, u, lab, meta, dom, use in entries}
    # Fontes das imagens também estavam misturadas na lista: ficam só nos créditos.
    groups = {'Contexto histórico': [], 'Radiação, células e saúde': [], 'Testemunhos e sobreviventes': [], 'Vídeos': []}
    for url, (rid, lab, meta, dom, use) in by_url.items():
        if 'youtube.com' in url: g = 'Vídeos'
        elif url in PHOTO_SOURCES or any(k in url for k in ['hpmm-db', 'icanw', 'Taniguchi', 'qrkaisetsu', '519686', 'blogs.icrc', 'atomic-bomb-survivors', 'pcf.city']): g = 'Testemunhos e sobreviventes'
        elif any(k in url for k in GROUP_OF['Contexto histórico']): g = 'Contexto histórico'
        else: g = 'Radiação, células e saúde'
        groups[g].append(url)
    numbers = {}
    n = 0
    html = ('<footer id="fontes" class="wrap bibliography"><div class="footer-heading"><div><p class="eyebrow">DOCUMENTAÇÃO</p><h2>Bibliografia e fontes.</h2></div><a href="#inicio">Voltar ao início ↑</a></div>'
            '<p class="bib-intro">Formato: <b>AUTOR OU INSTITUIÇÃO.</b> <i>Título</i> [título original, quando diferente]. Data de publicação (s.d. = sem data indicada). Língua. Disponível em: endereço. '
            'Todas as páginas foram consultadas entre novembro e dezembro de 2026. Os números entre parênteses retos [n] correspondem às referências indicadas ao longo do site; cada entrada indica as partes do trabalho onde é usada.</p>')
    for g, urls in groups.items():
        if not urls: continue
        html += f'<section class="bibliography-group"><h3>{g}</h3><ol class="bib-list">'
        for url in urls:
            n += 1
            rid, lab, meta, dom, use = by_url[url]
            numbers[rid] = n
            author, title, orig, date, lang = REFS.get(url, (meta.split(' · ')[0], unescape(lab), None, 's.d.', 'inglês'))
            parts = SECTION_OF_URL.get(url, [])
            html += (f'<li id="{rid}" value="{n}"><span class="bib-n">[{n}]</span><span class="bib-text"><b>{escape(author)}.</b> '
                     f'<a href="{escape(url, quote=True)}" target="_blank" rel="noopener noreferrer"><i>{escape(title)}</i></a>'
                     + (f' [{escape(orig)}]' if orig else '') + f'. {escape(date.rstrip("."))}. Em {escape(lang)}. Disponível em: <small>{escape(dom)}</small>.</span>'
                     + (f'<span class="bib-parts">Usado em: {escape(" · ".join(parts))}</span>' if parts else '')
                     + (f'<span class="bib-use">{use}</span>' if use else '') + '</li>')
        html += '</ol></section>'
    rest = footer[footer.index('<section class="bibliography-group"><p id="credito-video-abertura">'):]
    for a, b in CREDIT_FIXES:
        rest = rest.replace(a, b)
    rest = rest.replace('<span>CONTEXTO HISTÓRICO / 01</span>', '')
    footer = html + rest

    # Ligações no texto: «· bibliografia» passa a [n].
    def num(m):
        rid = m.group(1)
        return f'<a class="evidence-link" href="#{rid}">{m.group(2)} <span class="ref-n">[{numbers.get(rid, "?")}]</span></a>'
    body = re.sub(r'<a class="evidence-link" href="#(ref-[0-9a-f]+)">(.*?) · bibliografia</a>', num, body)
    footer = rep(footer, '<p id="credito-video-abertura">', '<p id="credito-animacao">Animação do bombardeamento de Hiroxima (início da parte sobre o corpo): animação ilustrativa criada com inteligência artificial, com som sintetizado e acrescentado. Não são imagens de arquivo.</p><p id="credito-video-abertura">')
    return body + footer


# ===========================================================================
# Ronda 2 — notas da Nayara (2 dez., 18h33)
# ===========================================================================
KM = 110  # unidades SVG por quilómetro (mapa esquemático, distâncias à escala)
HX, HY = 500, 470


def city_map():
    rings = ''.join(
        f'<g class="km-ring km-ring-{k}"><circle cx="{HX}" cy="{HY}" r="{k*KM}"/><text x="{HX}" y="{HY - k*KM - 10}">{k} km</text></g>'
        for k in (1, 2, 3))
    rivers = [
        'M470 -20 C478 120 505 230 512 300 C516 360 500 420 494 466',
        'M494 466 C470 540 440 640 438 760 C436 860 420 940 414 1020',
        'M494 466 C520 540 540 640 548 760 C556 860 566 940 572 1020',
        'M512 300 C570 330 640 420 700 520 C750 610 780 760 800 1020',
        'M470 -20 C430 80 360 160 330 260 C300 380 290 560 280 720 C272 840 262 940 258 1020',
        'M488 420 C450 470 400 540 372 640 C350 740 344 880 340 1020',
    ]
    river_svg = ''.join(f'<path d="{d}"/>' for d in rivers)
    return f'''<svg class="km-map" viewBox="0 0 1000 1000" role="img" aria-labelledby="km-map-title"><title id="km-map-title">Esquema de Hiroxima com círculos de 1, 2 e 3 quilómetros à volta do hipocentro. Rios e ruas simplificados; distâncias à escala.</title>
<defs><pattern id="km-blocks" width="22" height="22" patternUnits="userSpaceOnUse"><rect width="22" height="22" fill="#222524"/><rect x="2" y="2" width="8" height="7" fill="#3b3833"/><rect x="12" y="3" width="8" height="6" fill="#37342f"/><rect x="3" y="12" width="7" height="8" fill="#393631"/><rect x="12" y="12" width="8" height="8" fill="#3d3a35"/></pattern>
<radialGradient id="km-fire"><stop offset="0" stop-color="#fff8e6"/><stop offset=".35" stop-color="#ffd28a"/><stop offset=".7" stop-color="#e07a3f" stop-opacity=".85"/><stop offset="1" stop-color="#a9401d" stop-opacity="0"/></radialGradient>
<radialGradient id="km-burn"><stop offset="0" stop-color="#eaa66e" stop-opacity=".55"/><stop offset="1" stop-color="#eaa66e" stop-opacity="0"/></radialGradient></defs>
<g class="km-world">
<rect x="-200" y="-200" width="1400" height="1400" fill="url(#km-blocks)"/>
<g class="km-streets" stroke="#ffffff12" stroke-width="3">{''.join(f'<path d="M{x} -200V1200"/>' for x in range(-180, 1200, 66))}{''.join(f'<path d="M-200 {y}H1200"/>' for y in range(-180, 1200, 66))}</g>
<path class="km-sea" d="M-200 930 C100 905 300 950 520 925 C720 905 900 945 1200 920 V1200 H-200Z"/>
<g class="km-rivers">{river_svg}</g>
<g class="km-landmarks"><g transform="translate(508 372)"><rect x="-9" y="-9" width="18" height="18"/><text x="16" y="5">Castelo</text></g><g transform="translate(700 398)"><rect x="-9" y="-6" width="18" height="12"/><text x="16" y="5">Estação</text></g></g>
<circle class="km-burnzone" cx="{HX}" cy="{HY}" r="{3.5*KM}" fill="url(#km-burn)"/>
<g class="km-rings">{rings}</g>
<circle class="km-shock" cx="{HX}" cy="{HY}" r="10"/>
<circle class="km-fireball" cx="{HX}" cy="{HY}" r="60" fill="url(#km-fire)"/>
<g class="km-hypo"><circle cx="{HX}" cy="{HY}" r="7"/><circle class="km-pulse" cx="{HX}" cy="{HY}" r="7"/><text x="{HX + 14}" y="{HY + 26}">Hipocentro</text></g>
<g class="km-bomb"><path d="M{HX} 0 L{HX} {HY - 20}" class="km-fall"/><circle cx="{HX}" cy="{HY - 20}" r="6"/></g>
</g>
<rect class="km-flash" x="-200" y="-200" width="1400" height="1400"/>
</svg>'''


STEPS = [
    ('6 DE AGOSTO DE 1945 · 8H15', 'Uma manhã de segunda-feira.',
     'Às 8h15, o Enola Gay largou a Little Boy sobre o centro de Hiroxima. A bomba explodiu no ar, cerca de 600 metros acima do Hospital Shima.', ''),
    ('MENOS DE UM SEGUNDO', 'Um clarão.',
     'Formou-se uma bola de fogo cuja superfície atingiu cerca de 7000 °C. No solo, por baixo da explosão, a temperatura chegou a cerca de 3000 a 4000 °C. Ao mesmo tempo, a radiação inicial atravessou os corpos — sem se ver nem sentir.', ''),
    ('SEGUNDOS DEPOIS', 'A onda de choque.',
     'Uma onda de pressão e vento varreu a cidade: chegou a 1 km em cerca de 2 segundos e a 2 km em 4,5 segundos. Junto ao centro, o vento atingiu cerca de 280 metros por segundo.', ''),
    ('O FIO CONDUTOR', 'Tudo depende de uma pergunta: a que distância?',
     'O hipocentro é o ponto no solo diretamente por baixo da explosão. Calor, pressão e radiação diminuíam à medida que nos afastamos dele — mas não ao mesmo ritmo. Por isso, o que aconteceu ao corpo de cada vítima dependia, antes de tudo, da distância a que estava e do que a protegia. Vamos afastar-nos, círculo a círculo.', ''),
    ('ATÉ CERCA DE 1 KM', 'O corpo recebia tudo ao mesmo tempo.',
     'Ao ar livre e sem proteção, as queimaduras eram mortais até cerca de 1,2 km; entre 1 e 1,2 km, estima-se que morreu cerca de metade das pessoas. Quem sobrevivia às feridas tinha recebido doses de radiação capazes de esgotar a medula óssea: náuseas em horas, queda de cabelo e hemorragias em semanas, e um pico de mortes cerca de um mês depois.',
     '<a href="#tempo">Os primeiros efeitos e a síndrome aguda da radiação ↓</a><a href="#celula">Porque é que a radiação atinge as células ↓</a>'),
    ('ATÉ CERCA DE 2 KM', 'Sobreviver — mas com o ADN atingido.',
     'Até 2 km, as casas de madeira desabaram e os incêndios espalharam-se. A dose de radiação era menor: muitas pessoas sobreviveram às primeiras semanas, mas as suas células podiam ter ficado com alterações no ADN. Anos depois, foi entre estes sobreviventes — os «expostos próximos» da RERF — que os estudos encontraram mais leucemias e outros cancros.',
     '<a href="#danos">Danos e reparação do ADN ↓</a><a href="#cancro">Como pode surgir cancro ↓</a><a href="#efeitos-tardios">O que mostraram os estudos ↓</a>'),
    ('3 KM E MAIS LONGE', 'O calor chegava; a radiação quase não.',
     'A partir de cerca de 2,5 km, a dose de radiação inicial estimada era inferior a 0,005 Gy. Mas a pele exposta ainda podia queimar até 3,5 km, e os vidros, os destroços e o fogo feriam muito mais longe. E as feridas invisíveis — a perda, o medo de adoecer, a discriminação — atingiram sobreviventes a todas as distâncias. Hiroko Nagaki estava a cerca de 4 km.',
     '<a href="#consequencias-psicologicas">As consequências psicológicas ↓</a><a href="#hiroko-nagaki">Ouvir Hiroko ↓</a>'),
]

REACH = [  # (etiqueta, até km, classe)
    ('Queimaduras mortais sem proteção', 1.2, 'heat'),
    ('Cerca de metade das pessoas morreu', 1.2, 'death'),
    ('Casas de madeira destruídas', 2.0, 'blast'),
    ('Radiação inicial acima de 0,005 Gy', 2.5, 'rad'),
    ('Madeira carbonizada', 3.0, 'heat'),
    ('Pele exposta queimada', 3.5, 'heat'),
]


def km_section():
    steps = ''.join(
        f'<article class="km-step" data-step="{i}"><p class="kicker">{k}</p><h3>{h}</h3><p>{t}</p>' + (f'<p class="km-go">{go}</p>' if go else '') + '</article>'
        for i, (k, h, t, go) in enumerate(STEPS))
    bars = ''.join(
        f'<div class="reach-row reach-{c}"><span>{l}</span><div><i style="--w:{km/4*100:.1f}%"></i></div><b>≈ {str(km).replace(".", ",").replace(",0", "")} km</b></div>'
        for l, km, c in REACH)
    reach = f'''<div class="km-reach"><p class="kicker">RESUMO · HIROXIMA</p><h3>Cada perigo tinha o seu alcance.</h3><p class="km-reach-intro">A radiação inicial foi o perigo que se extinguiu mais depressa com a distância. É por isso que os efeitos da radiação no corpo se concentram nos dois primeiros círculos.</p>
<div class="reach-scale" aria-hidden="true"><span></span><div><span style="left:0">0</span><span style="left:25%">1 km</span><span style="left:50%">2 km</span><span style="left:75%">3 km</span><span style="left:100%">4 km</span></div><span></span></div>{bars}
<p class="km-why"><strong>O percurso desta parte segue os círculos.</strong> Começamos perto do centro, onde o corpo recebia calor, pressão e radiação ao mesmo tempo, e afastamo-nos: dos efeitos das primeiras semanas aos que só apareceram anos depois, até aos sobreviventes que estavam longe. No início de cada capítulo, um pequeno mapa indica <em>a que distância estamos</em>.</p>
<p class="km-note">Mapa esquemático: rios e ruas simplificados; os círculos estão à escala. Os alcances são aproximados e variavam com os edifícios, o relevo e a posição das pessoas.</p>''' + \
        cite('https://www.rerf.or.jp/uploads/2017/09/briefdescript_e.pdf', 'RERF — altura da explosão, temperaturas, onda de choque e alcances') + \
        cite('https://www.rerf.or.jp/en/programs/roadmap_e/health_effects-en/early-en/death_en/', 'RERF — distância a que morreu cerca de metade das pessoas') + \
        cite('https://www.rerf.or.jp/en/glossary/distal-en/', 'RERF — dose inferior a 0,005 Gy entre 2,5 e 10 km') + '</div>'
    return f'''<section class="km-scrolly" id="quilometros" aria-labelledby="km-title" style="--steps:{len(STEPS)}" data-stage="0">
<header class="km-head"><p class="kicker">HIROXIMA · A DISTÂNCIA AO HIPOCENTRO</p><h2 id="km-title">O que acontecia ao corpo<br><em>a cada distância?</em></h2><p>Desce a página: primeiro a explosão; depois, a cidade vista do alto, do centro para fora. Cada círculo leva-nos a um capítulo.</p></header>
<div class="km-stage"><div class="km-visual">{city_map()}<p class="km-time" aria-hidden="true"></p></div><div class="km-steps">{steps}</div></div>
{reach}</section>'''


def round2(page):
    # Decisão: os cartões substituem os parágrafos de alternativas e a pergunta de debate.
    page = rep(page, '<p>Havia outras possibilidades em discussão: continuar o bloqueio e os bombardeamentos, realizar uma demonstração da bomba ou procurar uma solução diplomática. Não existia consenso sobre os seus resultados, e alguns cientistas opuseram-se ao uso imediato da arma contra cidades.</p>', '')
    page = re.sub(r'<p class="decision-question">.*?</p>', '', page, count=1, flags=re.S)
    page = rep(page, '<p>A relação com a União Soviética também fazia parte do contexto político. Os historiadores discutem o peso deste fator, das alternativas e de cada acontecimento na rendição japonesa. Explicar a decisão não significa apresentar os bombardeamentos como inevitáveis.</p>', '')

    # Hiroxima: sai o bloco do hipocentro/Hiroko; entra a explosão quilómetro a quilómetro.
    i = page.index('<aside class="distance-intro">')
    page = page.replace(block(page, i, 'aside'), '', 1)
    i = page.index('<section class="radiation-entry" id="efeitos">'); entry = block(page, i, 'section')
    page = page.replace(entry, entry + km_section(), 1)
    page = rep(page, 'Para percebermos o que aconteceu aos corpos, começamos pela energia libertada na explosão. Depois, seguimos o seu efeito da pele até às células.',
               'Para percebermos o que aconteceu aos corpos, vamos seguir uma linha: a distância ao hipocentro. Quanto mais perto, mais calor, mais pressão e mais radiação recebia o corpo.')
    page = km_tags(page)

    # Nagasáqui: Fat Man ao lado de «A distância não conta tudo».
    i = page.index('<aside class="terrain-note">'); terrain = block(page, i, 'aside')
    j = page.index('<figure class="bomb-archive">'); fat = block(page, j, 'figure')
    page = page.replace(terrain, '', 1).replace(fat, '', 1)
    fat = fat.replace('</figure>', '<figcaption>Réplica da Fat Man, a bomba de plutónio lançada sobre Nagasáqui. Não é a bomba original.</figcaption></figure>')
    pair = f'<div class="terrain-pair">{terrain}{fat}</div>'
    k = page.index('<div class="nagasaki-story">'); story = block(page, k, 'div')
    page = page.replace(story, story + pair, 1)

    # Efeitos: o explorador de distâncias repetia os círculos; passa a remeter para Hiroxima.
    i = page.index('<section class="distance-explorer"')
    page = page.replace(block(page, i, 'section'), '', 1)
    page = rep(page, '<a class="chapter-return" href="#explorador-perigos" data-hazard-link="radiation">Voltar ao explorador de distâncias</a>',
               '<a class="chapter-return" href="#quilometros">Rever os círculos de Hiroxima ↑</a>')
    page = rep(page, 'Mais perto do hipocentro, a radiação inicial era geralmente mais intensa.',
               'Lembras-te dos círculos de Hiroxima? Mais perto do hipocentro, a radiação inicial era geralmente mais intensa.')

    # Hiroko: ligar os 4 km aos círculos vistos antes.
    page = rep(page, '<p class="rad-kicker">VOLTAMOS AOS 4 KM</p><p>Esta era a distância aproximada de Hiroko ao hipocentro. O número não conta, sozinho, o que viveu. Agora ouvimos a sua história.</p>',
               '<p class="rad-kicker">CERCA DE 4 KM</p><p>Recordas os círculos de Hiroxima? Hiroko estava um pouco para lá do último. A essa distância, a radiação inicial era muito baixa, mas o clarão, o fogo e a destruição chegavam lá. O número não conta, sozinho, o que viveu — por isso vamos ouvi-la.</p>')

    page = page.replace('site/editorial.js?v=distance-1', 'site/editorial.js?v=2').replace('site/radiation.js?v=distance-1', 'site/radiation.js?v=3')
    # Menu de capítulos.
    page = rep(page, '<a href="#hiroxima">Hiroxima</a><a href="#nagasaki">Nagasáqui</a>',
               '<a href="#hiroxima">Hiroxima</a><a href="#nagasaki">Nagasáqui</a>')
    page = rep(page, '<a href="#fissao">Da explosão ao corpo</a>', '<a href="#quilometros">A distância ao hipocentro</a><a href="#fissao">Da explosão ao corpo</a>')
    page = rep(page, '<span>O que acontece a quem é atingido — hoje, em semanas, em décadas?</span><small>Queimaduras · SAR · ADN · cancro · estudos</small>',
               '<span>O que acontece ao corpo a 1, 2 e 3 km do hipocentro — em segundos, semanas e décadas?</span><small>Distância · SAR · ADN · cancro · estudos</small>')
    page = page.replace('Recordas os círculos de Hiroxima? Hiroko estava um pouco para lá do último.', 'Recordas os círculos do início desta parte? Hiroko estava um pouco para lá do último.')
    page = page.replace('<a class="chapter-return" href="#quilometros">Rever os círculos de Hiroxima ↑</a>', '<a class="chapter-return" href="#quilometros">Rever os círculos ↑</a>')
    page = page.replace('Lembras-te dos círculos de Hiroxima? Mais perto', 'Lembras-te dos círculos? Mais perto')
    return page


def km_icon(active):
    """Mini-mapa de círculos; active: lista de anéis (0=centro, 1, 2, 3, 4=além) em destaque."""
    out = '<svg class="km-icon" viewBox="0 0 64 64" aria-hidden="true">'
    for k, r in ((4, 31), (3, 26), (2, 18), (1, 10)):
        on = ' class="on"' if k in active else ''
        out += f'<circle{on} cx="32" cy="32" r="{r}"/>'
    out += f'<circle class="c{" on" if 0 in active else ""}" cx="32" cy="32" r="3.5"/></svg>'
    return out


TAGS = [
    ('<h2>Uma explosão.<br>Vários tipos de lesão.</h2>', [0, 1, 2, 3], 'Do centro até cerca de 3,5 km', 'No instante da explosão: o calor e a onda de choque chegavam longe; a radiação inicial concentrava-se perto do centro.'),
    ('<h2>A explosão dura um instante.<br>Os efeitos têm outros tempos.</h2>', [1, 2], 'Sobretudo até cerca de 2 km', 'Quem sobreviveu ao primeiro impacto perto do centro recebeu as doses que provocavam os efeitos das semanas seguintes.'),
    ('<h2 id="journey-title">Vamos entrar<br>no corpo humano.</h2>', [1, 2], 'Até cerca de 2 km', 'Porque é que estas doses atacavam o corpo por dentro? Vamos à escala das células.'),
    ('<h2>Como a radiação<br>atinge estas instruções.</h2>', [1, 2], 'Mais perto = mais dose = mais danos', 'Quanto mais perto do hipocentro, maior a dose — e mais quebras no ADN de cada célula.'),
    ('@@CANCRO', [2], 'Cerca de 2 km', 'Doses que não matavam a pessoa, mas podiam deixar células vivas com o ADN alterado.'),
    ('<h2>O que revelaram<br>os anos seguintes?</h2>', [1, 2], 'Até cerca de 2,5 km', 'Onde a dose foi superior a 0,005 Gy, os estudos encontraram mais casos de cancro do que o esperado.'),
    ('<h2>A fertilidade:<br>capacidade de ter filhos</h2>', [1, 2], 'Até cerca de 2,5 km', 'As mesmas doses podiam atingir as células reprodutoras — e levantar perguntas sobre a geração seguinte.'),
    ('<h3>As consequências psicológicas</h3>', [0, 1, 2, 3, 4], 'Todas as distâncias', 'O medo, a perda e a discriminação não dependiam da dose recebida.'),
]


def km_tags(page):
    for anchor, rings, km, text in TAGS:
        tag = f'<a class="km-tag" href="#quilometros">{km_icon(rings)}<span><b>{km}</b>{text}</span></a>'
        if anchor == '@@CANCRO':  # o guião da animação do cancro usa o primeiro <svg> da secção
            page = rep(page, '<section class="cancer-story" id="cancro"', f'<div class="rad-wrap km-tag-wrap">{tag}</div><section class="cancer-story" id="cancro"')
            continue
        page = rep(page, anchor, anchor + tag)
    return page


def fission_steps(page):
    """A lista numerada da reação em cadeia dá lugar à animação dos quatro passos."""
    page = re.sub(r'<ol class="fission-route">.*?</ol>', '', page, count=1, flags=re.S)
    page = rep(page, 'Quando o processo continua, temos uma reação em cadeia:</p>',
               'Quando o processo continua, temos uma reação em cadeia — acompanha-a em quatro passos:</p>')
    after = '<p>Numa arma de fissão, essa reação cresce muito rapidamente. Uma enorme quantidade de energia é libertada num intervalo de tempo muito curto. É essa libertação de energia que vamos relacionar com os efeitos sobre as cidades e os corpos das vítimas.</p>'
    page = rep(page, after + '</section>', '</section>')
    i = page.index('<div class="fission-visuals"'); vis = block(page, i, 'div')
    return page.replace(vis, vis + after.replace('<p>', '<p class="fission-after">', 1), 1)


# ===========================================================================
# Ronda 4 — organização escolhida pela Nayara (3 dez.)
# ===========================================================================
def round4(page):
    # Fissão: passa para o fim do Projeto Manhattan (depois de Trinity).
    i = page.index('<div class="rad-wrap fission-entry" id="fissao">'); fis = block(page, i, 'div')
    page = page.replace(fis, '', 1)
    j = page.index('<section class="manhattan" id="manhattan">'); man = block(page, j, 'section')
    page = page.replace(man, man + f'<section class="rad-section fission-history" aria-label="A fissão nuclear">{fis}</section>', 1)
    page = rep(page, '<a href="#quilometros">A distância ao hipocentro</a><a href="#fissao">Da explosão ao corpo</a>', '<a href="#quilometros">A distância ao hipocentro</a>')
    page = rep(page, '<a href="#manhattan">Projeto Manhattan</a><a href="#hiroxima">', '<a href="#manhattan">Projeto Manhattan</a><a href="#fissao">A fissão nuclear</a><a href="#hiroxima">')

    # Gaveta: «Sobreviver não era o fim do perigo» e o teste rápido.
    i = page.index('<section class="rad-combined rad-block combined-early" id="cuidados-imediatos">')
    page = page.replace(block(page, i, 'section'), '', 1)
    i = page.index('<section class="rad-wrap quick-check" id="teste-rapido"')
    page = page.replace(block(page, i, 'section'), '', 1)

    # Hiroko só no fim, como caso real.
    page = rep(page, ' Hiroko Nagaki estava a cerca de 4 km.</p>', '</p>')
    page = rep(page, '<a href="#hiroko-nagaki">Ouvir Hiroko ↓</a>', '')
    page = rep(page, '<p class="rad-kicker">POR TRÁS DA CIÊNCIA, UMA VOZ</p>', '<p class="rad-kicker">UM CASO REAL</p>')

    # Animação do bombardeamento, com som, antes da parte do corpo.
    film = ('<section class="bomb-film" id="bombardeamento" aria-label="Animação do bombardeamento de Hiroxima">'
            '<video id="bomb-film-video" preload="metadata" playsinline poster="assets/videos/bombardeamento/bombardeamento-poster.jpg">'
            '<source src="assets/videos/bombardeamento/bombardeamento.mp4" type="video/mp4"></video>'
            '<button type="button" class="bomb-film-play" aria-controls="bomb-film-video"><span aria-hidden="true">▶</span> Ver com som</button></section>')
    # Informação sobre a origem das imagens: só no fim, nas fontes.
    page = re.sub(r'<p class="film-caption">.*?</p>', '', page, count=1, flags=re.S)
    page = rep(page, '<section class="radiation-entry" id="efeitos">', film + '<section class="radiation-entry" id="efeitos">')
    return page


# ===========================================================================
# Ronda 5 — fio condutor do corpo: «porque é que alguém parecia melhorar e voltava a adoecer?»
# ===========================================================================
THREAD = [
    'Porque é que alguém podia parecer melhorar — e voltar a adoecer?',
    'O que deixou de funcionar?',
    'De onde vêm as instruções que a fábrica segue?',
    'E se as instruções ficarem danificadas?',
    'Porque é que algumas consequências só apareceram muito mais tarde?',
    'Como é que os investigadores o descobriram?',
]


def thread_card(n, hint):
    dots = ''.join(f'<i class="{"on" if k == n else ("done" if k < n else "")}"></i>' for k in range(1, len(THREAD) + 1))
    return (f'<div class="thread-card"><p class="thread-meta"><span>O FIO CONDUTOR · PERGUNTA {n} DE {len(THREAD)}</span><span class="thread-dots" aria-hidden="true">{dots}</span></p>'
            f'<p class="thread-q">{THREAD[n-1]}</p><p class="thread-hint">{hint}</p></div>')


def swap_hook(page, section_anchor, new_html):
    i = page.index(section_anchor)
    m = re.compile(r'<div class="hook-card">.*?</p></div>', re.S).search(page, i)
    return page[:m.start()] + new_html + page[m.end():]


def deceptive_curve():
    # Esquema: como a pessoa se sente vs. células do sangue (glóbulos brancos e plaquetas), dias 0–60.
    W, H, x0, x1, y0, y1 = 760, 300, 60, 730, 40, 250
    X = lambda d: x0 + (x1 - x0) * d / 60
    feel = [(0, .85), (1, .35), (2, .45), (4, .78), (8, .82), (14, .78), (18, .6), (24, .3), (30, .22), (38, .3), (46, .5), (60, .72)]
    cells = [(0, .92), (4, .8), (8, .6), (14, .38), (20, .2), (28, .12), (34, .14), (42, .3), (50, .5), (60, .68)]
    path = lambda pts: 'M' + ' L'.join(f'{X(d):.0f} {y1 - (y1 - y0) * v:.0f}' for d, v in pts)
    ticks = ''.join(f'<g><line x1="{X(d):.0f}" y1="{y1}" x2="{X(d):.0f}" y2="{y1+6}"/><text x="{X(d):.0f}" y="{y1+24}">{d}</text></g>' for d in (0, 7, 14, 21, 28, 35, 42, 49, 56))
    return f'''<figure class="curve-fig" aria-labelledby="curve-cap"><p class="curve-legend"><span class="lg-feel">Como a pessoa se sente</span><span class="lg-cells">Glóbulos brancos e plaquetas no sangue</span></p><svg viewBox="0 0 {W} {H+20}" role="img" aria-label="Esquema: nos primeiros dias a pessoa sente-se mal, depois parece melhorar, enquanto as células do sangue continuam a descer; por volta das três a quatro semanas surgem infeções e hemorragias.">
<rect class="cz-latent" x="{X(3):.0f}" y="{y0-20}" width="{X(15)-X(3):.0f}" height="{y1-y0+20}"/><rect class="cz-ill" x="{X(17):.0f}" y="{y0-20}" width="{X(36)-X(17):.0f}" height="{y1-y0+20}"/>
<text class="cz-lab" x="{X(9):.0f}" y="{y0-4}">Parece melhorar</text><text class="cz-lab ill" x="{X(26.5):.0f}" y="{y0-4}">Infeções e hemorragias</text>
<g class="axis"><line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}"/>{ticks}<text class="ax-t" x="{(x0+x1)/2:.0f}" y="{y1+46}">dias depois da exposição</text></g>
<path class="cv cv-cells" d="{path(cells)}"/><path class="cv cv-feel" d="{path(feel)}"/>
<text class="lab-sick" x="{X(1.2):.0f}" y="{y1-(y1-y0)*.35+22:.0f}">náuseas</text>
</svg><figcaption id="curve-cap">Esquema simplificado, não são medições de uma pessoa real. Depois de doses elevadas, os primeiros sintomas podem passar, enquanto as células do sangue continuam a descer. A evolução — e a duração de cada fase — depende da dose: pode terminar em recuperação ou em morte.</figcaption></figure>'''


def blood_factory():
    cells = [('brancos', 'Glóbulos brancos', 'Combatem infeções', 'horas a poucos dias', 4, 'Infeções'),
             ('plaquetas', 'Plaquetas', 'Estancam hemorragias', 'cerca de 10 dias', 10, 'Hemorragias'),
             ('vermelhos', 'Glóbulos vermelhos', 'Transportam oxigénio', 'cerca de 120 dias', 120, 'Anemia')]
    rows = ''.join(
        f'<div class="bf-row" data-life="{life}" data-kind="{k}"><div class="bf-name"><b>{n}</b><span>{role} · vivem {lt}</span></div>'
        f'<div class="bf-bar"><i style="width:100%"></i></div><span class="bf-pct">100%</span><span class="bf-warn">{warn}</span></div>'
        for k, n, role, lt, life, warn in cells)
    return f'''<section class="blood-factory" id="fabrica-sangue" aria-labelledby="bf-title">{thread_card(2, 'A resposta está dentro dos ossos.')}
<h3 id="bf-title">Uma fábrica que não pode parar.</h3>
<p>Na medula óssea, células-mãe dividem-se sem parar para produzir as células do sangue. Cada tipo dura um tempo diferente: muitos glóbulos brancos vivem apenas horas ou poucos dias, as plaquetas cerca de 10 dias, os glóbulos vermelhos cerca de 120 dias. Por isso, têm de ser repostos constantemente.</p>
<p><strong>Experimenta:</strong> imagina que a fábrica para no dia 0. As células que já estão no sangue continuam a trabalhar — por isso, ao início, a pessoa pode sentir-se bem. Arrasta o tempo e vê o que se esgota primeiro.</p>
<div class="bf-sim"><label class="bf-slider"><span>Dias depois de a fábrica parar: <output id="bf-day">0</output></span><input id="bf-range" type="range" min="0" max="60" value="0" step="1"></label>
<button type="button" class="bf-play">▶ Avançar o tempo</button>
<div class="bf-rows">{rows}</div>
<p class="bf-msg" aria-live="polite">Dia 0: tudo parece normal.</p></div>
<p class="rad-note">Simulação simplificada: a fábrica para por completo e nada é reposto. Na realidade, a medula pode recuperar parcialmente e o ritmo depende da dose — mas a ordem é esta: primeiro faltam as defesas e as plaquetas, só muito depois os glóbulos vermelhos.</p>''' + \
        cite('https://www.msdmanuals.com/home/blood-disorders/biology-of-blood/formation-of-blood-cells', 'Manual MSD — formação e tempo de vida das células do sangue') + \
        '<p class="thread-next">É a explicação da melhoria enganadora. Mas porque é que a fábrica parou? Para perceber, temos de entrar no corpo — até ao interior de uma célula — e encontrar as instruções que ela segue.</p></section>'


def round5(page):
    # Pergunta 1 — a melhoria enganadora, antes da SAR.
    opener = ('<section class="deceptive" id="melhoria-enganadora">' + thread_card(1, 'Esta pergunta vai guiar-nos até ao interior das células — e, depois, até aos estudos que seguiram os sobreviventes durante décadas.') +
              '<h3>A melhoria enganadora.</h3><p class="deceptive-lead">Os primeiros sintomas podiam passar. Parecia que o pior tinha ficado para trás. Mas o sangue precisa de se renovar, mesmo quando nos sentimos bem. O que acontece se as células encarregadas de o renovar deixarem de o conseguir fazer?</p>'
              + deceptive_curve() + cite('https://www.cdc.gov/radiation-emergencies/hcp/clinical-guidance/ars.html', 'CDC — fases da síndrome aguda da radiação') + '</section>')
    page = rep(page, '<p class="reading-question">Primeiro, os dias que se seguiram: por que razão alguém podia parecer melhorar e voltar a adoecer?</p>', opener)
    # Pergunta 2 — a fábrica do sangue (simulação), a fechar os primeiros efeitos.
    page = rep(page, '<p class="reading-question">Já vimos os sintomas. Mas como pode uma lesão invisível impedir o sangue de se renovar — ou alterar uma célula que sobrevive? Vamos aproximar-nos.</p>', blood_factory())
    # Pergunta 3 — o ADN aparece quando precisamos das instruções.
    page = swap_hook(page, '<section class="rad-wrap rad-block" id="adn">' if '<section class="rad-wrap rad-block" id="adn">' in page else 'id="adn"',
                     thread_card(3, 'Antes de se dividir, cada célula da medula tem de copiar as suas instruções. Para fabricar o que precisa, tem de as ler. Essas instruções estão no ADN.'))
    page = rep(page, 'Uma ferida precisa de novas células. Uma célula precisa de instruções para produzir as moléculas com que trabalha. Onde estão essas instruções?',
               'Uma célula da medula precisa de instruções para se dividir e para produzir as moléculas com que trabalha. Onde estão essas instruções?')
    page = rep(page, '<section class="synthesis-extra rad-detail"><h4>Explorar a síntese proteica passo a passo</h4>',
               '<section class="synthesis-extra rad-detail"><h4>Explorar a síntese proteica passo a passo</h4><p class="thread-bridge">Abrir, copiar, sair, montar: é assim que uma célula usa as instruções. Na medula, é assim que os futuros glóbulos vermelhos fabricam, por exemplo, a hemoglobina, a proteína que transporta o oxigénio.</p>')
    # Pergunta 4 — instruções danificadas.
    page = swap_hook(page, 'id="viagem-radiacao"', thread_card(4, 'Uma célula com o ADN muito danificado pode deixar de se dividir. Se isso acontecer a muitas células da medula, a fábrica para — é a resposta à primeira pergunta.'))
    i = page.index('id="danos"')
    m = re.compile(r'<div class="hook-card">.*?</p></div>', re.S).search(page, i)
    page = page[:m.start()] + page[m.end():]
    page = rep(page, '<h4>Morte ou paragem</h4><p>Se muitas células deixarem de renovar um tecido, podem surgir os efeitos agudos que vimos antes.</p>',
               '<h4>Morte ou paragem</h4><p>Se isto acontecer a muitas células da medula, a fábrica para: é a melhoria enganadora do início.</p>')
    j = page.index('<div class="cell-fates">') if '<div class="cell-fates">' in page else page.index('class="cell-fates')
    j = page.rfind('<', 0, j + 1)
    fates = block(page, j, page[j+1:page.index(' ', j)])
    page = page.replace(fates, fates + '<p class="thread-next">E as células que sobrevivem com uma alteração? Muitas nunca causam problemas. Algumas podem — mas só anos depois.</p>', 1)
    # Pergunta 5 — consequências tardias.
    page = swap_hook(page, 'id="cancro"', thread_card(5, 'Um cancro costuma exigir várias alterações acumuladas e tempo para as células se multiplicarem. Esse tempo varia com o tipo de célula.'))
    # Pergunta 6 — a investigação.
    page = rep(page, '<p class="rad-intro">Uma animação explica como o cancro pode surgir. Mas como sabemos que houve mais casos entre os sobreviventes? Para responder, foi preciso acompanhar pessoas durante décadas.</p>',
               thread_card(6, 'Não bastava olhar para um doente. Foi preciso seguir milhares de pessoas durante décadas, reconstruir onde cada uma estava — e procurar pistas no próprio corpo, até nos dentes.'))
    page = rep(page, '<p class="rad-kicker">COMO SE MEDE UMA DOSE, ANOS DEPOIS?</p>', '<p class="rad-kicker">A INVESTIGAÇÃO · COMO SE MEDE UMA DOSE, ANOS DEPOIS?</p>')
    page = rep(page, '<h4>O corpo como testemunha</h4>', '<h4>A pista dos dentes</h4>')
    page = page.replace('site/melhorias.css?v=7', 'site/melhorias.css?v=9').replace('site/melhorias.js?v=7', 'site/melhorias.js?v=8')
    return page
