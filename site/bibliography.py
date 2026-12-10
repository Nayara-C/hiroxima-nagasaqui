"""Keep reference links at the end, without disturbing navigation or SVG markup."""
import re
from hashlib import sha1
from reference_metadata import REFERENCES, INSTITUTIONS
from html import escape, unescape
from urllib.parse import urlparse

def text(markup):
    return unescape(re.sub('<[^>]+>', '', markup)).replace('↗', '').strip()

def reference_id(url):
    return "ref-" + sha1(url.encode()).hexdigest()[:10]

def organize_sources(page):
    body, footer = page.split('<footer id="fontes"', 1)
    footer = '<footer id="fontes"' + footer
    credits = re.search(r'<details class="credits">(.*?)</details>', footer, re.S).group(1)
    credits = re.sub(r'<summary>.*?</summary>', '<h3>Imagens: autoria, origem e licenças</h3>', credits, flags=re.S)
    video_credit = re.search(r'<p id="credito-video-abertura">.*?</p>', footer, re.S).group(0)
    groups = {k: {} for k in ['Contexto histórico', 'Radiação, células e saúde', 'Vídeos e testemunhos', 'Fotografias dos sobreviventes']}
    overrides = {
        'https://www.youtube.com/watch?v=gG7uCskUOrA': 'yourgenome — From DNA to protein (animação)',
        'https://www.youtube.com/watch?v=s75T5g0TSFM': 'Museu Memorial da Paz de Hiroxima — testemunho de Hiroko Nagaki',
        'https://commons.wikimedia.org/wiki/File:Sumiteru_Taniguchi_back.jpg': 'Sumiteru Taniguchi — registo das queimaduras nas costas, janeiro de 1946; fonte e licença',
        'https://www.rerf.or.jp/en/programs/roadmap_e/health_effects-en/late-en/': 'RERF — efeitos tardios nos sobreviventes',
    }
    def register(url, label):
        if not url.startswith(('https://','http://')): return
        label = REFERENCES.get(url, {}).get('title', overrides.get(url, text(label)))
        label = re.sub(r'^Fonte:\s*', '', label)
        if 'Fonte e licença' in label: label = 'Queimaduras com o padrão do quimono — fotografia e licença (NARA 519686)'
        if 'youtube.com' in url or 'hpmm-db.jp' in url or 'icanw.org/a_survivor_and_advocate' in url: group = 'Vídeos e testemunhos'
        elif 'Taniguchi' in url or 'kimono' in url or '519686' in url or 'nagasakipeace.jp' in url: group = 'Fotografias dos sobreviventes'
        elif any(domain in url for domain in ['cancer.gov','cdc.gov','rerf.or.jp','yourgenome.org','env.go.jp','ncbi.nlm.nih.gov','remm.hhs.gov','icrc.org']): group = 'Radiação, células e saúde'
        else: group = 'Contexto histórico'
        groups[group].setdefault(url, label)
    pattern = r'<a\b([^>]*?)href="([^"]+)"([^>]*)>(.*?)</a>'
    for m in re.finditer(pattern, body, re.S): register(unescape(m[2]),m[4])
    old_sources = re.search(r'<div class="source-links">(.*?)</div>', footer, re.S).group(1)
    for m in re.finditer(pattern,old_sources,re.S):register(unescape(m[2]),m[4])
    register('https://www.rerf.or.jp/en/programs/roadmap_e/health_effects-en/late-en/', '')
    def remove_reference(m):
        url=unescape(m[2])
        if url.startswith(('http://','https://')) and 'data-cite="true"' in m[1]+m[3]:
            return '<a class="evidence-link" href="#'+reference_id(url)+'">'+escape(text(m[4]))+' · bibliografia</a>'
        if url.startswith(('http://','https://','#credito-')): return ''
        # Opening an image remains an image control, not an inline source link.
        if 'map-expand' in m[1]:
            return '<button type="button" class="map-expand" data-open-map="'+escape(url,quote=True)+'">Ampliar mapa</button>'
        return m[0]
    body = re.sub(pattern,remove_reference,body,flags=re.S)
    bibliography = '<footer id="fontes" class="wrap bibliography"><div class="footer-heading"><div><p class="eyebrow">DOCUMENTAÇÃO</p><h2>Bibliografia e fontes.</h2></div><a href="#inicio">Voltar ao início ↑</a></div><p>Fontes do contexto histórico, das explicações científicas e dos materiais audiovisuais. Os títulos são os originais quando registados; nos restantes casos, apresentam uma descrição em português do recurso. Muitas páginas estão em inglês.</p>'
    for heading,entries in groups.items():
        bibliography += '<section class="bibliography-group"><h3>'+heading+'</h3><ul>'
        for url,label in entries.items():
            record = REFERENCES.get(url, {})
            domain = urlparse(url).netloc
            institution = record.get('institution') or next((name for host,name in INSTITUTIONS.items() if domain == host or domain.endswith('.'+host)), '')
            if 'youtube.com' in domain:
                institution = 'Museu Memorial da Paz de Hiroxima · YouTube' if 's75T5g0TSFM' in url else 'yourgenome · YouTube'
            date = record.get('date', 'Data de publicação não registada')
            checked = ' · Consultado em '+record['checked'] if record.get('checked') else ''
            bibliography += '<li id="'+reference_id(url)+'"><a href="'+escape(url,quote=True)+'" target="_blank" rel="noopener noreferrer">'+escape(label)+'</a><span class="reference-meta">'+escape(institution+' · '+date+checked)+'</span><small>'+escape(domain)+'</small>'
            if record.get('use'):
                bibliography += '<p class="reference-use">Utilização neste trabalho: '+escape(record['use'])+'</p>'
            bibliography += '</li>'
        bibliography += '</ul></section>'
    bibliography += '<section class="bibliography-group">'+video_credit+'</section><section class="credits bibliography-group">'+credits+'</section><div class="footer-bottom"><span>HIROXIMA E NAGASÁQUI</span><span>UM TRABALHO DE NAYARA</span><span>HISTÓRIA · CIÊNCIA · MEMÓRIA</span></div></footer></body></html>'
    return body+bibliography
