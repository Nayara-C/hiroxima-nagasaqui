# -*- coding: utf-8 -*-
"""Perguntas para o leitor («Testa-te»), a pergunta final para pensar e o menu do topo.

Cada ponto de verificação fica no fim de uma parte do trabalho. As respostas e as
explicações usam apenas o que o próprio site explica antes da pergunta.
Chamado em reorganizacao.finish(), depois de todas as outras etapas.
"""
import html

# (âncora antes da qual entra, id, título, [(pergunta, resposta certa, [(letra, opção, explicação)])])
CHECKPOINTS = [
    ('<section class="chapter-transition" data-from="1945" data-to="1939"', 'contexto',
     'O caminho até à decisão', [
        ('Porque é que os EUA cortaram ao Japão o acesso ao seu petróleo, em 1941?', 'a', [
            ('a', 'Para limitar a expansão japonesa na Ásia.',
             'Certo. As medidas económicas americanas tentavam travar o avanço japonês, por exemplo na Indochina.'),
            ('b', 'Como resposta ao ataque a Pearl Harbor.',
             'Ainda não. O corte do petróleo veio antes: Pearl Harbor só aconteceu em dezembro de 1941, depois de várias negociações falhadas.'),
            ('c', 'Porque a guerra na Europa já tinha terminado.',
             'Ainda não. A guerra na Europa só terminou em maio de 1945, quatro anos depois.'),
        ]),
        ('Qual foi uma das principais justificações apresentadas para usar a bomba atómica?', 'b', [
            ('a', 'Fazer o primeiro teste de uma arma nuclear.',
             'Ainda não. O primeiro teste já tinha sido feito: o Trinity, no Novo México, em 16 de julho de 1945.'),
            ('b', 'Forçar uma rendição rápida e evitar uma invasão terrestre.',
             'Certo. Depois de Iwo Jima e Okinawa, receava-se que uma invasão das ilhas principais causasse muitas baixas. Os historiadores continuam a discutir se a bomba era necessária.'),
            ('c', 'Responder à entrada da União Soviética na guerra.',
             'Ainda não. A União Soviética só declarou guerra ao Japão a 8 de agosto, dois dias depois de Hiroxima.'),
        ]),
    ]),
    ('<section class="radiation-entry" id="efeitos">', 'cidades',
     'Hiroxima e Nagasáqui', [
        ('Os cerca de 140 mil mortos de Hiroxima até ao fim de 1945 são…', 'c', [
            ('a', '…as pessoas que morreram por causa da radiação.',
             'Ainda não. O número inclui todas as causas: calor, onda de choque, radiação, incêndios e complicações.'),
            ('b', '…uma contagem exata, pessoa a pessoa.',
             'Ainda não. É uma estimativa, com uma margem de cerca de 10 mil: muitas pessoas nunca foram encontradas nem identificadas.'),
            ('c', '…uma estimativa das mortes por todas as causas da explosão.',
             'Certo. E não inclui as mortes das décadas seguintes, estudadas mais à frente.'),
        ]),
        ('Em Nagasáqui, porque é que locais à mesma distância podiam sofrer danos diferentes?', 'a', [
            ('a', 'Porque as colinas protegiam algumas zonas.',
             'Certo. Estar atrás de uma elevação reduzia os efeitos — mas não garantia proteção total.'),
            ('b', 'Porque a Fat Man era mais fraca do que a Little Boy.',
             'Ainda não. A diferença entre zonas da mesma cidade vinha do terreno: as colinas reduziram os efeitos em algumas zonas.'),
            ('c', 'Porque choveu mais numa parte da cidade.',
             'Ainda não. A chuva negra tem a ver com contaminação, não com os danos da explosão. Aqui, o que contava eram as colinas.'),
        ]),
    ]),
    ('<section class="rad-wrap rad-block radiation-chapter" id="radiacao">', 'exterior',
     'O exterior e o que está por baixo da pele', [
        ('Porque é que algumas queimaduras reproduziam o padrão do quimono?', 'b', [
            ('a', 'Porque a tinta do tecido era tóxica.',
             'Ainda não. Não era a tinta: era a cor. As zonas escuras absorviam mais calor do clarão.'),
            ('b', 'Porque as zonas escuras do tecido absorviam mais calor.',
             'Certo. As zonas escuras queimaram a pele por baixo; as claras protegeram-na.'),
            ('c', 'Porque a radiação atravessava melhor o tecido escuro.',
             'Ainda não. Estas são queimaduras de calor, do clarão — não da radiação.'),
        ]),
        ('O que são «lesões combinadas»?', 'c', [
            ('a', 'Lesões que só aparecem anos depois.',
             'Ainda não. Lesões combinadas acontecem ao mesmo tempo, não anos depois.'),
            ('b', 'Queimaduras feitas pelo clarão e pelas chamas ao mesmo tempo.',
             'Quase. Podem incluir isso, mas o termo é mais largo: queimaduras, feridas, fraturas e radiação na mesma pessoa.'),
            ('c', 'Várias lesões na mesma pessoa, que se agravam umas às outras.',
             'Certo. Uma queimadura abre a porta às infeções, uma fratura impede a fuga, a perda de sangue enfraquece o corpo.'),
        ]),
    ]),
    ('<section class="rad-wrap rad-block" id="adn">', 'radiacao',
     'A radiação', [
        ('Uma pessoa foi irradiada, mas não ficou contaminada. Pode contaminar outras pessoas?', 'b', [
            ('a', 'Sim: a radiação fica guardada no corpo.',
             'Ainda não. A radiação não fica guardada como um líquido: o que pode ficar é o dano que causou.'),
            ('b', 'Não: ter sido irradiado não torna ninguém radioativo.',
             'Certo. Contaminação é outra coisa: material radioativo na pele, na roupa ou dentro do corpo.'),
            ('c', 'Só se tiver queda de cabelo.',
             'Ainda não. A queda de cabelo é um sinal do dano no corpo, não de que a pessoa emite radiação.'),
        ]),
        ('Muitos sobreviventes tinham pequenas manchas vermelhas ou arroxeadas na pele. Porquê?', 'a', [
            ('a', 'Faltavam plaquetas no sangue, por isso havia pequenas hemorragias.',
             'Certo. As plaquetas ajudam a estancar hemorragias. Estas manchas surgiam muitas vezes ao mesmo tempo que a queda de cabelo.'),
            ('b', 'Eram marcas do clarão.',
             'Ainda não. As queimaduras do clarão apareceram de imediato; estas manchas surgiam dias ou semanas depois.'),
            ('c', 'Eram manchas da chuva negra.',
             'Ainda não. A cor escura da chuva negra vinha da fuligem. As manchas eram hemorragias debaixo da pele.'),
        ]),
    ]),
    ('<section class="life-chapter mental-effects" id="consequencias-psicologicas">', 'celulas',
     'As células e a melhoria enganadora', [
        ('Uma pessoa parece melhorar na segunda semana e depois volta a adoecer. Porquê?', 'b', [
            ('a', 'A radiação saiu do corpo e depois voltou.',
             'Ainda não. A radiação não entra e sai: o problema é o dano que deixou na medula óssea.'),
            ('b', 'A medula parou, e as células que já estavam no sangue foram-se esgotando.',
             'Certo. As células antigas continuam a trabalhar durante algum tempo. Quando se esgotam, chegam as infeções e as hemorragias.'),
            ('c', 'A pessoa ficou contaminada outra vez.',
             'Ainda não. A recaída explica-se sem nova exposição: a fábrica do sangue tinha parado.'),
        ]),
        ('Se a fábrica do sangue parar, o que se esgota primeiro?', 'a', [
            ('a', 'Os glóbulos brancos.',
             'Certo. Muitos vivem apenas horas ou poucos dias. Depois faltam as plaquetas (cerca de 10 dias) e só muito depois os glóbulos vermelhos (cerca de 120 dias).'),
            ('b', 'As plaquetas.',
             'Quase. As plaquetas vêm em segundo: vivem cerca de 10 dias. Os glóbulos brancos esgotam-se antes.'),
            ('c', 'Os glóbulos vermelhos.',
             'Ainda não. São os que duram mais: cerca de 120 dias.'),
        ]),
        ('Uma mutação numa célula da pele passa para os filhos?', 'b', [
            ('a', 'Sim, todas as mutações passam.',
             'Ainda não. Só uma alteração num óvulo ou espermatozoide poderia, em princípio, ser transmitida.'),
            ('b', 'Não. Só uma alteração num óvulo ou espermatozoide poderia passar.',
             'Certo. E os estudos com os filhos dos sobreviventes não demonstraram efeitos hereditários na saúde atribuíveis à exposição dos pais.'),
            ('c', 'Só se a mutação causar cancro.',
             'Ainda não. O que importa é o tipo de célula: uma célula da pele não participa na reprodução.'),
        ]),
    ]),
    ('<section class="memory-ending wrap" id="memoria">', 'mente',
     'A mente e a discriminação', [
        ('Hiroko Nagaki estava a cerca de 4 km do hipocentro. O que podemos concluir?', 'c', [
            ('a', 'Que não correu perigo.',
             'Ainda não. A essa distância, o clarão, o fogo e a destruição chegavam lá — e teve de atravessar incêndios.'),
            ('b', 'Que recebeu uma dose alta de radiação, porque viu o clarão.',
             'Ainda não. O clarão não mede a dose. A 4 km, a radiação inicial era muito baixa.'),
            ('c', 'Que a radiação inicial era muito baixa, mas o perigo não acabou com o primeiro impacto.',
             'Certo. O testemunho mostra a experiência vivida; os registos médicos respondem a outras perguntas.'),
        ]),
        ('Porque é que muitos hibakusha esconderam que eram sobreviventes?', 'a', [
            ('a', 'Por receio de perder o emprego ou de não conseguir casar.',
             'Certo. A discriminação nasceu do medo e da desinformação, não da radiação.'),
            ('b', 'Porque eram contagiosos.',
             'Ainda não. Ter sido irradiado não torna ninguém contagioso — era precisamente essa a ideia errada.'),
            ('c', 'Porque o Governo os proibiu de falar.',
             'Ainda não. O trabalho explica o receio de discriminação no emprego e no casamento.'),
        ]),
    ]),
]


def e(text):
    return html.escape(text, quote=True)


def checkpoint(cid, title, questions):
    n = len(questions)
    out = [f'<section class="checkpoint" aria-labelledby="cp-{cid}"><div class="checkpoint-inner">'
           f'<p class="checkpoint-kicker">TESTA-TE · {n} PERGUNTAS</p>'
           f'<h3 id="cp-{cid}">{e(title)}: o que ficou?</h3>'
           '<p class="checkpoint-note">Escolhe uma resposta. Não conta para nada: serve para veres o que já percebeste.</p>']
    for i, (ask, right, options) in enumerate(questions, 1):
        qid = f'cp-{cid}-{i}'
        out.append(f'<div class="quiz-q" data-answer="{right}"><p class="quiz-ask" id="{qid}">{i}. {e(ask)}</p>'
                   f'<div class="quiz-options" role="group" aria-labelledby="{qid}">')
        for letter, text, why in options:
            out.append(f'<button type="button" data-option="{letter}" data-why="{e(why)}" aria-pressed="false">'
                       f'<span class="quiz-letter" aria-hidden="true">{letter}</span><span>{e(text)}</span></button>')
        out.append('</div><p class="quiz-feedback" aria-live="polite"></p></div>')
    out.append('</div></section>')
    return ''.join(out)


REFLECTION = ('<div class="reflection"><p class="checkpoint-kicker">PARA PENSAR</p>'
              '<label for="reflexao">Que parte deste trabalho mudou a forma como pensavas sobre Hiroxima e Nagasáqui?</label>'
              '<textarea id="reflexao" rows="3" placeholder="Escreve uma frase só para ti."></textarea>'
              '<p class="checkpoint-note">Não há resposta certa. O que escreveres fica só neste ecrã: não é guardado nem enviado.</p></div>')


OBJECTIVES = ('<div class="work-goals"><p class="eyebrow">NO FIM, VAIS CONSEGUIR</p><ul>'
              '<li>explicar porque é que os EUA decidiram usar a bomba — e porque é que isso ainda se discute;</li>'
              '<li>distinguir as lesões causadas pelo calor, pela onda de choque e pela radiação;</li>'
              '<li>explicar como a radiação danifica o ADN e porque é que alguém podia parecer melhorar e voltar a adoecer;</li>'
              '<li>perceber porque é que os sobreviventes foram discriminados — e o que a ciência responde a esses medos.</li>'
              '</ul><p class="work-time">Cerca de <strong>1 hora</strong> de leitura · <strong>13 perguntas</strong> pelo caminho para testares o que percebeste · podes começar por qualquer parte.</p></div>')

PART_TIMES = [('<small>Contexto · decisão · Projeto Manhattan</small>', 'cerca de 10 min'),
              ('<small>Feridas · respiração e ossos · SAR · ADN · cancro · fertilidade</small>', 'cerca de 40 min'),
              ('<small>Mente · Hiroko · discriminação · memória</small>', 'cerca de 7 min')]


def apply_opening(page):
    for small, t in PART_TIMES:
        assert page.count(small) == 1, small
        page = page.replace(small, small + f'<small class="wm-time">{t}</small>', 1)
    anchor = '</ol>\n<a class="work-map-skip"'
    assert page.count(anchor) == 1
    return page.replace(anchor, '</ol>\n' + OBJECTIVES + '<a class="work-map-skip"', 1)


def apply_questions(page):
    page = apply_lighter(page)
    for anchor, cid, title, questions in CHECKPOINTS:
        assert page.count(anchor) == 1, anchor
        page = page.replace(anchor, checkpoint(cid, title, questions) + anchor, 1)
    page = apply_opening(page)
    page = apply_glossary(page)
    # Menu do topo: a parte do corpo é mais de metade do trabalho.
    page = page.replace('<a href="#agosto">Agosto de 1945</a>', '<a href="#agosto">Agosto de 1945</a><a href="#efeitos">O corpo</a>', 1)
    page = page.replace('</head>', '<link rel="stylesheet" href="site/perguntas.css?v=4"><script src="site/perguntas.js?v=1" defer></script></head>', 1)
    return page


# ---------------------------------------------------------------------------
# Glossário: definições que abrem no próprio sítio (sem perder o lugar na leitura)
# (id, termo, expressão a procurar no texto, definição)
GLOSSARY = [
    ('hipocentro', 'Hipocentro', r'hipocentro', 'Ponto no solo diretamente abaixo da explosão.'),
    ('fissao', 'Fissão nuclear', r'fissão(?: nuclear)?', 'Divisão de um núcleo pesado em núcleos mais leves, que liberta energia e neutrões. Esses neutrões podem provocar novas fissões: uma reação em cadeia.'),
    ('dose', 'Dose absorvida', r'dose absorvida|doses?', 'Energia depositada pela radiação por unidade de massa de tecido. Mede-se em gray (Gy).'),
    ('radiacao-ionizante', 'Radiação ionizante', r'radiação ionizante', 'Radiação com energia suficiente para retirar eletrões aos átomos e alterar moléculas.'),
    ('irradiacao', 'Irradiação', r'irradiação|irradiad[oa]s?', 'A radiação atinge o corpo e deposita energia nos tecidos. Não torna a pessoa radioativa nem contagiosa.'),
    ('contaminacao', 'Contaminação', r'contaminação', 'Material radioativo fica na pele ou na roupa, ou entra no corpo (inalado ou ingerido). É esse material que continua a emitir radiação.'),
    ('sar', 'SAR', r'síndrome aguda da radiação', 'Síndrome aguda da radiação: alterações que podem surgir após uma dose elevada de radiação penetrante atingir todo o corpo, ou grande parte dele, num período curto.'),
    ('queloide', 'Queloide', r'queloides?', 'Cicatriz espessa que pode formar-se sobre uma queimadura durante a recuperação.'),
    ('lesoes-combinadas', 'Lesões combinadas', r'lesões combinadas', 'Várias lesões na mesma pessoa (queimaduras, feridas, fraturas, radiação) que se agravam umas às outras.'),
    ('medula-ossea', 'Medula óssea', r'medula óssea', 'Tecido no interior de vários ossos que funciona como «fábrica» das células do sangue. Não é a medula espinal.'),
    ('mutacao', 'Mutação', r'mutação', 'Alteração na sequência do ADN. Não significa, por si só, doença ou cancro.'),
    ('radicais-livres', 'Radicais livres', r'radicais livres', 'Partículas muito reativas que se podem formar quando a radiação atinge a água da célula. Podem danificar o ADN.'),
    ('apoptose', 'Apoptose', r'apoptose', 'Morte celular regulada, como um processo de desmontagem.'),
    ('metastase', 'Metástase', r'metástase', 'Novo foco de cancro, formado por células que viajaram pelo sangue ou pelos vasos linfáticos para outra parte do corpo.'),
    ('gameta', 'Gâmeta', r'gâmeta', 'Célula reprodutora: um óvulo ou um espermatozoide.'),
    ('hibakusha', 'Hibakusha', r'hibakusha', 'Termo japonês usado para as pessoas afetadas pelos bombardeamentos atómicos.'),
    ('pspt', 'Perturbação de stress pós-traumático', r'perturbação de stress pós-traumático', 'Perturbação que pode surgir depois de uma experiência extremamente traumática: é como se o alarme do corpo continuasse a disparar quando o perigo já passou.'),
]

# Imagens que acompanham algumas definições.
GLOSS_IMAGES = {
    'queloide': ('<img class="gloss-img" src="assets/imagens/07-sobreviventes/queloides-nara-292634.jpg" width="720" height="583" loading="lazy" '
                 'alt="Grande plano de pele com queloides: cicatrizes espessas e elevadas sobre queimaduras.">'
                 '<small class="gloss-credit">Queloides sobre queimaduras, Hiroxima. U.S. National Archives (292634) · domínio público · '
                 '<a href="https://commons.wikimedia.org/wiki/File:Effects_of_atomic_heat_and_radiation_on_humans._Japan_-_NARA_-_292634.jpg" target="_blank" rel="noopener">Fonte ↗</a></small>'),
}

SKIP_P = ('eyebrow', 'kicker', 'checkpoint', 'quiz', 'option', 'sr-only', 'work-time')


def _sort_key(term):
    import unicodedata
    return ''.join(c for c in unicodedata.normalize('NFD', term.lower()) if unicodedata.category(c) != 'Mn')


def _link_first(inner, pattern, gid, term, definition):
    """Liga a primeira ocorrência do termo no texto do parágrafo (fora de ligações e botões)."""
    import re
    parts = re.split(r'(<[^>]+>)', inner)
    depth = 0  # dentro de <a> ou <button>
    for k, part in enumerate(parts):
        if part.startswith('<'):
            tag = re.match(r'</?\s*([a-zA-Z]+)', part)
            if tag and tag.group(1).lower() in ('a', 'button'):
                depth += -1 if part.startswith('</') else 1
            continue
        if depth:
            continue
        m = re.search(r'(?<![\wÀ-ÿ])(' + pattern + r')(?![\wÀ-ÿ])', part, re.I)
        if m:
            word = m.group(1)
            pop = (f'<button type="button" class="gloss" popovertarget="gp-{gid}">{word}</button>'
                   f'<span popover id="gp-{gid}" class="gloss-pop" role="note"><b>{e(term)}</b> {e(definition)} '
                   + GLOSS_IMAGES.get(gid, '') +
                   f'<a href="#g-{gid}">Ver no glossário</a></span>')
            parts[k] = part[:m.start()] + pop + part[m.end():]
            return ''.join(parts), True
    return inner, False


def apply_glossary(page):
    import re
    # 1. Glossário completo, por ordem alfabética, com âncoras.
    items = sorted(GLOSSARY, key=lambda g: _sort_key(g[1]))
    dl = '<dl>' + ''.join(f'<div id="g-{gid}"><dt>{e(term)}</dt><dd>{e(d)}</dd></div>' for gid, term, _, d in items) + '</dl>'
    g = page.index('id="glossario"')
    a, b = page.index('<dl>', g), page.index('</dl>', g) + 5
    page = page[:a] + dl + page[b:]
    # 2. Primeira ocorrência de cada termo no texto corrido, a partir do contexto histórico.
    start, end = page.index('id="contexto"'), page.index('id="glossario"')
    body = page[start:end]
    todo = list(GLOSSARY)
    out, pos = [], 0
    for m in re.finditer(r'(<p(?:\s[^>]*)?>)(.*?)(</p>)', body, re.S):
        out.append(body[pos:m.start()]); pos = m.end()
        opening, inner = m.group(1), m.group(2)
        cls = re.search(r'class="([^"]*)"', opening)
        before = body[max(0, m.start() - 4000):m.start()]
        inside_quiz = before.rfind('class="checkpoint"') > before.rfind('</section>')
        if (cls and any(s in cls.group(1) for s in SKIP_P)) or inside_quiz:
            out.append(m.group(0)); continue
        for item in list(todo):
            inner, done = _link_first(inner, item[2], item[0], item[1], item[3])
            if done:
                todo.remove(item)
        out.append(opening + inner + m.group(3))
    out.append(body[pos:])
    page = page[:start] + ''.join(out) + page[end:]
    missing = [t[1] for t in todo]
    if missing:
        print('glossário: sem ocorrência no texto ->', ', '.join(missing))
    return page


# ---------------------------------------------------------------------------
# Blocos mais leves: notas técnicas passam para «Saber mais»; sai uma lista repetida.
def more(summary, body):
    return f'<details class="more-note"><summary>{summary} <span aria-hidden="true">+</span></summary>{body}</details>'


LIGHTER = [
    # Gráfico da leucemia: a nota estatística do último grupo.
    ('<p class="rad-note">No grupo acima de 2 Gy, o excesso estimado (28) ultrapassa ligeiramente as mortes observadas (25): é uma estimativa estatística com incerteza, apresentada pela RERF como 100%. Na dose mais baixa, apenas cerca de 6% das mortes por leucemia são atribuídas à radiação.</p>',
     more('Porque é que o último grupo diz 100%?',
          '<p>No grupo acima de 2 Gy, o excesso estimado (28) ultrapassa ligeiramente as mortes observadas (25): é uma estimativa estatística com incerteza, apresentada pela RERF como 100%. Na dose mais baixa, apenas cerca de 6% das mortes por leucemia são atribuídas à radiação.</p>')),
    # Limites do estudo.
    ('<p class="evidence-context"><strong>O estudo também tem limites.</strong> O acompanhamento começou em 1950: não inclui no grupo as pessoas que morreram antes. As doses são reconstruídas com informação sobre o local e a proteção, e têm incerteza. Por isso, estes resultados não substituem as estimativas de mortes de 1945.</p>',
     more('Os limites do estudo',
          '<p>O acompanhamento começou em 1950: não inclui no grupo as pessoas que morreram antes. As doses são reconstruídas com informação sobre o local e a proteção, e têm incerteza. Por isso, estes resultados não substituem as estimativas de mortes de 1945.</p>')),
    # SAR: a caixa repetia a lista dos três tipos de células que está logo acima.
    ('<section><h4>Uma «fábrica» dentro dos ossos</h4><p>Glóbulos brancos: defesa. Plaquetas: coagulação. Glóbulos vermelhos: transporte de oxigénio. Medula óssea não é medula espinal.</p></section>',
     '<p class="rad-note">Medula óssea não é medula espinal.</p>'),
    # SAR: o limite extremo — a ressalva passa para «Saber mais».
    ('Podem surgir confusão, convulsões e colapso circulatório, com morte rápida. Esta é uma descrição clínica geral de exposições extremas. Não permite contar quantas vítimas de 1945 tiveram este quadro, nem separar, em cada morte rápida, o peso da radiação, do calor e dos traumatismos.</p>',
     'Podem surgir confusão, convulsões e colapso circulatório, com morte rápida.</p>'
     + more('O que isto não permite saber',
            '<p>Esta é uma descrição clínica geral de exposições extremas. Não permite contar quantas vítimas de 1945 tiveram este quadro, nem separar, em cada morte rápida, o peso da radiação, do calor e dos traumatismos.</p>')),
]


def apply_lighter(page):
    for old, new in LIGHTER:
        assert page.count(old) == 1, old[:60]
        page = page.replace(old, new, 1)
    return page
