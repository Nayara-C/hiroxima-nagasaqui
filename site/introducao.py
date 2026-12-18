# -*- coding: utf-8 -*-
"""Vídeo de introdução da autora, no início do site (substitui «O que vais encontrar»)."""

TEXT = [
    'Olá, sou a Nayara e o meu trabalho é sobre as bombas atómicas de Hiroxima e Nagasáqui.',
    'Escolhi este tema porque tem biologia, radiação e mutações, e pude falar de ADN e de células, além de gostar também da Segunda Guerra Mundial.',
    'Escolhi fazer um site porque permite juntar texto, fotografias, animações e perguntas, e cada pessoa pode explorá-lo ao seu ritmo.',
    'Tenho três objetivos: compreender como se chegou a agosto de 1945, explicar o que o calor, a explosão e a radiação fizeram ao corpo humano, e mostrar como viveram os sobreviventes.',
    'A pergunta central é: o que fizeram as bombas atómicas ao corpo humano?',
]

SECTION = ('<section class="intro-video" id="introducao" aria-labelledby="introducao-titulo"><div class="intro-video-inner">'
           '<p class="eyebrow">HIROXIMA E NAGASÁQUI · INTRODUÇÃO</p><h2 id="introducao-titulo">Porque escolhi<br><em>este tema.</em></h2>'
           '<figure class="intro-video-frame"><video controls playsinline preload="metadata" '
           'poster="assets/videos/introducao/introducao-poster.jpg?v=2" width="1080" height="720" '
           'aria-label="Vídeo de introdução: a Nayara explica o tema, o formato e os objetivos do trabalho">'
           '<source src="assets/videos/introducao/introducao.mp4?v=2" type="video/mp4">'
           'O navegador não consegue mostrar o vídeo.</video>'
           '<figcaption>Cerca de 50 segundos · com som</figcaption></figure>'
           '</div></section>')


def apply_intro(page):
    import re
    # Sai «O que vais encontrar»: o vídeo já explica o tema e os objetivos.
    page, n = re.subn(r'<section class="work-map".*?</section>', '', page, count=1, flags=re.S)
    assert n == 1
    # O vídeo abre o site, antes da animação do bombardeamento.
    anchor = '<section class="film-opening'
    assert page.count(anchor) == 1
    # A animação já não é a primeira coisa: só se descarrega quando é precisa (ajustes.js).
    film = 'id="opening-film" muted playsinline preload="auto"'
    assert page.count(film) == 1
    page = page.replace(film, 'id="opening-film" muted playsinline preload="metadata"', 1)
    return page.replace(anchor, SECTION + anchor, 1)
