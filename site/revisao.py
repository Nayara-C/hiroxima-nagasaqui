# -*- coding: utf-8 -*-
"""Revisão final do texto: tira os travessões (—), reescrevendo cada frase à mão.
As etiquetas de fontes e créditos («RERF — leucemia») passam a usar dois pontos."""
import re

FRASES = [
    ('A guerra terminou. As consequências continuaram.', 'A guerra terminou em 1945, mas as consequências duraram décadas.'),
    ('técnicos e trabalhadores: não foi a obra de uma única pessoa.', 'técnicos e trabalhadores.'),
    ('É aqui que entra o perigo que não se via.', 'Este era o perigo que não se via.'),
    ('É aqui que nascem as mutações.', 'Assim nascem as mutações.'),
    ('A discriminação não nasceu da radiação, mas do medo e da desinformação.', 'A discriminação nasceu do medo e da desinformação sobre a radiação.'),
    ('noutras regiões asiáticas: não foi exclusivamente um confronto entre japoneses e americanos.', 'noutras regiões asiáticas, e envolvia muitos outros povos além de japoneses e americanos.'),
    ('da radiação — SAR', 'da radiação (SAR)'),
    ('Hiroxima e Nagasáqui — História e efeitos no corpo humano', 'Hiroxima e Nagasáqui · História e efeitos no corpo humano'),
    ('Hiroxima e Nagasáqui — Como chegámos aqui?', 'Hiroxima e Nagasáqui · Como chegámos aqui?'),
    ('Animação ilustrativa — não são imagens de arquivo.', 'Animação ilustrativa, não são imagens de arquivo.'),
    ('os Aliados — países que combatiam o Japão, incluindo os EUA e a China — começaram', 'os Aliados (países que combatiam o Japão, incluindo os EUA e a China) começaram'),
    ('Negociar — por exemplo, clarificando o futuro do imperador.', 'Negociar, por exemplo clarificando o futuro do imperador.'),
    ('temos uma reação em cadeia — acompanha-a em quatro passos:', 'temos uma reação em cadeia. Acompanha-a em quatro passos:'),
    ('da explosão — não apenas por radiação.', 'da explosão, e não apenas por radiação.'),
    ('do que a protegia — e da ordem em que os perigos a alcançaram.', 'do que a protegia e da ordem em que os perigos a alcançaram.'),
    ('pelas chamas — ou ficar preso nos escombros', 'pelas chamas ou ficar preso nos escombros'),
    ('ao mesmo tempo — e, perto do centro, também tinham recebido radiação.', 'ao mesmo tempo. Perto do centro, também tinham recebido radiação.'),
    ('sem se ver nem sentir — e atacava os tecidos', 'sem se ver nem sentir, e atacava os tecidos'),
    ('aparecer à superfície — dias ou semanas depois, e não no instante da explosão:', 'aparecer à superfície, dias ou semanas depois da explosão:'),
    ('Cada célula — da pele, do intestino, da medula — precisa', 'Cada célula (da pele, do intestino, da medula) precisa'),
    ('formam os degraus — A com T e G com C.', 'formam os degraus: A com T e G com C.'),
    ('um poro nuclear — uma passagem na membrana do núcleo — e chegar', 'um poro nuclear (uma passagem na membrana do núcleo) e chegar'),
    ('as pode danificar — e como a célula tenta repará-las.', 'as pode danificar e como a célula tenta repará-las.'),
    ('Algumas podem — mas só anos depois.', 'Algumas podem, mas só anos depois.'),
    ('passa a ter uma mutação — o primeiro passo, não o último.', 'passa a ter uma mutação. É o primeiro passo de um processo longo.'),
    ('É este padrão — mais dose, mais excesso — que permite', 'É este padrão (mais dose, mais excesso) que permite'),
    ('descrevem um mecanismo — não um resultado medido nas vítimas de 1945.', 'descrevem um mecanismo, e não um resultado medido nas vítimas de 1945.'),
    ('parecer melhorar — e voltar a adoecer?', 'parecer melhorar e voltar a adoecer?'),
    ('A evolução — e a duração de cada fase — depende da dose:', 'A evolução e a duração de cada fase dependem da dose:'),
    ('têm de copiar o ADN — e um ADN com muitas quebras', 'têm de copiar o ADN, e um ADN com muitas quebras'),
    ('continuam a trabalhar — por isso, ao início,', 'continuam a trabalhar. Por isso, ao início,'),
    ('depende da dose — mas a ordem é esta:', 'depende da dose. Mas a ordem é esta:'),
    ('o que viveu — por isso vamos ouvi-la.', 'o que viveu. Por isso, vamos ouvi-la.'),
    ('em grande sofrimento — uma cena que descreve como um inferno.', 'em grande sofrimento. Descreve a cena como um inferno.'),
    ('efeitos hereditários durante décadas — ', 'efeitos hereditários durante décadas: '),
    ('do clarão — não da radiação.', 'do clarão, e não da radiação.'),
    ('reduzia os efeitos — mas não garantia proteção total.', 'reduzia os efeitos, mas não garantia proteção total.'),
    ('chegavam lá — e teve de atravessar incêndios.', 'chegavam lá, e teve de atravessar incêndios.'),
    ('não torna ninguém contagioso — era precisamente essa a ideia errada.', 'não torna ninguém contagioso. Era essa a ideia errada.'),
    ('pelo corpo: do exterior para o interior. Primeiro a pele, depois o que está por baixo dela, o sangue e as células — e, por fim, a mente de quem sobreviveu.',
     'pelo corpo, do exterior para o interior. Primeiro a pele, depois o que está por baixo dela, o sangue e as células e, por fim, a mente de quem sobreviveu.'),
]


def apply_revision(page):
    for old, new in FRASES:
        page = page.replace(old, new)
    head, sep, rest = page.partition('<body')
    # Etiquetas de fontes, créditos e legendas: «RERF — leucemia» → «RERF: leucemia».
    # Se a etiqueta já tem dois pontos depois, usa-se vírgula («RERF, Life Span Study: …»).
    rest = re.sub(r'(?s)(<script.*?</script>)|\s—\s(?=[^<:]*:)', lambda m: m.group(1) or ', ', rest)
    rest = re.sub(r'(?s)(<script.*?</script>)|\s—\s', lambda m: m.group(1) or ': ', rest)
    head = head.replace(' — ', ' · ')
    page = head + sep + rest
    page = page.replace('site/melhorias.js?v=7', 'site/melhorias.js?v=10').replace('site/radiation.js?v=3', 'site/radiation.js?v=4')
    return page
