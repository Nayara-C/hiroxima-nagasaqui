# -*- coding: utf-8 -*-
"""Ajustes pedidos pela autora (10 dez. 2026): animações ao lado de textos, cortes e assinatura no fim.

Chamado em reorganizacao.finish(), depois das perguntas e antes de juntar os estilos.
As animações respeitam o botão «Movimento» e a opção do sistema «reduzir movimento»:
nesses casos mostram logo o estado final, sem se mexer.
"""
import re

REPLAY = '<button type="button" class="anim-replay">↺ Repetir animação</button>'

# ---------------------------------------------------------------------------
# 1. A explosão: bola de fogo a crescer, com os valores ao lado (todos já estão no texto).
FIREBALL = '''<figure class="anim-fig anim-once fireball-fig">
<svg viewBox="0 0 360 300" role="img" aria-label="Animação: a bomba explode a cerca de 600 metros de altura; em menos de um segundo forma-se uma bola de fogo; a onda de choque espalha-se depois pelo solo.">
<defs>
 <radialGradient id="fbCore"><stop offset="0" stop-color="#fffbe8"/><stop offset=".45" stop-color="#ffd27a"/><stop offset=".8" stop-color="#e8742f"/><stop offset="1" stop-color="#a9401d"/></radialGradient>
 <radialGradient id="fbGlow"><stop offset="0" stop-color="#f2b47f" stop-opacity=".55"/><stop offset="1" stop-color="#f2b47f" stop-opacity="0"/></radialGradient>
</defs>
<g class="fb-city" fill="#3a3d3a">
 <rect x="20" y="236" width="26" height="26"/><rect x="50" y="244" width="18" height="18"/><rect x="72" y="230" width="22" height="32"/><rect x="98" y="242" width="30" height="20"/>
 <rect x="232" y="240" width="28" height="22"/><rect x="264" y="228" width="20" height="34"/><rect x="288" y="244" width="24" height="18"/><rect x="316" y="236" width="24" height="26"/>
</g>
<line x1="10" y1="262" x2="350" y2="262" stroke="#7b7d76" stroke-width="2"/>
<g class="fb-height"><line x1="180" y1="98" x2="180" y2="258" stroke="#c4c1b7" stroke-width="1.2" stroke-dasharray="5 6"/>
 <text x="190" y="186" fill="#d8d4ca" font-size="13" font-family="IBM Plex Mono, monospace">≈ 600 m</text></g>
<g class="fb-rays" stroke="#f2b47f" stroke-width="2" stroke-linecap="round" opacity=".8">
 <line x1="150" y1="120" x2="60" y2="226"/><line x1="165" y1="128" x2="120" y2="230"/><line x1="195" y1="128" x2="240" y2="230"/><line x1="210" y1="120" x2="300" y2="226"/>
</g>
<ellipse class="fb-shock" cx="180" cy="262" rx="160" ry="14" fill="none" stroke="#eaa66e" stroke-width="2.5"/>
<circle class="fb-glow" cx="180" cy="90" r="78" fill="url(#fbGlow)"/>
<circle class="fb-ball" cx="180" cy="90" r="40" fill="url(#fbCore)"/>
</svg>
<dl class="fb-values">
 <div class="fbv1"><dt>≈ 600 m</dt><dd>altura da explosão</dd></div>
 <div class="fbv2"><dt>&lt; 1 s</dt><dd>para se formar a bola de fogo</dd></div>
 <div class="fbv3"><dt>≈ 7000 °C</dt><dd>à superfície da bola de fogo</dd></div>
 <div class="fbv4"><dt>3000–4000 °C</dt><dd>no solo, por baixo da explosão</dd></div>
 <div class="fbv5"><dt>≈ 2 s</dt><dd>para a onda de choque chegar a 1 km</dd></div>
</dl>''' + REPLAY + '</figure>'

# ---------------------------------------------------------------------------
# 2. A célula: membrana, núcleo com ADN, mitocôndrias e ribossomas.
CELL = '''<figure class="anim-fig anim-loop cell-fig">
<svg viewBox="0 0 340 270" role="img" aria-label="Animação de uma célula: a membrana envolve o citoplasma; o núcleo guarda o ADN; as mitocôndrias e os ribossomas trabalham no citoplasma.">
<g class="cl-body">
 <ellipse cx="160" cy="138" rx="138" ry="104" fill="#24403a" stroke="#9fc7b5" stroke-width="3"/>
 <path d="M70 92 q30 -12 60 0 t60 0" fill="none" stroke="#5f8f80" stroke-width="2" opacity=".7"/>
 <path d="M80 190 q30 12 60 0 t60 0" fill="none" stroke="#5f8f80" stroke-width="2" opacity=".7"/>
 <g class="cl-mito"><ellipse cx="236" cy="104" rx="28" ry="13" fill="#b8745a" stroke="#efb398" stroke-width="1.5"/><path d="M214 104 q6 -8 11 0 t11 0 t11 0 t11 0" fill="none" stroke="#f2d0bb" stroke-width="1.4"/></g>
 <g class="cl-mito cl-mito2"><ellipse cx="96" cy="176" rx="24" ry="11" fill="#b8745a" stroke="#efb398" stroke-width="1.5"/><path d="M78 176 q5 -7 9 0 t9 0 t9 0 t9 0" fill="none" stroke="#f2d0bb" stroke-width="1.4"/></g>
 <g class="cl-ribo" fill="#eaa66e"><circle cx="110" cy="96" r="3"/><circle cx="124" cy="88" r="3"/><circle cx="214" cy="186" r="3"/><circle cx="230" cy="176" r="3"/><circle cx="250" cy="160" r="3"/><circle cx="74" cy="134" r="3"/><circle cx="244" cy="136" r="3"/></g>
 <circle cx="160" cy="138" r="50" fill="#3d3550" stroke="#c9b3cf" stroke-width="2.5"/>
 <g class="cl-dna" fill="none" stroke-width="2.6" stroke-linecap="round">
  <path class="cl-s1" d="M128 138 q8 -16 16 0 t16 0 t16 0 t16 0" stroke="#f1d5a2"/>
  <path class="cl-s2" d="M128 138 q8 16 16 0 t16 0 t16 0 t16 0" stroke="#88c0d0"/>
 </g>
</g>
<g class="cl-labels" font-family="Source Sans 3, sans-serif" font-size="12.5" fill="#ece7dd">
 <line x1="160" y1="88" x2="160" y2="22" stroke="#c4c1b7"/><text x="160" y="16" text-anchor="middle">Núcleo — guarda o ADN</text>
 <line x1="262" y1="104" x2="318" y2="70" stroke="#c4c1b7"/><text x="336" y="62" text-anchor="end">Mitocôndria</text>
 <line x1="230" y1="176" x2="300" y2="230" stroke="#c4c1b7"/><text x="336" y="246" text-anchor="end">Ribossomas</text>
 <line x1="28" y1="150" x2="8" y2="214" stroke="#c4c1b7"/><text x="4" y="232">Membrana</text>
</g>
</svg></figure>'''

# ---------------------------------------------------------------------------
# 3. Da instrução à proteína: o ribossoma lê o ARN e junta aminoácidos.
PROTEIN = '''<figure class="anim-fig anim-loop protein-fig">
<svg viewBox="0 0 360 240" role="img" aria-label="Animação: o ribossoma percorre o ARN mensageiro, lê as letras três a três e junta aminoácidos numa cadeia, que forma uma proteína.">
<clipPath id="pfClip"><rect x="0" y="150" width="360" height="40"/></clipPath>
<g clip-path="url(#pfClip)"><g class="pf-mrna">
 <line x1="-360" y1="170" x2="720" y2="170" stroke="#88c0d0" stroke-width="3"/>
 <g font-family="IBM Plex Mono, monospace" font-size="14" fill="#cfe6ee" text-anchor="middle">
  <text x="-330" y="186">A</text><text x="-300" y="186">U</text><text x="-270" y="186">G</text><text x="-240" y="186">G</text><text x="-210" y="186">C</text><text x="-180" y="186">U</text><text x="-150" y="186">A</text><text x="-120" y="186">A</text><text x="-90" y="186">G</text><text x="-60" y="186">U</text><text x="-30" y="186">C</text><text x="0" y="186">C</text>
  <text x="30" y="186">A</text><text x="60" y="186">U</text><text x="90" y="186">G</text><text x="120" y="186">G</text><text x="150" y="186">C</text><text x="180" y="186">U</text><text x="210" y="186">A</text><text x="240" y="186">A</text><text x="270" y="186">G</text><text x="300" y="186">U</text><text x="330" y="186">C</text><text x="360" y="186">C</text>
  <text x="390" y="186">A</text><text x="420" y="186">U</text><text x="450" y="186">G</text><text x="480" y="186">G</text><text x="510" y="186">C</text><text x="540" y="186">U</text><text x="570" y="186">A</text><text x="600" y="186">A</text><text x="630" y="186">G</text><text x="660" y="186">U</text><text x="690" y="186">C</text><text x="720" y="186">C</text>
 </g></g></g>
<g class="pf-chain">
 <path d="M180 112 C150 92 130 70 100 62 S50 50 30 30" fill="none" stroke="#7b7d76" stroke-width="2" stroke-dasharray="3 4"/>
 <circle class="pf-aa a1" cx="180" cy="112" r="11" fill="#e8742f"/>
 <circle class="pf-aa a2" cx="158" cy="94" r="11" fill="#c9b3cf"/>
 <circle class="pf-aa a3" cx="134" cy="76" r="11" fill="#9fc7b5"/>
 <circle class="pf-aa a4" cx="108" cy="64" r="11" fill="#f1d5a2"/>
 <circle class="pf-aa a5" cx="80" cy="56" r="11" fill="#88c0d0"/>
 <circle class="pf-aa a6" cx="54" cy="44" r="11" fill="#eaa66e"/>
</g>
<g class="pf-ribo">
 <ellipse cx="180" cy="140" rx="52" ry="30" fill="#5b4a6b" stroke="#c9b3cf" stroke-width="2"/>
 <ellipse cx="180" cy="186" rx="46" ry="16" fill="#4a3c58" stroke="#c9b3cf" stroke-width="2" opacity=".92"/>
 <rect class="pf-read" x="165" y="160" width="30" height="34" rx="4" fill="none" stroke="#ffd27a" stroke-width="2"/>
</g>
<g font-family="Source Sans 3, sans-serif" font-size="12.5" fill="#ece7dd">
 <text x="236" y="134">Ribossoma</text>
 <text x="12" y="228">ARN mensageiro (cópia da instrução)</text>
 <text x="12" y="16">Cadeia de aminoácidos → proteína</text>
</g>
</svg></figure>'''

# ---------------------------------------------------------------------------
# 4. A discriminação: as pessoas afastam-se de uma e cochicham.
def person(x, y, cls, fill):
    return (f'<g class="{cls}"><g transform="translate({x} {y})"><circle cx="0" cy="-34" r="11" fill="{fill}"/>'
            f'<path d="M-15 12 v-22 q0 -12 15 -12 q15 0 15 12 v22 z" fill="{fill}"/></g></g>')


WHISPER = '''<figure class="anim-fig anim-once crowd-fig">
<svg viewBox="0 0 360 200" role="img" aria-label="Animação: várias pessoas afastam-se de uma sobrevivente e cochicham entre si.">
<line x1="10" y1="168" x2="350" y2="168" stroke="#b9b5aa" stroke-width="2"/>
<circle class="cr-halo" cx="180" cy="132" r="40" fill="#b8572a" opacity=".1"/>
''' + person(180, 156, 'cr-center', '#b8572a') + person(100, 156, 'cr-p cr-l1', '#6f716b') + person(58, 156, 'cr-p cr-l2', '#8d8f88') \
    + person(260, 156, 'cr-p cr-r1', '#6f716b') + person(302, 156, 'cr-p cr-r2', '#8d8f88') + '''
<g class="cr-bubble cr-b1" font-family="Source Sans 3, sans-serif"><rect x="57" y="52" width="44" height="24" rx="12" fill="#fff" stroke="#b9b5aa"/><path d="M75 76 l4 8 l4 -8z" fill="#fff"/><text x="79" y="69" text-anchor="middle" font-size="16" fill="#191b1a">…</text></g>
<g class="cr-bubble cr-b2" font-family="Source Sans 3, sans-serif"><rect x="259" y="52" width="44" height="24" rx="12" fill="#fff" stroke="#b9b5aa"/><path d="M285 76 l-4 8 l-4 -8z" fill="#fff"/><text x="281" y="69" text-anchor="middle" font-size="16" fill="#191b1a">…</text></g>
</svg>''' + REPLAY + '</figure>'


def split(text_html, figure, cls=''):
    return f'<div class="anim-split {cls}"><div class="anim-text">{text_html}</div>{figure}</div>'


def apply_adjustments(page):
    # Animação da explosão ao lado do texto de abertura do exterior.
    m = re.search(r'<p class="rad-intro">A bomba explodiu a cerca de 600 metros.*?</p>', page, re.S)
    page = page.replace(m.group(0), split(m.group(0), FIREBALL, 'split-fireball'), 1)

    # Célula ao lado de «Para perceber os danos, temos de conhecer a célula.»
    m = re.search(r'<div class="cell-bridge">(.*?)</div>', page, re.S)
    page = page.replace(m.group(0), '<div class="cell-bridge">' + split(m.group(1), CELL, 'split-cell') + '</div>', 1)

    # Proteína ao lado dos três parágrafos sobre bases, genes e proteínas.
    m = re.search(r'<p>As bases são como as letras de um abecedário.*?funcionamento da célula\.</p>', page, re.S)
    page = page.replace(m.group(0), split(m.group(0), PROTEIN, 'split-protein'), 1)

    # Pessoas a afastarem-se ao lado do texto sobre os hibakusha.
    m = re.search(r'(<div class="discrimination-body">)(<h3>Os hibakusha</h3>.*?desinformação\.</p>)', page, re.S)
    page = page.replace(m.group(0), m.group(1) + split(m.group(2), WHISPER, 'split-crowd'), 1)

    # Sai a legenda dos tipos de evidência (as etiquetas continuam em cada afirmação).
    page, n = re.subn(r'<div class="ev-legend">.*?</div>', '', page, count=1, flags=re.S)
    assert n == 1
    # Sai a tabela «Ler o relato com o que aprendemos» e a nota «O limite do relato».
    page, n = re.subn(r'<div class="source-reading">.*?<a class="evidence-link" href="#ref-103457c99d">.*?</a></div>', '', page, count=1, flags=re.S)
    assert n == 1
    page, n = re.subn(r'\s*<p class="evidence-context"><strong>O limite do relato\.</strong>.*?</p>', '', page, count=1, flags=re.S)
    assert n == 1

    # Assinatura do trabalho: sai da conclusão e passa para o fim da página.
    m = re.search(r'<p class="work-identity">.*?</p>', page, re.S)
    page = page.replace(m.group(0), '', 1)
    i = page.rindex('<div class="footer-bottom">')
    page = page[:i] + '<div class="site-signature">' + m.group(0) + '</div>' + page[i:]

    # Texto de entrada «Por baixo da superfície» maior.
    old = '<article class="journey-step" data-step="0"><div><p class="rad-kicker">Atravessar a pele</p>'
    assert page.count(old) == 1
    page = page.replace(old, '<article class="journey-step journey-lead" data-step="0"><div><p class="rad-kicker">Atravessar a pele</p>', 1)

    from introducao import apply_intro
    page = apply_intro(page)
    from mapa import apply_map
    page = apply_map(page)
    from conclusao import apply_conclusion
    page = apply_conclusion(page)
    page = page.replace('src="site/app.js"', 'src="site/app.js?v=3"', 1)
    page = page.replace('</head>', '<link rel="stylesheet" href="site/ajustes.css?v=8"><script src="site/ajustes.js?v=6" defer></script></head>', 1)
    from revisao import apply_revision
    page = apply_revision(page)
    return page
