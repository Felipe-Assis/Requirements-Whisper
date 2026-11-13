# QA — série da janela de Iara no varal

13/11/2026 · Ren'Py 8.5.3.26051504 · projeto canônico · janela de SDK exclusiva liberada ao integrador do varal; áudio dummy; saves e capturas em `X:/dev-tmp/requirements-whisper/varal-serie-13nov/`. Contrato em [`contrato.md`](contrato.md); hashes antes/depois em [`snapshot-varal.json`](snapshot-varal.json). Sem commit e sem HTML.

## Resultado

| Verificação | Resultado |
|---|---|
| Lint | limpo: 6.354 blocos, 384 menus, 565 imagens, 135 telas |
| `varal_serie` (nova) | **44 casos / 196 asserções**, aprovados |
| `cgs_favores_sete::varal_noite_save_load_rollback` | aprovado (7 asserções) depois de corrigir a fixture; a fixture antiga falha |
| `cgs_favores_sete::varal_retorno_exposicao` | 12 casos aprovados (dia/noite, texto normal/ampliado, 3 composições) |
| `campeonato` | 28 / 207, aprovado |
| `corpos_favores` | 62 / 308, aprovado |
| `corpos_favores_isolamento` | 11 / 36, aprovado |
| `avatares_favores` | 16 / 79, aprovado |
| `favores_historias` | 13 / 34, aprovado |
| `colega_jantar` | 12 / 70, aprovado |
| CPU: `test_varal_serie` + campeonato, favores, integração, portas, avisos, corpos, `test_audio_npc_direction` | 102 OK |

Execuções iniciais com falha, mantidas no histórico: a primeira rodada de `varal_serie` teve 6 casos reprovados porque a minha fixture avançava até o fim da cena sem responder aos menus de presente e de segunda etapa (timeout de 45 s); corrigi a ordem dos cliques na fixture, sem tocar em código de jogo, e a segunda rodada passou inteira.

## O que `varal_serie` cobre

- **Mapa** (`favor_aterro` e `copa_mesa`, dia e noite, texto normal e ampliado, 4 composições): número de fotos 3 / 1 / 0 / 0 conforme os gates; cada foto com a borda de cima 1 px da corda calculada para o contexto "mapa"; fundo certo por sala e hora (`copa_aterro_dia|noite` na Copa; `favor_aterro_abrigo_exposicao|noite` no Varal); botão "Examinar a série da janela" só quando há foto na linha; a folha abre com título curto, uma imagem por foto na linha, sem gastar minutos nem energia e sem entregar item.
- **Cena** (retorno do Varal): antes da fala "Troquei no horário combinado" a camada está vazia; depois da legenda, três fotos; save/load restaura as três e o rollback volta ao estado vazio sem perder a troca ao concluir; história mostra só a da tarde; segunda etapa pendente não mostra nenhuma e não ganha legenda.
- **Cena da Copa** com o Varal concluído: as três fotos na camada atrás do elenco, dia e noite.

## Corda e fotos no motor

Corda medida nas capturas do motor (1920×1080, no vão entre fotos): cena 387,3 (dia) e 386,7 (noite); mapa 587,3 e 585,7 (Copa seca dia/noite), 587,3 e 586,3 (Varal dia/noite). A função dá 386,6 (cena) e 586,6 (mapa). Os quatro fundos pedidos mais o fundo do Varal concluído de dia (`aterro_abrigo_exposicao`) têm a corda na mesma altura de fonte (468,5–469,2), então a mesma projeção serve a todos.

Inspeção visual: nas capturas de cena as três fotos pendem da corda real entre os painéis, com os pregadores na corda; Iara fica na frente da terceira foto (a camada está atrás do elenco, como antes). No mapa a parte de baixo das fotos fica sob o painel "Outras salas" (92 % opaco), como previsto; a corda e o topo das fotos ficam visíveis e o botão de inspeção não colide com o botão da Copa, nem com texto ampliado. Capturas selecionadas: `captura-cena-dia.jpg`, `captura-mapa-copa-noite.jpg`, `captura-inspecao-ampliada.jpg` (nesta pasta); as demais, em `X:/dev-tmp/requirements-whisper/varal-serie-13nov/capturas/motor/`.

## Fixture `varal_noite_save_load_rollback`: causa

Não era bug de jogo. O roteiro de preparar ganhou falas de Dora e Iara depois de `cg_retirar` (corpos dos sete). A fixture fazia `Rollback()` a partir da folha esperando cair dentro da CG; antes da expansão a última fala antes da folha ainda tinha a CG, agora cai na fala "Se não couber hoje…", sem CG. Rodei a fixture antiga (versão do HEAD) com o código atual: falha em `cgs_favores_sete.rpy:183` (`assert cg_ativa == "favor_varal_chuva_noite"`), como previsto. A fixture corrigida mantém a asserção de CG e a faz valer onde ela é verdadeira (rollback de dentro da CG, a partir de "Mas dá para ver o dia mudando.") e acrescenta a asserção do estado real fora da CG (`cg_ativa is None`, fala de Iara). Nenhuma asserção foi relaxada. O arquivo foi restaurado depois da rodada com a versão antiga e o hash conferido.

## Arte

As três fotos entregues (cortina, sombra, noite; vidro fechado, mesma fachada) passam em `medir_corda.py --fotos` (1536×1024, sem transparência, sem margem clara). A leitura do reflexo **não é inequívoca**: o reflexo de Iara com o telefone é pequeno, está num painel e, na folha ampliada (cada foto com até 280 px), parece uma pessoa atrás do vidro. As legendas dizem "reflexo" porque o roteiro diz; o que a arte comunica sem texto são a cortina e a sombra. Se o coordenador quiser que o reflexo seja inequívoco, é decisão de arte: a folha existente não ampliaria mais que isso sem mudar `favor_folha`.

## Falhas fora deste escopo (CPU)

A bateria completa de `tools/` (421 testes) tem 48 falhas e 24 erros que não passam por estes arquivos: cues de áudio (`audio_sfx_cues.json`, `audio_voice_cues.json`; a frente de áudio já reancorou), preservação de catálogo (`source.review_drift`), `test_cgs` (janelas de `story/joice.rpy` e contagem de CGs com as duas CGs da Copa), `test_interiores_integracao` (hash do quarto), `test_agenda_semanal`, `test_world_routine` e `test_audio_transition_runtime`. Não alterei fixtures nem texto para contorná-los. As duas âncoras de áudio que apontam para `07_varal.rpy` (linhas 13 e 30) ficam antes das minhas inserções e não se deslocaram; `test_audio_npc_direction` passa.

## Limites

Sem áudio, Web, campanha completa nem HTML. O estado de entrada é controlado (como nas outras suítes de favores). O botão de inspeção só existe no mapa; na cena as fotos estão visíveis e a folha "O que cabe no abrigo" do preparar já mostra a série. Não toquei em `data/` e `logic/favores_mundo`, áudio, fundos nem nas 20 artes da Copa. Os saves retidos de outras frentes não foram tocados; apaguei os meus. Permanecem 129 MB de capturas e logs em `X:/dev-tmp/requirements-whisper/varal-serie-13nov/`. SDK devolvido: nenhum processo meu ativo.
