# -*- coding: utf-8 -*-
"""Versão reorganizada — nova ordem do trabalho, pedida pela Nayara.

1. A abertura passa a ser a animação do bombardeamento (começa sozinha, sem som;
   o botão «Ligar som» ativa o áudio). O vídeo do teste Grable sai.
2. A parte do corpo segue uma linha do exterior para o interior:
   camada 1 — o exterior (calor, queimaduras, pessoas desaparecidas, sombra, destroços, fogo);
   camada 2 — por baixo da pele (vias respiratórias, lesões internas, músculos e ossos, lesões combinadas);
   camada 3 — a radiação: SAR (incluindo os sinais visíveis no exterior do corpo);
   camada 4 — as células: ADN, mutações, cancro, estudos, fertilidade;
   fecho     — porque é que alguém podia parecer melhorar e voltar a adoecer (+ o tempo dos efeitos);
   camada 5 — a mente: consequências psicológicas, Hiroko Nagaki, discriminação.
3. A secção da distância ao hipocentro (círculos) sai; as distâncias passam para o texto.

Corre dentro de build.py: reorganize() antes da bibliografia (para as fontes novas
serem numeradas) e finish() no fim.
"""
import re
from editorial import block
from melhorias import cite
import melhorias

LAYERS = ['O exterior do corpo', 'Por baixo da pele', 'O sangue e os tecidos', 'As células', 'A mente e a vida']


def rep(page, old, new, count=1):
    n = page.count(old)
    if n != count:
        raise ValueError(f'Âncora encontrada {n} vezes (esperado {count}): {old[:120]}')
    return page.replace(old, new)


def take(page, pattern):
    """Tira do texto o elemento que contém `pattern` na etiqueta de abertura."""
    i = page.index(pattern)
    i = page.rfind('<', 0, i + 1)
    tag = re.match(r'<(\w+)', page[i:]).group(1)
    html = block(page, i, tag)
    return page[:i] + page[i + len(html):], html


def layer_card(n, hint):
    dots = ''.join(f'<i class="{"on" if k == n else ("done" if k < n else "")}"></i>' for k in range(1, len(LAYERS) + 1))
    return (f'<div class="thread-card layer-card"><p class="thread-meta"><span>DO EXTERIOR PARA O INTERIOR · CAMADA {n} DE {len(LAYERS)}</span>'
            f'<span class="thread-dots" aria-hidden="true">{dots}</span></p><p class="thread-q">{LAYERS[n-1]}</p><p class="thread-hint">{hint}</p></div>')


def strip_threads(html):
    html = re.sub(r'<div class="thread-card">.*?<p class="thread-hint">.*?</p></div>', '', html, flags=re.S)
    html = re.sub(r'<a class="km-tag" href="#quilometros">.*?</a>', '', html, flags=re.S)
    html = re.sub(r'<div class="rad-wrap km-tag-wrap">\s*</div>', '', html)
    return html


# ---------------------------------------------------------------------------
# 1. Abertura
# ---------------------------------------------------------------------------
def opening(page):
    i = page.index('<section class="film-opening" id="inicio"')
    old = block(page, i, 'section')
    new = ('<section class="film-opening opening-animation" id="inicio" aria-label="Abertura: animação do bombardeamento de Hiroxima">'
           '<h1 class="sr-only">Hiroxima e Nagasáqui — Como chegámos aqui?</h1>'
           '<video id="opening-film" muted playsinline preload="auto" tabindex="0" '
           'aria-description="Prima Enter para reproduzir ou pausar. Pode avançar na página para continuar." '
           'poster="assets/videos/bombardeamento/bombardeamento-poster.jpg" aria-label="Animação ilustrativa do bombardeamento de Hiroxima">'
           '<source src="assets/videos/bombardeamento/bombardeamento.mp4" type="video/mp4">'
           'O navegador não suporta vídeo. Continua para o contexto histórico.</video>'
           '<button type="button" class="opening-sound" aria-pressed="false"><span aria-hidden="true">♪</span> <b>Ligar som</b></button>'
           '<p class="opening-note">Animação ilustrativa — não são imagens de arquivo.</p></section>')
    page = page.replace(old, new, 1)
    # A animação deixa de aparecer antes da parte do corpo.
    page, _ = take(page, '<section class="bomb-film" id="bombardeamento"')
    return page


# ---------------------------------------------------------------------------
# 2. Textos novos da parte do corpo
# ---------------------------------------------------------------------------
RERF_BRIEF = 'https://www.rerf.or.jp/uploads/2017/09/briefdescript_e.pdf'
RERF_HALF = 'https://www.rerf.or.jp/en/programs/roadmap_e/health_effects-en/early-en/death_en/'
SHADOW = 'https://www.hiroshimapeacemedia.jp/?p=120719'
EPILATION = 'https://www.genken.nagasaki-u.ac.jp/abomb/epilation_e.html'
NPS_HIBAKUSHA = 'https://home.nps.gov/mapr/learn/historyculture/atomic-bomb-survivors.htm'
CDC_ARS = 'https://www.cdc.gov/radiation-emergencies/hcp/clinical-guidance/ars.html'
COMMONS = 'https://commons.wikimedia.org/wiki/File:'


def sensitive(n, src, w, h, alt, label, caption, commons_file):
    """Fotografia de ferida, escondida até a pessoa decidir vê-la (como as do resto do site)."""
    return (f'<figure class="ext-photo"><p class="photo-label">{label}</p><div class="sensitive-photo">'
            f'<button type="button" class="photo-reveal" aria-expanded="false" aria-controls="ext-photo-{n}">Mostrar fotografia</button>'
            f'<div id="ext-photo-{n}" hidden><img src="assets/imagens/07-sobreviventes/{src}" width="{w}" height="{h}" loading="lazy" alt="{alt}"></div></div>'
            f'<figcaption>{caption} <a class="rad-source" href="{COMMONS}{commons_file}">Fonte e licença ↗</a></figcaption></figure>')


# Fichas Commons das fotografias novas: título próprio na bibliografia (em vez do nome genérico «Fonte e licença»).
PHOTO_REFS = {
    'Victim_of_Atomic_Bomb_003.jpg': ('Kikuchi Shunkichi (Wikimedia Commons)', 'Toyoko Kugata, queimaduras no rosto e no braço, outubro de 1945 — ficha e licença', '1945'),
    'Human_Shadow_Etched_Position_-_shadow.jpg': ('U.S. National Archives (Wikimedia Commons)', 'A sombra nos degraus do Banco Sumitomo, 342-USAF-11077 — ficha e licença', '1946'),
    "An_infant_injured_by_the_blast_receiving_treatment_-_in_front_of_Michino'o_station,_Nagasaki_City_-_after_1500_10_August_1945_-_Yamahata_Yōsuke.png": ('Yamahata Yōsuke (Wikimedia Commons)', 'Um bebé ferido pela explosão, Nagasáqui, 10 de agosto de 1945 — ficha e licença', '1945'),
    'A_victim_of_atomic_bombing_with_burn_on_whole_back_-_Hiroshima_-_late_August_1945.png': ('Wikimedia Commons', 'Vítima com queimaduras em todas as costas, Hiroxima, agosto de 1945 — ficha e licença', '1945'),
    'A_girl_losing_her_hair_due_to_the_exposure_to_radioactivity.png': ('Matsumoto Eiichi (Wikimedia Commons)', 'Menina que perdeu o cabelo por causa da radiação, setembro de 1945 — ficha e licença', '1945'),
    "A_victim_of_the_American_atomic_bombing_to_Hiroshima_with_hair_loss_and_punctate_bleed_-_August_1945_-_Kimura_Gon'ichi.png": ("Kimura Gon'ichi (Wikimedia Commons)", 'Vítima de Hiroxima com queda de cabelo e manchas de hemorragia, agosto de 1945 — ficha e licença', '1945'),
    'Fluoroscopy_burn.jpg': ('L. K. Wagner; Vlietstra et al. (Wikimedia Commons)', 'Lesões da pele causadas por raios X em procedimentos médicos — ficha e licença (CC BY-SA 3.0)', '2012'),
}


def register_photo_refs():
    for f, (author, title, date) in PHOTO_REFS.items():
        url = COMMONS + f
        melhorias.REFS[url] = (author, title, None, date, 'inglês')
        melhorias.PHOTO_SOURCES.add(url)


def sign_photo(src, w, h, alt, caption, commons_file):
    """Fotografia de um sinal da radiação à superfície (não mostra feridas abertas, por isso não fica escondida)."""
    return (f'<figure class="sign-photo"><img src="assets/imagens/07-sobreviventes/{src}" width="{w}" height="{h}" loading="lazy" alt="{alt}">'
            f'<figcaption>{caption} <a class="rad-source" href="{COMMONS}{commons_file}">Fonte e licença ↗</a></figcaption></figure>')


def exterior(survivors, skin_strip, remm_source):
    # A fotografia do quimono passa para junto das queimaduras de clarão; Taniguchi fica no fim, com os queloides.
    kimono = re.search(r'<article><h4>O calor deixou um padrão\.</h4>.*?</article>', survivors, re.S).group(0)
    survivors = survivors.replace(kimono, '', 1)
    kimono_fig = re.search(r'<figure>.*?</figure>', kimono, re.S).group(0)
    kimono_fig = kimono_fig.replace('<figure>', '<figure class="ext-photo"><p class="photo-label">O padrão do quimono</p>', 1)
    kimono_fig = kimono_fig.replace('</figcaption>', ' <a class="rad-source" href="https://catalog.archives.gov/id/519686">Registo dos National Archives ↗</a></figcaption>', 1)
    kimono_fig = kimono_fig.replace('<figcaption>', '<figcaption>As zonas escuras do quimono absorveram mais calor e queimaram a pele por baixo; as zonas claras protegeram-na. ', 1)
    survivors = survivors.replace('<h3>O que ficou nos corpos.</h3><p class="sensitive-notice">As fotografias seguintes são registos de queimaduras graves. Podes escolher se queres vê-las.</p>',
                                  '<h3>Meses depois: o que ficou nos corpos.</h3><p class="sensitive-notice">Um registo de queimaduras graves, feito cinco meses depois. Podes escolher se o queres ver.</p>')

    face = sensitive(1, 'queimaduras-rosto-kugata-1945.jpg', 632, 729,
                     'Toyoko Kugata, de 22 anos, com queimaduras no rosto e no braço, a ser tratada no Hospital da Cruz Vermelha de Hiroxima',
                     'Queimaduras no rosto e no braço',
                     'Toyoko Kugata, 22 anos, recebe tratamento no Hospital da Cruz Vermelha de Hiroxima, 6 de outubro de 1945. As queimaduras estão no lado do corpo que ficou virado para a explosão. Fotografia de Kikuchi Shunkichi · domínio público segundo a ficha Commons.',
                     'Victim_of_Atomic_Bomb_003.jpg')
    shadow = (
        '<figure class="shadow-figure" id="sombra">'
        '<img src="assets/imagens/07-sobreviventes/sombra-degraus-sumitomo-1946.jpg" width="1123" height="829" loading="lazy" '
        'alt="Degraus de granito à entrada do Banco Sumitomo, em Hiroxima, com uma mancha escura onde uma pessoa estava sentada no momento da explosão">'
        '<figcaption><b>A sombra nos degraus.</b> Uma pessoa estava sentada nos degraus de pedra do Banco Sumitomo, à espera que o banco abrisse, '
        'a cerca de 260 m do hipocentro. O clarão desbotou a pedra à sua volta; o corpo protegeu a parte que ficou por trás e deixou uma sombra escura. '
        'Em 1971, os degraus foram levados para o Museu Memorial da Paz de Hiroxima, onde a sombra continua a desvanecer-se. '
        + cite(SHADOW, 'Hiroshima Peace Media Center — a sombra humana nos degraus do Banco Sumitomo') +
        '<span class="shadow-credit">Fotograma do filme militar americano «Flash Burn and Shadow Detail», 1946 · U.S. National Archives, 342-USAF-11077 · domínio público.</span>'
        '<a class="rad-source" href="https://commons.wikimedia.org/wiki/File:Human_Shadow_Etched_Position_-_shadow.jpg">Fonte e licença ↗</a></figcaption></figure>')
    blast = sensitive(2, 'bebe-ferido-explosao-nagasaki-1945.jpg', 766, 1100,
                      'Um bebé ferido pela explosão é tratado por socorristas em frente à estação de Michino-o, em Nagasáqui, ao colo da mãe',
                      'Um bebé ferido pela explosão',
                      'Em frente à estação de Michino-o, em Nagasáqui, um bebé ferido pela explosão recebe tratamento ao colo da mãe, na tarde de 10 de agosto de 1945, o dia seguinte. Fotografia de Yamahata Yōsuke · domínio público segundo a ficha Commons.',
                      "An_infant_injured_by_the_blast_receiving_treatment_-_in_front_of_Michino'o_station,_Nagasaki_City_-_after_1500_10_August_1945_-_Yamahata_Yōsuke.png")
    back = sensitive(3, 'queimaduras-costas-hiroxima-1945.jpg', 1100, 794,
                     'Uma vítima deitada, com queimaduras extensas em todas as costas, em Hiroxima, no fim de agosto de 1945',
                     'Queimaduras em todas as costas',
                     'Uma vítima com queimaduras em toda a extensão das costas, Hiroxima, fim de agosto de 1945. O registo não indica se as queimaduras foram causadas pelo clarão ou pelas chamas: muitas pessoas sofreram as duas. Fotografia provavelmente da equipa fotográfica do Quartel-General Marítimo do Exército japonês · domínio público segundo a ficha Commons.',
                     'A_victim_of_atomic_bombing_with_burn_on_whole_back_-_Hiroshima_-_late_August_1945.png')

    seq = [
        ('0 s', 'O clarão e o calor', 'Queimaduras de clarão',
         'A luz e o calor chegaram primeiro, à velocidade da luz. Queimaram sobretudo a pele virada para a explosão e desprotegida: o rosto, as mãos, os braços. As roupas escuras absorviam mais calor do que as claras, e por isso algumas queimaduras reproduziam os padrões dos tecidos.',
         'Ao ar livre, as queimaduras eram mortais até cerca de 1,2 km; a pele exposta ainda queimava até cerca de 3,5 km.',
         '<div class="ext-photos">' + face + kimono_fig + '</div>'),
        ('0 s', 'Perto do centro', 'Pessoas que desapareceram',
         'Por baixo da explosão, o solo chegou a cerca de 3000 a 4000 °C. Diz-se muitas vezes que ali houve pessoas «vaporizadas». O que os registos mostram é igualmente terrível: muitos corpos ficaram carbonizados e muitas pessoas nunca foram encontradas nem identificadas. Em alguns lugares, ficou apenas uma sombra.',
         'O caso mais conhecido está a cerca de 260 m do hipocentro.', shadow),
        ('+ 1 a 10 s', 'A onda de choque', 'Destroços, vidros e quedas',
         'Segundos depois, uma onda de pressão e vento varreu a cidade: chegou a 1 km em cerca de 2 segundos. Projetou pessoas, derrubou casas e transformou vidros e pedaços de madeira em projéteis. Cortes profundos, feridas com vidros espetados na pele e hemorragias foram das lesões mais frequentes.',
         'As casas de madeira ficaram destruídas até cerca de 2 km; os vidros partidos feriam pessoas muito mais longe.',
         '<div class="ext-photos one">' + blast + '</div>'),
        ('minutos e horas', 'Os incêndios', 'Queimaduras pelas chamas',
         'O calor incendiou madeira, papel e tecidos, e as casas destruídas alimentaram o fogo. Quem tinha escapado ao clarão podia ser queimado pelas chamas — ou ficar preso nos escombros sem conseguir fugir. E o fumo leva-nos à camada seguinte: o que entra no corpo quando se respira.',
         'A madeira chegou a carbonizar até cerca de 3 km.',
         '<div class="ext-photos one">' + back + '</div>'),
    ]
    items = ''.join(
        f'<li class="ext-step"><span class="ext-time">{t}</span><div><p class="ext-kicker">{k}</p><h3>{h}</h3><p>{p}</p><p class="ext-reach">{r}</p>{ph}</div></li>'
        for t, k, h, p, r, ph in seq)
    return (
        '<section class="rad-wrap rad-block exterior-chapter" id="exterior">'
        '<p class="rad-kicker">8H15 · 6 DE AGOSTO DE 1945</p><h2>Primeiro, o exterior.<br><em>As feridas que se viam.</em></h2>'
        + layer_card(1, 'Começamos onde a explosão tocou primeiro: a superfície do corpo. Seguimos os perigos pela ordem em que chegaram.') +
        '<p class="rad-intro">A bomba explodiu a cerca de 600 metros de altura. Em menos de um segundo, formou-se uma bola de fogo com cerca de 7000 °C à superfície. '
        'O que aconteceu a cada pessoa dependia do lugar onde estava, do que a protegia — e da ordem em que os perigos a alcançaram.</p>'
        + cite(RERF_BRIEF, 'RERF — altura da explosão, temperaturas, onda de choque e alcances') +
        '<p class="sensitive-notice ext-notice">Cada ferida é acompanhada de fotografias reais de 1945. As que mostram feridas estão escondidas: podes escolher se as queres ver.</p>'
        f'<ol class="ext-sequence">{items}</ol>'
        + cite(RERF_HALF, 'RERF — distância a que morreu cerca de metade das pessoas') +
        '<div class="skin-panel"><div class="skin-panel-text"><p class="ext-kicker">Depois das queimaduras</p><h3>Quando a pele fecha.</h3>'
        '<p>As queimaduras não ficavam pela superfície. Uma queimadura extensa destrói a barreira que nos protege dos microrganismos e faz perder líquidos. '
        'Quando fecha, pode deixar cicatrizes espessas, os <strong>queloides</strong>.</p></div>' + skin_strip + '</div>'
        + survivors + remm_source + '</section>')

JOURNEY_TEXT = [
    ('<p class="rad-kicker">Luz e calor</p><h3>Da ferida visível<br>à célula invisível.</h3><p>O corpo que vemos é feito de tecidos; os tecidos são feitos de células. Vamos mudar de escala: da superfície lesada até às instruções que permitem às células funcionar e renovar-se.</p>',
     '<p class="rad-kicker">Atravessar a pele</p><h3>Por baixo da superfície.</h3><p>Já vimos o que o calor, os destroços e o fogo fizeram à pele. Agora vamos atravessá-la, camada a camada, e acompanhar o que podia acontecer por dentro: primeiro ao respirar, depois aos órgãos, aos músculos e aos ossos.</p>'),
    ('<p class="rad-kicker">Depois da queimadura</p><h3>A pele pode ficar marcada.</h3><p>Fechar uma ferida não significa recuperar exatamente a pele anterior.',
     '<p class="rad-kicker">Depois da queimadura</p><h3>A pele pode ficar marcada.</h3><p>Fechar uma ferida não significa recuperar exatamente a pele anterior. Em Hiroxima e Nagasáqui, cerca de quatro meses depois, surgiram sobre muitas queimaduras os queloides.'),
    ('<p class="rad-kicker">O fumo dos incêndios</p><h3>Respirar também fica em risco.</h3><p>A explosão também pode incendiar edifícios e outros materiais. Ao respirar o fumo',
     '<p class="rad-kicker">As vias respiratórias</p><h3>Respirar também fica em risco.</h3><p>A primeira porta para o interior do corpo é o ar. A cidade estava a arder: ao respirar o fumo e o ar quente'),
    ('<p class="rad-kicker">Onda de choque e destroços</p><h3>Nem todas as lesões se veem.</h3><p><strong>Cortes e hemorragias.</strong> Vidros e destroços podem penetrar no corpo e romper vasos sanguíneos. A perda de sangue pode ser externa ou ficar escondida no interior.<br><br><strong>Pressão sobre os órgãos.</strong>',
     '<p class="rad-kicker">Os órgãos</p><h3>Nem todas as lesões se veem.</h3><p><strong>Hemorragias escondidas.</strong> Os vidros e destroços que vimos à superfície podiam entrar fundo no corpo e romper vasos sanguíneos. A perda de sangue nem sempre se via: podia ficar escondida no interior.<br><br><strong>Pressão sobre os órgãos.</strong>'),
    ('<p class="rad-kicker">Lesões combinadas</p><h3>Uma ferida precisa de cicatrizar.</h3><p>Vimos que as lesões podiam agravar-se umas às outras. Agora seguimos a reparação por dentro: produzir novas células e reconstruir tecido exige que a informação celular possa ser lida e copiada. É essa ligação que nos leva ao ADN.</p>',
     '<p class="rad-kicker">Lesões combinadas</p><h3>Quando tudo se soma.</h3><p>Muitas vítimas não tinham uma só lesão: tinham queimaduras, feridas e fraturas ao mesmo tempo — e, perto do centro, também tinham recebido radiação. Chama-se a isto <strong>lesões combinadas</strong>. Cada lesão tornava as outras mais perigosas: uma queimadura abre a porta às infeções, uma fratura impede a fuga, a perda de sangue enfraquece o corpo. E para uma ferida cicatrizar, o corpo tem de produzir células novas. É exatamente isso que a radiação vem dificultar.</p>'),
    ('<p class="rad-kicker">Dentro dos tecidos</p><h3>Aproximamo-nos das células.</h3><p>Os tecidos são formados por células que trabalham em conjunto. Alguns precisam de substituir continuamente muitas células, como o revestimento do intestino e a pele. Se a radiação destruir as células responsáveis por essa renovação, o tecido deixa de conseguir repor o que perde. É por isso que a morte de células microscópicas pode acabar por afetar um órgão inteiro.</p>',
     '<p class="rad-kicker">Dentro dos tecidos</p><h3>Tecidos que nunca param.</h3><p>Os tecidos são formados por células que trabalham em conjunto. Alguns precisam de substituir continuamente muitas células: a pele, o revestimento do intestino, a medula óssea que fabrica o sangue. Se a radiação destruir as células responsáveis por essa renovação, o tecido deixa de conseguir repor o que perde. É aqui que entra o perigo que não se via.</p>'),
]


def journey(html):
    html = strip_threads(html)
    html = rep(html, '<p class="rad-kicker">DA SUPERFÍCIE AO ADN</p><h2 id="journey-title">Vamos entrar<br>no corpo humano.</h2>',
               '<p class="rad-kicker">DA PELE PARA DENTRO</p><h2 id="journey-title">Respirar, órgãos,<br>músculos e ossos.</h2>'
               + layer_card(2, 'Debaixo da pele estão as vias respiratórias, os órgãos, os músculos e os ossos. As lesões que aqui acontecem nem sempre se veem.'))
    for old, new in JOURNEY_TEXT:
        html = rep(html, old, new)
    # O último passo (o núcleo da célula) passa para o início da camada das células.
    html = re.sub(r'<article class="journey-step" data-step="3">.*?</article>', '', html, flags=re.S)
    return html


def radiation_chapter(exposure, black_rain, legend, dose, sar_heading, body_map, organ_grid, tissue_note, ars_source):
    outside = (
        '<section class="radiation-outside" id="radiacao-exterior"><p class="rad-kicker">E NO EXTERIOR DO CORPO?</p>'
        '<h3>A radiação também deixou sinais à vista.</h3>'
        '<p>A radiação atuava por dentro, mas alguns dos seus efeitos acabaram por aparecer à superfície — dias ou semanas depois, e não no instante da explosão:</p>'
        '<div class="outside-grid">'
        '<article><b>Queda de cabelo.</b> Em Nagasáqui, alguns sobreviventes perderam cabelo logo na primeira semana, a maioria na terceira. Era mais frequente perto do hipocentro e, na maioria, o cabelo voltou a crescer 12 a 14 semanas depois.' + sign_photo(
            'queda-cabelo-menina-1945.jpg', 665, 1100,
            'Uma menina de cabelo muito curto e ralo, sentada numa esteira, depois de perder o cabelo por causa da radiação',
            'Uma menina que perdeu o cabelo por causa da radiação, setembro de 1945. Fotografia de Matsumoto Eiichi · domínio público segundo a ficha Commons.',
            'A_girl_losing_her_hair_due_to_the_exposure_to_radioactivity.png') + '</article>'
        '<article><b>Manchas na pele.</b> Pequenas manchas vermelhas ou arroxeadas: hemorragias debaixo da pele, que surgiam muitas vezes ao mesmo tempo que a queda de cabelo. São um sinal de que faltavam plaquetas no sangue.' + sign_photo(
            'queda-cabelo-manchas-kimura-1945.jpg', 999, 1100,
            'Um jovem de cabeça baixa, quase sem cabelo, com pequenas manchas escuras na cabeça e no rosto',
            'Uma vítima de Hiroxima com queda de cabelo e pequenas manchas de hemorragia na pele (os pontos escuros na cabeça), agosto de 1945. Fotografia de Kimura Gon&#39;ichi · domínio público segundo a ficha Commons.',
            "A_victim_of_the_American_atomic_bombing_to_Hiroshima_with_hair_loss_and_punctate_bleed_-_August_1945_-_Kimura_Gon'ichi.png") + '</article>'
        '<article><b>Lesões da pele pela radiação.</b> Vermelhidão, bolhas e feridas que demoram a sarar podem surgir em exposições muito intensas da pele.' + sign_photo(
            'lesao-pele-radiacao-fluoroscopia.jpg', 381, 256,
            'Costas e braço de um doente com manchas vermelhas bem delimitadas, causadas por raios X',
            '<b>Não é uma fotografia de 1945.</b> Lesões causadas por raios X num doente submetido a vários procedimentos médicos longos: manchas vermelhas, com contornos nítidos, onde o feixe atravessou a pele. Mostram o aspeto de uma lesão da pele pela radiação. L. K. Wagner; Vlietstra et al. · CC BY-SA 3.0.',
            'Fluoroscopy_burn.jpg') + '</article>'
        '</div>'
        '<p class="evidence-context"><strong>Não confundir com as queimaduras do clarão.</strong> As queimaduras que vimos na camada 1 foram causadas pelo calor e apareceram de imediato. Os sinais da radiação surgem mais tarde e são o reflexo, à superfície, do que se passa no interior: no sangue e nas células que se renovam.</p>'
        + cite(EPILATION, 'Universidade de Nagasáqui — queda de cabelo') + '</section>')
    return (
        '<section class="rad-wrap rad-block radiation-chapter" id="radiacao">'
        '<p class="rad-kicker">O PERIGO QUE NÃO SE VIA</p><h2>A radiação.<br><em>Síndrome aguda da radiação.</em></h2>'
        + layer_card(3, 'O calor e a onda de choque deixavam marcas que se viam. A radiação atravessava o corpo sem se ver nem sentir — e atacava os tecidos que nunca param de se renovar.') +
        '<p class="rad-intro">No mesmo instante do clarão, a radiação inicial atravessou os corpos. Perto do centro, sobretudo até cerca de 2 km, as doses podiam ser muito elevadas. '
        'Mas, antes de vermos o que provocou, é preciso distinguir duas formas de contacto com a radiação.</p>'
        + exposure + black_rain + legend + dose + sar_heading + body_map + organ_grid + tissue_note + ars_source + outside +
        '</section>')


CELL_BRIDGE = (
    '<div class="cell-bridge"><p class="rad-kicker">ANTES DE CONTINUAR</p>'
    '<h3>Para perceber os danos, temos de conhecer a célula.</h3>'
    '<p>Já vimos o que a radiação fez ao corpo: o cabelo que caía, as manchas na pele, o sangue que deixava de se renovar. '
    'Mas porque é que isto acontece? A resposta está numa escala que não se vê: a célula.</p>'
    '<p>Por isso, antes de voltarmos aos danos, vamos estudar como é feita uma célula e como funciona o ADN que ela guarda. '
    'Só conhecendo a célula saudável conseguimos perceber e interpretar o que a radiação lhe faz: as quebras no ADN, as mutações, o cancro e os problemas de fertilidade.</p></div>')


CELLS_INTRO = (layer_card(4, 'Entramos numa célula. No núcleo estão as instruções que ela usa para viver e para se dividir: o ADN. Perceber como funcionam é perceber as mutações, o cancro e os problemas de fertilidade.') +
               '<p class="rad-intro">A célula é uma pequena unidade viva. A membrana delimita-a; no interior, o citoplasma contém estruturas que a mantêm a funcionar. '
               'Na maioria das células humanas, o núcleo guarda a maior parte do ADN. ')


def final_question(deceptive, factory, timeline_parts):
    deceptive = re.sub(r'<section class="deceptive" id="melhoria-enganadora">', '<section class="deceptive">', deceptive)
    deceptive = strip_threads(deceptive)
    factory = strip_threads(factory)
    factory = rep(factory, '<p class="thread-next">É a explicação da melhoria enganadora. Mas porque é que a fábrica parou? Para perceber, temos de entrar no corpo — até ao interior de uma célula — e encontrar as instruções que ela segue.</p>',
                  '<p class="thread-next">Se as células-mãe da medula sobreviverem em número suficiente, a fábrica volta a trabalhar e a pessoa pode recuperar. Se não sobreviverem, as infeções e as hemorragias podem ser fatais. Por isso as mortes por radiação da fase aguda tiveram um pico cerca de um mês depois da explosão.</p>')
    steps = [
        ('A radiação atinge o ADN', 'Na medula óssea, as células-mãe dividem-se sem parar. Para se dividirem, têm de copiar o ADN — e um ADN com muitas quebras não pode ser copiado em segurança.'),
        ('A fábrica para', 'Como vimos nos destinos da célula, uma célula muito danificada morre ou deixa de se dividir. Se isso acontecer a muitas células da medula, deixam de nascer células do sangue.'),
        ('A pessoa parece melhorar', 'As células que já estavam no sangue continuam a trabalhar durante algum tempo. Os primeiros sintomas passam e parece que o pior ficou para trás.'),
        ('E volta a adoecer', 'Os glóbulos brancos esgotam-se primeiro, depois as plaquetas. Faltam defesas: chegam as infeções. Falta coagulação: surgem hemorragias e manchas na pele.'),
    ]
    ol = ''.join(f'<li><span>{i:02d}</span><h3>{h}</h3><p>{p}</p></li>' for i, (h, p) in enumerate(steps, 1))
    return (
        '<section class="rad-wrap rad-block final-question" id="melhoria-enganadora">'
        '<p class="rad-kicker">JUNTAR AS PEÇAS</p><h2>Porque é que alguém podia<br><em>parecer melhorar — e voltar a adoecer?</em></h2>'
        '<p class="rad-intro">Depois das primeiras náuseas, muitos sobreviventes sentiram-se melhor. Dias ou semanas mais tarde, voltaram a adoecer, e muitos morreram. '
        'Esta «melhoria enganadora» intrigou quem tratava as vítimas em 1945. Agora que conhecemos a medula, as células e o ADN, conseguimos explicá-la.</p>'
        + deceptive +
        f'<ol class="explain-steps">{ol}</ol>' + factory +
        '<div class="effects-time" id="tempo"><p class="rad-kicker">DO INSTANTE ÀS DÉCADAS</p><h3>O tempo de todos os efeitos.</h3>'
        '<p class="rad-intro">A explosão durou um instante, mas cada efeito que vimos tem o seu próprio tempo: alguns surgem em horas, outros em semanas, outros só décadas depois. Este percurso junta-os todos.</p>'
        + timeline_parts + cite(CDC_ARS, 'CDC — fases da síndrome aguda da radiação') + '</div></section>')


def discrimination(hibakusha_article):
    text = re.sub(r'^<article>|</article>$', '', hibakusha_article.strip())
    text = re.sub(r'<p>A distinção que vimos antes.*?</p>', '', text, flags=re.S)
    return (
        '<section class="rad-wrap rad-block discrimination" id="discriminacao">'
        '<p class="rad-kicker">DEPOIS DAS FERIDAS, O OLHAR DOS OUTROS</p><h2>A discriminação.</h2>'
        '<p class="rad-intro">Hiroko sobreviveu. Mas, para muitos sobreviventes, ter estado em Hiroxima ou Nagasáqui tornou-se também uma marca social.</p>'
        f'<div class="discrimination-body">{text}'
        '<p>Muitos esconderam que eram sobreviventes, com receio de perder o emprego ou de não conseguir casar. Havia quem acreditasse que a doença «passava» de pessoa para pessoa, ou que os filhos nasceriam doentes.</p>'
        '<p>A ciência que percorremos responde a estes medos. <a href="#irradiacao-contaminacao">Ter sido irradiado não torna ninguém contagioso</a>. '
        'E os estudos com os filhos dos sobreviventes procuraram efeitos hereditários durante décadas — <a href="#fertilidade-familia">vimos o que encontraram</a>. '
        'A discriminação não nasceu da radiação, mas do medo e da desinformação.</p>'
        + cite(NPS_HIBAKUSHA, 'National Park Service — os sobreviventes (hibakusha)') + '</div></section>')


# ---------------------------------------------------------------------------
# 3. Montagem
# ---------------------------------------------------------------------------
def body(page):
    a = page.index('<section class="radiation-entry" id="efeitos">')
    b = page.index('<section class="memory-ending')
    part = page[a:b]

    part, entry = take(part, '<section class="radiation-entry" id="efeitos">')
    part, _ = take(part, '<section class="km-scrolly" id="quilometros"')
    entry = re.sub(r'<p class="chapter-bridge">.*?</p>',
                   '<p class="chapter-bridge">Vamos seguir o caminho da explosão pelo corpo: do exterior para o interior. Primeiro a pele, depois o que está por baixo dela, o sangue e as células — e, por fim, a mente de quem sobreviveu.</p>', entry, flags=re.S)

    # --- Camada 1: o exterior
    part, instante = take(part, '<section class="rad-wrap rad-block" id="instante">')
    instante, exposure = take(instante, 'id="irradiacao-contaminacao"')
    instante, black_rain = take(instante, '<aside class="context-note">')
    instante, skin_strip = take(instante, '<div class="skin-strip">')
    instante, survivors = take(instante, 'id="sobreviventes"')
    remm = re.search(r'<a class="rad-source" href="https://remm.hhs.gov/nuclearexplosion.htm"[^>]*>.*?</a>', instante).group(0)
    survivors = rep(survivors, '<p class="rad-kicker">QUEIMADURAS PELO CALOR</p>', '<p class="rad-kicker">QUEIMADURAS PELO CALOR · REGISTOS REAIS</p>')
    ext = exterior(survivors, skin_strip, remm)

    # --- Camada 3 e fecho: peças da antiga secção «tempo»
    part, tempo = take(part, '<section class="rad-wrap rad-block" id="tempo">')
    tempo, legend = take(tempo, '<div class="ev-legend">')
    tempo, mt = take(tempo, '<div class="med-timeline">')
    mt_note = re.search(r'<p class="rad-note">As datas observadas.*?</p>', tempo).group(0)
    dose = re.search(r'<p class="dose-definition">.*?</p>', tempo).group(0)
    tempo, deceptive = take(tempo, '<section class="deceptive" id="melhoria-enganadora">')
    tempo, sar_heading = take(tempo, '<div class="sar-heading">')
    tempo, body_map = take(tempo, '<figure class="body-map">')
    tempo, organ_grid = take(tempo, '<div class="organ-grid">')
    tissue_note = re.search(r'<p class="rad-note">Os tecidos que precisam.*?</p>', tempo).group(0)
    ars_source = re.search(r'<a class="rad-source" href="https://www.cdc.gov/radiation-emergencies/hcp/clinical-guidance/ars.html"[^>]*>.*?</a>', tempo).group(0)
    tempo, factory = take(tempo, '<section class="blood-factory" id="fabrica-sangue"')
    exposure = exposure.replace('<h3>Irradiação e contaminação.</h3><p>Ao longo desta parte, falamos de radiação ionizante',
                                '<h3>Irradiação e contaminação.</h3><p>Falamos de radiação ionizante')
    rad = radiation_chapter(exposure, black_rain, legend, dose, sar_heading, body_map, organ_grid, tissue_note, ars_source)
    final = final_question(deceptive, factory, mt + mt_note)

    # --- Camada 2: a viagem por baixo da pele
    part, jour = take(part, '<section class="body-journey" id="celula"')
    jour = journey(jour)

    # --- Camada 4: células, ADN, cancro, estudos, fertilidade
    part, adn = take(part, '<section class="rad-wrap rad-block" id="adn">')
    adn = strip_threads(adn)
    adn = rep(adn, '<section class="rad-wrap rad-block" id="adn">', '<section class="rad-wrap rad-block" id="adn">' + CELL_BRIDGE)
    adn = rep(adn, '<p class="rad-intro">Uma célula da medula precisa de instruções para se dividir e para produzir as moléculas com que trabalha. Onde estão essas instruções? ',
              CELLS_INTRO + 'Cada célula — da pele, do intestino, da medula — precisa de instruções para se dividir e para produzir as moléculas com que trabalha. ')
    part, viagem = take(part, '<section class="body-journey" id="viagem-radiacao"')
    viagem = strip_threads(viagem)
    viagem = rep(viagem, 'Continuamos no interior da célula. Já conhecemos as instruções; agora vemos como podem ser danificadas e reparadas.',
                 'Continuamos no interior da célula. Já conhecemos as instruções; agora vemos como a radiação as pode danificar — e como a célula tenta repará-las. É aqui que nascem as mutações.')
    part, danos = take(part, '<section class="rad-damage rad-block" id="danos">')
    danos = strip_threads(danos)
    danos = rep(danos, '<p>Se isto acontecer a muitas células da medula, a fábrica para: é a melhoria enganadora do início.</p>',
                '<p>Se isto acontecer a muitas células da medula, a fábrica do sangue para. Guarda esta ideia: no fim, vai explicar porque é que alguém podia parecer melhorar e voltar a adoecer.</p>')
    danos = rep(danos, '<p class="rad-intro">Voltamos ao livro de receitas: algumas instruções',
                '<p class="rad-intro">Uma alteração que fica no ADN chama-se mutação. Voltamos ao livro de receitas: algumas instruções')
    part, tardios = take(part, '<section class="rad-wrap rad-block late-chapter" id="efeitos-tardios"')
    tardios = strip_threads(tardios)
    tardios = rep(tardios, '<div class="survivor-evidence" id="estudos-sobreviventes">',
                  '<div class="survivor-evidence" id="estudos-sobreviventes"><p class="rad-intro">Uma animação explica como o cancro pode surgir. Mas como sabemos que houve mais casos entre os sobreviventes? Não bastava olhar para um doente: foi preciso seguir milhares de pessoas durante décadas e reconstruir a dose que cada uma recebeu.</p>')
    part, fert = take(part, '<section class="rad-wrap rad-block life-effects" id="fertilidade-familia"')
    fert = strip_threads(fert)
    fert = rep(fert, '<p class="rad-intro">Ter filhos, transmitir uma alteração genética',
               '<p class="rad-intro">As mutações não atingem só as células do sangue ou da pele. Também podem atingir as células que tornam possível ter filhos. Ter filhos, transmitir uma alteração genética')

    # --- Camada 5: a mente
    part, mental = take(part, '<section class="rad-wrap life-effects">')
    mental = strip_threads(mental)
    mental = rep(mental, '<p class="rad-kicker">AS FERIDAS QUE NÃO SE VEEM</p><h3>As consequências psicológicas</h3>',
                 '<p class="rad-kicker">AS FERIDAS QUE NÃO SE VEEM</p><h3>As consequências psicológicas</h3>'
                 + layer_card(5, 'A camada mais funda não se vê ao microscópio. É a memória, o medo e a vida de quem sobreviveu.'))
    mental = rep(mental, '<p>Até agora, falámos sobretudo dos danos físicos.',
                 '<p>Atravessámos a pele, os órgãos, o sangue e as células. Até agora, falámos de danos físicos.')
    part, hiroko = take(part, '<section class="rad-combined rad-block">')
    hiroko = strip_threads(hiroko)
    hiroko = rep(hiroko, 'Recordas os círculos do início desta parte? Hiroko estava um pouco para lá do último. A essa distância,',
                 'Hiroko estava a cerca de quatro quilómetros do hipocentro, o ponto no solo por baixo da explosão. A essa distância,')
    hiroko = re.sub(r'<a href="#explorador-perigos">Calor e distância ↑</a>', '<a href="#exterior">O clarão e o calor ↑</a>', hiroko)
    if 'Calor e distância' in hiroko:
        hiroko = re.sub(r'<a ([^>]*)href="#explorador-perigos"([^>]*)>Calor e distância ↑</a>', r'<a \1href="#exterior"\2>O clarão e o calor ↑</a>', hiroko)

    leftover = re.sub(r'<nav class="rad-nav".*?</nav>', '', part, flags=re.S)
    leftover = re.sub(r'</?section[^>]*>|\s', '', leftover)
    if leftover:
        raise ValueError('Ficou conteúdo por colocar na parte do corpo: ' + leftover[:300])

    nav = ('<nav class="rad-nav" aria-label="Do exterior para o interior"><a href="#exterior">O exterior</a><a href="#celula">Por baixo da pele</a>'
           '<a href="#radiacao">A radiação</a><a href="#adn">As células</a><a href="#melhoria-enganadora">Melhorar e recair</a>'
           '<a href="#consequencias-psicologicas">A mente</a></nav>')
    corpo = ('<section class="rad-section" id="corpo">' + nav + ext + jour + rad + adn + viagem + danos + tardios + fert + final
             + mental + hiroko + '</section>')
    return page[:a] + entry + corpo + page[b:]


def memory(page):
    i = page.index('<section class="memory-ending')
    mem = block(page, i, 'section')
    m = re.search(r'<article><h3>Os hibakusha</h3>.*?</article>', mem, re.S)
    new_mem = mem.replace(m.group(0), '', 1)
    page = page.replace(mem, new_mem, 1)
    return page.replace('<section class="memory-ending', discrimination(m.group(0)) + '<section class="memory-ending', 1)


def work_map(page):
    page = rep(page, '<span>O que acontece ao corpo a 1, 2 e 3 km do hipocentro — em segundos, semanas e décadas?</span><small>Distância · SAR · ADN · cancro · estudos</small>',
               '<span>O que acontece ao corpo — do exterior para o interior, em segundos, semanas e décadas?</span><small>Feridas · respiração e ossos · SAR · ADN · cancro · fertilidade</small>')
    page = rep(page, '<li><a href="#hiroko-nagaki"><span class="wm-n">03</span><strong>Vidas</strong><span>Como se vive depois?</span><small>Testemunhos · hibakusha · memória</small>',
               '<li><a href="#consequencias-psicologicas"><span class="wm-n">03</span><strong>Vidas</strong><span>Como se vive depois?</span><small>Mente · Hiroko · discriminação · memória</small>')
    return page


def reorganize(page):
    page = opening(page)
    page = body(page)
    page = memory(page)
    page = work_map(page)
    # «Usado em» da bibliografia: recalculado com as partes novas.
    import melhorias
    register_photo_refs()
    melhorias.PARTS[:] = [('inicio', 'Abertura'), ('contexto', 'Contexto histórico'), ('manhattan', 'Projeto Manhattan'), ('hiroxima', 'Hiroxima'),
        ('nagasaki', 'Nagasáqui'), ('end-title', 'Fim da guerra'), ('efeitos', 'Da explosão ao corpo'), ('exterior', 'O exterior do corpo'),
        ('celula', 'Por baixo da pele'), ('radiacao', 'A radiação e a SAR'), ('adn', 'ADN e proteínas'), ('viagem-radiacao', 'Danos no ADN'),
        ('danos', 'Danos e reparação'), ('cancro', 'Cancro'), ('efeitos-tardios', 'Estudos dos sobreviventes'),
        ('fertilidade-familia', 'Fertilidade e gravidez'), ('melhoria-enganadora', 'Melhorar e voltar a adoecer'), ('tempo', 'Cronologia dos efeitos'),
        ('consequencias-psicologicas', 'Consequências psicológicas'), ('hiroko-nagaki', 'Hiroko Nagaki'), ('discriminacao', 'A discriminação'),
        ('memoria', 'Sobreviventes e memória'), ('conclusao', 'Conclusão')]
    melhorias.SECTION_OF_URL.clear()
    melhorias.map_sources(page)
    page = page.replace('</head>', '<link rel="stylesheet" href="site/reorganizacao.css?v=8"><script src="site/reorganizacao.js?v=1" defer></script></head>', 1)
    return page


def finish(page):
    # O vídeo do teste Grable saiu: o crédito também.
    page = re.sub(r'<p id="credito-video-abertura">.*?</p>', '', page, count=1, flags=re.S)
    # Notas que a autora pediu para retirar e legenda do quimono mais limpa.
    page = page.replace('<p>O desenho reúne lesões possíveis para orientar a viagem. Não representa uma vítima específica.</p>', '')
    page = page.replace('<p class="rad-note">Ilustração educativa: escalas, cores e tempos simplificados. As lesões mostradas são possibilidades, não o percurso inevitável de uma vítima.</p>', '')
    page = page.replace(' A ficha consultada não identifica a sobrevivente nem a sua distância ao hipocentro.', '')
    page = page.replace(' A identidade não é indicada na ficha consultada.', '')
    page = page.replace('Gonichi Kimura · National Archives, registo 519686 · domínio público segundo a ficha Commons.',
                        'Fotografia de Gonichi Kimura, 1945 · U.S. National Archives, registo 519686 · domínio público.')
    page = page.replace('Animação do bombardeamento de Hiroxima (início da parte sobre o corpo)', 'Animação do bombardeamento de Hiroxima (vídeo de abertura)')
    # Ligações antigas para secções que deixaram de existir.
    for old, new in [('#quilometros', '#exterior'), ('#explorador-perigos', '#exterior'), ('#instante', '#exterior'), ('#bombardeamento', '#inicio')]:
        page = page.replace(f'href="{old}"', f'href="{new}"')
    # Menu «Explorar o site»: segue a nova ordem (a página marca o capítulo pela ordem dos links).
    menu = ''.join(f'<a href="#{i}">{t}</a>' for i, t in [
        ('contexto', 'Contexto histórico'), ('manhattan', 'Projeto Manhattan'), ('fissao', 'A fissão nuclear'),
        ('hiroxima', 'Hiroxima'), ('nagasaki', 'Nagasáqui'), ('exterior', 'O exterior: queimaduras e feridas'),
        ('celula', 'Respirar, órgãos, músculos e ossos'), ('radiacao', 'A radiação: SAR'), ('adn', 'As células e o ADN'),
        ('danos', 'Danos e reparação'), ('cancro', 'Como pode surgir cancro'), ('efeitos-tardios', 'Estudos e efeitos tardios'),
        ('fertilidade-familia', 'Fertilidade e gravidez'), ('melhoria-enganadora', 'Melhorar e voltar a adoecer'),
        ('consequencias-psicologicas', 'Consequências psicológicas'), ('hiroko-nagaki', 'Hiroko Nagaki'),
        ('discriminacao', 'A discriminação'), ('memoria', 'Sobreviventes e memória'), ('conclusao', 'Conclusão'),
        ('glossario', 'Glossário'), ('fontes', 'Bibliografia')])
    page = re.sub(r'(<nav id="chapter-menu"[^>]*>).*?(</nav>)', lambda m: m.group(1) + menu + m.group(2), page, count=1, flags=re.S)
    # Avaliação Lighthouse: foto mais leve, nomes dos botões das etapas e ícone do separador.
    page = page.replace('little-boy-tinian-1945.jpg" alt="Little Boy em Tinian, antes da missão de agosto de 1945." loading="lazy" width="2354" height="2618"',
                        'little-boy-tinian-1945-web.jpg" alt="Little Boy em Tinian, antes da missão de agosto de 1945." loading="lazy" decoding="async" width="1348" height="1500"')
    page = re.sub(r'(<button type="button" data-cancer-go="(\d)" aria-label=")', lambda m: m.group(1) + f'{int(m.group(2)) + 1}. ', page)
    # Vídeo do bombardeamento comprimido (720p, 2,4 MB; o original de 9,6 MB fica na pasta).
    page = page.replace('bombardeamento/bombardeamento.mp4', 'bombardeamento/bombardeamento-web.mp4')
    if 'bombardeamento-poster.jpg" as="image"' not in page:
        page = page.replace('<meta charset="utf-8">', '<meta charset="utf-8"><link rel="preload" href="assets/videos/bombardeamento/bombardeamento-poster.jpg" as="image" fetchpriority="high">', 1)
    if 'rel="icon"' not in page:
        page = page.replace('<meta charset="utf-8">', '<meta charset="utf-8"><link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 32 32%22%3E%3Ccircle cx=%2216%22 cy=%2216%22 r=%2213%22 fill=%22%23a9401d%22/%3E%3C/svg%3E">', 1)
    from perguntas import apply_questions
    page = apply_questions(page)
    from ajustes import apply_adjustments
    page = apply_adjustments(page)
    page = bundle_css(page)
    return page


def bundle_css(page):
    """Junta as folhas de estilo da página num só ficheiro (site/site.css), pela mesma ordem.
    Menos pedidos antes de a página aparecer. Os ficheiros separados continuam a ser os que se editam."""
    import re
    from pathlib import Path
    site = Path(__file__).resolve().parent
    links = re.findall(r'<link rel="stylesheet" href="site/([^"?]+)(?:\?[^"]*)?">', page)
    parts = []
    for name in links:
        css = (site / name).read_text()
        # A foto do Little Boy tem uma cópia leve para a web.
        css = css.replace('little-boy-tinian-1945.jpg', 'little-boy-tinian-1945-web.jpg')
        parts.append(f'/* ---- {name} ---- */\n{css}\n')
    bundle = ''.join(parts)
    (site / 'site.css').write_text(bundle)
    import hashlib
    v = hashlib.md5(bundle.encode()).hexdigest()[:8]
    first = True
    def swap(m):
        nonlocal first
        if first:
            first = False
            return f'<link rel="stylesheet" href="site/site.css?v={v}">'
        return ''
    return re.sub(r'<link rel="stylesheet" href="site/[^"]+">', swap, page)
