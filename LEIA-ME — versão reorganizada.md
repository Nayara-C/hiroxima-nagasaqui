# Versão reorganizada

Cópia da **Versão redesenhada** com uma nova ordem. As pastas «Versão melhorada» e «Versão redesenhada» não foram alteradas.

Abrir `Abrir site.command` (ou `index.html`). Depois de editar, regenerar com `python3 site/build.py` nesta pasta.

## O que mudou
1. **Abertura:** a animação do bombardeamento passa a ser o vídeo inicial e começa sozinha (sem som, porque os navegadores bloqueiam o som automático; há um botão «Ligar som»). O vídeo do teste Grable saiu.
2. **Parte do corpo, do exterior para o interior** (5 camadas):
   1. **O exterior:** pela ordem em que chegaram — clarão e calor, pessoas desaparecidas perto do centro e a sombra nos degraus, onda de choque e destroços, incêndios — com as distâncias de cada lesão; fotografias das queimaduras.
   2. **Por baixo da pele:** vias respiratórias, órgãos, músculos e ossos, lesões combinadas (a animação que desce pelo corpo).
   3. **A radiação — SAR:** irradiação e contaminação, chuva negra, SAR, e os sinais da radiação no exterior do corpo (cabelo, manchas na pele).
   4. **As células:** ADN, mutações, cancro, estudos, fertilidade.
   - **Fecho:** «Porque é que alguém podia parecer melhorar — e voltar a adoecer?», explicado em 4 passos, com a fábrica do sangue e a cronologia de todos os efeitos.
   5. **A mente:** consequências psicológicas, Hiroko Nagaki e a discriminação (secção nova).
3. A secção da distância ao hipocentro (os círculos) saiu; as distâncias estão no texto.

## Fotografias da camada 1 (pasta assets/imagens/07-sobreviventes)
- `assets/imagens/07-sobreviventes/sombra-degraus-sumitomo-1946.jpg` — fotograma do filme militar americano «Flash Burn and Shadow Detail», 1946 (U.S. National Archives, 342-USAF-11077). Domínio público, via Wikimedia Commons: https://commons.wikimedia.org/wiki/File:Human_Shadow_Etched_Position_-_shadow.jpg

- `queimaduras-rosto-kugata-1945.jpg` — Toyoko Kugata no Hospital da Cruz Vermelha de Hiroxima, 6 out. 1945, fotografia de Kikuchi Shunkichi (Commons: Victim_of_Atomic_Bomb_003.jpg).
- `bebe-ferido-explosao-nagasaki-1945.jpg` — bebé ferido pela explosão, estação de Michino-o, Nagasáqui, 10 ago. 1945, fotografia de Yamahata Yōsuke (Commons).
- `queimaduras-costas-hiroxima-1945.jpg` — vítima com queimaduras nas costas, Hiroxima, fim de ago. 1945 (Commons).
- Estas três são fotografias japonesas de 1945, em domínio público segundo a regra japonesa para fotografias antigas, tal como indicado nas fichas do Commons. Estão escondidas até se clicar «Mostrar fotografia».

## Fotografias dos sinais da radiação (camada 3, «E no exterior do corpo?»)
- `queda-cabelo-menina-1945.jpg` — menina que perdeu o cabelo pela radiação, set. 1945, fotografia de Matsumoto Eiichi (Commons: A_girl_losing_her_hair_due_to_the_exposure_to_radioactivity.png). Domínio público segundo a ficha.
- `queda-cabelo-manchas-kimura-1945.jpg` — vítima de Hiroxima com queda de cabelo e manchas de hemorragia, ago. 1945, fotografia de Kimura Gon'ichi (Commons). Domínio público segundo a ficha.
- `lesao-pele-radiacao-fluoroscopia.jpg` — lesões da pele por raios X em procedimentos médicos (não é de 1945; a legenda diz isso). L. K. Wagner; Vlietstra et al., CC BY-SA 3.0 (Commons: Fluoroscopy_burn.jpg).
- Estas não mostram feridas abertas, por isso ficam visíveis (sem botão).
- Cada fotografia tem agora a sua própria entrada na bibliografia (antes apareciam todas com o nome da fotografia do quimono).

## Avaliação (Lighthouse 12.8, 9 dez. 2026)
| | Telemóvel antes → depois | Computador antes → depois |
|---|---|---|
| Desempenho | 53 → 66 | 96 → 96 |
| Acessibilidade | 97 → 100 | 97 → 100 |
| Boas práticas | 96 → 100 | 96 → 100 |
| SEO | 100 → 100 | 100 → 100 |
- Foto do Little Boy: cópia mais leve `little-boy-tinian-1945-web.jpg` (3,2 MB → 0,5 MB; o original fica na pasta).
- Contraste AA nas letras pequenas da bibliografia, dos números de referência e da comparação de vítimas.
- Botões das etapas do cancro: o nome lido em voz alta começa pelo número visível.
- O vídeo inicial deixou de ter o papel de «botão» (continua a responder a Enter).
- Ícone do separador (acabou o erro 404 do favicon).
- Vídeo de abertura comprimido: `bombardeamento-web.mp4`, 1280×720, com som (9,6 MB → 2,4 MB; o original fica na pasta). Feito com as ferramentas de vídeo do macOS (AVFoundation).
- A página inteira passou de 13,5 MB para 6,5 MB. A nota de desempenho no telemóvel não mudou (66): o que ainda atrasa o primeiro ecrã são as 9 folhas de estilo carregadas em separado.

## Perguntas para o leitor (10 dez. 2026)
- **Testa-te:** 6 cartões com 13 perguntas, no fim de cada parte (contexto, cidades, exterior, radiação, células, mente). Cada resposta mostra logo uma explicação tirada do texto do site; pode tentar-se de novo.
- **Qual escolherias?** nas 5 opções de Truman: as dúvidas só aparecem depois de o leitor escolher.
- **Para pensar:** pergunta aberta no fim da conclusão (o que se escreve não é guardado nem enviado).
- **Menu do topo:** passou a ter «O corpo».
- **Abertura:** «No fim, vais conseguir» (4 objetivos), cerca de 1 hora de leitura e tempo de cada parte (história ~10 min, corpo ~40 min, vidas ~7 min, a 200 palavras por minuto).
- **Glossário:** passou de 6 para 17 termos, por ordem alfabética. A primeira vez que cada termo aparece no texto fica sublinhado a pontos: ao clicar, a definição abre no fundo do ecrã sem sair do sítio (Esc ou clicar fora fecha), com ligação «Ver no glossário».
- **Blocos mais leves:** na SAR saiu a caixa que repetia a lista dos glóbulos brancos, plaquetas e glóbulos vermelhos; três notas técnicas (o «100%» do gráfico da leucemia, os limites do estudo, o que a descrição do limite extremo não permite saber) passaram para «Saber mais».
- **Estilos num só ficheiro:** ao gerar o site, os 10 ficheiros de estilo são juntos em `site/site.css` (pela mesma ordem). **Continua a editar os ficheiros separados** — o `site.css` é refeito a cada `python3 site/build.py` e não deve ser editado à mão.
- A capa do Projeto Manhattan ainda usava a foto de 3,2 MB como fundo: passou para a versão leve. A página inteira tem agora 3,7 MB (eram 13,5 MB).
- **«1945» gigante:** saiu do regresso a agosto (o título já diz o ano); fica no início e na viagem 1945 → 1939, onde o número muda.
- **Desempenho no telemóvel (Lighthouse):** 65 no servidor local, que não comprime ficheiros; 79 com compressão, como num alojamento real (GitHub Pages, Netlify).
- Ficheiros: `site/perguntas.py` (textos das perguntas — editar aqui), `site/perguntas.js`, `site/perguntas.css`.

## Por fazer
- O organizador (`organizar.html`) ainda mostra os blocos da ordem antiga.

## Ficheiros novos
- `site/reorganizacao.py` — a nova ordem e os textos de ligação (chamado em `build.py`).
- `site/reorganizacao.css`, `site/reorganizacao.js` — estilo dos blocos novos e botão de som.

## Ajustes de 10 dez. 2026 (`site/ajustes.py`, `ajustes.css`, `ajustes.js`)

- **Animações ao lado do texto:** a bola de fogo a crescer, com os valores ao lado (600 m, menos de 1 s, 7000 °C, 3000–4000 °C, 2 s); uma célula; o ribossoma a montar uma proteína; pessoas a afastarem-se de uma sobrevivente e a cochichar. Tocam ao entrar no ecrã. Com «Movimento» desligado, mostram logo o estado final.
- **Decisão de Truman:** o texto «O Governo de Harry Truman decidiu…» só aparece depois de o leitor escolher uma opção.
- **Glossário:** a definição de «queloide» mostra uma fotografia (U.S. National Archives 292634, domínio público).
- **Retirado:** a legenda dos tipos de evidência, a tabela «Ler o relato com o que aprendemos» e a nota «O limite do relato», e a pergunta «Para pensar».
- **Assinatura** («Um trabalho de Nayara · História» e o objetivo) passou para o fim da página.
- O texto «Por baixo da superfície» está maior.
- **Mapa do Japão** (`site/mapa.py`, dados em `site/japao-mapa.json`): antes de Hiroxima, a secção «Onde ficam as duas cidades» mostra o Japão com as províncias de Hiroxima e Nagasáqui destacadas, o hipocentro de cada bomba, Tóquio como referência e um detalhe ampliado da zona. Contornos: Global Map Japan (GSI), via dataofjapan/land — para uso não comercial, basta indicar a fonte (já está na legenda).
- **Vídeo de introdução** (`site/introducao.py`, `assets/videos/introducao/`): gravado no Photo Booth, com animações por cima (temas, objetivos, pergunta central) acertadas pelas pausas da voz, e o som normalizado. Fica antes de «O que vais encontrar»; a descida automática da abertura pára agora aqui. Uma cópia para entregar está em «Introdução — Nayara (com animações).mp4», na pasta de cima.
- **18 dez.:** o vídeo de introdução abre agora o site, antes da animação do bombardeamento; saiu «O que vais encontrar». A animação de abertura começa quando aparece no ecrã. No vídeo, a autora foi recortada do fundo (Vision do macOS) e posta sobre um fundo escuro com brilho cor de brasa e o mapa da zona das duas cidades. Cópias para entregar, na pasta de cima: «Introdução — Nayara (fundo novo).mp4» e «Introdução — Nayara (com animações).mp4» (fundo original, neutro).
- **18 dez. (tarde):** saiu «Ler o que digo no vídeo». Quando a introdução acaba, a página desce até à animação do bombardeamento, que começa com som (se o navegador bloquear o som, a animação começa sem som e o som liga-se ao primeiro clique ou tecla). Corrigida a descida automática depois da animação, que deixara de funcionar quando a introdução passou para o início. Novo vídeo de conclusão (`assets/videos/conclusao/`), antes da conclusão escrita, com o mesmo fundo e animações; cópias para entregar na pasta de cima.
