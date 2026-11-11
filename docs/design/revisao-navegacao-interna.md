# Revisão da navegação dentro de prédios e cenários

Revisão de 11/11/2026 na base `Requirements-Whisper` (branch `main`, base `4470029` + árvore de trabalho com mudanças de outras frentes). Não alterei código do jogo. A primeira versão era só leitura de código. A segunda (mesma data, tarde) acrescenta testes no SDK 8.5.3 numa **cópia isolada** do projeto (`X:/dev-tmp/requirements-whisper/auditoria-final/proj`, junções para imagens, áudio e gui). Foi usada uma suíte temporária `zz_auditoria_navegacao` que não entra no repositório. Snapshots e hashes: `snapshot.txt` (12:49 UTC) e `snapshot2.txt` (12:58 UTC). Nenhuma partida humana foi jogada.

Página interativa com plantas, fundos reais e demonstração: [`docs/catalogo/navegacao.html`](../catalogo/navegacao.html). Auditoria anterior, de 10/11: [`sidequests-navegacao.md`](sidequests-navegacao.md). Esta revisão a atualiza com as portas e salas dos favores e com os problemas encontrados.

## Três estados, sem misturar

| Estado | O que significa aqui |
| --- | --- |
| **Motor (commitado)** | Código em `main` com teste no repositório. Dá para jogar numa campanha normal. |
| **Integração em andamento** | Código presente na árvore de trabalho, ainda sem commit (favores: `game/scripts/mechanics/favores_interacao.rpy`, `game/data/favores_mundo.rpy`, `game/logic/favores_mundo.rpy`). A frente de favores relata `favores_integracao` (15 casos) aprovado. Nenhum favor foi jogado numa campanha completa. Pode mudar até o commit. |
| **Proposta** | Ainda não existe no jogo. Na página HTML, sempre com o selo "Proposta". |

## Verificado no motor (cópia isolada)

| Caso | Resultado |
| --- | --- |
| Torre s1: baia → central pela lista; Esc na inspeção e depois na sala | Passou. Relógio, minutos e energia inalterados; o mapa não abre; o primeiro Esc fica na central, o segundo volta ao mapa |
| Salas futuras | CAB só a partir da s5, servidores só a partir da s7 (fora da lista antes disso) |
| Fundos às 19h | Corporativo: central → noite; café, refeitório e arquivo continuam de tarde. Startup: terraço noturno às 15h |
| Transição | Torre com transições ligadas: tela `im_transicao` do elevador. Prédio da equipe: nenhuma tela |
| Pessoas | Saúde s3, reuniões: Emily e Robert no painel; nenhum sprite na cena |
| Casarão | mesa, sala de vidro, terraço e mesa aberta do café; o Café da esquina fica fora da lista |
| Galeria (favores) | Foco na porta + Enter → balcão (0 min); bancada reservada oculta; objetos e Esc funcionam |
| Favores às 18h | **Bug**: Startup s6 e Corporativo s8 fechavam todas as etapas. O núcleo corrigiu e o reteste confirmou (ver `docs/validacao/favores-matriz.md`) |

Capturas: `X:/dev-tmp/requirements-whisper/auditoria-final/capturas/01…09`. Suítes do repositório rodadas na cópia (snapshot 2): `mundo_rotina` 20/20, `interiores_integracao` 36/36, `favores_integracao` 28/28.

## Resposta direta

1. **Ir de uma sala a outra sem voltar à cidade já funciona** (motor). Dentro de um interior, o painel "Outras salas · sem gastar minutos" lista as salas abertas do mesmo prédio. A troca custa 0 min e não abre o mapa. Teste: `trocar_sala_sem_mapa_nem_custo` em `game/tests/mundo_rotina.rpy:47`.
2. **Há prédios com várias salas comprovados no código** (motor): Torre Vértice (Corporativo, 7 salas da rota + café público), Prédio da equipe (Saúde, 5 salas da rota + sala de estudo da faculdade) e Casarão (Startup, 3 salas + mesa aberta do café).
3. **Portas clicáveis no cenário** existem só nas salas dos favores (integração em andamento): Galeria (corredor ↔ balcão ↔ bancada), Academia, Cineclube, Mercado e Centro Pontes. Os prédios das rotas continuam só com a lista.
4. **Objetos com hover discreto** existem, mas numa tela separada aberta pelo botão "Objetos desta sala". Na sala em si, a arte não reage ao mouse.
5. **Pessoas (NPCs)** aparecem como retrato e ações no painel lateral, conforme a agenda da semana. Não aparecem como sprite clicável no cenário.

## Como a navegação funciona hoje

```
mapa (im_mapa) ──"Entrar e explorar"──▶ sala (im_interior) ◀──"Outras salas" / porta──▶ outra sala do mesmo prédio
     ▲                                     │
     └──────── "Mapa da cidade · Esc" ─────┤
                                           ├──"Objetos desta sala"──▶ inspeção (interior_explorar | favor_explorar) ──Esc──▶ mesma sala
                                           └──"Encerrar o tempo livre"──▶ volta para casa e resumo
```

- **Entrada:** `Entrar e explorar` no painel do lugar (`game/scripts/mechanics/mapa_screen.rpy:690`) devolve `("visitar", poi)`. `label im_visitar` (`game/scripts/mechanics/intermissao_fluxo.rpy:105`) confere `im_visita_disponivel` (sala aberta e trajeto que cabe nos minutos), cobra o trajeto e mostra o fundo. Entrar não executa atividade.
- **Laço da sala:** `label .local` (`intermissao_fluxo.rpy:60`) chama `screen im_interior` (`game/scripts/mechanics/mundo_rotina.rpy:32`) até o jogador voltar ao mapa ou encerrar.
- **Troca de sala:** `im_salas_predio` (`game/logic/mundo_rotina.rpy:10`) lista os POIs abertos com o mesmo `lugar`. `im_trajeto` (`game/logic/intermissao.rpy:428`) dá 0 min para o mesmo lugar. Torre usa o meio interno `elevador` e Casarão usa `escada`: uma tela de transição de cerca de 1 s com som. Nos outros prédios (`interno: None`) não há tela.
- **Transitividade:** a lista é um grafo completo. De qualquer sala aberta se chega direto a qualquer outra do prédio, sem passar por um corredor. As portas dos favores desenham adjacência (galeria: corredor → balcão → bancada), mas a lista continua permitindo ir do corredor direto à bancada.
- **Saída:** "Mapa da cidade · Esc", tecla Esc (`game_menu`), clique direito ou Backspace voltam ao mapa no mesmo bloco de tempo. "Encerrar o tempo livre" termina o bloco e leva para casa. Não existe um "Sair do prédio" à parte. O mapa já faz esse papel.
- **Condições de acesso:** `im_pois` (`intermissao.rpy:136`) marca a sala como `aberto`, `fechado` (motivo da semana) ou `futuro` (`abre` > semana). Dentro do prédio, só as abertas aparecem. A agenda (`agenda` de cada semana em `game/data/intermissoes_<rota>.rpy`) põe pessoas nas salas. Favores: salas a partir da semana 3, só no bloco principal ("Fechado à noite" nos blocos de terça/quinta). As salas reservadas (bancada, estúdio, sala de fazer) só aparecem na janela combinada (`favor_poi_estado`, `game/logic/favores_mundo.rpy:182`).
- **Fundo por horário:** `im_poi_bg` (`intermissao.rpy:165`) usa `bg_noite` das 18h às 6h. Para um fundo com sufixo `_manha`/`_tarde`/`_noite`, troca pela variante do período (`time_period`) quando ela existe. Sem variante, fica o fundo original.

## Prédios com várias salas

| Prédio (`lugar`) | Rota | Salas (POI) e abertura | Estado |
| --- | --- | --- | --- |
| Torre Vértice (`torre_vertice`, meio interno elevador) | Corporativo | baia, central, cafe, refeitorio, arquivo (sem. 1); sala_cab (sem. 5); servidores (sem. 7); + `cidade_torre` (café público, todas as rotas) | Motor |
| Prédio da equipe (`predio_projeto`) | Saúde | mesa, sala_reunioes, cafe, refeitorio (sem. 1); servidores (sem. 6); + `campus_sala` (faculdade, todas as rotas) | Motor |
| Casarão (`casarao`, meio interno escada) | Startup | mesa, sala_vidro, terraco; + `cidade_casarao` (mesa aberta do café) | Motor |
| Galeria Estação (`galeria`) | todas, sem. 3+ | corredor, balcão, bancada (reservada) | Integração |
| Centro Pontes (`pontes`) | todas, sem. 3+ | entrada, sala comunitária, sala de fazer (reservada) | Integração |
| Academia, Cineclube, Mercado | todas, sem. 3+ | 2 salas cada (estúdio reservado na Academia) | Integração |

Fontes: `game/data/intermissoes_corporativo.rpy:24-44`, `game/data/intermissoes_saude.rpy:19-32`, `game/data/intermissoes_startup.rpy:18-31`, `game/data/campus_rotina.rpy:10-15`, `game/data/cidade_aberta.rpy`, `game/data/favores_mundo.rpy:40-110` e `:175`.

## Objetos e inspeção

- **Motor:** `INTERIOR_SALAS` (`game/data/interiores_exploracao.rpy`) cobre 7 ambientes: ambulatório, sala de vidro, central, quarto, sala de estudo, café/copa e casa de Joice. O botão "Objetos desta sala" (overlay `interior_exploracao_entrada`) abre `screen interior_explorar`. Ali, os objetos são `imagebutton` sobre o mesmo fundo, com brilho +0,16 e o nome em etiqueta no hover ou foco, `alt` para leitor de tela e uma lista de botões como alternativa ao clique. Os objetos pessoais (bloco, garrafa, caneta) dependem da posse real. A "fonte" do projeto (prancheta, pasta, terminal) só aparece depois da observação ou do estudo daquela sala.
- **Integração:** `FAVORES_OBJETOS` (`game/logic/favores_mundo.rpy:217`) cobre 8 salas de favores com arte própria e condição por etapa. A tela é `favor_explorar` (`favores_interacao.rpy:105`). Examinar não gasta tempo e não entrega nem empresta nada.
- **Sem objetos:** mesa da equipe, baia, refeitório, sala de reuniões, arquivo, terraço, servidores, CAB e bandejão.

## Teclado

| Onde | Teclas |
| --- | --- |
| Interior | Tab/setas movem o foco (padrão do Ren'Py); Enter ativa; Esc, Backspace ou clique direito → mapa; Alt+↑/↓ rola a lista de salas; PgUp/PgDn rolam as ações |
| Portas (integração) | São `button` com `alt`; recebem foco e Enter. O teste usa `renpy.set_focus` + `K_RETURN` |
| Inspeção | Clique ou Tab+Enter na lista; Esc fecha primeiro a folha ampliada e depois volta à sala |

## Problemas prioritários

1. **Objetos fora da sala.** Na sala, nada no cenário reage ao mouse. Os objetos só aparecem depois de "Objetos desta sala", numa segunda tela com o mesmo fundo. Por isso o jogador não descobre o que é clicável olhando a arte. *Efeito:* a exploração parece um menu. *Sugestão:* desenhar os hotspots já em `im_interior` e manter a lista como alternativa (ver proposta 1).
2. **Prédios das rotas sem portas.** Torre, Prédio da equipe e Casarão têm só a lista; as portas existem apenas nos prédios dos favores. Assim, os lugares mais visitados são os menos espaciais. Na Torre, com 6 a 8 salas, a lista precisa de rolagem por Alt+↓, atalho pouco visível.
3. **Painel de salas cobre o cenário.** O quadro "Outras salas" ocupa x 40–1200, y 610–900 da tela 1920×1080 (cerca de 60% da largura da metade inferior). Isso cobre mesas e chão, onde estariam os objetos. A captura da galeria mostra a sobreposição.
4. **Fundo por horário incompleto (confirmado no motor para as salas das rotas).** Sem variante noturna: `empresa_cafe` (café/copa nas três rotas), `refeitorio_tarde`, `sala_reunioes`, `sala_arquivo_tarde`. `startup_terraco_noite` não tem variante de dia, então o terraço aparece noturno às 15h. Os fundos dos favores eram fixos; depois desta auditoria, o núcleo passou a escurecer o mesmo arquivo à noite (`bg favor_*_noite`), e a recepção da academia usa `_manha` e `_tarde`. Os blocos começam entre 11h30 e 18h e duram até 3h30, então a noite acontece de fato. *Exemplo:* Corporativo, semana 8, começa às 18h. A central tem `bg_noite`, mas o café do térreo continua de tarde.
5. **Salas futuras ou fechadas somem dentro do prédio.** No mapa elas aparecem com o motivo ("Abre na semana 5"). Dentro da Torre, a sala do CAB simplesmente não existe antes da semana 5.
6. **Cafés duplicados ou separados.** Na Torre, a lista do Corporativo mostra "Café do térreo" e "Torre Vértice · café público", com o mesmo fundo. Na Startup, o Café da esquina fica a 0 min (escada), mas tem `lugar` próprio e não entra na lista do Casarão, enquanto "Casarão · mesa aberta do café" entra.
7. **Pessoas só no painel.** A agenda decide quem está na sala, mas o cenário fica vazio, e "Ninguém agora" aparece no painel. Os personagens dos favores não entram na agenda do mapa (lacuna já registrada em `favores-nucleo.md`).
8. **Troca sem transição nos prédios sem meio interno.** `im_mostrar_local` faz `renpy.scene()` + `renpy.show()` sem `with`. O comentário em `mapa_cidade.rpy` fala em "só um dissolve". **Confirmado no motor:** no Prédio da equipe, a troca não registra nenhuma tela de transição.
9. **Porta e lista divergem.** As portas da galeria sugerem um caminho linear (corredor → balcão → bancada), mas a lista deixa pular etapas. Não está errado, mas o jogador recebe duas lógicas espaciais diferentes.

## Propostas (não implementadas)

1. **Hotspots na própria sala.** Os objetos de `INTERIOR_SALAS`/`FAVORES_OBJETOS` ficam visíveis em `im_interior`, com o mesmo brilho e a mesma etiqueta. Clicar abre o painel de inspeção sem trocar o fundo. "Objetos desta sala" passa a ser só a lista acessível.
2. **Portas para os prédios das rotas.** Reaproveitar `FAVORES_PORTAS` como formato genérico (`destino, retângulo, rótulo`) para Torre (painel do elevador com andares), Prédio da equipe (escada/corredor) e Casarão (escada para o terraço e para o café da esquina). A lista continua como alternativa.
3. **Lista recolhível.** Uma linha "Salas do prédio (N)" que abre a lista sob demanda, liberando o cenário. Salas futuras aparecem desabilitadas, com o motivo.
4. **Fundos noturnos:** a prioridade é o café/copa e o refeitório, que aparecem nas três rotas. Antes de gerar arte nova, testar uma variante escurecida por `matrixcolor`, como já se faz nos objetos (`BrightnessMatrix(-0.12)`).
5. **Pessoas presentes no cenário:** um sprite pequeno ou retrato no lugar onde a pessoa está, ligado à mesma ação "Conversar" do painel. Exige revisar as posições de cada fundo.

## O que já dá para testar

- **Corporativo, semana 1** (sexta, 15h): o tempo livre começa na baia. Em "Outras salas", ir à central, ao café e ao arquivo, e conferir que o relógio não anda. Na central, depois de observar, use "Objetos desta sala" para ver o terminal, o bloco e a garrafa. Esc volta à sala e Esc de novo volta ao mapa.
- **Saúde, semana 3:** prédio da equipe com mesa, reuniões, café, refeitório e sala de estudo. Pessoas por sala segundo a agenda (por exemplo, Emily e Robert na sala de reuniões).
- **Integração (antes do commit), semana 3+, bloco principal:** no mapa, Galeria Estação → Entrar e explorar → porta "Balcão da loja de Sérgio" (mouse ou foco + Enter) → "Objetos desta sala" → luminária, caixa, vaso.

## Verificação desta revisão

- Leitura do código citado acima.
- SDK 8.5.3 numa cópia isolada (ver "Verificado no motor"). Uma rodada sem `RW_INSPECAO_DIR` gravou capturas na pasta compartilhada do núcleo entre 09:50 e 09:58 (horário local). A lista foi enviada ao núcleo; nada foi apagado.
- A página HTML foi testada no navegador (Playwright): links, imagens, teclado e largura de celular.
- **Limites:** nenhuma partida humana. A suíte temporária prepara estado (rota, semana, local, itens); ela comprova o comportamento das telas, não que a campanha leve o jogador até ali. As posições dos objetos no HTML são aproximações (imagem inteira no lugar do `recorte`). Lint não foi rodado por mim; o núcleo relata lint limpo.
