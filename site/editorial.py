"""Narrative connections and distance thread, assembled before bibliography."""
import re
from pathlib import Path

def block(s, start, tag):
    depth = 0
    for m in re.finditer(r'</?'+tag+r'\b[^>]*>', s[start:]):
        depth += -1 if m.group().startswith('</') else 1
        if depth == 0: return s[start:start+m.end()]
    raise ValueError(f'Unclosed {tag}')

def rings(label='Hiroko · cerca de 4 km'):
    return f'''<figure class="distance-map"><svg viewBox="0 0 480 430" role="img" aria-label="Distâncias ao hipocentro: círculos de 1, 2 e 4 quilómetros. Hiroko estava a cerca de 4 quilómetros; a direção é apenas ilustrativa."><g fill="none" stroke="currentColor"><circle cx="225" cy="210" r="180" opacity=".4"/><circle cx="225" cy="210" r="90" opacity=".5"/><circle cx="225" cy="210" r="45" opacity=".7"/><path d="M225 210H405" stroke-dasharray="4 6"/></g><circle cx="225" cy="210" r="6" fill="#e4a067"/><circle cx="405" cy="210" r="7" fill="#e4a067"/><g fill="currentColor" font-size="18"><text x="235" y="200">Hipocentro</text><text x="234" y="159">1 km</text><text x="234" y="114">2 km</text><text x="234" y="24">4 km</text><text x="225" y="420" text-anchor="middle">{label}</text></g><path d="M405 220v165H275" fill="none" stroke="#e4a067"/></svg><figcaption>Esquema de distâncias, não um mapa de danos. A posição angular de Hiroko é ilustrativa.</figcaption></figure>'''

def apply_editorial(page):
    # A single introduction, preserving the existing visual language.
    start=page.index('<div class="effects-door')
    door=block(page,start,'div')
    page=page.replace(door,'')
    route='''<div class="effects-route"><a href="#explorador-perigos" data-hazard-link="heat">Calor<span>Pele e queimaduras</span></a><a href="#explorador-perigos" data-hazard-link="blast">Onda de choque<span>Feridas e lesões internas</span></a><a href="#explorador-perigos" data-hazard-link="radiation">Radiação ionizante<span>Células e ADN</span></a></div>'''
    page=page.replace('<h2>Uma explosão.<br>Vários tipos de lesão.</h2>','<h2>Uma explosão.<br>Vários tipos de lesão.</h2>'+route)
    page=page.replace('<section class="radiation-entry" id="efeitos"><p>A guerra terminou. As consequências continuaram.</p>', '<section class="radiation-entry" id="efeitos"><p>A guerra terminou. As consequências continuaram.</p>')
    page=page.replace('<h2>Da explosão<br>às suas consequências</h2>','<h2>Da explosão<br>às suas consequências</h2><p class="chapter-bridge">Para percebermos o que aconteceu aos corpos, começamos pela energia libertada na explosão. Depois, seguimos o seu efeito da pele até às células.</p>')
    anchor='<p>A cidade foi atingida por uma combinação devastadora de calor, onda de choque e radiação.</p>'
    page=page.replace(anchor,anchor+'''<aside class="distance-intro"><p class="eyebrow">UMA DISTÂNCIA, MUITAS HISTÓRIAS</p><h3>Onde fica o hipocentro?</h3><p>É o ponto no solo diretamente abaixo da explosão. A distância a esse ponto ajuda a compreender a exposição, mas os edifícios, o relevo e a posição da pessoa também contavam.</p>'''+rings()+'''<p>Hiroko Nagaki tinha 14 anos e estava a cerca de <strong>4 km</strong>. Mais à frente, vamos ouvir o que viveu.</p><a href="#hiroko-nagaki">Conhecer Hiroko</a><a href="https://hpmm-db.jp/list/detail/?cate=testify_en&amp;data_id=14286&amp;search_type=detail">Museu de Hiroxima — localização de Hiroko Nagaki</a></aside>''')
    # Distinct dates and uncertainty remain beside each mortality estimate.
    page=page.replace('<strong>140 mil pessoas</strong>','<strong class="city-death-number">140 mil pessoas</strong>')
    page=page.replace('<strong>74 mil mortos</strong>','<strong class="city-death-number">74 mil mortos</strong>')
    n=page.index('id="nagasaki"'); p=page.index('</p>',page.index('74 mil',n))+4
    page=page[:p]+'''<aside class="terrain-note"><h3>A distância não conta tudo.</h3><svg viewBox="0 0 600 200" role="img" aria-label="Corte esquemático: uma colina pode reduzir a exposição de zonas situadas atrás dela, sem garantir proteção total."><circle cx="65" cy="38" r="15" fill="#e4a067"/><path d="M65 60V165M82 42 280 96M82 42 240 130" stroke="#e4a067" fill="none" stroke-dasharray="5 5"/><path d="M0 170H160Q220 165 275 65Q300 40 330 90L380 170H600" fill="#73706b55" stroke="currentColor" stroke-width="2"/><path d="M435 170v-35h35v35M500 170v-25h35v25" fill="none" stroke="currentColor" stroke-width="2"/></svg><p>Em Nagasáqui, as colinas reduziram os efeitos da explosão em algumas zonas. Locais à mesma distância podiam sofrer danos diferentes: estar atrás de uma elevação não garantia proteção total.</p><a href="https://www.atomicarchive.com/resources/documents/med/med_chp16.html">Manhattan Engineer District — proteção pelo relevo em Nagasáqui</a></aside>'''+page[p:]
    # Hazard selector and distance share one accessible result.
    page=page.replace('<div class="rad-tabs" role="group" aria-label="Perigos da explosão">','<div id="explorador-perigos" class="rad-tabs" role="group" aria-label="Perigos da explosão">')
    i=page.index('<div id="explorador-perigos"'); tabs=block(page,i,'div')
    explorer=(Path(__file__).parent/'distance-explorer.html').read_text()
    page=page.replace(tabs,tabs+explorer)
    # Keep historical fallout separate from distance to initial radiation.
    note='''<aside class="context-note"><h4>A chuva negra: um exemplo de contaminação.</h4><p>Depois das explosões, chuva arrastou fuligem e partículas para o solo. Parte dessa precipitação podia transportar material radioativo. A cor escura vinha da fuligem: não permitia medir a radioatividade. A deposição dependia também do vento e da chuva, não apenas da distância ao hipocentro.</p><a href="https://www.rerf.or.jp/uploads/2017/09/residualrad_ps_e.pdf">RERF — radiação residual e chuva negra</a></aside>'''
    i=page.index('<div class="exposure-distinction'); section=block(page,i,'div'); page=page.replace(section,section+note)
    page=page.replace('Sobrevivente de Nagasáqui. O registo de 31 de janeiro de 1946 mostra as lesões nas costas, meses depois do bombardeamento.','Tinha 16 anos e distribuía correio de bicicleta em Nagasáqui, a cerca de <strong>1,8 km do hipocentro</strong>. O registo de 31 de janeiro de 1946 mostra as lesões nas costas, meses depois do bombardeamento.')
    i=page.index('<section class="survivor-gallery'); gallery=block(page,i,'section'); edited=gallery.replace('<h3>Sumiteru Taniguchi</h3>','<h4>Sumiteru Taniguchi</h4>').replace('<h3>O calor deixou um padrão.</h3>','<h4>O calor deixou um padrão.</h4>')
    edited=edited.replace('<h4>Queimaduras graves nas costas</h4>','<p class="photo-label">Queimaduras graves nas costas</p>').replace('<h4>Lesões da pele</h4>','<p class="photo-label">Lesões da pele</p>')
    edited=edited.replace('<div class="survivor-grid">','<p class="sensitive-notice">As fotografias seguintes são registos de queimaduras graves. Podes escolher se queres vê-las.</p><div class="survivor-grid">')
    # Hide actual pixels until an explicit choice; names and context remain visible.
    count=0
    def sensitive(m):
        nonlocal count
        count+=1
        return f'<div class="sensitive-photo"><button type="button" class="photo-reveal" aria-expanded="false" aria-controls="medical-photo-{count}">Mostrar fotografia de queimaduras graves</button><div id="medical-photo-{count}" hidden>'+m[0]+'</div></div>'
    edited=re.sub(r'<img\b[^>]*>',sensitive,edited)
    edited=edited.replace('A imagem documenta o efeito térmico da explosão.','A imagem documenta o efeito térmico da explosão. A ficha consultada não identifica a sobrevivente nem a sua distância ao hipocentro.')
    page=page.replace(gallery,edited)
    # Place combined injuries before the late-effects heading, with the urgent care discussion.
    i=page.index('<section class="rad-combined rad-block">'); combined=block(page,i,'section'); page=page.replace(combined,'',1)
    combined=combined.replace('class="rad-combined rad-block"','class="rad-combined rad-block combined-early" id="cuidados-imediatos"',1).replace('<h2>Sobreviver à explosão<br>não era o fim do perigo.</h2>','<h3>Sobreviver à explosão<br>não era o fim do perigo.</h3>').replace('<h3>Mortos ou feridos.</h3>','<h4>Mortos ou feridos.</h4>')
    sar='''<p class="context-note">Mais perto do hipocentro, a radiação inicial era geralmente mais intensa. A SAR dependia da dose recebida: a distância ajuda a compreender o risco, mas não substitui a informação sobre abrigo e exposição.</p><a class="chapter-return" href="#explorador-perigos" data-hazard-link="radiation">Voltar ao explorador de distâncias</a>'''
    page=page.replace('<h3 class="late-title">',sar+combined+'<p class="chapter-bridge">Os cuidados urgentes respondiam às primeiras lesões. O acompanhamento dos sobreviventes revelou também consequências que surgiam anos depois.</p><h3 id="efeitos-tardios" class="late-title">',1)
    page=page.replace('<h4>Leucemia e outros cancros</h4>','''<h4>Leucemia e outros cancros</h4><div class="dose-path"><span>Distância + abrigo</span><span>Exposição e dose</span><span>Risco ao longo dos anos</span></div><p>Nos estudos da RERF, doses mais elevadas associam-se a um maior aumento do risco de cancro. A distância ajuda a estimar a exposição; não permite prever o destino de uma pessoa.</p>''')
    # Close the distance thread without asserting a compass position.
    page=page.replace('<div class="witness-intro">','<div class="witness-distance"><div><p class="rad-kicker">VOLTAMOS AOS 4 KM</p><p>Esta era a distância aproximada de Hiroko ao hipocentro. O número não conta, sozinho, o que viveu. Agora ouvimos a sua história.</p></div>'+rings()+'</div><div class="witness-intro">',1)
    # The second journey already starts at data-step=4 (cellular radiation).
    # Remove unused large body/skin/tissue/cell layers, preserving scene indices.
    i=page.index('<section class="body-journey" id="viagem-radiacao"'); journey=block(page,i,'section'); new=journey
    for idx,name in enumerate(['body','skin','tissue','cell','radiation','dna','outcomes','cancer']):
        marker=f'<g class="j-layer" data-layer="{name}">'
        if marker not in new: continue
        start=new.index(marker); layer=block(new,start,'g')
        new=new.replace(layer, '' if idx<4 else layer.replace('class="j-layer"',f'class="j-layer" data-scene="{idx}"',1),1)
    new=new.replace('Superfície', 'Célula')
    new=new.replace('Viagem visual da pele e dos músculos até à célula e ao ADN; a radiação pode alterar bases e quebrar cadeias','Continuação no interior da célula: radiação, danos no ADN e reparação')
    new=new.replace('atinge estas instruções.</h2>','atinge estas instruções.</h2><p>Continuamos no interior da célula. Já conhecemos as instruções; agora vemos como podem ser danificadas e reparadas.</p>')
    page=page.replace(journey,new)
    final=(Path(__file__).parent/'memory-ending.html').read_text()
    page=page.replace('</main>',final+'</main>')
    nav='''<aside class="chapter-dock"><button type="button" id="chapter-toggle" aria-expanded="false" aria-controls="chapter-menu">Explorar o site <span id="chapter-current">Início</span></button><nav id="chapter-menu" aria-label="Capítulos do trabalho" hidden>'''
    for id,label in [('contexto','Contexto histórico'),('manhattan','Projeto Manhattan'),('hiroxima','Hiroxima'),('nagasaki','Nagasáqui'),('fissao','Da explosão ao corpo'),('adn','ADN e proteínas'),('danos','Danos e reparação'),('cancro','Como pode surgir cancro'),('tempo','Efeitos ao longo do tempo'),('fertilidade-familia','Fertilidade e gravidez'),('consequencias-psicologicas','Consequências psicológicas'),('hiroko-nagaki','Hiroko Nagaki'),('memoria','Sobreviventes e memória'),('conclusao','Conclusão'),('glossario','Glossário'),('fontes','Bibliografia')]:
        nav+=f'<a href="#{id}">{label}</a>'
    nav+='</nav></aside>'
    page=page.replace('</main>', '</main>'+nav)
    page=page.replace('</head>','<link rel="stylesheet" href="site/editorial.css?v=distance-1"><script src="site/editorial.js?v=distance-1" defer></script></head>')
    return page
