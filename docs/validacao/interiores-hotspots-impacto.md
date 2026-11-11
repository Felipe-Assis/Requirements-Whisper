# Interiores: hotspots, objetos, portas e sprites sobre os fundos candidatos

**Data:** 11/11/2026. **Autoria:** Sol, só leitura (nenhum fundo, script ou teste foi alterado; SDK não usado). Complementa `docs/design/interiores-materiais-identidade.md` (agente de fundos), que decide a seleção e o material; este documento só registra **o que o runtime desenha por cima de cada fundo**, para o gerador não mover um objeto e deixar um clique no lugar errado. Ferramentas e evidências fora do repositório: `X:/dev-tmp/requirements-whisper/interiores-hotspots/` (`zonas.json`, `overlay_*.png` com todas as zonas desenhadas sobre cada PNG, `tabelas.md`, `gera.py`, `compara.py`).

## Correção das passagens (rodada 2, 11/11/2026)

Distinção que orientou a correção: as faixas `_FAV_ESQ`/`_FAV_DIR` (150x400 nas bordas) eram **botões de navegação genéricos de propósito** ("faixas no lado onde a passagem existe", comentário do dado), não hotspots de uma porta pintada; só os retângulos específicos foram desenhados sobre uma porta. Verificado nos PNG com grade de coordenadas:

| Tipo | Passagens | Por quê |
| --- | --- | --- |
| **Hotspot de porta** (mantido, sem mudar o retângulo) | galeria corredor→mesa de artistas (700,400,220,200: banco com mural), academia recepção→estúdio (780,200,300,400: porta dupla de vidro), cine foyer→sala (770,230,420,370: porta dupla), pontes entrada→sala (560,430,240,170: porta do alpendre), pontes sala→fazer (900,270,300,280: vão com folhas abertas; a geometria é igual nas duas variantes `tarde` e `manha`) | o retângulo cai sobre a porta ou abertura, na área livre |
| **Atalho de saída** (novo) | todas as outras 13: galeria corredor→balcão (o arco leva à rua; a loja é a vitrine à direita), balcão→corredor (parede de vidro), balcão→bancada (a porta existe em x 1160-1480 nativos, **atrás do painel da sala**), bancada→balcão (porta na borda direita, atrás do painel), mesa→corredor, academia estúdio→recepção (janela), cine sala→foyer (parede), cine sala→cabine e cabine→sala (tela de projeção), ateliê→salão (cabideiro), salão→ateliê, pontes sala→entrada (porta à rua na borda direita, atrás do painel), pontes fazer→sala (janela) | ou a porta pintada fica sob o painel de leitura (x > 1260) e não pode ser clicada, ou não há porta no ângulo do fundo; não se move arquitetura nem se cria clique sobre janela, estante ou ferramenta |

**O atalho** é uma pílula rotulada ("→ Bancada de reparos"), fundo escuro, sem cobrir a arte: `FAVORES_ATALHOS` em `data/favores_mundo.rpy` (encaixe A 40,536 440x64 e B 500,536 440x64, na faixa livre acima da lista "Outras salas", alinhada a ela). Mesmos ids (`favor_porta_<destino>`), mesma ação (`Return(("visitar", destino))`), 0 min/0 energia; a lista de salas continua o caminho alternativo. Alt do leitor de tela: "Atalho para {sala}". `favor_portas()` mantém o formato `(destino, retângulo, rótulo)`; `favor_porta_atalho(rect)` diz o tipo. Nenhum fundo, sprite, objeto, custo ou horário foi alterado.

Arquivos: `game/data/favores_mundo.rpy` (dados), `game/logic/favores_mundo.rpy` (`favor_portas`, `favor_porta_atalho`), `game/scripts/mechanics/favores_interacao.rpy` (só `screen favor_portas_overlay`: aparência e alt; autorizado pelo coordenador), testes novos `tools/test_favores_portas.py` (9 casos estáticos) e `game/tests/favores_portas.rpy` (SDK 8.5.3: `lint` limpo e 52 casos aprovados, só esta suíte; as demais não foram repetidas). Cobertura: tipo de cada uma das 18 passagens na tela real, em fonte normal e maior, com captura; foco por teclado, ida e volta sem gastar tempo, minutos nem energia (cada clique é uma visita); a lista de salas leva ao mesmo destino; as passagens somem com a inspeção de objetos aberta. Capturas em `X:/dev-tmp/requirements-whisper/portas-atalhos/atual/`, nada sobrescreve referências do projeto.

**Conferência visual das capturas:** as pílulas ficam na faixa acima da lista "Outras salas", alinhadas a ela, sem tocar a HUD, as notificações, o título nem o painel; com texto maior os rótulos cabem numa linha; os hotspots que ficaram (Mesa de artistas, Sala de fazer, Estúdio do grupo, Sala de projeção, Sala comunitária) continuam sobre a porta. O botão "Objetos desta sala" (180,130) ficava parcialmente atrás da pilha de avisos de favor aceito; tratado na rodada 3 (abaixo). Um caso do teste de teclado falhava só porque o ponteiro deixado por um caso anterior roubava o foco; o teste agora move o ponteiro antes (não é defeito do jogo).

### Rodada 3: avisos da HUD x "Objetos desta sala"

Causa: no `im_interior` (e nas cenas de quarto) a coluna de avisos começava em y 150 (104 fora do interior), x 16-456, e cobria o botão (xpos 180, ypos 130, 155 no quarto). Correção mínima aprovada, só em `game/scripts/mechanics/hud_faixa.rpy` (`screen hud_avisos` e dois ajudantes novos), sem mudar chips, tempos, fila, `hud_visiveis` nem o ramo do mapa:
- **Pausa:** `favor_explorar`, `interior_explorar`, `interior_observar` e `quarto_objetos` entraram na lista que já fazia os avisos esperarem (`HUD_TELAS_QUE_PAUSAM`, `hud_avisos_esperam()`; antes: notebook, mochila, contatos, escolhas). A fila fica intacta (sem perder, duplicar ou gastar tempo) e os cartões voltam ao sair.
- **Zona segura:** com o botão na tela, `hud_avisos_topo()` põe a coluna em `y_botao + altura real do botão + 8` (altura medida do texto 25/30 mais o padding de `nb_botao`; sem número fixo): cerca de 201 normal / 207 maior no interior, mais embaixo no quarto. Sem o botão, 150/104 como antes.
- **Limite inferior:** com 3 avisos a coluna termina em ~523 px no interior (a pílula de atalho começa em 536; folga ~10 px, que pode apertar se um título de aviso quebrar em três linhas) e bem acima da caixa de diálogo (720/770) no quarto.
- **Testes:** `tools/test_favores_avisos_sala.py` (7, estático: lista de telas, números do botão iguais nos dois arquivos de origem, ramo do mapa e timers intactos) e `game/tests/favores_avisos_sala.rpy` (SDK, 10 casos aprovados: interior e quarto em fonte normal e maior, topo calculado igual ao botão desenhado ±2 px, sem botão a coluna fica em 150, fila intacta e consumida uma vez ao abrir e fechar a exploração com 5 s de espera, as quatro telas mais mochila e contatos pausam, mapa com um aviso por vez). `hud_faixa` (8), `interiores_exploracao` (13) e `favores_portas` (52) seguem aprovados. Capturas em `X:/dev-tmp/requirements-whisper/avisos-objetos-sala/atual/`, sem atualizar referências.

## Resumo dos achados (por prioridade)

1. **Alta: nada no runtime acompanha o fundo.** Hotspots, objetos "pegar", objetos à vista no quarto, portas e animais são desenhados em **pixels de tela fixos** sobre a imagem (`pos`/`xpos` nos arquivos listados abaixo). Se uma variante gerada mover a borda de uma mesa, de um balcão ou de uma moldura em mais de ~10 px nativos, o clique e o desenho passam a ficar fora da superfície, sem erro nem aviso. Os de maior risco, por ordem: **quarto** (11 zonas em 3 sistemas sobre a mesma mesa e parede), **ambulatório, sala de vidro e central** (a "fonte" clicável do projeto + bloco + garrafa/caneta na borda da mesa), **café e campus** (bloco/caneta/garrafa na frente do balcão e entre objetos já pintados).
2. **Alta: áreas que precisam ficar vazias.** Vários objetos não existem no fundo: são PNGs compostos sobre um trecho **livre** (banco de apoio da academia, tigela de Pontes, placa e expositor da galeria, manequim e peça do ateliê, panela e bilhete da República, mesa da feira na praça, o bloco e o caderno dos interiores). O gerador não pode "decorar" essas áreas (planta, banco, tapete, cartaz) sem colidir com o objeto composto.
3. **Alta (tratada na rodada 2, ver acima): as faixas de porta nem sempre coincidiam com a porta pintada.** `_FAV_ESQ`/`_FAV_DIR` são faixas genéricas de 150x400 px nas bordas. Conferido sobre as imagens: **batem** em cine foyer→sala, academia recepção→estúdio, pontes entrada→sala, galeria corredor→balcão (arco) e galeria balcão→corredor (janela da arcada); **não batem** em galeria balcão→bancada (cai na estante; a porta aberta está mais à direita), galeria bancada→balcão (cai no painel de ferramentas), ateliê→salão (cai no cabideiro), pontes sala→entrada (cai na mesa; a saída à rua é a borda direita), pontes fazer→sala (cai na janela), academia estúdio→recepção (cai na janela), cine sala→foyer (parede) e cine sala→cabine (sobre a tela). O gerador **não deve usar essas faixas como verdade de onde a porta está**, nem "consertar" a porta movendo a abertura para dentro da faixa.
4. **Média: variantes de horário/clima precisam ter a mesma geometria.** Os pares conferidos **olhando** (consultório, sala de vidro, campus e quarto, dia/noite) já mantêm a geometria (a variante é a mesma sala reiluminada); central e casa de Joice só pela correlação de estrutura (0,69 a 0,94 nas zonas). Esse é o padrão a exigir de qualquer regeneração. O café só tem manhã e tarde (a noite reusa a tarde).
5. **Média: CGs dependem da identidade da sala** (ver tabela de CGs): a CG usa o mesmo mobiliário e materiais do fundo. Mudar material no fundo sem a CG deixa a transição CG↔cena visivelmente trocada.
6. **Média: sobreposições já existentes nos slots do quarto.** `mesa` slots 1 e 2 se sobrepõem em 80 px de tela; `parede` slots 0 e 1 em 60 px. Pode ser intencional (itens alternativos); registrar para ninguém "corrigir" movendo.
7. **Baixa: não há teste que confira alinhamento.** `interiores_exploracao`, `capturas_interiores_casa` e `favores_integracao` verificam comportamento e tiram capturas, mas nada compara a posição do hotspot com a arte.

## Como o runtime coloca as coisas

**Conversão fundo ↔ tela (1920x1080).** Todos os fundos entram por `fit="cover"` centralizado (os de `data/backgrounds.rpy` por `bg_cobrir`, que dá o mesmo resultado): `s = max(1920/L, 1080/A)`, `x_tela = x_nat·s − (L·s − 1920)/2`, `y_tela = y_nat·s − (A·s − 1080)/2`.
- 1672x941: `s = 1,148`, sem corte útil (<1 px). 1536x1024: `s = 1,25`, corte vertical de 100 px de tela (80 nativos), nenhum horizontal.
- As tabelas abaixo usam essa conta em sentido inverso. "Preservar" = zona nativa + 24 px de margem.

**Onde cada coisa é desenhada**

| Sistema | Arquivo:linha | Âncora | Fundo de trás |
| --- | --- | --- | --- |
| Inspeção das salas (fonte, bloco, garrafa, caneta, mural, caderno de Joice) | `scripts/mechanics/interiores_exploracao.rpy:108` (`screen interior_explorar`), posições em `data/interiores_exploracao.rpy:65-73`, tamanhos em `:56-63`, fontes em `scripts/mechanics/interiores_integracao.rpy:2-6` | canto superior esquerdo do sprite em (x, y) | `interior_exploracao_fundo` (`:15`) = `im_poi_bg` da sala |
| "Pegar" notebook e celular | `scripts/mechanics/quarto_objetos.rpy:4-20`, telas `:37` e `:43` | canto superior esquerdo | `bg quarto_manha` (cena do início) |
| Objetos de favor à vista no quarto | `data/favores_mundo.rpy:276-279` (`FAVORES_QUARTO_SLOTS`: x do centro, y do pé), tamanhos `:272`; tela `favores_quarto_ambiente` (`favores_interacao.rpy:95`, zorder 4) | centro do pé | qualquer cena com `bg quarto_manha`/`quarto_noite` |
| Objetos das salas de favor | `logic/favores_mundo.rpy:238-319` (x do centro, y do pé, tamanho), tela `favor_explorar` (`favores_interacao.rpy:127`) | centro do pé | `im_poi_bg` da sala |
| Portas das salas de favor | `data/favores_mundo.rpy:229-245` (`_FAV_ESQ`, `_FAV_DIR`, `FAVORES_PORTAS`), tela `favor_portas_overlay` (`favores_interacao.rpy:72`, zorder 62) | retângulo (x, y, l, a) | fundo da sala |
| Animais das cenas | `data/favores_mundo.rpy` (`transform favor_chao`) e `story/favores/14_animais.rpy`, `09_foto_joice.rpy` | pé centralizado | fundo da cena |

**Sobreposições de interface que não podem esconder uma zona** (tela, 1920x1080): faixa da HUD y 10-90 (energia termina em x 1726, relógio a partir de x 1736; chip de local em x ≥ 106); botão "Objetos desta sala" em (180, 130) (155 no quarto); título da sala (180-1560, 24-120); painel de leitura 1260-1880 x 190-900 (40-860 x 500-920 no quarto e 40-660 x 150-910 na praça); lista de salas 40-1200 x 610-900 quando há mais de uma sala; caixa de diálogo a partir de y 770 (720 com texto maior). Sprites de personagem: `left_zoom` 0-614, `left_zoom_2` 261-875, `center_zoom` 653-1267, `right_zoom2` 1045-1659, `right_zoom` 1306-1920 (largura 614, altura 922, base na borda inferior).

## Fundos candidatos, zonas e áreas a preservar

Todas as coordenadas são em pixels **nativos** do PNG (`x0,y0-x1,y1`); a coluna "tela" está em `zonas.json`. "Variantes" têm de manter a mesma geometria (ver achado 4).

### Profissionais antigos com fonte explicitamente clicável (prioridade 1)

**Ambulatório (Saúde, consultório)** · `evolucao/interiores/saude_consultorio_dia.png` (`bg escritorio_medica`) e `_noite.png` (`bg saude_consultorio_noite`) · 1672x941. Caminho: `interior_explorar("ambulatorio")` e `interior_observar("saude_ficha")`; também cenas 6 e 21 (`scene bg escritorio_medica`) com sprites.
- fonte `saude_ficha` (prancheta, clicável): 427,650-653,725 → preservar 403,626-677,749. Apoia na borda da mesa da frente.
- bloco: 679,640-832,719 → preservar 655,616-856,743.
- garrafa: 819,588-881,701 → preservar 795,564-905,725. Apoia na borda da mesa dos fundos.
- Áreas a manter: tampos e bordas das duas mesas de madeira; nada novo sobre os tampos nessas zonas.
- CG dependente: **S6** (cena 21, mesma sala e mobiliário).

**Sala de vidro (Startup, reunião)** · `evolucao/interiores/trocado_entrevista_dia.png` / `_noite.png` · 1672x941. Caminho: `interior_explorar("sala_vidro")`.
- fonte `trocado_roteiro`: 401,592-610,647 → preservar 377,568-634,671.
- bloco: 636,597-788,675 → preservar 612,573-812,699.
- caneta: 610,675-736,706 → preservar 586,651-760,730 (fica entre a mesa e a cadeira; qualquer reposicionamento de cadeira conflita).
- Áreas a manter: tampo e borda frontal da mesa, cadeira em primeiro plano.
- CG dependente: nenhuma evidente (as CGs U1/U2 usam coworking e sala de reuniões, não esta sala).

**Central de atendimento (Corporativo)** · `evolucao/interiores/farol_central_dia.png` (`bg central_atendimento_manha/tarde`) e `_noite.png` · 1672x941. Caminho: `interior_explorar("central")`; cenas co_04, co_17, co_18 com sprites.
- fonte `farol_atendimento` (terminal, clicável): 70,605-209,693 → preservar 46,581-233,717 (borda esquerda da imagem, tampo da primeira baia).
- bloco: 274,645-427,723 → preservar 250,621-451,747.
- garrafa: 470,566-533,680 → preservar 446,542-557,704.
- Áreas a manter: tampo da baia da esquerda, a divisória e a cadeira; margem esquerda da imagem (a fonte quase toca a borda).
- CG dependente: nenhuma evidente (C1 e C3 usam `escritorio_interior`, não esta sala; a central só aparece em co_04, co_17 e co_18 fora das CGs).

**Seu quarto** · `evolucao/quarto/quarto_manha_base.png` (`bg quarto_manha`) e `quarto_noite_base.png` · 1672x941. Três sistemas sobre as mesmas superfícies. A base é **vazia de propósito** (os objetos são compostos).
- bloco 1376,479-1528,558 (preservar 1352,455-1552,582); garrafa 1515,414-1578,527 (preservar 1491,390-1602,551).
- notebook (pegar) 1371,486-1554,520 (preservar 1347,462-1578,544); celular (pegar) 196,568-279,584 (criado-mudo; preservar 172,544-303,608).
- favor mesa: slots 0/1/2 em 1075,392-1224,523 / 1424,390-1572,521 / 1502,390-1650,521 (o tampo da mesa à direita é a superfície de apoio; preservar 1051,368-1672,547).
- favor parede: slots 0-3 em 100,140-318,288 / 266,131-483,279 / 1328,79-1546,227 / 1433,183-1650,331 (parede lisa; manter **sem quadros, cartazes ou interruptores** nessas áreas).
- Áreas a manter: mesa e cadeira à direita da janela, criado-mudo à esquerda, as duas áreas de parede lisa.
- CG dependente: **T1** (mesma mesa, cadeira, janela e cortina; um material novo nesses elementos cria divergência visível na entrada e na saída da CG).
- Observação: `notebook_fechado_manha.png` e `celular_manha.png` servem aos dois horários; só importam antes do primeiro "pegar".

**Campus, sala de estudo** · `evolucao/campus/campus_mesa.png` (`bg campus_sala_dia`) e `campus_noite_mesa.png` · 1672x941. Caminho: `interior_explorar("campus_sala")`, rotina de aula/grupo, J5 campus.
- mural (prancheta) 671,262-845,318 (preservar 647,238-869,342, estante metálica ao lado do quadro); bloco 610,714-762,793 (preservar 586,690-786,817); garrafa 906,610-968,723 (preservar 882,586-992,747).
- Áreas a manter: tampo da mesa em primeiro plano (já tem garrafa, livros e caderno pintados: **não deslocar nem acrescentar** objetos no centro do tampo), estante do mural.
- CG dependente: **J5 campus** (sala de estudo muito parecida; provável, não confirmado pelo gancho).

**Café ou copa** · `bg/empresa_cafe_tarde.png` e `empresa_cafe_manha.png` · 1536x1024 (sem variante de noite; `im_poi_bg` cai para a tarde). Caminho: `interior_explorar("cafe")`, três rotas, Joice (semana 2).
- garrafa 816,512-874,616; bloco 552,592-692,664; caneta 440,608-556,636 (preservar 792,488-898,640 / 528,568-716,688 / 416,584-580,660).
- **Risco existente:** bloco e caneta ficam sobre a **face frontal** do balcão, abaixo do tampo, não sobre a superfície. Qualquer ajuste de altura do balcão desalinha de vez.
- CG dependente: **J2 café** (mesma copa, de outro ângulo; manter reconhecíveis armários, cafeteira, micro-ondas e a mesa redonda).

**Casa de Joice** · `evolucao/joice/casa_dia.png`, `casa_tarde.png`, `casa_noite.png`, `casa_chuva.png` · 1672x941. Caminho: `interior_explorar("joice_casa")` e o caderno de Joice.
- caderno 697,553-897,610 (preservar 673,529-921,634); referências de cor 923,531-962,605 (preservar 899,507-986,629); garrafa 618,505-681,619 (preservar 594,481-705,643).
- Áreas a manter: tampo da mesa de centro e a pontinha da mesa lateral.
- CG dependente: **J5 casa**.

### Salas dos favores (galeria, academia e vizinhas)

**Galeria Estação** (1536x1024, `favores/bg/`)
- Corredor `galeria_corredor_tarde.png` (e a mesa de artistas, que usa o mesmo arquivo): expositor 80,424-496,696 (preservar 56,400-520,720); placa 624,576-816,712 (preservar 600,552-840,736, chão livre); porta→balcão 872,232-992,552 (cai no arco: **preservar o arco**); porta→mesa de artistas 560,400-736,560 (banco encostado na parede).
- Balcão `galeria_balcao_tarde.png`: luminária 428,640-692,832, caixa 676,728-860,848, vaso 844,688-980,840 (preservar 404,616-1004,872; **o tampo e a borda do balcão devem continuar onde estão**: os objetos apoiam no cantinho frontal); porta→corredor 40,232-160,552 (janela da arcada); porta→bancada 872,232-992,552 (**não bate**: a porta aberta está à direita).
- Bancada `galeria_bancada.png`: porta→balcão 872,232-992,552 (**não bate**: cai no painel de ferramentas; a porta é a borda direita). Preservar o painel, a bancada e o banquinho (ver Identidade dos interiores).
- CG dependente: nenhuma evidente.

**Academia Passo Livre** (1536x1024)
- Recepção `academia_recepcao_tarde.png`: porta→estúdio 624,240-864,560 (**bate** com a porta dupla de vidro; manter a abertura e o piso à frente); banco de apoio 416,616-704,800 (preservar 392,592-728,824; **área de piso livre**, o banco é composto).
- Estúdio `academia_estudio.png`: porta→recepção 40,232-160,552 (**não bate**: cai na janela da esquerda). Preservar barras, piso e a área de movimento.
- CG dependente: nenhuma evidente.

**Outras salas de favor com zona** (mesma regra; conferidas por sobreposição)

| Sala | Fundo | Zonas nativas (preservar = ±24) |
| --- | --- | --- |
| Cine foyer | `cine_foyer_tarde.png` | envelope 248,560-440,688 (base da bilheteria); porta→sala 616,264-952,560 (**bate** com a porta dupla) |
| Cine sala / cabine | `cine_sala_escura.png`, `cine_sala_acesa.png` (a cabine reusa a escura) | porta→foyer 40,232-160,552 e porta→cabine 872,232-992,552 (**não batem**: parede e tela) |
| Ateliê do mercado | `mercado_atelie_tarde.png` | peça 668,448-820,640 (cadeira); manequim 768,400-976,720 (**piso livre**); carretel 152,440-264,528 (mesa de corte); porta→salão 872,232-992,552 (cabideiro) |
| Salão do mercado | `mercado_salao.png` | porta→ateliê 40,232-160,552 |
| Pontes entrada | `pontes_exterior.png` | porta→sala 448,424-640,560 (**bate**) |
| Pontes sala | `pontes_sala_tarde.png` (plantão) e `pontes_sala_manha.png` (janela) | tigela 484,720-636,824 (**piso livre** nas duas); porta→entrada 872,232-992,552 (**não bate**); porta→fazer 720,296-960,520 |
| Pontes fazer | `pontes_sala_fazer.png` | porta→sala 872,232-992,552 (cai na janela) |
| República, cozinha | `republica_cozinha_tarde.png` | panela 636,440-804,560 e bilhete 828,464-980,568 (tampo e pia) |
| Praça (feira) | `praca_tarde.png`, `praca_feira.png` | luminária, caixa, rádio, retrato e caderno em 1132-1500 x 528-720 (a mesa de toalha só existe em `praca_feira`) |

### Cenas de história com sprites (sem hotspot) e CG dependente

Nenhuma dessas imagens tem hotspot; o risco é de identidade visual com a CG e de colisão com sprites (`right_zoom` e `center_zoom` cobrem o terço inferior e a direita).

| Fundo | Cenas | CG que reproduz a sala |
| --- | --- | --- |
| `startup_coworking_manha/tarde/noite` | st_01, 04, 06, 09, 11, 18, intermissões startup | **U1** (escada e mesa longa) |
| `sala_reunioes_manha/tarde` | cena 3, co_02, co_05, st_05 | **U2** (mesa de vidro, tapete) |
| `escritorio_interior_manha/tarde/noite/festa` | cenas 2, 5, 7, 8, 10-12, 15, co_01, co_14, co_18 | **S1**, **S4** (festa), **C1** (manhã), **C2** (festa), **C3** (noite) |
| `quarto_manha/noite` | cenas 1, 4, 5, 9, 13, 17-19, co_03/08/12, epílogo | **T1** |
| `escritorio_medica` | cenas 6 e 21 | **S6** |

## Proteção técnica para o agente de fundos

1. **Referência e regra.** Gerar sempre a partir do PNG atual como referência explícita, com a instrução de manter câmera, perspectiva, móveis e posição de cada objeto, mudando só material, cor e detalhes. Quem gera **não mexe** nos arquivos de posição acima; se a imagem nova não encaixar, **rejeita a imagem**, não o hotspot.
2. **Mesmo tamanho nativo e mesmo nome de variante.** Rejeitar qualquer PNG com tamanho diferente do atual (1672x941 ou 1536x1024): o enquadramento e as contas acima dependem dele.
3. **Zonas.** Usar `zonas.json` (nativas, com `tela` e `preservar`) e `overlay_*.png` para localizar as áreas. Em cada zona: o tampo, a borda ou o piso de apoio continuam no mesmo ponto (tolerância sugerida ±8 px nativos na linha de apoio e ±15 px de lado) e as áreas marcadas como livres continuam livres.
4. **Verificação.** `python compara.py <sala> <original> <candidato>` imprime, por zona, a correlação de estrutura (gradiente, margem de 60 px) e grava um par lado a lado e uma mistura 50/50 de cada zona. Calibração feita **com os pares dia/noite existentes** (mesma geometria, luz diferente): zonas com textura ficam entre 0,76 e 0,93; deslocar a mesma zona 8 px dá até 0,78 e 16 px até 0,83; zonas lisas (parede do quarto) dão ruído (<0,25). Por isso o script marca "plano (use o olho)" nas lisas e "REVISAR" abaixo de 0,80. **É um filtro**, não uma prova: a mistura 50/50 é a conferência decisiva.
5. **Variantes juntas.** Manhã/tarde/noite (e chuva da casa de Joice) saem da mesma geometria; comparar cada variante com a base antes de aceitar.
6. **Depois da integração.** Rodar `interiores_exploracao`, `capturas_interiores_casa` e `favores_integracao` (capturas `favores_sala_*`, `favores_galeria_*`, `favores_quarto_*`) e olhar as capturas com os hotspots abertos; hoje nenhum teste falha se o objeto ficar no lugar errado. Sugestão: uma captura por sala com `interior_explorar` aberto, dia e noite.
7. **Se for preciso mover mesmo assim** (decisão do dono, não do gerador): editar juntos `data/interiores_exploracao.rpy:65-73`, `scripts/mechanics/interiores_integracao.rpy:2-6`, `scripts/mechanics/quarto_objetos.rpy:4-20`, `data/favores_mundo.rpy:229-245` e `:276-279`, `logic/favores_mundo.rpy:238-319`, e refazer as capturas; mexer só em um deles deixa o quarto ou a sala inconsistente consigo mesma.

## Limites

Leitura de código e das imagens: as posições vêm dos arquivos de dados e foram conferidas sobre os PNGs por sobreposição, não no motor (sem SDK). "Bate / não bate" das portas é leitura visual da arte, não regra de produto. Os sprites de personagem não têm zona própria porque seguem os `transform` genéricos. O método de comparação foi calibrado só com os pares dia/noite existentes e não substitui a conferência visual; o limiar 0,80 é uma sugestão. Não avalia o conteúdo dos manifestos nem seleciona arquivos para regerar.
