# Cinema e projeção

Caderno da frente **CIN** do [plano de demonstrações visuais](README.md). Parte do [mapa das campanhas e dos favores](../2026-11-22-demonstracoes-visuais-em-cena.md#o-telão-do-cineclube) e do checkout local em 22/11/2026.

Hoje, o filme aparece numa caixa quase preta, de borda dura, em cima de uma tela pintada. Parece um monitor pendurado na parede. Este caderno resolve isso pela tela comum de projeção, sem tocar nos 13 quadros. Depois, propõe uma única atividade opcional na cabine, em que o jogador escolhe como a cópia ocupa a tela e vê o efeito nas sessões seguintes.

Resumo do que fica proposto:

| Proposta | Tipo | Classificação | Custo |
| --- | --- | --- | --- |
| Projeção tratada: cor, preto, borda e legenda | Direção de arte na tela comum | **Piloto CIN-1 (agora)** | Baixo. Uma tela, uma matriz de cor, nenhuma arte nova. |
| Luz do quadro na sala (halo) | Direção de arte | **Piloto CIN-1, caso A/B 2** | Baixo. Uma textura gerada por script, sem ImageGen. |
| Janela da projeção na cabine | Escolher entre duas representações, com ensaio sem punição | **Piloto CIN-2 (agora, opcional no jogo)** | Baixo. Uma tela nova e uma chave de escolha. Usa a arte atual. |
| Trecho separado na tela, na sessão comentada | Mostrar em vez de descrever | **Expansão (depois)** | Baixo em código. Depende de decisão sobre um quadro reservado. |
| Olhar para a plateia no último quadro | Observar ou pular | **Expansão (depois)** | Médio. Pede uma pose nova de Ademar. |
| Remontar os quadros da curta de Rita | Ordenar | **Descarte** | Quebra a autoria que o favor protege. |
| Ordenar o programa da sessão comentada | Ordenar | **Descarte** | Vira gabarito de uma resposta só. |
| Ajustar o foco do projetor | Mexer diretamente | **Descarte por ora** | Gesto sem decisão nem consequência na história. |

## O que existe no checkout

### Três fluxos e uma tela

Tudo passa pela mesma `screen cinema_quadro`. Por isso, um ajuste nela chega aos 13 quadros sem regenerar nenhum arquivo.

| Fluxo | Onde | Quadros | Sala antes → durante → depois | Saídas | Registro e custo |
| --- | --- | --- | --- | --- | --- |
| Sessão alternativa (semanas 7–8) | [`label cinema_sessao`](../../../game/scripts/mechanics/cinema_projecao.rpy#L25), chamada por [`etapa filme_*`](../../../game/story/favores/06_cineclube.rpy#L12) | 3 filmes × 3 quadros de [`CINEMA_FILMES`](../../../game/scripts/mechanics/cinema_projecao.rpy#L10) | Sala do mapa (`favor_cine_sala_escura`, [vazia](../../../game/logic/favores_mundo.rpy#L211)) → [`projecao_publico`](../../../game/scripts/mechanics/cinema_projecao.rpy#L36) → [`acesa_publico`](../../../game/scripts/mechanics/cinema_projecao.rpy#L52) | [“Deixar esta sessão para outro momento”](../../../game/scripts/mechanics/cinema_projecao.rpy#L32), [“Encerrar exibição”](../../../game/scripts/mechanics/cinema_projecao.rpy#L45), fim | `<filme>_assistido` só [no último quadro](../../../game/scripts/mechanics/cinema_projecao.rpy#L54). Etapa de [20 min, energia 0](../../../game/data/favores_mundo.rpy#L211). |
| Visita à cabine (continuidade) | [`label cinema_abertura`](../../../game/scripts/mechanics/cinema_projecao.rpy#L83), chamada [na continuidade](../../../game/story/favores/06_cineclube.rpy#L143) | 3 quadros de Maré de Estrelas, com legendas próprias | Sala do mapa (a cabine usa [`favor_cine_sala_escura`](../../../game/data/favores_mundo.rpy#L168)) → [`projecao` vazia](../../../game/scripts/mechanics/cinema_projecao.rpy#L92) → `acesa` vazia | [“Continuar só com a visita à cabine”](../../../game/scripts/mechanics/cinema_projecao.rpy#L89), Encerrar, fim | `mare_estrelas_assistido` [gravado pelo chamador](../../../game/story/favores/06_cineclube.rpy#L144). |
| Curta de Rita no evento | [`label cinema_curta(publico)`](../../../game/scripts/mechanics/cinema_projecao.rpy#L111), formatos [curta](../../../game/story/favores/06_cineclube.rpy#L83) e [comentada](../../../game/story/favores/06_cineclube.rpy#L67) | Portão, toalha, frutas e ônibus | [`acesa_publico`](../../../game/story/favores/06_cineclube.rpy#L54) → `projecao_publico` → [`escura_publico`](../../../game/scripts/mechanics/cinema_projecao.rpy#L121) → `acesa_publico` | Só avançar. Sem Encerrar (`abertura=False`). | Etapa `evento`. A roda [não projeta](../../../game/story/favores/06_cineclube.rpy#L72). |

A tela comum ([`screen cinema_quadro`](../../../game/scripts/mechanics/cinema_projecao.rpy#L57)):

- **Caixa** em `(560, 122)`, com `1010 × 435` ([L60–65](../../../game/scripts/mechanics/cinema_projecao.rpy#L60)): fundo `Solid("#080808")` e o quadro com `fit="contain"`. A caixa tem proporção 2,32:1 e os quadros 1672 × 941 (1,78:1), então a imagem ocupa 773 × 435, com uma faixa de cerca de 118 px de cada lado.
- **Tela pintada**: `bg_cobrir` corta 80 px nativos em cima e embaixo e amplia 1,25 ([`bg_cobrir`](../../../game/data/backgrounds.rpy#L8)). A tela clara da arte fica entre x 556–1572 e y 121–556, medida pelos cantos registrados na [produção do telão](../../arte/producao-cenarios-2026-11-12/cinema-abertura.md#L17) e na [correção de público](../../arte/producao-cenarios-2026-11-12/correcao-publico-festa-cinema.md#L14).
- **Legenda e controles** num `frame` em `yalign 0.88`, `xmaximum 1400`. O texto usa [`size (34 if persistent.texto_maior else 28)`](../../../game/scripts/mechanics/cinema_projecao.rpy#L73), com os botões “Próximo quadro” e, quando `abertura`, “Encerrar exibição”.
- **Teclas** ([L79–81](../../../game/scripts/mechanics/cinema_projecao.rpy#L79)): Enter e Espaço avançam. Esc encerra quando `abertura`; na curta, Esc avança.

Áudio: [`default rw_audio_projection = False`](../../../game/logic/audio_local.rpy#L16). Quando é `True` numa base `bg favor_cine_sala_*`, o resolvedor toca `projector_loop` e tira a música ([L469–471](../../../game/logic/audio_local.rpy#L469)). No evento, o roteiro também marca os momentos [`projecao`](../../../game/story/favores/06_cineclube.rpy#L81) e `conversa`.

Preferências que a tela deve respeitar: [`persistent.texto_maior` e `tamanho_texto_maior`](../../../game/screens.rpy#L11) (o helper está [na L22](../../../game/screens.rpy#L22)); a variante `small` sobe o texto base para [45](../../../game/gui.rpy#L439). Movimento segue o padrão de [`cg_transicao`](../../../game/scripts/mechanics/cgs.rpy#L30) e [`_vn_emote_movimento`](../../../game/scripts/mechanics/reacoes_visuais.rpy#L147): só anima com `_preferences.transitions != 0` e `persistent.vida_movimento`.

### Os 13 quadros medidos

Medição feita fora do jogo, nos PNGs do checkout. As medidas usam luminância de 0 a 255; “p2” é o preto prático, o valor abaixo do qual ficam 2% dos pixels. Todos têm 1672 × 941, RGB sem alfa.

| Quadro | Arquivo | Cor média | p2 | Mediana | p98 | Saturação média | Leitura |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Maré 1 · nave | [`mare_estrelas_01_nave`](../../../game/images/favores/cinema/mare_estrelas_01_nave.png) | `#233942` | 16 | 41 | 160 | 163 | Noturno muito saturado. É o que mais “acende” como monitor. |
| Maré 2 · observatório | `mare_estrelas_02_observatorio` | `#3c3845` | 15 | 51 | 157 | 108 | Noturno. |
| Maré 3 · aurora | `mare_estrelas_03_aurora` | `#334557` | 18 | 56 | 171 | 134 | Noturno saturado. |
| Ponte 1 | `ponte_nuvens_01` | `#597c91` | 23 | 117 | 218 | 109 | Claro. |
| Ponte 2 | `ponte_nuvens_02` | `#698585` | 29 | 120 | 247 | 96 | Claro, com altas quase estouradas. |
| Ponte 3 · cidade | [`ponte_nuvens_03`](../../../game/images/favores/cinema/ponte_nuvens_03.png) | `#789395` | 21 | 142 | 245 | 89 | O mais claro. Testa se o tratamento lava o sol e as nuvens. |
| Orbital 1–3 | `cidade_orbital_01..03` | `#5c5151`, `#575052`, `#645e5c` | 8–17 | 73–87 | 203–220 | 90–98 | Médios. O 02 tem o preto mais fundo do conjunto. |
| Rita · portão | [`cine_quadro_portao`](../../../game/images/favores/artefatos/cine_quadro_portao.png) | `#7b6f60` | 36 | 111 | 208 | 66 | Quente, pouco saturado, com o preto já levantado. |
| Rita · toalha | `cine_quadro_toalha` | `#a2876b` | 67 | 143 | 222 | 87 | O mais claro da curta. |
| Rita · frutas | `cine_quadro_frutas` | `#817763` | 45 | 120 | 206 | 75 | Quente. |
| Rita · ônibus | `cine_quadro_onibus` | `#7e7b70` | 45 | 118 | 212 | 57 | O menos saturado. |

O que isso diz: as faixas `#080808` (8) são mais escuras que o preto de qualquer quadro (8 a 67). Por isso, a imagem parece um painel aceso sobre um vazio. A curta de Rita já tem preto alto e pouca cor, então um tratamento forte demais a deixa lavada. Os filmes alternativos, ao contrário, ganham com menos saturação.

### Achados que o piloto precisa considerar

1. **Filete claro em volta da caixa.** Na [captura atual](../../catalogo/capturas-interacoes-extras/cinema_quadro_primeiro.jpg), a coluna x = 559 tem luminância 72 contra 15 ao redor, e x = 1569–1571 tem cerca de 62. A tela pintada aparece por 1–2 px nas laterais da caixa. Isso desenha uma moldura de monitor. A correção é cobrir 4 px além da caixa, sem mudar a área do quadro.
2. **Entrada seca.** A sala muda de acesa para projeção no mesmo instante em que o quadro aparece ([curta](../../../game/scripts/mechanics/cinema_projecao.rpy#L115); [sessão](../../../game/scripts/mechanics/cinema_projecao.rpy#L36)). Se alguém puser um `dissolve` direto no fundo, a tela pintada clara de `cine_sala_projecao*.png` vai brilhar vazia durante a transição. A caixa preta precisa entrar antes do escurecimento.
3. **Legenda menor que a fala.** 28/34 px fixos, contra 33 da fala no desktop e 45 no celular. Na variante `small`, a legenda fica bem menor que os próprios botões.
4. **Sessões alternativas com público.** O contrato de arte de 12/11 previa bases vazias para filmes alternativos ([correção de público, L12](../../arte/producao-cenarios-2026-11-12/correcao-publico-festa-cinema.md#L12); [integração, L82](../../arte/producao-cenarios-2026-11-12/integracao-localidades.md#L82)). Mesmo assim, `cinema_sessao` usa `projecao_publico` e `acesa_publico`. A sala do mapa estava vazia e escura antes do menu, e a plateia surge com o filme. Isso precisa de decisão; ver o caso A/B 3.
5. **Recusa ainda custa a etapa na primeira vez.** O despacho cobra os 20 min ao abrir uma etapa de favor aceito ([`favor_op_abrir`](../../../game/logic/favores_mundo.rpy#L377)). Recusar no menu não devolve o tempo, e uma nova tentativa não cobra de novo. O teste [`filmes_em_sessoes_independentes`](../../../game/tests/cinema_localidades.rpy#L131) confirma esse comportamento. Nada disso muda aqui. Qualquer passo novo também não pode cobrar uma segunda vez.
6. **Esc avança a curta.** Sem Encerrar, Esc faz [`Return(True)`](../../../game/scripts/mechanics/cinema_projecao.rpy#L81). Não é erro grave, porque o evento não deve ser abandonado no meio. Ainda assim, registrar no teste de teclado se a pessoa esperava sair.
7. **Duas faixas cinza-azuladas sobre a plateia** aparecem nas capturas ([com projeção](../../catalogo/capturas-interacoes-extras/cinema_quadro_final.jpg); [sala acesa](../../catalogo/capturas-interacoes-extras/cinema_resultado.jpg)): uma sobre uma cabeça à esquerda (cerca de x 227–320, y 650–667) e outra em perspectiva à direita (cerca de x 1573–1780, y 560–596). Elas não existem no PNG do fundo. A origem ainda precisa ser identificada antes das capturas A/B, para não atribuir ao tratamento algo de outra camada.
8. **Quadro reservado sem uso.** [`cine_quadro_conversa_parada.png`](../../../game/images/favores/artefatos/cine_quadro_conversa_parada.png) está na [lista de reservas](../../arte/localidades-final-2026-11-12/reservas.md#L89) com a regra de não criar ação só para consumir o arquivo. Ver a expansão “Trecho separado”.

Testes que já cobrem o cinema: [`cinema_localidades`](../../../game/tests/cinema_localidades.rpy#L84), com recusa sem custo extra, cobrança única, filmes independentes, saída, formatos e save/rollback em [`filme_alternativo_saida_save_rollback`](../../../game/tests/cinema_localidades.rpy#L237); [`cinema_filmes_entregues`](../../../game/tests/cinema_localidades.rpy#L40); [`cinema_saida_e_load`](../../../game/tests/audio_cenarios.rpy#L62) para áudio; [`publico_persiste_entre_luzes`](../../../game/tests/cenarios_vida.rpy#L82); e as capturas de [`cinema_sessao_completa`](../../../game/tests/catalogo_extras_capturas.rpy#L253). As duas suítes de `cinema_localidades.rpy` estão com `enabled False` e precisam ser chamadas pelo nome.

## Direção de arte: cor, preto, recorte e halo

O objetivo é que a pessoa diga “parece uma sala de projeção”. A imagem deve continuar nítida, a legenda e os botões fora do tratamento, e o quadro sem distorção.

| Camada | Proposta inicial | Por quê | Onde fica |
| --- | --- | --- | --- |
| **Cor** | `SaturationMatrix(0.88) * ContrastMatrix(0.90) * TintMatrix("#fff6ec")` | Tira o brilho de tela de celular da nave e da aurora (saturação 134–163). O contraste 0,90 leva o preto 0 a cerca de 13 e o branco a cerca de 242. O tom quente imita a lâmpada. | Uma `transform cinema_cor` aplicada ao conjunto caixa + quadro. |
| **Preto e faixas** | O mesmo `matrixcolor` sobre um `Solid("#000")` | O preto das faixas fica idêntico ao preto levantado do quadro (≈ 13). O quadro deixa de parecer um painel aceso. | Fundo da caixa. Substitui o `#080808`. |
| **Recorte e borda** | Cobrir 4 px além da caixa (`556, 118, 1018 × 443`) e suavizar a borda externa com uma máscara de 8 px | Apaga o filete da tela pintada e tira a quina de monitor. A área do quadro continua `1010 × 435`. | Máscara `AlphaMask` com textura pequena gerada por script. |
| **Halo** | Textura elíptica de 1500 × 760, centrada em `(1065, 340)` e um pouco puxada para baixo, com `alpha` em torno de 0,22 e mistura aditiva, tingida pela cor do quadro | A luz toca a borda do palco e as primeiras cabeças. Na simulação, 0,22 já aparece na madeira sem criar névoa. Testar também 0,18 e 0,30. | Antes da caixa, dentro da mesma tela. Estático, sem animação. |
| **Fora do tratamento** | Legenda, botões, relógio e o fundo da sala | O texto conserva o contraste do jogo. A sala já tem luz pintada nas cabeças (`projecao_publico`). | — |

Cor do halo por quadro: valores iniciais, a recalcular pelo script da tarefa Codex. Foram obtidos pela média do quadro, com luminosidade fixada em 0,55 e saturação ampliada.

| Quadro | Luz | Quadro | Luz |
| --- | --- | --- | --- |
| mare_estrelas_01_nave | `#48a7d0` | cidade_orbital_01 | `#a47476` |
| mare_estrelas_02_observatorio | `#816ea9` | cidade_orbital_02 | `#9f7885` |
| mare_estrelas_03_aurora | `#518bc6` | cidade_orbital_03 | `#9e7f79` |
| ponte_nuvens_01 | `#5599c3` | cine_quadro_portao | `#ae8f6a` |
| ponte_nuvens_02 | `#6badad` | cine_quadro_toalha | `#c18d56` |
| ponte_nuvens_03 | `#6aa8ae` | cine_quadro_frutas | `#af9868` |
| | | cine_quadro_onibus | `#a29976` |

Uma alternativa sem tabela é derivar o halo do próprio quadro, reduzido e desfocado. Ela dispensa dados, mas custa um desfoque a cada redesenho e precisa ser medida no navegador móvel. Para o piloto, a tabela basta. Ela é calculada uma vez e não recalcula brilho a cada quadro da interface.

**Uma matriz ou duas?** A simulação mostrou que a curta de Rita perde um pouco de calor com a mesma matriz dos filmes. Começar com uma matriz só. Se a comparação A/B 1 confirmar a perda, usar a mesma matriz com saturação 0,95 e contraste 0,95 só em `cinema_curta`. Isso pede só um parâmetro a mais na tela.

## Como o efeito chega aos 13 quadros sem regenerar arquivos

- Os quadros continuam sendo lidos pelo caminho. A tela recebe `arquivo` e aplica tudo por `Transform`/`matrixcolor`. Nenhum PNG em `images/favores/cinema/` ou `images/favores/artefatos/cine_quadro_*` é aberto para escrita.
- As duas texturas novas, halo e borda, são geradas por um script determinístico (Python/PIL) em `game/images/favores/cinema/fx/`. Não são ilustrações e não passam pelo ImageGen.
- Prova de que nada foi regenerado: SHA-256 dos 13 PNGs antes e depois do patch, registrado no relatório.
- Uma prévia composta fora do jogo ajuda a escolher os valores iniciais. A resposta das cores, do halo e das bordas deve ser conferida nas capturas do Ren’Py.

![Três quadros em comparação. À esquerda, as cores atuais. À direita, a simulação suaviza o verde no mar, os brilhos das nuvens e o contraste na cena do portão.](cinema-comparacao-de-cor.png)

Simulação com a arte existente, na ordem Maré de Estrelas, A Ponte das Nuvens e o curta da Rita. Ela mostra a direção de cor. O halo e a leitura da legenda ficam para a comparação em jogo.

## Três comparações A/B

Cada caso usa os mesmos quadros, a mesma sala e o mesmo tamanho de janela. As capturas vão para `RW_INSPECAO_DIR` com `RW_INSPECAO_FASE=A` ou `B` ([`rw_insp.cap`](../../../game/tests/inspecao.rpy#L10)), em 1920 × 1080, com texto normal e com texto maior. O interruptor A/B deve ser lido do ambiente na inicialização, como `RW_INSPECAO_DIR`. Assim, ele não entra no save e sai quando a decisão estiver tomada.

| Caso | A | B | Quadros | O que olhar | Decide-se por B se… |
| --- | --- | --- | --- | --- | --- |
| **1 · Cor, preto e borda** | Tela atual | Matriz + faixas com o mesmo preto + 4 px de cobertura + borda suave | Nave, Ponte 3, Rita · portão | Velas e farol da nave, sol e cachoeiras da Ponte, mãos no portão. Filete lateral sumiu? | Três pessoas apontam B como “projetado”, sem perder detalhe. O portão não fica cinzento. |
| **2 · Halo** | B do caso 1 | B + halo estático tingido | Nave, Ponte 3, Orbital 3, Rita · ônibus | A luz pertence à sala ou vira névoa? Toca o palco e a primeira fileira? A legenda continua igual? | A sala ganha presença em quadro escuro e claro, sem queda de fluidez no navegador móvel. |
| **3 · Entrada, troca e saída** | Corte seco de hoje | Caixa preta primeiro, imagem acende em 0,25–0,35 s, troca passando pelo preto, saída apagando o quadro antes da luz | Fluxo inteiro: curta com público, Maré na cabine e uma sessão alternativa | Algum quadro da tela pintada clara aparece? O projetor soa quando a imagem acende? Com movimento reduzido, nada anima e nada pisca? | Nenhum flash em nenhuma das três salas. A troca não parece galeria nem fica lenta. |

O caso 3 também serve para decidir o **público nas sessões alternativas** (achado 4). Rodar a mesma sessão com a base atual (`projecao_publico`/`acesa_publico`) e com as bases vazias do contrato. Minha recomendação é manter o público, porque uma sessão programada com sala cheia lê como sessão. Nesse caso, a sala deve aparecer acesa e ocupada antes do menu, e não escura e vazia. Isso altera o contrato de 12/11 e cabe ao coordenador registrar. Se ficar a base vazia, trocar as duas linhas de `cinema_sessao`. A visita à cabine continua vazia nos dois casos.

## Onde testar escurecimento, som, foco, saídas e custos

| Percurso | Como chegar | Público | Escurecimento sem flash | Som | Foco e teclado | Saídas a cobrir | Custo |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Evento, formato curta | `favor_historia_cineclube("evento")` com `formato="curta"`; teste [`formatos_do_favor_preservados`](../../../game/tests/cinema_localidades.rpy#L167) | Sim | `acesa_publico` → `projecao_publico` logo depois de Celina dizer [“Antes de apagar a luz”](../../../game/story/favores/06_cineclube.rpy#L80). A fala anuncia exatamente o gesto que a imagem deve fazer. | Música some, projetor entra; volta `conversa` [depois da folha](../../../game/story/favores/06_cineclube.rpy#L85) | Enter/Espaço/toque avançam; Esc avança (achado 6) | Fim → `escura_publico` → narração → `acesa_publico` | Etapa `evento`, uma vez |
| Evento, comentada | Mesmo label, `formato="comentada"` | Sim | Igual à curta | Igual | Igual | Igual, seguido da folha “Sessão comentada” | Uma vez |
| Evento, roda | `formato="roda"` | Sim, sem projeção | Nada deve escurecer | `rw_audio_projection` continua `False` | — | — | Uma vez |
| Cabine · Maré | Continuidade; teste [`rw_cinema_abertura`](../../../game/tests/cinema_localidades.rpy#L1) | Não | Sala do mapa → `projecao` vazia | Projetor só durante os quadros | Esc = Encerrar | Recusa (nenhum quadro), Encerrar, fim | 20 min da visita, uma vez ([teste](../../../game/tests/cinema_localidades.rpy#L111)) |
| Sessão alternativa | Etapas `filme_*`; teste [`rw_cinema_sessao`](../../../game/tests/cinema_localidades.rpy#L22) | Hoje sim (achado 4) | Sala escura vazia → sala cheia projetando: o maior salto visual do conjunto | Projetor entra e sai com `rw_audio_projection`; [`cinema_saida_e_load`](../../../game/tests/audio_cenarios.rpy#L62) | Esc = Encerrar | Recusa, Encerrar no 1º e no 2º quadro, fim | 20 min ao abrir, inclusive quando recusa; sem segunda cobrança |
| Só a tela | [`rw_cinema_quadro`](../../../game/tests/cinema_localidades.rpy#L8), parametrizado pelos 4 quadros da curta em [`projecao_e_saida`](../../../game/tests/cinema_localidades.rpy#L154) | Não | Para A/B de cor e borda | — | Foco nos dois botões | Encerrar | — |

Pontos de foco que precisam de verificação manual:

- Com o foco do teclado em “Encerrar exibição”, Enter precisa encerrar. Hoje a tela tem `key "K_RETURN" action Return(True)`. Conferir se o botão focado recebe o Enter antes da tecla da tela. Se não receber, a pessoa encerra pelo teclado e o filme avança.
- Ao abrir cada quadro, o foco deve estar em “Próximo quadro”. No toque, os dois botões precisam de alvo com pelo menos 88 px de altura na variante `small`.
- Saves: [`filme_alternativo_saida_save_rollback`](../../../game/tests/cinema_localidades.rpy#L237) salva no primeiro quadro, carrega e volta com rollback. Repetir o mesmo save criado **antes** do patch e carregado **depois**.
- Pular e avanço automático param na projeção, porque cada quadro é um `call screen`. Isso preserva o comportamento atual: ninguém assiste a um filme sem querer.

## Interações com agência

O jogo já tem muitas perguntas de três alternativas. O cinema não precisa de mais uma. As propostas abaixo dão ao jogador uma ação no espaço da sala, com um retorno que ele vê. Nenhuma adiciona clique obrigatório à sessão, e todas respeitam as permissões do favor: a cópia de Rita não se altera, a cabine só com Celina e os arquivos pessoais da montadora fechados ([fala de Celina](../../../game/story/favores/06_cineclube.rpy#L140)).

| Proposta | O jogador faz | Objetivo narrativo | Retorno observável | Classificação e motivo |
| --- | --- | --- | --- | --- |
| **Janela da projeção** | Na cabine, alterna entre “Imagem inteira” e “Preencher a tela” sobre os quadros de Maré, vê o que sai da tela e escolhe, ou volta sem mudar. | Celina vive de conferir o que a cópia realmente é (“a cópia que realmente chegou”, [chat](../../../game/data/chat_roteiros.rpy#L152)). Aqui, o jogador decide como mostrar uma cópia liberada sem alterá-la. | A sessão logo em seguida e as sessões alternativas usam a janela escolhida. A curta de Rita continua sempre inteira, e Celina explica por quê. | **Piloto CIN-2.** Duas representações defensáveis, sem gabarito. Arte e quadros existentes. Fica atrás de uma opção a mais num menu que já existe. |
| **Trecho separado na tela** | Na sessão comentada, depois dos créditos, um intertítulo “Trecho separado · autorizado por Rita e Ademar” e o quadro da parada. Avançar é o único gesto. | Celina diz que “o intervalo fica visível” ([L62](../../../game/story/favores/06_cineclube.rpy#L62)). Hoje, isso é contado numa folha. | O jogador vê o filme acabar, a tela apagar e a outra parte começar com outro nome. | **Expansão.** Mostra em vez de narrar, mas usa um quadro reservado. O homem do quadro tem cabelo curto e liso; Ademar tem cabelo crespo e bigode. Como o trecho é de anos atrás, decidir com a direção de arte se isso basta. Só no ramo `comentada` com `trecho_autorizado`. |
| **Olhar para a plateia** | No último quadro da curta (o ônibus), um botão opcional “Olhar para Ademar” desce o olhar para a plateia por um instante. Avançar segue funcionando. | A cópia termina sem a conversa de Ademar. Ver o rosto dele nesse quadro prepara a fala [“A rua ficou bonita”](../../../game/story/favores/06_cineclube.rpy#L87). | Ademar iluminado pela tela, e a fala dele ganha um antes. | **Expansão.** Os sprites de Ademar são frontais e de pé ([`alternativo_*`](../../../game/data/favores_corpos.rpy#L11)). Sentado de costas para a câmera, assistindo, exige pose nova. Avaliar depois do CIN-1. |
| **Remontar a curta** | Ordenar portão, toalha, frutas e ônibus. | — | — | **Descarte.** A curta é montagem de Rita. O favor trata justamente de não colar nem remontar trabalho alheio. |
| **Ordenar o programa da comentada** | Arrastar “filme”, “créditos”, “intervalo” e “trecho” numa faixa. | — | — | **Descarte.** A autorização fixa a ordem. Viraria uma pergunta de uma resposta certa, disfarçada de arraste. |
| **Foco do projetor** | Girar o foco até a imagem ficar nítida. | Fraco. Celina diz que olha “a luz, o som, a saída” ([chat](../../../game/data/chat_roteiros.rpy#L154)), mas o gesto não decide nada. | Nitidez. | **Descarte por ora.** Seria um clique sem escolha. Reconsiderar só se a cabine ganhar cenário próprio e precisar de um gesto de abertura. |

## Piloto CIN-1 · projeção tratada

### Batidas

| Momento | Hoje | Com o piloto |
| --- | --- | --- |
| Entrada | Sala acesa → corte → sala escura com a imagem já acesa | A caixa entra preta antes, cobrindo a tela pintada. A sala muda para a base de projeção. A imagem acende em 0,25–0,35 s, junto do projetor. Com movimento reduzido, a sala muda e a imagem aparece sem animação, sem flash. |
| Ação | “Próximo quadro”, Enter, Espaço ou toque | Igual. |
| Resposta | Troca seca | Caso 3 B: o quadro passa pelo preto da caixa (~0,25 s). Com movimento reduzido, a troca é seca, como hoje. |
| Saída | Encerrar → sala acesa no mesmo instante | O quadro apaga em ~0,25 s e depois a sala acende. Na curta, `escura_publico` e a narração [“A tela escurece”](../../../game/scripts/mechanics/cinema_projecao.rpy#L123) continuam. |

Texto: nenhuma fala nova. As legendas de `CINEMA_FILMES` e da curta continuam as mesmas. O ganho de texto é a fala de Celina na [L80](../../../game/story/favores/06_cineclube.rpy#L80), “Antes de apagar a luz…”, que passa a ter a luz realmente apagando logo depois.

### Tela em 1920 × 1080 e na variante small

```
1920 × 1080                                              (halo só no caso 2)
┌────────────────────────────────────────────────────────────────────────┐
│ teto                                                     [relógio 19:00]│
│            ░░░░░░░░░░░░░ halo 1500×760, alpha ~0,22 ░░░░░░░░░░░░░       │
│      ┌──────┬──────────────────────────────────┬──────┐  y 118–561      │
│      │faixa │  quadro 773×435, matriz de cor    │faixa │  caixa 1010×435 │
│      │~118px│  (mesmo preto nas faixas)         │      │  + 4 px de capa │
│      └──────┴──────────────────────────────────┴──────┘  borda suave 8px│
│   palco ░░░ luz no palco e nas primeiras cabeças ░░░                    │
│        ┌──────────────────────────────────────────────┐ yalign 0.88     │
│        │ Uma nave atravessa o silêncio           33/42 │ legenda        │
│        │ [Próximo quadro]   [Encerrar exibição]        │ botões         │
│        └──────────────────────────────────────────────┘                 │
│ Voltar  Histórico  Pular  Auto  Salvar …                  (quick menu)  │
└────────────────────────────────────────────────────────────────────────┘
```

Na variante `small`, a composição é a mesma, porque a caixa acompanha a tela pintada e não deve mudar. Muda o bloco de legenda: `xmaximum 1800`, texto 45/50, botões com altura mínima de 88 px e espaço de 48 px entre eles. Se “Encerrar exibição” não couber na linha com texto maior, ele desce para baixo de “Próximo quadro”. O bloco não pode passar da linha do quick menu.

### Toque, teclado, texto maior, movimento e controles

- **Toque:** os dois botões são os alvos. Tocar no quadro não faz nada, como hoje. Evita avançar sem querer ao apontar a tela.
- **Teclado e foco:** foco inicial em “Próximo quadro”. Setas trocam entre os dois botões. Enter ativa o botão focado (verificar o achado sobre `K_RETURN`). Espaço avança. Esc encerra quando há Encerrar.
- **Texto maior:** a legenda passa a usar `tamanho_texto_maior(gui.text_size, 42) if persistent.texto_maior else gui.text_size`, igual à fala ([padrão](../../../game/screens.rpy#L158)).
- **Movimento reduzido:** com transições desligadas ou `vida_movimento` falso, nada anima. A ordem caixa preta → sala → imagem continua, e é ela que evita o flash. Cor, preto, borda e halo são estáticos e valem nos dois modos.
- **Voltar e pular:** rollback volta ao quadro anterior, como já cobre o teste. Pular para na projeção. Carregar um save no meio retoma o mesmo quadro com o tratamento.

### Estado, persistência, saves e rollback

- **Lê:** `arquivo`, `legenda`, `abertura`, `persistent.texto_maior`, `_preferences.transitions`, `persistent.vida_movimento` e a variável de ambiente do A/B, lida na inicialização e fora do save.
- **Escreve:** nada. `rw_audio_projection`, `<filme>_assistido` e a cobrança continuam nos mesmos pontos.
- **Saves antigos:** a tela ganha só parâmetros com valor padrão (`fit="contain"`, `curta=False`). Um save feito dentro de um `call screen cinema_quadro(...)` com três argumentos continua válido. Para não mexer nos pontos de retorno, **não inserir instruções novas entre `show bg` e `call screen`** nos três labels. A entrada fica dentro da própria tela, que desenha a caixa preta antes do quadro.
- **Rollback:** sem estado novo, não há o que reverter além do quadro.

### O que precisa mudar

Arquivo: [`cinema_projecao.rpy`](../../../game/scripts/mechanics/cinema_projecao.rpy). Mudar só a `screen cinema_quadro`, uma `transform` de cor, uma de acender e uma tabela `CINEMA_LUZ`. Na chamada da curta, só acrescentar `curta=True` se o caso 1 pedir a matriz mais leve. Mais as texturas `game/images/favores/cinema/fx/halo.png` e `borda.png`, geradas por script. Nenhum quadro novo, nenhum fundo novo.

### Reuso e arte

| Peça | Situação | Ação |
| --- | --- | --- |
| 13 quadros | Existentes, 1672 × 941 | Reusar sem tocar. Hash antes e depois. |
| Seis bases da sala (`cine_sala_acesa/escura/projecao`, com e sem público) | Existentes | Reusar. A luz pintada nas cabeças de `projecao_publico` já combina com o halo. |
| Celina e Ademar | Existentes. Celina por `celina_mostrar(roupa, gesto)` com `preparo`/`sessao` × `acolher`/`conferir`/`explicar` ([L2](../../../game/logic/celina_cena.rpy#L2)); Ademar `alternativo_neutral`/`_explicando`/`_reacao` | Sem mudança. Os dois saem de cena durante a projeção, como hoje. |
| Halo e borda | Não existem | Gerar por script determinístico. Não é ilustração, e não há prompt de ImageGen. |

### Como reproduzir e validar

1. Gerar a prancha A/B fora do jogo e escolher os números.
2. Aplicar o patch e rodar o lint pelo Python do SDK.
3. Rodar pelo nome: `cinema_localidades`, `cinema_filmes_entregues`, `audio_cenarios`, `cenarios_vida` e o trecho de cinema de `catalogo_extras_capturas`. Saídas em `X:\dev-tmp\requirements-whisper\cin\<execucao>\`.
4. Capturar os casos 1–3 nas fases A e B, com texto normal e maior, em 1920 × 1080 e numa janela estreita com a variante `small` forçada.
5. Conferir o hash dos 13 PNGs, a ausência de flash quadro a quadro na entrada (gravação de tela ou sequência de capturas a cada 50 ms) e o save antigo carregado no novo build.
6. No navegador móvel, seguir o [teste de toque existente](../../../tools/verificar-toque-web.cjs) como referência de perfil e anotar se foi emulação ou aparelho.

## Piloto CIN-2 · janela da projeção na cabine

### Ideia

A tela do cineclube é mais larga que as cópias. Um projecionista decide: mostrar a imagem inteira, com faixas escuras dos lados, ou encher a tela e perder um pouco de cima e de baixo. Com os números reais, preencher a caixa amplia o quadro para 1010 × 569 e corta cerca de 67 px de tela em cima e embaixo, ou 110 px nativos de 941. Na nave, a ponta da vela e as bandeirolas saem da tela. Na Ponte 3, sai parte dos raios de sol.

As duas escolhas são boas, por razões diferentes. A imagem inteira respeita a composição; a tela cheia fica maior e mais envolvente para quem senta no fundo. O jogador ensaia nas três cenas de Maré de Estrelas, sem errar, e decide. A curta de Rita fica fora dessa escolha. Foi montada assim, e o favor existe para não mexer no trabalho dela.

### Batidas

| Momento | O que acontece |
| --- | --- |
| **Entrada** | Na visita à cabine, o menu que já existe ([`cinema_abertura`](../../../game/scripts/mechanics/cinema_projecao.rpy#L86)) ganha uma terceira opção, entre as duas atuais: **“Ver com Celina como a cópia cabe na tela”**. Quem não escolhe essa opção faz exatamente o caminho de hoje. |
| **Ação** | Abre a tela `cinema_janela`: a sala vazia (`bg favor_cine_sala_projecao`) com a caixa real no telão, já tratada pelo CIN-1. Dois botões grandes, **Imagem inteira** e **Preencher a tela**, mais **Ver próximo quadro**, que percorre nave, observatório e aurora. |
| **Resposta** | Em “Preencher a tela”, a parte que sai do telão aparece apagada (alfa 0,25) acima e abaixo da caixa, com contorno tracejado. A pessoa vê exatamente o que perde. Em “Imagem inteira”, as faixas laterais ficam visíveis. Uma linha de Celina muda com a escolha. Nada é gravado enquanto a pessoa alterna. |
| **Saída** | **Usar em Maré de Estrelas e nas sessões alternativas** grava a escolha e volta ao menu com uma fala de Celina. **Voltar sem mudar** volta ao menu sem gravar nada e sem fala nova. Em seguida, “Assistir a Maré de Estrelas” já projeta com a janela escolhida: esse é o retorno imediato. Nas semanas 7–8, as sessões alternativas usam a mesma janela. |

### Texto exemplo

Dentro da tela, como fala de Celina vinda da cabine, sem retrato:

- Ao abrir: “A tela é mais larga que essa cópia. Dá para mostrar tudo com faixa dos lados, ou encher a tela e perder um pedaço de cima e de baixo.”
- **Imagem inteira** (nave): “Assim a vela cabe inteira. A faixa escura fica, mas nada da cópia sai.”
- **Preencher a tela** (nave): “Lá do fundo fica enorme. Só que a ponta da vela sai da tela.”
- Fallback para os outros quadros. Inteira: “Cabe tudo o que veio na cópia.” Cheia: “Fica maior, sem faixa. O que estava bem em cima e bem embaixo sai.”

Depois de confirmar, já no diálogo:

> **Celina:** Combinado. Maré de Estrelas e as sessões alternativas ficam assim.
> **Celina:** A da Rita continua inteira. Foi desse jeito que ela montou e autorizou.

As falas por quadro devem ser escritas olhando o recorte real de cada um. Só a da nave foi conferida neste caderno.

### Tela em 1920 × 1080 e na variante small

```
1920 × 1080 · bg favor_cine_sala_projecao (vazia), caixa real no telão
┌────────────────────────────────────────────────────────────────────────┐
│        ┄┄┄┄┄┄┄┄ sai da tela (alfa 0,25) · y 55–122 ┄┄┄┄┄┄┄┄             │  só em "Preencher"
│      ┌──────────────────────────────────────────────────┐              │
│      │  quadro na caixa 1010×435 (x 560, y 122)          │              │
│      └──────────────────────────────────────────────────┘              │
│        ┄┄┄┄┄┄┄┄ sai da tela (alfa 0,25) · y 557–624 ┄┄┄┄┄┄┄┄            │
│  ┌─────────────────────────────┐   ┌─────────────────────────────┐     │  y 690–800
│  │ ● Imagem inteira   Selecionada│   │ ○ Preencher a tela           │     │
│  │ Faixas escuras nos lados.     │   │ Sem faixas. Topo e base       │     │
│  │ Nada da cópia fica de fora.   │   │ da imagem ficam fora.         │     │
│  └─────────────────────────────┘   └─────────────────────────────┘     │
│  Celina: “Assim a vela cabe inteira. A faixa escura fica…”              │  y 820–890
│  [Ver próximo quadro · 1 de 3]  [Usar em Maré de Estrelas e nas sessões alternativas]  [Voltar sem mudar] │  y 920–1000
└────────────────────────────────────────────────────────────────────────┘
```

Na variante `small`, a sala e a caixa ficam no mesmo lugar, porque a comparação é espacial e precisa da escala real. Os dois botões de escolha ocupam cada um metade da largura (2 × 900 px), com texto 45. A linha de Celina tem no máximo duas linhas. Os três botões finais ficam em duas linhas: “Ver próximo quadro” em cima, “Usar…” e “Voltar sem mudar” embaixo. O topo dos botões de escolha começa abaixo de y 640, para não cobrir a faixa cortada de baixo.

### Toque, teclado, texto maior, movimento e controles

- **Toque:** o botão de escolha inteiro é o alvo, com no mínimo 88 px de altura. O estado selecionado tem marca “●”, a palavra **Selecionada** e borda; a cor não é o único sinal.
- **Teclado e foco:** foco inicial na opção já gravada (`inteira` por padrão). Setas esquerda/direita trocam entre as duas escolhas. Tab e setas para baixo levam aos botões finais. Enter ativa o botão focado. Esc equivale a **Voltar sem mudar**. Ao voltar ao menu, o foco vai para a primeira opção do menu, como em qualquer `menu`.
- **Texto maior:** os rótulos e a fala usam `tamanho_texto_maior`. Com texto maior, as descrições curtas continuam visíveis; se faltar espaço, a descrição quebra a linha, sem sumir.
- **Movimento reduzido:** a troca entre as duas janelas é instantânea. Com movimento ligado, a faixa apagada entra em 0,2 s. A informação é a mesma nos dois casos, porque o texto já diz o que sai.
- **Voltar e pular:** rollback a partir da tela volta ao menu, sem nada gravado. Depois de confirmar, rollback desfaz a escolha, porque `favor_escolher` grava no `store`. Pular para no menu e na tela, como todo menu e `call screen`.

### Estado, persistência, saves e rollback

| Item | Detalhe |
| --- | --- |
| Estado existente lido | `favor_historia_valor("cineclube", chave, padrao)` ([L153](../../../game/data/favores_historias.rpy#L153)); quadros de `CINEMA_FILMES["mare_estrelas"]`. |
| Estado novo | Uma chave em `escolhas` do favor: `favor_escolher("cineclube", "janela", "inteira" \| "cheia")` ([`favor_escolher`](../../../game/logic/favores.rpy#L107)). A tela guarda a escolha provisória e o quadro atual em `default` de tela, que não vão para o save como escolha. |
| Escrita | Só ao tocar em “Usar em Maré de Estrelas e nas sessões alternativas”. Alternar e ver quadros não grava nada, não marca `mare_estrelas_assistido` e não mexe em tempo ou energia. |
| Quem lê depois | `cinema_abertura` (Maré logo em seguida) e `cinema_sessao` passam `fit=cinema_janela_fit()` à tela comum. `cinema_curta` nunca passa: a curta fica sempre inteira. |
| Saves antigos | Sem a chave, `cinema_janela_fit()` devolve `"contain"`, o comportamento de hoje. Nenhum label é renomeado. |
| Rollback | A chave está no registro do favor, que fica no `store`. Rollback antes da confirmação não deixa rastro. |
| Listagens | Nenhuma tela percorre `escolhas` genericamente. O resumo do favor ([L213](../../../game/data/favores_historias.rpy#L213)) lê chaves específicas. A janela pode entrar ali depois, se fizer sentido. |
| Permissões | A opção só existe dentro da visita à cabine, que já exige o acesso combinado. Mexe só na apresentação de cópias liberadas. Os arquivos de Rita ficam fora. |
| Custo | Zero além da visita, que continua cobrada uma vez. |

### O que precisa mudar

1. Em `cinema_abertura`, colocar um `label cinema_abertura_escolha:` logo antes do `menu` existente e acrescentar a opção nova entre as duas atuais. Ela chama `cinema_janela_conferir` e faz `jump cinema_abertura_escolha`. As duas opções antigas mantêm texto e posição relativa, e os testes que clicam nelas seguem válidos.
2. Novo `label cinema_janela_conferir`: `call screen cinema_janela(...)`. Se houver retorno, grava com `favor_escolher` e Celina fala as duas linhas. Não troca fundo nem áudio: a tela desenha a própria sala.
3. Nova `screen cinema_janela(atual)` no mesmo arquivo, reaproveitando a caixa tratada do CIN-1.
4. Na tela comum, o parâmetro `fit` aceita `"contain"` (padrão) e `"cover"`. “Preencher” usa recorte explícito, `Transform(arquivo, crop=(0, 110, 1672, 721), xysize=(1010, 435))`, que vale para os 13 quadros porque todos têm 1672 × 941.
5. As chamadas de `cinema_abertura` e `cinema_sessao` passam `fit=cinema_janela_fit()`, só mudando argumentos.

### Reuso e arte

| Peça | Origem | Precisa de arte nova? |
| --- | --- | --- |
| Sala vazia com o projetor ligado | `bg favor_cine_sala_projecao` | Não. A cabine não tem cenário próprio: o mapa usa `favor_cine_sala_escura` ([L168](../../../game/data/favores_mundo.rpy#L168)). Por isso, a atividade acontece olhando para o telão, que é o que importa. |
| Quadros | Os três de Maré de Estrelas | Não. |
| Celina | Só a voz, na tela e no diálogo. Ela está na cabine, e o label já a esconde ([L85](../../../game/scripts/mechanics/cinema_projecao.rpy#L85)). | Não. Se a direção quiser rosto, testar antes `celina_mostrar("preparo", "explicar")` ao confirmar. |
| Contorno tracejado e faixa apagada | Desenho nativo de tela (`Frame`/`Solid` com alfa) | Não. |

### Como reproduzir e validar

1. Partida com o cineclube concluído e acesso combinado, na semana 7. Repetir o preparo de [`revisita_elegivel_e_cobranca_unica`](../../../game/tests/cinema_localidades.rpy#L111).
2. Teste novo `cinema_janela`: (a) abrir e voltar sem mudar, com a chave ausente e os minutos iguais; (b) alternar várias vezes e ver os três quadros, sem `mare_estrelas_assistido`; (c) confirmar “cheia”, assistir Maré e conferir `scope["fit"] == "cover"`; (d) `cinema_curta` com a chave “cheia” continua `contain`; (e) rollback depois de confirmar remove a chave; (f) save no meio da tela, carregar e confirmar uma vez.
3. Rodar os testes atuais de cinema sem mudança nos cliques.
4. Capturas: entrada, cada janela com texto normal e maior, retorno no primeiro quadro de Maré e uma sessão alternativa com “cheia”.
5. Playtest com uma pessoa que não conhece a cena: “O que muda entre as duas?” e “Onde você vai ver essa escolha de novo?”. Observar se ela encontra a opção sem ajuda e se confunde a prévia com a decisão.

## Implementação mínima em Ren’Py

Esboço para o executor. Os nomes existentes foram conferidos no checkout. Os nomes novos são sugestões. Propriedades a confirmar no 8.5.3: `blend "add"` em `add`/`Transform` e `matrixcolor` aplicado a um `fixed` com filhos. Se a matriz não alcançar o `Solid`, aplicar a mesma `transform` no `Solid` e no quadro, separadamente.

```renpy
init python:
    import os
    # Mesma matriz no quadro e nas faixas: o preto dos dois fica igual.
    CINEMA_COR = SaturationMatrix(0.88) * ContrastMatrix(0.90) * TintMatrix("#fff6ec")
    CINEMA_COR_CURTA = SaturationMatrix(0.95) * ContrastMatrix(0.95) * TintMatrix("#fff6ec")
    # Interruptor do A/B lido do ambiente: fora do save, removido depois da decisão.
    CINEMA_AB = os.environ.get("RW_CINEMA_AB", "B")
    CINEMA_LUZ = {
        "mare_estrelas_01_nave": "#48a7d0",
        # ... os 13 valores, recalculados pelo script
    }

    def cinema_animar():
        return bool(persistent.vida_movimento) and _preferences.transitions != 0

    def cinema_luz(arquivo):
        nome = arquivo.rsplit("/", 1)[-1][:-4]
        return CINEMA_LUZ.get(nome, "#c8b8a0")

    def cinema_janela_fit():
        return "cover" if favor_historia_valor("cineclube", "janela", "inteira") == "cheia" else "contain"

    def cinema_imagem(arquivo, fit):
        if fit == "cover":
            # 1672 × 941 → recorte central de 721 px de altura, mesma proporção da caixa.
            return Transform(arquivo, crop=(0, 110, 1672, 721), xysize=(1010, 435))
        return Transform(arquivo, fit="contain", xysize=(1010, 435))

transform cinema_acende(t=0.3):
    alpha 0.0
    linear t alpha 1.0

# Containers recebem a matriz por "at"; propriedades de transform soltas valem no "add".
transform cinema_cor(curta=False):
    matrixcolor (CINEMA_COR_CURTA if curta else CINEMA_COR)

screen cinema_quadro(arquivo, legenda, abertura=False, fit="contain", curta=False):
    modal True
    zorder 110
    $ animar = cinema_animar() and CINEMA_AB == "B"
    if CINEMA_AB == "B":
        add "images/favores/cinema/fx/halo.png":
            xpos 315 ypos -40
            xysize (1500, 760)
            matrixcolor TintMatrix(cinema_luz(arquivo))
            alpha 0.22
            blend "add"
    fixed:
        # 4 px além da caixa de sempre: cobre o filete da tela pintada.
        xpos 556 ypos 118 xysize (1018, 443)
        add AlphaMask(Solid("#000"), "images/favores/cinema/fx/borda.png")
        fixed:
            xpos 4 ypos 4 xysize (1010, 435)
            at cinema_cor(curta)
            add Solid("#000")
            if animar:
                add cinema_imagem(arquivo, fit) xalign 0.5 yalign 0.5 at cinema_acende
            else:
                add cinema_imagem(arquivo, fit) xalign 0.5 yalign 0.5
    frame:
        xalign 0.5
        yalign 0.88
        xmaximum (1800 if renpy.variant("small") else 1400)
        padding (28, 20)
        vbox:
            spacing 15
            text legenda size (tamanho_texto_maior(gui.text_size, 42) if persistent.texto_maior else gui.text_size)
            hbox:
                spacing 36
                textbutton _("Próximo quadro") action Return(True) default_focus True
                if abertura:
                    textbutton _("Encerrar exibição") action Return(False)
    key "K_RETURN" action Return(True)
    key "K_SPACE" action Return(True)
    key "K_ESCAPE" action Return(False if abertura else True)
```

Notas do esboço:

- A caixa preta é desenhada na mesma interação em que o fundo muda, e o quadro acende por cima dela. Por isso, não existe instante em que a tela pintada clara apareça sozinha. Isso vale com ou sem animação.
- O `fit` default e `curta=False` preservam todas as chamadas atuais. Os testes que leem `scope["arquivo"]` continuam funcionando.
- A saída apagando o quadro (caso 3 B) pode usar `SetScreenVariable("saindo", True)` mais um `timer 0.25 action Return(...)` quando `animar`. Sem animação, o `Return` é direto. Só adotar se o A/B mostrar ganho; ela atrasa a saída em um quarto de segundo.
- No CIN-2, a `screen cinema_janela` usa `default janela = atual` e `default i = 0`, botões com `SetScreenVariable`, `Return(janela)` para confirmar e `Return(None)` para voltar.

## Agora e depois

| Agora (primeira leva) | Depois (com evidência do piloto) |
| --- | --- |
| CIN-1 caso 1: cor, preto, 4 px de cobertura, borda suave e legenda com o helper | Matriz mais leve na curta, se o caso 1 pedir |
| CIN-1 caso 2: halo estático tingido por tabela | Halo derivado do próprio quadro, se a tabela parecer genérica e o custo couber no celular |
| CIN-1 caso 3: caixa preta antes, imagem acendendo, troca pelo preto | Saída apagando o quadro antes da luz |
| Decisão registrada sobre público nas sessões alternativas | Sala acesa e cheia antes do menu da sessão alternativa, se o público ficar |
| CIN-2: janela da projeção na cabine, com retorno em Maré e nas sessões alternativas | Linha no programa ou no resumo do favor citando a janela |
| Identificar as duas faixas cinza-azuladas das capturas | Trecho separado projetado na comentada (decidir o quadro reservado) |
| — | Olhar para a plateia, com pose nova de Ademar; cenário próprio da cabine |

## Prompt de execução para o Codex

Tarefa de código e de texturas geradas por script. Não usa ImageGen.

```text
Execute o pacote CIN do plano de demonstrações visuais de Requirements-Whisper.
Leia docs/design/demonstracoes-visuais/README.md e docs/design/demonstracoes-visuais/cinema-e-projecao.md.

Escopo e limites
- Arquivos que pode editar: game/scripts/mechanics/cinema_projecao.rpy e game/tests/cinema_localidades.rpy.
  Pode criar game/images/favores/cinema/fx/halo.png, game/images/favores/cinema/fx/borda.png
  e um script tools/arte/cinema_fx.py que os gera.
- Não altere nenhum dos 13 quadros (images/favores/cinema/*.png e images/favores/artefatos/cine_quadro_*.png),
  nenhum fundo cine_sala_*, nem 06_cineclube.rpy. Não renomeie labels. Não insira instruções entre
  "show bg" e "call screen" nos três labels de cinema; mude só argumentos dessas chamadas.
- Temporários, capturas e saídas de teste em X:\dev-tmp\requirements-whisper\cin\<execucao>\. Apague no fim.
- Trabalhe numa worktree própria. Não faça commit na main sem o coordenador.

Passos
1. Reproduza a base: rode pelo nome as suítes cinema_localidades e cinema_filmes_entregues (estão com enabled False)
   e o caso cinema_saida_e_load de audio_cenarios. Guarde o SHA-256 dos 13 quadros.
2. Identifique a origem das duas faixas cinza-azuladas sobre a plateia em
   docs/catalogo/capturas-interacoes-extras/cinema_quadro_final.jpg. Se vierem de outra camada, registre e não corrija neste pacote.
3. Escreva tools/arte/cinema_fx.py (PIL, determinístico, sem rede):
   a) halo.png 512×260 em tons de cinza com alfa: elipse suave, centro a 46% da altura, queda (1-d)^1.6;
   b) borda.png 1018×443: branco opaco com 8 px de degradê até transparente nas bordas;
   c) imprime a tabela CINEMA_LUZ dos 13 quadros: média 96×54, luminosidade 0,55, saturação ×1,6 + 0,1;
   d) gera fora do repo uma prancha A/B dos 13 quadros compostos em cine_sala_projecao_publico
      (bg_cobrir: recorte y 80–944, escala 1,25; caixa 560,122,1010×435), A = atual, B = matriz proposta.
4. Implemente o CIN-1 conforme o esboço do caderno: matriz de cor, preto comum, 4 px de cobertura, borda,
   legenda com tamanho_texto_maior, foco inicial em "Próximo quadro", halo controlado por RW_CINEMA_AB (A|B)
   lido na inicialização e fora do save.
5. Confira no SDK 8.5.3 se "blend" e "matrixcolor" em fixed funcionam como esperado; se não, use a
   alternativa descrita no caderno e registre.
6. Rode o lint pelo Python do SDK até ficar 100% limpo. Rode de novo os testes do passo 1.
7. Capture os três casos A/B (RW_INSPECAO_FASE=A e B), com texto normal e maior, em 1920×1080 e na variante small.
   Faça uma sequência de capturas a cada 50 ms na entrada da curta com público e da sessão alternativa para provar que não há flash.
8. Implemente o CIN-2 só depois de o coordenador aprovar o CIN-1: opção nova no menu de cinema_abertura,
   label cinema_janela_conferir, screen cinema_janela, chave favor "janela", fit nas chamadas de cinema_abertura e
   cinema_sessao, curta sempre contain. Acrescente o teste cinema_janela com os seis percursos do caderno.
9. Teste com um save criado antes do patch, dentro de cinema_quadro, carregado depois.

Entrega
- Diff, hashes dos 13 quadros antes/depois (iguais), saída do lint, resultado das suítes, caminhos das capturas
  e da prancha, decisão sugerida para cada caso A/B e para o público nas sessões alternativas.
- Informe modelo e esforço efetivos, arquivos tocados, limitações e o que ficou para depois.
- Limpe X:\dev-tmp\requirements-whisper\cin\<execucao>\ e informe o que ficou retido e por quê.
```

## Prompts opcionais de imagem

Nenhuma imagem nova é necessária para os pilotos. O halo e a borda são texturas geradas pelo script acima. Fica registrado um prompt **opcional, para depois**, a usar só se a visita à cabine ganhar cena própria. Hoje o lugar “Cineclube · cabine de projeção” mostra a sala escura.

```text
Tarefa ImageGen (Codex) — opcional, só com aprovação do coordenador
Arquivo de saída: game/images/favores/bg/cine_cabine.png, 1536×1024, RGB opaco.
Referências locais a abrir antes: game/images/favores/bg/cine_sala_escura.png (madeira, vinho, luz baixa),
game/images/favores/bg/cine_foyer_tarde.png (mesmo prédio), docs/guia/arte.md e docs/arte/README.md (estilo C:
contorno escuro, cores suaves, luz por horário).
Cena: pequena cabine de projeção de um cineclube de bairro, vista de dentro, à altura dos olhos. À esquerda,
um projetor digital compacto sobre bancada de madeira, sem marca. Ao centro, a janela de vidro da cabine dando
para a sala escura: através dela, um retângulo de tela levemente aceso, sem imagem. À direita, prateleira com
latas e caixas sem rótulo legível e uma luminária de mesa apagada. Sem pessoas.
Área reservada: o centro-direito (x 700–1300, y 520–1000) fica livre para a Celina em pé e para a caixa de fala;
o vidro da janela não pode ter reflexo de pessoa.
Proibido: texto, números, logotipos, interface, cartazes legíveis, imagem dentro da tela, personagens.
Inspeção: abrir o PNG, conferir 1536×1024, ausência de texto, coerência de material e luz com a sala escura,
espaço livre para sprite com zoom 0,48 e pés em y≈1040 (na tela) depois do bg_cobrir. Registrar prompt,
SHA-256 e referência em docs/arte/. Não substituir nenhuma base existente.
```

Para a expansão “Olhar para a plateia”, o prompt da pose de Ademar sentado, de costas e iluminado pela tela fica para quando a expansão for aprovada. Antes disso, testar se um enquadramento da plateia de `projecao_publico`, sem Ademar, já sustenta o momento.

## Registro desta frente

- **Modelo e esforço:** Claude Opus 5.5 (`claude-opus-5-5`, identificado no prompt de sistema da sessão), esforço `high` confirmado pela variável `CLAUDE_EFFORT=high` do processo desta sessão do Claude Code no Orca. Não consultei os metadados do despacho no Orca.
- **Como foi feito:** leitura do código e dos testes citados, das capturas existentes e dos manifestos de arte. Medição dos 13 quadros, da captura atual e da tela pintada com Python/PIL fora do repositório. Simulação da matriz de cor, do halo e do recorte “Preencher” sobre a sala, para escolher os valores iniciais. As simulações não substituem as capturas do motor.
- **Não feito:** nada foi executado no SDK. Nenhum arquivo do jogo, índice ou outro caderno foi alterado.
- **Temporários:** as pranchas de simulação ficaram em `X:\dev-tmp\requirements-whisper\cinema-doc\` e foram apagadas ao final.
