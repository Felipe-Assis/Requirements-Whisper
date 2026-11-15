# HUD superior, avisos temporários e conquistas

**Implementado em 11/11/2026** (`game/scripts/mechanics/hud_faixa.rpy`), com testes no motor em `game/tests/hud_faixa.rpy`. Este documento registra as decisões e o que ficou de fora.

## O problema

A HUD eram quatro telas soltas em alturas diferentes: mochila grande no canto (120 px), relógio no canto direito, energia logo abaixo e um painel de 480 px com “Projeto n/t registros” e o botão textual “Notebook · n mensagens novas”. Itens, amizade e conquistas apareciam como frases no aviso padrão do Ren’Py, sem imagem nem identidade.

## Faixa superior: só estado permanente

Decisão do usuário: a faixa mostra **somente** mochila, local atual, mensagens novas, energia e relógio. Cada peça é um chip de 80 px de altura, alinhado no mesmo topo (y = 10), com fundo escuro translúcido e a mesma família de texto da interface.

| Chip | Posição (1920 × 1080) | Fonte de dados | Quando aparece |
| --- | --- | --- | --- |
| Mochila | x 16 | `inventory_button` (PNG normal e aberto ao foco, `ShowMenu("inventory_screen")`, `focus_mask`) | `inventory_enabled`, como antes |
| Local | x 106 | `im_local`, `im_poi(im_local)["nome"]`, `MAPA_LUGARES[im_lugar_do_poi(...)]`, `agenda_semana_visivel()` | Conversas do tempo livre (`im_semana_atual` > 0). No mapa e no interior não aparece: os dois já têm cabeçalho com o lugar. Fora do tempo livre a cena não informa o lugar e o chip não inventa um. |
| Mensagens | encostado à esquerda da energia (ou x 1630 sem energia) | `notebook_mensagens()` contra `notebook_mensagens_lidas` | Mesma condição do antigo `mundo_hud`. Conjunto de sprites reais: notebook (`evolucao/objetos/notebook.png`) com o celular (`evolucao/objetos/celular.png`) por cima, girado −16°. Composto em código, sem raster novo. Selo vermelho numérico mantido: o número é a informação, não a cor. Mantém o id `mundo_notebook` e abre o notebook. |
| Energia | encostada no relógio, largura do conteúdo | `energia_hud_texto()`, quadrados cheios ou vazados | `energia_mostrar`, como antes. A largura é o maior entre o texto medido (`renpy.render`) e os dez quadrados, mais 28 px de padding; não sobra área vazia, inclusive no texto maior. |
| Relógio | x 1736 | `game_hour`, `game_minute` | `show_clock`, como antes |

As telas antigas continuam existindo e só delegam: `relogio_caixa` usa `hud_relogio` e `hud_local`; `energia_caixa` usa `hud_energia`; `mundo_notebook_status` usa `hud_mensagens`. Por isso o mapa e o interior, que são modais e desenham a HUD por conta própria, ficam iguais ao resto do jogo sem outra mudança.

“Projeto n/t registros” saiu da faixa. A contagem continua no cabeçalho do notebook (`registros_contagem()`), e `mundo_progresso()` foi mantida.

No mapa, o texto da barra própria foi limitado a 1220 px para não passar por baixo da energia e do relógio.

## Avisos temporários (camada separada)

`screen hud_avisos` (zorder 150) é a **única** camada de avisos temporários, sem botões e sem capturar cliques.

- **Na cena:** coluna de 440 px à esquerda, sob a mochila, com no máximo 3 avisos visíveis. Os demais esperam a vez sem serem descartados; a fila não tem teto (os eventos de uma partida são finitos). No interior, a coluna desce 46 px para não cobrir o cabeçalho da sala.
- **No mapa:** balões e painel do lugar ocupam a arte inteira. A única faixa que o mapa reserva é o rodapé (`IM_RODAPE`: os balões param acima dele), e o lado direito do rodapé fica vazio. Ali aparece um aviso por vez (`HUD_MAPA_SLOT`), sem cobrir balões, rótulos, painel nem botões.
- **Escolhas e notebook:** com a tela `choice` ou o notebook aberto, a fila fica oculta. Ela volta depois; som e prêmio não se repetem, e o voo não reinicia depois de concluído.
- **Mensagens padrão do jogo:** `renpy.notify` ("Novo no mapa", "Anotado no notebook", "Pista" etc.) entra na mesma fila pelo hook oficial `config.notify`, como cartão de texto. Nenhuma mensagem é suprimida. Dentro de menus abertos por `ShowMenu`, em skip e na reexecução após rollback, continua a exibição padrão do Ren’Py.
- **Favor aceito e concluído:** com o ouvinte da HUD registrado em `FAVORES_EVENTOS`, `favor_aceitar`/`favor_concluir` emitem os eventos `aceito`/`concluido` em vez de abrir `favor_aceito_aviso`/`favor_concluido_aviso`. O hook foi aplicado pela frente de favores e os sons continuam os mesmos. Os avisos entram na fila como capas com o símbolo SVG e a cor do favor. Sem ouvinte, as telas antigas continuam funcionando.

| Aviso | Origem real | Visual |
| --- | --- | --- |
| Item recebido | `INVENTARIO_EVENTOS` (logic/inventory.rpy), só quando o item ainda não estava na mochila; `FAVORES_EVENTOS` evento `recebido` | Sprite real (`item <id>` ou `favor_item_imagem`) surge no centro livre, acima do diálogo, faz um breve destaque e voa encolhendo até a mochila; a mochila pulsa ao receber. Cartão “↓ Na mochila” com sprite e nome. |
| Empréstimo | `FAVORES_EVENTOS` `emprestado` | Mesmo voo; cartão “↓ Emprestado” com o prazo de devolução. |
| Saída | `devolvido`, `entregue`, `saiu` | Sem voo. Cartão “↑ Devolvido / Entregue / Saiu da mochila”. |
| Amizade | `AMIZADE_EVENTOS` (logic/friendship.rpy), só se o valor mudou | Retrato do personagem, “♥ +0.5 amizade” em verde, nome e total. Sem mudança (teto) não há aviso. |
| Conquista | Comparação, a cada interação, entre o que consta como obtido e `hud_conquistas_vistas` (salvo) | Capa com a cor e o ícone da origem e o título. |
| Favor aceito / concluído | `FAVORES_EVENTOS` `aceito` / `concluido` | Capa com o símbolo e a cor do favor. |
| Mensagem do jogo | `config.notify` | Cartão de texto. |
| Energia | `ENERGIA_EVENTOS` (logic/energia.rpy) | Ícone com os dez quadrados no valor novo; “⚡ Energia −1”; motivo numa linha própria, com quebra dentro da coluna; “8 → 7 de 10”. Pedido do usuário: o texto antigo era uma linha longa. |
| Contato adicionado | `CONTATO_EVENTOS` (logic/friendship.rpy) | Retrato com o celular da mochila sobreposto, “☎ Contato adicionado” e nome, no mesmo accent azul-acinzentado das mensagens (o coração verde fica só para amizade). |

Cor nunca é o único sinal: entrada usa ↓, saída ↑, amizade ♥, energia ⚡, contato ☎, e todo aviso tem texto. Os sinais usam `prefer_emoji False`: sem isso o Ren’Py 8.5 desenha ♥ com a fonte de emoji colorida, em vermelho, e ignora a cor pedida (achado nas capturas).

**Fila.** No máximo 3 visíveis na cena e 1 no mapa. Os pendentes aparecem conforme os primeiros saem; nenhum pendente é descartado: a fila não tem teto. Voos simultâneos saem com 0,4 s de intervalo.

**Duração.** O voo leva cerca de 1,4 s. Os cartões ficam 3,6 s (4,4 s quando há voo) e as conquistas 4,2 s. `HUD_TEMPO` escala todas essas durações: vale 1.0 no jogo, e os testes usam 6.0 para fotografar o voo.

**Movimento reduzido.** Com “Movimento dos personagens: não” (`persistent.vida_movimento`) ou transições desligadas, não há voo nem pulso: o cartão aparece com um fade curto e o texto é o mesmo.

**Sem duplicar nem conceder nada.**
- O aviso nasce depois da mudança real, gravada pela função de origem.
- A fila é um objeto `NoRollback` criado no init: não vai para o save nem volta no rollback. Ela fica preservada enquanto uma tela modal a suspende **na mesma sessão**; carregar um save a limpa (`after_load_callbacks`) e não reemite avisos antigos, enquanto itens e contatos ficam como estavam no save.
- `after_load_callbacks` recebe `hud_avisos_limpar` por `append`, preservando os demais callbacks.
- Durante skip, no menu principal e na reexecução após rollback (`renpy.game.after_rollback`) não há aviso.
- Ao voltar ao menu principal a fila é limpa. Antes, um aviso pendente de uma partida podia aparecer na seguinte; nos testes isso travou `conquistas_consulta` e quebrou `favores`.
- `hud_conquistas_vistas` começa `None`: um save antigo marca em silêncio o que já tinha.
- A checagem de conquistas não roda dentro de menus (`_menu`, contextos aninhados como `ShowMenu`). Esses menus revertem o store ao sair, e marcar ali repetia o mesmo splash, defeito visto na captura da galeria. A mesma conquista também não entra duas vezes na fila.
- Com o ouvinte da HUD registrado, as funções de origem deixam de chamar o aviso de texto. Nas rotas, a guarda é `HUD_CONQUISTA_SPLASH` em `estado_startup.rpy`, `estado_corporativo.rpy` e `intermissao.rpy`.

## Conquistas como biblioteca

`conquistas_consulta` agora é uma grade de capas (410 px), agrupadas por origem.

| Seção | Fonte | Ícone e cor |
| --- | --- | --- |
| Projeto · empresa | `notebook_conquistas()` (contrato existente, inalterado) | Marca da rota (`images/brands/*_icon.png`) e cor do projeto |
| Tempo livre | idem, origem “Tempo livre” | Ícone de café do mapa, verde-oliva |
| Favores concluídos | `favores_aceitos` + `favor_estado(id)["concluido"]` | SVG do favor (`FAVORES[id]["icone"]`) e cor do símbolo |
| Marcos da partida | `agenda_semana_visivel()` ≥ 3; pessoas conhecidas = `contacts` ∪ Joice (se `joice_conhece()`), sem duplicar, limiares 5 e 10 | Marcador “Você” do mapa, lilás |

A tela mostra só o que já foi obtido, sem total e sem bloqueadas, como exige `tools/test_conquistas_consulta.py`. `agenda_semana_visivel()` só cresce: lê `agenda_semana_atual`, `im_semana_atual` e as semanas de `im_feitas`, todos salvos. Por isso o marco da semana 3 não some fora do bloco livre. Favores concluídos aparecem na biblioteca; o aviso da conclusão vem pela fila da HUD.

## Hooks mínimos combinados

| Arquivo | Mudança |
| --- | --- |
| `logic/inventory.rpy` | `INVENTARIO_EVENTOS`; com ouvinte, avisa só item novo e omite o texto. |
| `logic/friendship.rpy` | `AMIZADE_EVENTOS(cid, antes, depois)` e `CONTATO_EVENTOS(cid)`; com ouvinte, omite o texto. |
| `logic/energia.rpy` | `ENERGIA_EVENTOS(antes, depois, motivo)`; com ouvinte, omite o texto. |
| `scripts/mechanics/contacts_screen.rpy` | Coração da grade em verde (`HUD_COR_AMIZADE`), mesma cor dos avisos de amizade, pedido do usuário. |
| `logic/favores.rpy` | Aplicado pela frente de favores: com ouvinte em `FAVORES_EVENTOS`, aceite e conclusão emitem `aceito`/`concluido` em vez de abrir as telas próprias. |
| `tests/favores.rpy` | O caso de aceite espera o aviso “Favor aceito” na fila da HUD em vez da tela antiga; a exigência do aviso continua. |
| `scripts/mechanics/inventory_screen.rpy` | Mochila em escala de chip (autorizado pela frente de favores). |
| `clock_screen.rpy`, `mapa_screen.rpy`, `mundo_rotina.rpy` | Telas antigas delegam aos chips; barra do mapa limitada. |
| `story/rota_*/estado_*.rpy`, `logic/intermissao.rpy` | Guarda do texto “Conquista: …”. |

## Verificação

- `hud_faixa`: 8 casos (normal, texto maior, sem movimento) passaram no SDK 8.5.3.
- `hud_faixa_colisoes`: 8 casos passaram:
  - cinco eventos simultâneos no diálogo (item, amizade, favor aceito, mensagem padrão, conquista), em texto normal e maior;
  - escolha aberta esconde a fila, que volta depois sem duplicar;
  - mapa normal e maior;
  - mapa com o painel do lugar aberto;
  - energia, contato e amizade, em texto normal e maior. A captura confere o verde real do coração (#62CF86) nos avisos e na grade de contatos.
- `favores` (7 casos) e `conquistas_consulta` (4 casos) passaram.
- Lint limpo.
- As capturas ficam em `docs/validacao/capturas/hud/` (JPEG 1280 × 720).

**Divergência conhecida.** `tools/check_catalog_preservation.py`, regra `inventory.hover`: os padrões `xpos 30`/`ypos 30` deixam de existir porque a mochila virou o primeiro chip da faixa. PNGs, ação e máscara de foco foram preservados. O contrato precisa de uma revisão explícita do seu dono.

## Limites

- Marcos não têm evento próprio: aparecem na interação seguinte ao estado ser alcançado.
- O chip de local não existe fora do tempo livre, porque as cenas não declaram o lugar.
- Itens de favor sem arte recebem o símbolo do favor no cartão e não voam.
- Não há captura nova do selo vermelho com mensagens não lidas; o código do selo não mudou.
- Dentro de menus (`ShowMenu`) a mensagem padrão do Ren’Py continua no centro da tela.
- Durante uma escolha, a fila espera. Se a escolha abrir no meio de um voo, o voo recomeça quando a fila volta.
- Conquistas sociais (achado em [revisão da amizade](revisao-amizade.md), sem mudança na HUD): amizade 10 não tem benefício próprio. Memória Viva exige amizade com Jorge ≥ 5, mas a descrição não informa e a condição só é verificada ao escolher a wiki em co_14; ela pode ser perdida para sempre com 4,5.
