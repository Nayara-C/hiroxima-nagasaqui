# -*- coding: utf-8 -*-
"""Versão redesenhada: liga os tipos de letra locais e a camada de design."""


def apply_redesign(page):
    head = ('<link rel="preload" href="site/fonts/Newsreader-normal-300-700-latin.woff2" as="font" type="font/woff2" crossorigin>'
            '<link rel="preload" href="site/fonts/SourceSans3-normal-300-700-latin.woff2" as="font" type="font/woff2" crossorigin>'
            '<link rel="stylesheet" href="site/fonts.css?v=1">'
            '<link rel="stylesheet" href="site/redesenho.css?v=4">'
            '<script src="site/redesenho.js?v=2" defer></script>')
    assert page.count('</head>') == 1
    return page.replace('</head>', head + '</head>')
