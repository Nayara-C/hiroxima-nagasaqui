# -*- coding: utf-8 -*-
"""Paleta «papel, carvão e brasa» da versão redesenhada.

Corre uma vez sobre os ficheiros de interface para trocar as cores antigas
(verdes escuros, papel amarelado, laranja) pelas novas. Os esquemas didáticos
de radiation.html e radiation.js não são alterados: as cores das ilustrações
(pele, células, ADN) mantêm o significado que tinham.

Uso, na pasta da versão:  python3 site/paleta.py
É seguro correr de novo: as cores novas não voltam a ser trocadas.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

# Ficheiros de interface (não ilustrações).
FILES = ['site/style.css', 'site/melhorias.css', 'site/editorial.css', 'site/radiation.css',
         'site/reading-revision.css', 'site/hierarquia.css',
         'site/build.py', 'site/melhorias.py', 'site/editorial.py']

COLOR_MAP = {
    # Fundos escuros: verde-negro -> carvão quente
    '0e1a16': '121413', '0f1d19': '131615', '0c1b19': '111413', '101c1d': '131617',
    '142420': '171a19', '142824': '181b1a', '1b211e': '1a1c1b', '172923': '1a1d1c',
    '1c2722': '191b1a', '1c3029': '1e2120', '20362f': '222524', '26332d': '272a28',
    # Cinzentos-esverdeados (texto secundário e linhas sobre escuro) -> cinzas quentes
    '4f5c50': '56585a', '5e665d': '5f615c', '636a60': '5d5f59', '9fb0a5': 'aaa9a1',
    'a9b8ad': 'b2b0a8', 'b5c6ba': 'bebcb3', 'cfd5c8': 'd8d4ca', 'd5d8cb': 'dcd7cc',
    'a8bca3': 'b4b1a5', 'bfc2b5': 'c4c1b7', 'bfc3b5': 'c4c1b7', 'bac3b6': 'c4c1b7',
    'b7baa9': 'bdbaae', '6f8f80': '7b7d76', 'aeb8a1': 'b7b4a6', '819b8a': '8e8f88',
    '9caf9b': 'a9a99f', '91a895': '9e9c92', 'c8c9bc': 'd5cfc3', 'aaa98f': 'aca799',
    'c9cbb6': 'cdc9bc', 'bec6b7': 'c6c3b9', 'e7e8dc': 'ece8df',
    # Papel: mais claro e limpo
    'eeeae1': 'f3efe7', 'e9e5d8': 'ece7dd', 'f1ece0': 'f5f0e7', 'ede8d9': 'efeae0',
    'e9e1ca': 'ede5d6', 'f6f3ec': 'f9f6f0', 'e4dfd2': 'e9e3d7', 'c9c5b6': 'd3ccbf',
    # Brasa: laranja mais profundo (contraste AA sobre papel) e âmbar sobre escuro
    'b84e2f': 'a9401d', 'a65032': 'a03f1c', 'a45936': 'a0461f', '8d3a22': '8a3317',
    'e3ac80': 'eaa66e', 'efb398': 'f2b47f', 'eeb6a0': 'f2b47f', 'd89674': 'e29a68',
    'd9a078': 'e4a067',
}

HEX = re.compile(r'#([0-9a-fA-F]{6})(?=[0-9a-fA-F]{2}\b|\b)')


def neutral(hexcode, keep_light_greens=False):
    """Verdes que sobram -> cinzas quentes (mesma luminosidade, matiz 40°, pouca saturação).
    Em radiation.css os verdes médios e claros ficam: são o acento «sálvia» da parte científica."""
    import colorsys
    r, g, b = [int(hexcode[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    if not (90 <= h * 360 <= 180 and s > 0.06):   # os azuis (água, rios) ficam
        return hexcode
    if keep_light_greens and l >= 0.3:
        return hexcode
    r, g, b = colorsys.hls_to_rgb(40 / 360, l, min(s * 0.3, 0.07))
    return ''.join(f'{round(x * 255):02x}' for x in (r, g, b))


def recolor(text, keep_light_greens=False):
    def swap(m):
        code = m.group(1).lower()
        code = COLOR_MAP.get(code, code)
        return '#' + neutral(code, keep_light_greens)
    return HEX.sub(swap, text)


def refont(text):
    # Os tipos de letra passam a vir dos tokens definidos em redesenho.css.
    text = text.replace("font-family:Georgia,'Times New Roman',serif", 'font-family:var(--serif)')
    text = re.sub(r'font-family:system-ui(,sans-serif)?', 'font-family:var(--sans)', text)
    text = text.replace('font-family:monospace', 'font-family:var(--mono)')
    # Atalhos «font:» com famílias escritas à mão.
    def fix(m):
        s = m.group(0)
        s = s.replace("-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif", 'var(--sans)')
        s = re.sub(r'Georgia,serif$', 'var(--serif)', s)
        s = re.sub(r'system-ui(,sans-serif)?$', 'var(--sans)', s)
        s = re.sub(r'(?<![\w-])monospace$', 'var(--mono)', s)
        return s
    text = re.sub(r'font:[^;}!]*', fix, text)
    return text


if __name__ == '__main__':
    for name in FILES:
        path = ROOT / name
        old = path.read_text()
        new = recolor(old, keep_light_greens=name.endswith('radiation.css'))
        if name.endswith('.css'):
            new = refont(new)
        if new != old:
            path.write_text(new)
            print('atualizado', name)
