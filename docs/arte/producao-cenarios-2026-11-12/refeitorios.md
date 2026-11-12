# Refeitórios e copa interna — produção de 12/11/2026

Sete PNGs produzidos com `image_gen` built-in e inspecionados individualmente. Caminhos e variantes alinhados antes da geração com o integrador `ctx_025ed6959295` (resposta `msg_d6aad24bd8d2`). Prompts completos, fontes e SHA-256 estão em `refeitorios.json`. Sem alteração de runtime, HTML, áudio, CG, SDK ou commits por este produtor.

| Família | Arquivos em game/images/bg | Consumidor e luz |
| --- | --- | --- |
| Polo | refeitorio_tarde.png; refeitorio_noite.png | scene_11 e POI Saúde. Dia neutro para 13h12–13h24 e acesso diurno; noite para semanas 2/5/6 às 19h30. |
| Torre | refeitorio_torre_tarde.png; refeitorio_torre_noite.png | co_10 às 12h30 e POI corporativo. Salão do segundo andar; semana 2 permite acesso até 19h30. |
| Universidade | bandejao_universitario_tarde.png; bandejao_universitario_noite.png | POI bandejao e observações Startup; semana 5 permite acesso até 19h30. |
| Casarão, copa interna | copa_casarao_tarde.png | st_10, 12h30–13h30, marmita coletiva. Não é café público do térreo. |

Os nomes `tarde` mantêm o contrato combinado, mas representam luz diurna neutra, não pôr do sol. Nenhuma variante matinal adicional foi combinada. O integrador deve usar a base diurna onde o relógio assim exigir e preservar os horários existentes.

## Identidade e revisão

Polo: reconstrução funcional do restaurante/bar legado, com bandejas, distribuição, mesas laváveis, vidro e concreto ligados ao edifício baixo. O original está preservado em `_deprecated/originais/refeitorios/refeitorio_tarde.png`. A primeira geração parecia render arquitetônico; o estudo foi preservado e o acabamento revisto com a academia como referência.

Torre: salão amplo, infraestrutura de bufê e devolução, pedra clara, esquadrias escuras e vista à altura das copas das árvores. Mesa da janela e mesa central correspondem às alternativas de co_10. A linguagem é mais sóbria que a do Casarão.

Bandejão: concreto estrutural, azulejos verdes, bancos coletivos e passagem coberta do campus. A revisão recuou a mesa central e adicionou luminárias permanentes antes de derivar a noite. O estudo inicial foi preservado.

Casarão: cozinha de apoio doméstica, mesa comprida, janelas arqueadas verdes, madeira e alvenaria caiada. A revisão aproximou o acabamento do coworking aprovado e reduziu o aspecto de reboco degradado. O estudo foi preservado. Não há balcão comercial nem acesso público desenhado.

As três noites removem as manchas de sol e usam luminárias internas, exterior escuro e luzes localizadas. Âncoras foram inspecionadas antes da derivação. Revisão visual confirma identidade e continuidade geral; não certifica alinhamento perfeito por pixel.

## Geometria para integração

Coordenadas aproximadas medidas visualmente, normalizadas de 0 a 1, na ordem x/y. São pontos de partida, não hotspots certificados. Todos os arquivos são 1672×941, exceto Polo noite, 1671×941; preservar o dimensionamento para o canvas do jogo e conferir qualquer dissolução. Não houve upscale ou recorte posterior.

| Família | Apoio principal, quadrilátero aproximado | Piso / restrição |
| --- | --- | --- |
| Polo | mesa central: (0.42,0.444), (0.59,0.444), (0.628,0.481), (0.38,0.481) | Piso frontal abaixo de y=0.70. Encostos ocultam parte do tampo; props devem ficar na superfície, não sobre encostos. |
| Torre | mesa central: (0.38,0.513), (0.55,0.513), (0.568,0.548), (0.358,0.548); janela: (0.74,0.527), (0.91,0.527), (0.99,0.556), (0.78,0.565) | Piso frontal abaixo de y=0.77; mesas da janela ocupam lateral direita em profundidade. |
| Bandejão | mesa central: (0.34,0.529), (0.45,0.529), (0.506,0.584), (0.36,0.59) | Corredor direito livre; bancos à esquerda persistem até primeiro plano. Não presumir que qualquer posição lateral serve para sentar. |
| Copa Casarão | mesa longa: (0.26,0.548), (0.72,0.548), (0.815,0.59), (0.215,0.59) | Piso frontal abaixo de y=0.84, com cadeiras até aproximadamente y=0.82. Mesa longa atravessa os dois grupos narrativos. |

Alimentos, marmitas, bolo, travessas, canecas, celular e pessoas não foram fixados na base: devem responder ao estado da cena. Bandejas empilhadas e equipamentos de distribuição são infraestrutura permanente. O tampo da copa pode receber pratos e travessas, mas sua largura projetada exige escala moderada; não usar ícone de inventário como objeto de mesa.

Segundo o integrador, não há CG associada aos três almoços em data/cgs. Os sprites atuais usam left/right_zoom: cena sentada ainda exige pose/enquadramento e oclusão local de mesa/cadeira, ou composição frontal adequada. Não basta reduzir o sprite sobre o tampo. Conferir fonte normal/ampliada, HUD, mouse, teclado e props no motor. Esta entrega não executou esses testes nem os declara aprovados. Novas câmeras substituem a geometria do bar legado; não reutilizar coordenadas antigas sem revisão.

## Proveniência e limites

Referências vistas com view_image: academia, campus, elevador, coworking, fachadas Polo, Torre e Casarão, além do refeitório anterior. Hashes registrados no JSON. Originais e três estudos intermediários preservados no subdiretório próprio; resultados finais copiados sem edição de pixels do diretório gerado pela ferramenta. As fontes geradas permanecem no destino padrão da ferramenta.

TodoWrite indisponível nesta sessão. Etapas concluídas: leitura e contrato de consumidores; referências e original preservado; produção e inspeção de quatro âncoras e três noites; cópia e manifesto com hashes. A pasta temporária própria `X:/dev-tmp/requirements-whisper/refeitorios-producao` foi criada e não recebeu arquivos; a política de execução bloqueou sua remoção, encaminhada ao coordenador. Nenhum recurso Docker ou worktree foi criado. Integração e validação de composição permanecem com o integrador.
