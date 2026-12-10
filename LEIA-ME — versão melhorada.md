# Versão melhorada

Cópia separada do site. O original, na pasta acima, não foi alterado.

Abrir `index.html` (ou `Abrir site.command`). Depois de editar textos, regenerar com `python3 site/build.py` nesta pasta.

As alterações estão todas em `site/melhorias.py`, `site/melhorias.css` e `site/melhorias.js`; `build.py` só ganhou a chamada a estes ficheiros.

## O que mudou (pontos da crítica)
- **4 · Decisão americana:** cartões com as cinco opções em discussão em 1945, a dúvida associada a cada uma e uma pergunta para debate.
- **5 · Números:** Hiroxima e Nagasáqui lado a lado, com o mesmo período (até dez. 1945), a margem de incerteza e a indicação de que são mortes por todas as causas, não só por radiação.
- **6 · Ciência cativante:** cada capítulo científico abre com uma pergunta e uma ligação direta às vítimas; teste rápido interativo de 4 perguntas antes dos estudos; o aprofundamento mantém-se.
- **7 · Repetições:** escada de corda, definição de radiação ionizante, hipocentro, mutação ≠ cancro, cicatrizes, frase final duplicada e vídeo da síntese proteica (agora depois da animação, como revisão).
- **8 · Cronologia médica:** cronologia deslizante com 8 etapas datadas (0 s, horas, 1–3 semanas, ≈1 mês, 4–14 meses, 1–2 anos, ≈2 anos, décadas), cada uma com fonte.
- **9 · Como sabemos:** reconstrução das doses (entrevistas, DS02, tijolos e telhas, cromossomas e esmalte dos dentes, incerteza de ±35%) e gráfico dose‑resposta da leucemia (6% → 100%).
- **10 · Possibilidade vs. evidência:** selos «Observado nos sobreviventes», «Mecanismo biológico», «Descrição clínica geral» e «Não demonstrado», com legenda; nota explícita sobre o que não se sabe da fertilidade.
- **11 · Testemunho:** síntese mais concreta da ficha do museu e tabela «o que Hiroko descreve / o que o trabalho explica / o que não podemos concluir», incluindo a dose estimada a 4 km.
- **14 · Bibliografia:** formato uniforme, numerada [n], com língua, data (s.d. quando não existe) e as partes do trabalho onde cada fonte é usada; créditos das imagens traduzidos.
- **Extra:** legenda visível no vídeo de abertura (teste de 1953), mapa do trabalho com a pergunta central, correção de uma ligação ilegível no testemunho.

## Ainda para a Nayara
- Conclusão (ponto 12): a reflexão pessoal deve ser escrita por ti.
- Testemunho: se quiseres apresentá‑lo em aula, identifica no vídeo os minutos do clarão, da saída e da fuga.

## Ronda 2 (2 dez., notas da Nayara)
- Hierarquia tipográfica única (`site/hierarquia.css`): títulos de capítulo, de secção, de cartão, etiquetas e texto corrido com tamanhos consistentes.
- Fotografia da nuvem sobre Hiroxima maior, sem recorte, fixa ao lado do texto enquanto se lê.
- Retirado o bloco «Onde fica o hipocentro?» / Hiroko da secção de Hiroxima.
- Nova secção «Hiroxima, quilómetro a quilómetro»: animação da explosão (queda, clarão, onda de choque), zoom ao hipocentro e círculos de 1, 2 e 3 km com o que aconteceu em cada um, resumo dos alcances e explicação de porque isto importa para o trabalho. Fontes: RERF.
- Nagasáqui: Fat Man ao lado de «A distância não conta tudo».
- Decisão: retirados a pergunta para debate e os dois parágrafos (alternativas; União Soviética) — os cartões substituem-nos.
- Efeitos: retirado o explorador de distâncias (repetia os círculos); as ligações remetem para a nova secção. Texto de Hiroko ligado aos círculos.

## Ronda 3 — a distância como fio condutor
- A secção dos quilómetros passou de Hiroxima para o início da parte do Corpo («A distância ao hipocentro»): explosão → hipocentro → 1 km → 2 km → 3 km e mais longe, agora descrevendo o que acontecia ao corpo em cada círculo, com botões para o capítulo correspondente.
- Cada capítulo do Corpo começa com um mini-mapa de círculos que indica a que distância estamos (até 1 km: SAR e células; ~2 km: ADN, cancro, estudos, fertilidade; todas as distâncias: consequências psicológicas; 4 km: Hiroko).
- Espaço previsto para a animação do bombardeamento (prompt na conversa): colocar o vídeo antes do mapa.
