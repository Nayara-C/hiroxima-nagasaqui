# Versão redesenhada

Cópia da **Versão melhorada** com um novo design: paleta, tipos de letra e movimento.
Os textos, as imagens, as fontes e a estrutura do trabalho **não mudaram**. A pasta «Versão melhorada» não foi alterada.

Abrir `Abrir site.command` (ou `index.html`). Depois de editar textos, regenerar com `python3 site/build.py` nesta pasta.

## Paleta — «papel, carvão e brasa»
| Papel | Cor | Uso |
|---|---|---|
| Papel | `#f3efe7` | fundo principal, mais claro e limpo |
| Cartões | `#e9e3d7` | blocos sobre o papel |
| Tinta | `#191b1a` | texto |
| Texto secundário | `#5d5f59` | legendas, notas |
| Brasa | `#a9401d` | destaque sobre papel (datas, etiquetas) — contraste 5,3:1 |
| Âmbar | `#eaa66e` | destaque sobre fundo escuro — contraste 9:1 |
| Carvão | `#121413` / `#1e2120` | secções escuras (antes verde-escuro) |

- Todos os pares de texto passam o nível AA de contraste (≥ 4,5:1).
- Os **esquemas científicos** (pele, células, ADN) mantêm as cores originais, porque cada cor tem significado. Na parte do corpo, os verdes claros ficam como acento «sálvia» da ciência.
- Os **azuis da água** (rios no mapa de Hiroxima) mantêm-se.
- A troca de cores está em `site/paleta.py` (corre-se uma vez; é seguro correr de novo).

## Tipos de letra (guardados na pasta, funcionam sem Internet)
- **Newsreader** — títulos e textos de abertura (serifa editorial).
- **Source Sans 3** — texto corrido.
- **IBM Plex Mono** — datas, etiquetas e números, como num documento de arquivo.
- Os números das vítimas passam a serifa sem negrito, mais sóbrios.
- Licença: SIL Open Font License 1.1 (Google Fonts). Ficheiros em `site/fonts/`.

## Movimento
Discreto e com propósito; tudo para com o botão «Movimento» ou com a opção do sistema «reduzir movimento».
- **Fotografias de arquivo «revelam-se»** uma vez, como numa câmara escura (de sépia desfocada a nítida).
- **Títulos de capítulo** entram uma vez com uma máscara que sobe.
- As entradas que já existiam ficaram mais suaves (curva personalizada e leve desfocagem).
- **«Saber mais»** abre com suavidade e o «+» roda para «×».
- Botões afundam ligeiramente ao premir; cartões sobem 2 px com sombra; ligações e menu com sublinhado que se desenha.
- Barra de progresso de leitura em gradiente brasa → âmbar.
- Deliberadamente **sem** contadores animados nos números de vítimas, sem efeitos a piscar e sem animações em ciclo.

## Ficheiros novos
- `site/redesenho.css` — camada de design (carregada por último).
- `site/redesenho.js` — revelação das fotografias e dos títulos.
- `site/redesenho.py` — liga os ficheiros acima à página (chamado em `build.py`).
- `site/paleta.py` — troca de cores e de tipos de letra nos CSS.
- `site/fonts.css` e `site/fonts/` — tipos de letra locais.

## Verificado
- Texto da página idêntico ao da Versão melhorada (só mudaram códigos de cor e as ligações aos ficheiros novos).
- 1440 px e 390 px (telemóvel), sem deslocamento horizontal.
- Todas as fotografias e títulos ficam visíveis ao percorrer a página.
- Movimento reduzido (botão e opção do sistema): tudo aparece logo no estado final.
- Sem erros novos na consola.
