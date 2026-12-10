# -*- coding: utf-8 -*-
"""Divide o site em blocos para a Nayara os reorganizar (organizar.html).

- index.html recebe um pequeno guião: com ?ordem=a,b,c mostra o site nessa ordem
  (pré-visualização); sem parâmetro, nada muda.
- organizar.html é o "tabuleiro": arrastar, tirar para a gaveta, notas, copiar.
"""
import json
from pathlib import Path

# (id, parte, título, resumo, seletores CSS — o primeiro elemento de cada seletor)
BLOCOS = [
    ('abertura', 'História', 'Vídeo de abertura', 'Teste nuclear de 1953, com legenda.', ['#inicio']),
    ('pergunta', 'História', '«Como chegámos aqui?»', 'Pergunta em grande, num ecrã.', ['#pergunta']),
    ('recuo', 'História', 'Recuo 1945 → 1931', 'Os anos a andar para trás.', ['#regresso']),
    ('mapa-trabalho', 'História', 'O que vais encontrar', 'Pergunta central e as três partes do trabalho.', ['.work-map']),
    ('intro-1931', 'História', 'Antes de agosto, 1931', 'Porque começamos em 1931.', ['#contexto']),
    ('linha-temporal', 'História', 'Linha temporal 1931–1945', 'Manchúria, China, petróleo, Pearl Harbor, Pacífico, kamikaze, Europa, Potsdam.', ['.timeline-shell']),
    ('decisao', 'História', 'A decisão americana', 'Porque usaram a bomba + cartões com as opções.', ['section.decision']),
    ('transicao-1939', 'História', 'Transição: «Enquanto a guerra decorria…»', 'Recuo a 1939.', ['.chapter-transition:not(.chapter-return)']),
    ('manhattan', 'História', 'Projeto Manhattan', 'Capa, como começou, cientistas e funções.', ['#manhattan']),
    ('centros', 'História', 'Los Alamos, Oak Ridge, Hanford', 'Os três centros do projeto.', ['#manhattan .centres']),
    ('bombas', 'História', 'Little Boy e Fat Man', 'Urânio e plutónio, lado a lado.', ['#manhattan .bomb-history']),
    ('trinity', 'História', 'O teste Trinity', '16 de julho de 1945.', ['#manhattan .trinity']),
    ('fissao', 'História', 'A fissão nuclear', 'Como libertavam tanta energia (animação de 4 passos).', ['#fissao']),
    ('transicao-agosto', 'História', 'Transição: «De volta a agosto de 1945»', 'Regresso à cronologia.', ['.chapter-transition.chapter-return']),
    ('hiroxima', 'História', 'Hiroxima, 6 de agosto', 'Fotografia da nuvem, Enola Gay, número de mortos, a missão.', ['#hiroxima']),
    ('hiroxima-antes-depois', 'História', 'Hiroxima antes e depois', 'Duas fotografias aéreas.', ['#hiroxima .city-memory']),
    ('ponte-tres-dias', 'História', '«Três dias depois»', 'Ligação de 6 para 9 de agosto.', ['.city-bridge']),
    ('nagasaqui', 'História', 'Nagasáqui, 9 de agosto', 'Comparação dos mortos nas duas cidades, antes e depois.', ['#nagasaki']),
    ('relevo', 'História', 'A distância não conta tudo + Fat Man', 'As colinas de Nagasáqui.', ['#nagasaki .terrain-pair']),
    ('fim-guerra', 'História', 'Até ao fim da guerra', 'URSS, Nagasáqui, anúncio e rendição (4 cartões).', ['.aftermath']),

    ('entrada-corpo', 'Corpo', 'Da explosão às suas consequências', 'Título de entrada da parte do corpo.', ['#efeitos']),
    ('distancia', 'Corpo', 'A distância ao hipocentro', 'Animação da explosão, mapa, círculos de 1, 2 e 3 km, alcances.', ['#quilometros']),
    ('lesoes', 'Corpo', 'Uma explosão, vários tipos de lesão', 'Explorador: calor, onda de choque, radiação.', ['#instante']),
    ('irradiacao', 'Corpo', 'Irradiação e contaminação + chuva negra', 'Diferença entre receber radiação e ter material radioativo.', ['#irradiacao-contaminacao', '#instante > aside.context-note']),
    ('fotos-sobreviventes', 'Corpo', 'O que ficou nos corpos', 'Fotografias de queimaduras (escondidas até clicar).', ['#sobreviventes']),
    ('cronologia', 'Corpo', 'Cronologia dos efeitos', 'Do segundo 0 às décadas: 8 etapas deslizantes.', ['#tempo']),
    ('sar', 'Corpo', 'A melhoria enganadora + SAR', 'Pergunta 1: parecer melhorar e voltar a adoecer; síndrome aguda.', ['#melhoria-enganadora', '#tempo .sar-heading', '#tempo > figure.body-map', '#tempo .organ-grid']),
    ('fabrica', 'Corpo', 'A fábrica do sangue', 'Pergunta 2: simulação — o que se esgota primeiro quando a medula para.', ['#fabrica-sangue']),
    ('viagem-corpo', 'Corpo', 'Viagem ao corpo humano', 'Da pele até à célula (animação ao descer).', ['#celula']),
    ('adn', 'Corpo', 'O ADN: quatro letras', 'Nucleótidos, bases, CASA → CAPA.', ['#adn']),
    ('proteinas', 'Corpo', 'Síntese proteica', 'Animação passo a passo + vídeo 3D.', ['#adn .synthesis-extra', '#adn .science-video']),
    ('viagem-radiacao', 'Corpo', 'A radiação atinge o ADN', 'Quebras simples e duplas (animação).', ['#viagem-radiacao']),
    ('danos', 'Corpo', 'Dois caminhos até ao ADN', 'Danos diretos e indiretos, guanina oxidada, ligações cruzadas.', ['#danos']),
    ('reparacao', 'Corpo', 'Reparação do ADN e destinos da célula', 'Unir as pontas ou copiar; reparar, morrer ou mudar.', ['#reparacao', '#danos .repair-heading', '#danos .cell-fates']),
    ('cancro', 'Corpo', 'Como pode surgir cancro', 'Animação da célula que se multiplica.', ['#danos .km-tag-wrap', '#cancro']),
    ('estudos', 'Corpo', 'Como sabemos: os estudos', 'Seguir vidas, reconstruir doses, gráfico da leucemia.', ['#efeitos-tardios']),
    ('efeitos-tardios', 'Corpo', 'Leucemia, cancros, cataratas', 'Os efeitos que surgiram anos depois.', ['#efeitos-tardios .late-effects']),
    ('fertilidade', 'Corpo', 'Fertilidade e filhos', 'Homens, mulheres, o que não se sabe, descendentes.', ['#fertilidade-familia']),
    ('gravidez', 'Corpo', 'Exposição durante a gravidez', 'O que pode acontecer e o que foi observado.', ['#fertilidade-familia > section.life-chapter:last-of-type']),

    ('psicologicas', 'Vidas', 'Consequências psicológicas', 'As feridas que não se veem.', ['#consequencias-psicologicas']),
    ('hiroko', 'Vidas', 'Hiroko Nagaki', 'Testemunho em vídeo e leitura do relato.', ['section.rad-combined:not(#cuidados-imediatos)']),
    ('memoria', 'Vidas', 'Sobreviver. Reconstruir. Lembrar.', 'Hibakusha, Sumiteru Taniguchi, memória.', ['#memoria']),
    ('conclusao', 'Vidas', 'Conclusão', 'Síntese final do trabalho.', ['#conclusao']),
    ('glossario', 'Vidas', 'Glossário', 'Palavras difíceis explicadas.', ['#glossario']),
]

PREVIEW_SCRIPT = r'''<script id="ordem-blocos">(function(){
var q=new URLSearchParams(location.search),ordem=q.get('ordem'),foco=q.get('foco');
var B=%s,main=document.querySelector('main');
function els(id){return (B[id]||[]).map(function(s){return document.querySelector(s)}).filter(Boolean)}
if(foco){addEventListener('load',function(){var e=els(foco)[0];if(e)setTimeout(function(){e.scrollIntoView()},300)})}
if(!ordem||!main)return;
var ids=ordem.split(',').filter(function(i){return B[i]});
var all=Object.keys(B),grab={};
function depth(id){var e=els(id)[0],d=0;while(e&&e!==main){e=e.parentElement;d++}return d}
all.sort(function(a,b){return depth(b)-depth(a)}).forEach(function(id){
  var list=els(id);if(!list.length)return;
  var wrap=null,inner=null,p=list[0].parentElement;
  while(p&&p!==main){var c=p.cloneNode(false);c.removeAttribute('id');if(c.classList)c.classList.remove('reveal');if(!wrap){wrap=inner=c}else{c.appendChild(wrap);wrap=c}p=p.parentElement}
  var frag=document.createDocumentFragment();list.forEach(function(e){(inner||frag).appendChild(e)});
  if(wrap)frag.appendChild(wrap);
  grab[id]=frag;
});
['#agosto','#corpo'].forEach(function(s){var e=document.querySelector(s);if(e)e.remove()});
[].slice.call(main.children).forEach(function(e){if(!e.textContent.trim()&&!e.querySelector('video,img,svg'))e.remove()});
ids.forEach(function(id){if(grab[id])main.appendChild(grab[id])});
var hid=document.createElement('div');hid.hidden=true;hid.setAttribute('aria-hidden','true');all.forEach(function(id){if(ids.indexOf(id)<0&&grab[id])hid.appendChild(grab[id])});main.appendChild(hid);
var bar=document.createElement('a');bar.href='organizar.html';bar.className='ordem-aviso';bar.textContent='Pré-visualização da tua ordem · voltar ao organizador';document.body.appendChild(bar);
})();</script><style>.ordem-aviso{position:fixed;top:12px;left:50%%;transform:translateX(-50%%);z-index:999;background:#e3ac80;color:#0e1a16;font:600 13px system-ui;padding:9px 16px;border-radius:30px;text-decoration:none;box-shadow:0 6px 20px #0006}</style>'''


def apply_preview(page):
    sels = {bid: s for bid, _, _, _, s in BLOCOS}
    return page.replace('</body>', PREVIEW_SCRIPT % json.dumps(sels, ensure_ascii=False) + '</body>', 1)


def build(root):
    data = [dict(id=b, parte=p, titulo=t, resumo=r) for b, p, t, r, _ in BLOCOS]
    tpl = (Path(__file__).parent / 'organizar-modelo.html').read_text()
    (root / 'organizar.html').write_text(tpl.replace('/*BLOCOS*/[]', json.dumps(data, ensure_ascii=False)))
