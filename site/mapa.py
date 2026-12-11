# -*- coding: utf-8 -*-
"""Mapa do Japão com as regiões de Hiroxima e Nagasáqui, antes da história das duas cidades.

Contornos: Global Map Japan (地球地図日本), Geospatial Information Authority of Japan (GSI),
convertidos por dataofjapan/land (japan.topojson). Projeção simples (equiretangular,
corrigida para a latitude 37° N). Os caminhos já simplificados estão em site/japao-mapa.json.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))


def map_html():
    m = json.load(open(os.path.join(HERE, 'japao-mapa.json')))
    W, H = m['size']
    hx, hy = m['hiro']; nx, ny = m['naga']; tx, ty = m['tokyo']
    km = m['km']
    # Detalhe ampliado da zona das duas cidades (lon 128.95–133.6, lat 32.5–35.4), no canto do mar do Japão.
    C = 0.7986355100472928 * 50  # px por grau de longitude
    x0, x1 = (128.95 - 128.4) * C, (133.6 - 128.4) * C
    y0, y1 = (45.7 - 35.4) * 50, (45.7 - 32.5) * 50
    S, OX, OY = 1.85, 8, 8
    iw, ih = (x1 - x0) * S, (y1 - y0) * S
    X = lambda x: OX + (x - x0) * S
    Y = lambda y: OY + (y - y0) * S
    ihx, ihy, inx, iny = X(hx), Y(hy), X(nx), Y(ny)
    zone = lambda cls, d: f'<path class="{cls}" d="{d}"/>'
    svg = f'''<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="mapa-jp-t mapa-jp-d">
<title id="mapa-jp-t">Mapa do Japão</title>
<desc id="mapa-jp-d">Mapa do Japão com as províncias de Hiroxima, na ilha de Honshu, e de Nagasáqui, na ilha de Kyushu, destacadas, e um detalhe ampliado dessa zona. Hiroxima fica a cerca de {km["tokyo-hiro"]} km de Tóquio; Nagasáqui fica a cerca de {km["hiro-naga"]} km de Hiroxima.</desc>
<defs><clipPath id="jp-clip"><rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}"/></clipPath></defs>
<g class="jp-sea"><text x="262" y="392">MAR DO JAPÃO</text><text x="470" y="690">OCEANO PACÍFICO</text></g>
{zone("jp-land", m["land"])}{zone("jp-zone jp-hiro", m["hiroshima"])}{zone("jp-zone jp-naga", m["nagasaki"])}
<g class="jp-tokyo"><circle cx="{tx}" cy="{ty}" r="5"/><text x="{tx+10}" y="{ty+5}">Tóquio</text></g>
<circle class="jp-dot" cx="{hx}" cy="{hy}" r="3.2"/><circle class="jp-dot" cx="{nx}" cy="{ny}" r="3.2"/>
<rect class="jp-frame" x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}"/>
<path class="jp-leader" d="M{x0} {y0}L{OX} {OY+ih}M{x1} {y0}L{OX+iw} {OY+ih}"/>
<g class="jp-inset">
 <rect class="jp-inset-bg" x="{OX}" y="{OY}" width="{iw}" height="{ih}"/>
 <g transform="translate({OX} {OY}) scale({S}) translate({-x0} {-y0})" clip-path="url(#jp-clip)">
  {zone("jp-land", m["land"])}{zone("jp-zone jp-hiro", m["hiroshima"])}{zone("jp-zone jp-naga", m["nagasaki"])}
 </g>
 <rect class="jp-inset-frame" x="{OX}" y="{OY}" width="{iw}" height="{ih}"/>
 <text class="jp-inset-label" x="{OX+iw-10}" y="{OY+ih-10}" text-anchor="end">ZONA AMPLIADA</text>
 <path class="jp-route" d="M{ihx} {ihy} Q{(ihx+inx)/2+10} {(ihy+iny)/2-50} {inx} {iny}"/>
 <text class="jp-km" x="{(ihx+inx)/2-20}" y="{(ihy+iny)/2+22}">≈ {km["hiro-naga"]} km</text>
 <g class="jp-city jp-c1"><circle class="jp-ring" cx="{ihx}" cy="{ihy}" r="14"/><circle cx="{ihx}" cy="{ihy}" r="5.5"/>
  <text x="{ihx+14}" y="{ihy+30}">Hiroxima</text><text class="jp-date" x="{ihx+14}" y="{ihy+47}">6 AGO 1945</text></g>
 <g class="jp-city jp-c2"><circle class="jp-ring" cx="{inx}" cy="{iny}" r="14"/><circle cx="{inx}" cy="{iny}" r="5.5"/>
  <text x="{inx+16}" y="{iny+6}">Nagasáqui</text><text class="jp-date" x="{inx+16}" y="{iny+23}">9 AGO 1945</text></g>
</g>
<g class="jp-island"><text x="{tx-120}" y="{ty-40}">Honshu</text><text x="{tx+70}" y="95">Hokkaido</text></g>
</svg>'''
    return f'''<section class="japan-map" id="onde" aria-labelledby="onde-titulo">
<div class="japan-map-text">
 <p class="eyebrow">ONDE FICAM AS DUAS CIDADES</p>
 <h2 id="onde-titulo">Duas cidades<br><em>no sul do Japão.</em></h2>
 <p class="lead">O Japão é um arquipélago: quatro ilhas principais e milhares de ilhas mais pequenas. As duas cidades bombardeadas ficam no sudoeste do país, longe da capital.</p>
 <dl class="japan-facts">
  <div><dt><span class="jp-key jp-key-hiro"></span>Hiroxima</dt><dd>Na ilha de Honshu, junto ao mar interior de Seto. A cerca de {km["tokyo-hiro"]} km de Tóquio, em linha reta.</dd></div>
  <div><dt><span class="jp-key jp-key-naga"></span>Nagasáqui</dt><dd>Na ilha de Kyushu, a mais a sul das quatro principais, virada para o mar. A cerca de {km["hiro-naga"]} km de Hiroxima.</dd></div>
 </dl>
 <p class="japan-note">As zonas coloridas são as províncias (prefeituras) de Hiroxima e de Nagasáqui; o ponto marca o hipocentro de cada bomba.</p>
</div>
<figure class="anim-fig anim-once japan-fig">{svg}
<figcaption>Contornos: Global Map Japan (地球地図日本), Autoridade de Informação Geoespacial do Japão (GSI), via dataofjapan/land. Distâncias em linha reta, calculadas a partir das coordenadas.</figcaption>
</figure>
</section>'''


def apply_map(page):
    anchor = '<section class="city-hiroshima" id="hiroxima">'
    assert page.count(anchor) == 1
    return page.replace(anchor, map_html() + anchor, 1)
