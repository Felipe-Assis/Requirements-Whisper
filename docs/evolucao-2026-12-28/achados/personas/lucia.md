# Simulação: Lúcia

Simulação feita por IA (Claude Sonnet 5.6); não é pesquisa com jogadores e não aprova entregas.

**Objetivo:** ajustar a leitura, saber qual opção está em foco, recuperar uma fala no histórico e usar mochila, notebook, celular, escrita e planejamento com texto ampliado. **Percurso:** partida nova, sem som, teclado. **Evidências:** capturas da 1.8.2 (pares normal e `_maior`, abertura da Saúde, mapa, salvar) e código. Não há captura do histórico, e nenhuma tecla foi testada: tudo sobre teclado vem do código.

## Conseguiu?

Em parte. Ampliar é fácil e as telas de atividade respondem bem. Hesitaria em saber o foco nas Preferências e nos menus, em achar o botão final do planejamento e em reler o que ficou pequeno. O histórico existe (rodapé ou Esc), mas não guarda a resposta escolhida.

## Diário

1. `telas/inspecao/atual/preferencias_maior.png`: "Liguei Texto maior e esta tela não mudou. Funcionou?" Só o rótulo passa de "não" para "sim"; a diferença de pixels entre as duas capturas fica restrita a ele.
2. Mesma captura: "Janela ou Tela cheia? Uma é branca, outra cinza. É só isso?"
3. `telas/dispositivos_capturas/atual/notebook_registros_maior.png` (par com o normal): "Agora leio sem encostar na tela. Mas o rodapé de ajuda continua miúdo."
4. `telas/inspecao/atual/mochila_foco_maior.png`: "A descrição cresceu; o nome embaixo de cada item, não."
5. `telas/inspecao/atual/escrita_campo1_longo_maior.png`: "O pedido agora corta no meio e rola numa caixinha. Como revisora, quero origem e texto juntos."
6. `telas/inspecao/atual/plano_cheio_maior.png`: "Cadê o resto do botão Conferir este plano? Está caindo para fora do painel."
7. `telas/dispositivos_capturas/atual/celular_historico_longo_maior.png`: "Balões ótimos. 'Disponível agora' e os nomes continuam pequenos."
8. `telas/catalogo_interacoes_capturas/atual/catalogo_mapa_visao_geral.png`: "No mapa, desisto e procuro 'Ver como lista'."

## Achados

Pixels na base 1920x1080.

| Achado | Evidência | Efeito (hipótese) | Gravidade | Como conferir |
|---|---|---|---|---|
| Em Preferências e menus, foco e seleção mudam só a cor do texto. Foco (#c1e0ff) contra selecionado (#ffffff) dá 1,37:1; contra inativo (#888888), 2,6:1. O fundo de foco é transparente e nenhuma marca de seleção aparece na captura | `game/gui.rpy:31-42`; `gui/button/hover_background.png` (alfa 0); `preferencias.png` | Lúcia perde o foco e confirma a opção errada | Alta | Percorrer Preferências só com setas |
| "Texto maior" não alcança Preferências, navegação, salvar/carregar ("Espaço vazio" 21 pt, cerca de 19 px) nem rodapé (21 pt). A opção não promete essas telas | capturas idênticas; `gui.rpy:194,233`; `screens.rpy:1069` | Acha que a opção falhou | Alta | Ligar e abrir Salvar |
| Planejamento comum: "Conferir este plano" passa da borda do painel e quase sai da tela, no normal e no maior. A Startup usa outra tela (kanban) | `plano_cheio*.png`; `learning_activities.rpy:579-700` | Não sabe se há mais botões | Média | Fazer um plano na Saúde ou no Corporativo |
| Texto fixo pequeno no mapa: "Você está aqui", estado do lugar, frases do balão e "+2 pessoas" em 14 pt (cerca de 11 px) | `mapa_screen.rpy:700-773`; captura do mapa | Não lê quem está onde | Média | Mapa com Texto maior; comparar com a lista |
| Nomes, cabeçalhos, abas e dicas não crescem ou crescem pouco (mochila, celular, notebook) | pares citados no diário | Relê com esforço | Média | Alternar a opção em cada tela |
| Com texto maior, escrita e revisão cortam origem, critério e checklist em rolagens separadas | `escrita_campo1_longo_maior.png`, `escrita_revisao_longa_maior.png` | Confere o checklist sem ver o texto inteiro | Média | Escrever perto de 400 caracteres |
| Botões desabilitados fracos: 4,0:1 nas telas claras; nos menus, cerca de 2,2:1 (calculado de #8888887f) | `plano_cheio.png`; `gui.rpy:45` | Acha que o botão sumiu | Baixa | Abrir plano cheio |
| Descoberta: Shift+A abre a tela do Ren'Py com escala de fonte e alto contraste, e V liga a leitura em voz. Preferências não citam, e a tela e a Ajuda saem em inglês (tradução comum igual ao original) | SDK `00keymap.rpy:59-60`; `tl/None/common.rpym:73-99`; `screens.rpy:1397-1402` | Lúcia não descobre o recurso, ou desiste ao ver inglês | Média | Shift+A em português; testar se a escala máxima quebra os painéis |

Os contrastes do texto comum estão bons: inativo do menu 5,6:1, "Espaço vazio" 8,5:1, rodapé 11,7:1 (desabilitado 4,8:1).

## O que Lúcia adorou

- Foco com bloco azul cheio em contatos, mochila e botões do jogo (`contatos_startup_foco.png`): inconfundível. É o padrão a levar aos menus.
- Estados escritos: "Texto maior: sim", "Indisponível agora", "CONFERIDO/PENDENTE".
- Falas, escolhas, registros e conversas crescem de verdade, e a fala instantânea já é opção.

## Três oportunidades

1. **Marcador de revisora (ousada).** Uma tecla grampeia a fala atual; o notebook ganha "Meus grampos", com quem disse, onde e quando. O histórico passa a registrar também "Você escolheu: ..." (hoje só guarda falas). Exemplo: na entrevista com stakeholders, grampear a queixa sobre o cadastro e relê-la ao escrever o requisito.
2. **"Ler em página".** Na escrita, no plano, no mapa e no histórico, uma tecla abre o mesmo conteúdo numa folha única, corpo grande, alto contraste, uma coluna, na ordem origem, meu texto, checklist. Exemplo: revisar o requisito do GranaGo sem três rolagens.
3. **Foco com forma e tamanho em tudo.** Seta "▶" e borda no foco, "●" no selecionado, e Texto maior valendo também para menus, salvar, rodapé e mapa. Exemplo: "▶ ● Janela" e "Tela cheia".

Falta validar em partida, com pessoa de baixa visão e leitura em voz.
