# -*- coding: utf-8 -*-
"""Vídeo de conclusão da autora, depois da conclusão escrita, antes do glossário."""

SECTION = ('<section class="intro-video outro-video" id="conclusao-video" aria-labelledby="conclusao-video-titulo"><div class="intro-video-inner">'
           '<p class="eyebrow">HIROXIMA E NAGASÁQUI · CONCLUSÃO</p><h2 id="conclusao-video-titulo">O que <em>concluí.</em></h2>'
           '<figure class="intro-video-frame"><video controls playsinline preload="metadata" '
           'poster="assets/videos/conclusao/conclusao-poster.jpg?v=1" width="1080" height="720" '
           'aria-label="Vídeo de conclusão: a Nayara explica o que concluiu e as dificuldades que teve">'
           '<source src="assets/videos/conclusao/conclusao.mp4?v=1" type="video/mp4">'
           'O navegador não consegue mostrar o vídeo.</video>'
           '<figcaption>Cerca de 1 minuto e 20 segundos · com som</figcaption></figure>'
           '</div></section>')


def apply_conclusion(page):
    anchor = '<section class="site-glossary wrap" id="glossario">'
    assert page.count(anchor) == 1
    return page.replace(anchor, SECTION + anchor, 1)
