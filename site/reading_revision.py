"""Reader-led revision: clinical questions, mechanisms, then historical evidence."""
from pathlib import Path
import re
from editorial import block

HERE = Path(__file__).parent

def replace_once(page, old, new):
    if page.count(old) != 1:
        raise ValueError(f'Expected one editorial anchor: {old[:90]} ({page.count(old)} found)')
    return page.replace(old, new, 1)

def apply_reading_revision(page):
    page = replace_once(page,
        'Para percebermos por que razão os americanos optaram por lançar bombas atómicas sobre o Japão, temos de voltar a 1931.',
        'Começamos em 1931 para acompanhar a expansão japonesa e o caminho que levou à decisão americana de usar as bombas atómicas.')
    page = replace_once(page,
        '<strong class="city-death-number">74 mil mortos</strong>. As estimativas não permitem conhecer com exatidão o número de vítimas.',
        '<strong class="city-death-number">74 mil mortos</strong> até ao final de 1945. O relatório divulgado em 1950 estimou 73 884 mortes; aqui, o valor está arredondado. Tal como em Hiroxima, trata-se de uma estimativa, não de uma contagem exata.</p><p class="mortality-note">Os totais das duas cidades incluem mortes pelos diferentes efeitos dos bombardeamentos e pelas suas complicações. Não representam mortes exclusivamente por radiação, nem incluem todas as mortes ocorridas nas décadas seguintes.</p><p><a data-cite="true" href="https://nagasakipeace.jp/content/files/education/download/heiwa_nagasaki_c28.pdf">Nagasáqui — estimativa até dezembro de 1945, p. 12')
    # Close the added source before the original paragraph closes.
    page = page.replace('Nagasáqui — estimativa até dezembro de 1945, p. 12</p>', 'Nagasáqui — estimativa até dezembro de 1945, p. 12</a></p>')
    # Keep the conclusion of the historical sequence, without narrating the dates twice.
    page = re.sub(r'<p class="war-ending">.*?</p>',
        '<p class="war-ending">A rendição encerrou a guerra. Para quem tinha sobrevivido, começava uma luta diferente: tratar as feridas, procurar ajuda e viver com consequências ainda desconhecidas.</p>', page, count=1, flags=re.S)

    # Separate acute and late effects around the molecular explanation.
    start = page.index('<section class="rad-wrap rad-block" id="tempo">')
    timeline = block(page, start, 'section')
    split = timeline.index('<h3 id="efeitos-tardios"')
    acute = timeline[:split]
    bridge = '<p class="chapter-bridge">Os cuidados urgentes respondiam às primeiras lesões. O acompanhamento dos sobreviventes revelou também consequências que surgiam anos depois.</p>'
    acute = acute.replace(bridge, '')
    acute = acute.replace('<h2>O tempo dos efeitos.</h2>', '<h2>A explosão dura um instante.<br>Os efeitos têm outros tempos.</h2>')
    acute = acute.replace('A radiação inicial atua logo na explosão, mas algumas consequências só se tornam visíveis mais tarde. A dose absorvida é a quantidade de energia que a radiação deposita por unidade de massa do tecido. Os intervalos variam com a dose, os tecidos atingidos e a pessoa.',
        'Uma vítima podia sobreviver ao primeiro impacto e adoecer depois. Outras consequências só se tornariam visíveis anos mais tarde. Este percurso ajuda a distinguir o momento da exposição do momento em que aparecem os seus efeitos.')
    clock_start = acute.index('<div class="effects-clock">')
    clock = block(acute, clock_start, 'div')
    acute = acute.replace(clock, (HERE/'effects-timeline.html').read_text())
    acute = acute.replace('<div class="sar-heading">', '<p class="reading-question">Primeiro, os dias que se seguiram: por que razão alguém podia parecer melhorar e voltar a adoecer?</p><div class="sar-heading">', 1)
    acute = acute.replace('<h4>Exposições extremas</h4>', '<h4>O limite extremo da exposição</h4>')
    acute = acute.replace('São efeitos de situações extremas; não descrevem qualquer contacto com radiação.',
        'Esta é uma descrição clínica geral de exposições extremas. Não permite contar quantas vítimas de 1945 tiveram este quadro, nem separar, em cada morte rápida, o peso da radiação, do calor e dos traumatismos.')
    acute += '<p class="reading-question">Já vimos os sintomas. Mas como pode uma lesão invisível impedir o sangue de se renovar — ou alterar uma célula que sobrevive? Vamos aproximar-nos.</p></section>'
    late = '<section class="rad-wrap rad-block late-chapter" id="efeitos-tardios"><p class="rad-kicker">DOS MECANISMOS ÀS PESSOAS ESTUDADAS</p>' + timeline[split:]
    late = late.replace('<h3 id="efeitos-tardios" class="late-title">O que pode ficar para mais tarde?</h3>', '<h2>O que revelaram<br>os anos seguintes?</h2>',1)
    late = replace_once(late, '<div class="late-effects">', (HERE/'survivor-evidence.html').read_text()+'<div class="late-effects">')
    page = page[:start]+late+page[start+len(timeline):]
    journey = page.index('<section class="body-journey" id="celula"')
    page = page[:journey]+acute+page[journey:]

    # Each level of the body journey now adds a consequence instead of restarting it.
    page = replace_once(page, '<h3>A pele conta a primeira parte.</h3>', '<h3>Da ferida visível<br>à célula invisível.</h3>')
    page = replace_once(page,
        '<p>O calor pode destruir a barreira que nos protege. Uma queimadura pode atingir apenas as camadas superficiais ou avançar para tecidos mais profundos.<br><br><strong>Perda de proteção.</strong> A pele lesada facilita a entrada de microrganismos e a perda de líquidos. Quando a área queimada é extensa, todo o organismo pode ser afetado.</p>',
        '<p>O corpo que vemos é feito de tecidos; os tecidos são feitos de células. Vamos mudar de escala: da superfície lesada até às instruções que permitem às células funcionar e renovar-se.</p><p>O desenho reúne lesões possíveis para orientar a viagem. Não representa uma vítima específica.</p>')
    page = replace_once(page,
        'A pele funciona como uma barreira protetora. Quando essa barreira é destruída, os microrganismos conseguem entrar com mais facilidade e podem provocar infeções. Durante a recuperação, podem formar-se cicatrizes permanentes e espessas.',
        'Fechar uma ferida não significa recuperar exatamente a pele anterior. Durante a recuperação, podem formar-se cicatrizes permanentes e espessas.')
    page = replace_once(page,
        'Para uma ferida cicatrizar, o corpo precisa de produzir novas células, reconstruir o tecido e combater os microrganismos que entrem. Se a radiação também danificar as células que renovam os tecidos e reduzir as defesas do sangue, essas tarefas tornam-se mais difíceis. Não é apenas ter duas lesões ao mesmo tempo; uma pode dificultar a recuperação da outra.',
        'Vimos que as lesões podiam agravar-se umas às outras. Agora seguimos a reparação por dentro: produzir novas células e reconstruir tecido exige que a informação celular possa ser lida e copiada. É essa ligação que nos leva ao ADN.')
    page = replace_once(page, '<h2>Quatro letras.<br>Muitas instruções.</h2>', '<h2>Quatro letras.<br>Como ajudam a manter-nos vivos?</h2>')
    page = replace_once(page,
        'Para percebermos os efeitos da radiação, temos primeiro de perceber o que é o ADN.',
        'Uma ferida precisa de novas células. Uma célula precisa de instruções para produzir as moléculas com que trabalha. Onde estão essas instruções?')
    page = replace_once(page,
        '<p>Um gene é uma região do ADN; muitos genes contêm instruções para produzir proteínas. O ARN, ou ácido ribonucleico, é outra molécula: neste processo, o ARN mensageiro transporta uma cópia da informação. Os aminoácidos são as pequenas unidades que formam as proteínas. É como seguir uma receita: primeiro copia-se a informação de um gene para ARN mensageiro; depois, o ribossoma lê essa cópia e junta os aminoácidos pela ordem indicada. A cadeia dobra-se para adquirir uma forma que lhe permite funcionar.</p>',
        '<p>Um gene é uma região do ADN; muitos genes contêm instruções para produzir proteínas. O ARN, ou ácido ribonucleico, é outra molécula; o ARN mensageiro transporta uma cópia da informação. Os aminoácidos são as unidades que formam as proteínas. Vamos acompanhar uma receita, desde a cópia até à montagem.</p>')
    page = page.replace('<h3>Do ADN à proteína — 3D</h3>', '<h3>O mesmo processo, em 3D</h3>')
    page = page.replace('Vê como a informação do ADN é usada para montar uma proteína. Animação da yourgenome.',
        'Complemento opcional: depois de acompanhares os passos abaixo, podes rever o processo na animação da yourgenome.')
    # Retain the animated double break; reserve the names and comparison of repair paths for later.
    page = replace_once(page,
        'Uma possibilidade é voltar a unir as extremidades partidas. Essa reparação pode resultar, mas também pode perder ou alterar informação. Em certas fases da vida da célula, existe outra opção: usar uma cópia correspondente do ADN como referência, como consultar uma «cópia de segurança». Nenhum método é infalível.',
        'As extremidades voltam a aproximar-se. Na animação, acompanhamos uma tentativa de união. Mas fechar uma quebra e recuperar toda a informação não são necessariamente a mesma coisa. A seguir, vamos comparar as opções de reparação.')
    page = page.replace('<h3>Como se repara uma escada partida?</h3>', '<h3>Reparar: unir as pontas<br>ou consultar uma cópia?</h3>')
    # Remove repeated definitions here: the interactive ladder already teaches single/double breaks.
    repair_start = page.index('id="reparacao"')
    repair_open = page.rfind('<',0,repair_start)
    repair = block(page,repair_open,'section')
    revised = repair
    articles=list(re.finditer(r'<article\b[^>]*>.*?</article>',repair,re.S))
    if len(articles)>=4:
        revised=revised.replace(articles[0][0],'').replace(articles[1][0],'')
        revised=revised.replace('class="rad-kicker">03</span>', 'class="rad-kicker">01</span>').replace('class="rad-kicker">04</span>', 'class="rad-kicker">02</span>')
        page=page.replace(repair,revised,1)
    # Avoid an unproductive second explanation of the same three cell outcomes.
    page=page.replace('O corpo tem mecanismos de reparação. Algumas enzimas funcionam como uma «equipa de limpeza»: reconhecem bases danificadas, retiram a parte alterada e ajudam a repor a sequência correta, usando a informação da outra cadeia. Nem todos os danos são detetados ou reparados com sucesso.',
        'Além de unir quebras, a célula pode remover bases danificadas e substituí-las: uma «equipa de limpeza» molecular. O resultado dessa reparação abre três caminhos. O terceiro ajuda-nos a perceber o risco de cancro.')
    page=page.replace('<h4>Reparação correta</h4><p>A célula pode continuar a funcionar normalmente.</p>', '<h4>Reparação correta</h4><p>A informação é recuperada e a célula pode continuar a funcionar.</p>')
    page=page.replace('<h4>Morte ou paragem</h4><p>Uma lesão grave pode matar a célula ou impedir que continue a dividir-se.</p>', '<h4>Morte ou paragem</h4><p>Se muitas células deixarem de renovar um tecido, podem surgir os efeitos agudos que vimos antes.</p>')
    page=page.replace('<h4>Alteração persistente</h4><p>Se uma mudança ficar fixada na sequência do ADN, há uma mutação. Muitas não causam cancro.</p>', '<h4>Alteração persistente</h4><p>A célula sobrevive, mas uma mutação pode ficar. O que acontece se afetar o controlo da divisão?</p>')

    # Explicitly label the kind of evidence, without turning possibilities into historical counts.
    page=page.replace('<h2>A fertilidade:<br>capacidade de ter filhos</h2></header>', '<h2>A fertilidade:<br>capacidade de ter filhos</h2></header><p class="rad-intro">Ter filhos, transmitir uma alteração genética e expor um feto à radiação são três questões diferentes. Comecemos pelas células que tornam a reprodução possível.</p><p class="evidence-context"><strong>Mecanismo biológico.</strong> As fontes do National Cancer Institute explicam efeitos dos tratamentos oncológicos, incluindo radioterapia. Sustentam a explicação seguinte, mas não medem a frequência de infertilidade nos sobreviventes de 1945.</p>')
    page=page.replace('<h3>A exposição durante a gravidez é uma situação diferente</h3>', '<h3>E se a exposição acontecer<br>durante a gravidez?</h3><p class="evidence-context"><strong>Uma exposição direta.</strong> A explicação seguinte descreve possibilidades clínicas gerais, dependentes da dose e da fase do desenvolvimento. Não é uma lista de efeitos ocorridos em todas as gravidezes após os bombardeamentos.</p>')
    anchor='<p>Um problema causado por exposição direta durante a gravidez não é, por isso, automaticamente hereditário.</p>'
    page=replace_once(page,anchor,anchor+'''<aside class="evidence-context"><h4>O que foi observado em Hiroxima e Nagasáqui?</h4><p>Entre pessoas expostas antes de nascer, os estudos identificaram efeitos no desenvolvimento cerebral, sobretudo após exposição entre as 8 e as 15 semanas depois da fecundação. A dose e a fase do desenvolvimento faziam diferença. Isto é exposição do próprio feto; distingue-se dos estudos dos filhos concebidos depois da exposição dos pais.</p><a data-cite="true" href="https://www.rerf.or.jp/library/scidata/tr_all/TR1987-16.pdf">RERF — desenvolvimento cerebral após exposição intrauterina</a></aside>''')

    # Replace the repeated city photos with an analysis of what a testimony can establish.
    i=page.index('<div class="witness-photos">'); photos=block(page,i,'div')
    page=page.replace(photos,(HERE/'witness-reading.html').read_text(),1)
    page=page.replace('<p class="rad-note">Estas fotografias mostram o contexto da cidade. Não identificam Hiroko nem o percurso que descreve.</p>','')
    page=page.replace('Ouvir a sua voz ajuda-nos a ligar os efeitos que estudámos à experiência de uma pessoa.', 'Ao ouvir, acompanha três momentos: o clarão, a saída do escritório e a procura de refúgio. O que muda entre o perigo inicial e o caminho pela cidade?')
    # Menu follows the actual reading order so the chapter indicator stays meaningful.
    menu_start=page.index('<nav id="chapter-menu"'); menu=block(page,menu_start,'nav')
    items=[('contexto','Contexto histórico'),('manhattan','Projeto Manhattan'),('hiroxima','Hiroxima'),('nagasaki','Nagasáqui'),('fissao','Da explosão ao corpo'),('tempo','Os primeiros efeitos'),('celula','Da ferida à célula'),('adn','ADN e proteínas'),('danos','Danos e reparação'),('cancro','Como pode surgir cancro'),('efeitos-tardios','Estudos e efeitos tardios'),('fertilidade-familia','Fertilidade e gravidez'),('consequencias-psicologicas','Consequências psicológicas'),('hiroko-nagaki','Hiroko Nagaki'),('memoria','Sobreviventes e memória'),('conclusao','Conclusão'),('glossario','Glossário'),('fontes','Bibliografia')]
    page=page.replace(menu,'<nav id="chapter-menu" aria-label="Capítulos do trabalho" hidden>'+''.join(f'<a href="#{id}">{name}</a>' for id,name in items)+'</nav>',1)
    page=page.replace('<a href="#tempo">Ao longo do tempo</a>', '<a href="#efeitos-tardios">Os estudos</a>')
    page=page.replace('<a href="#celula">A célula</a>', '<a href="#tempo">Os sintomas</a><a href="#celula">A célula</a>')
    page=page.replace('<a href="#tempo">O que acontece depois?</a>', '<a href="#tempo">Quando aparecem os efeitos?</a>')
    page=page.replace('</head>','<link rel="stylesheet" href="site/reading-revision.css?v=2"></head>')
    return page
