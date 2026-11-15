# Main integrada: curr?culo, portal, guia, dispositivos e aprendizagem

Valida??o executada em 15/11/2026 por Sol para `task_b48efa006ff8`. **O fluxo inicial funciona nas tr?s rotas, mas esta revis?o n?o recebe aprova??o global:** h? sobreposi??o visual, dois timeouts SDK, falhas Python e pend?ncias reais de preserva??o. Nenhum c?digo de produ??o, teste existente, cat?logo, hash aprovado, ?ndice ou hist?rico foi alterado nesta tarefa.

## Revis?o realmente executada

- Branch de origem: **main**, commit exato `1ef35e044abe088e23949bdfdd8fe0ad148d3fdc` (merge do curr?culo/portal/dispositivos `a244687`). N?o inclui a evolu??o posterior de S?nia.
- A branch do worker ficou em `1427fd34cd3d8936548cafe1b271c0bd62e82e86` antes de adicionar somente estas evid?ncias; ela **n?o** foi usada como jogo testado. N?o foi feito merge nem push.
- Snapshot completo local e destacado em `X:/dev-tmp/Requirements-Whisper/sol-e8-main-20261115a/main-python`, obtido com `git clone --shared --no-checkout`, `core.autocrlf=true` e `checkout --detach 1ef35e0`. Necess?rio para testes Python que verificam Git, arquivos de m?dia e hashes f?sicos. Nenhuma rede ou worker auxiliar.
- SDK em snapshot fino `.../sdk-main`: 393 arquivos rastreados de fonte/dados copiados do checkout exato, SHA256 conjunto `e0bdfee2bb9002a55ddaeabf9f32f8cda257073408ebed3f22202f431046e078`. Asset searchpath aponta ao `main-python/game` congelado, nunca ao jogo vivo de uma branch que avan?ou durante o ensaio.
- SDK Ren'Py **8.5.3.26051504 / Python 3.12.7**. Descoberta Python usa Python **3.10.5** instalado no ambiente; n?o ? apresentada como execu??o Python 3.12. Hash conjunto das fontes game/tools desse ensaio: `96e47257f069cfe2601f8ea1f6d08e2ea2e3ba5c9e4693d9e0df4b290d89a438`.
- Fonte SDK DejaVuSans SHA256 `3fdf69cabf06049ea70a00b5919340e2ce1e6d02b0cc3c4b44fb6801bd1e0d22`. Manifesto inclui tamb?m Bold, Twemoji e OpenDyslexic; n?o havia fontes personalizadas rastreadas.

`proveniencia-main.json` registra caminhos, 393 hashes f?sicos, fonte/fontes e savedirs; cada sa?da do runner registra a revis?o e o comando. Confer?ncia final: **393 fontes SDK sem altera??o**, fontes Python sem altera??o, status rastreado do clone Python vazio. Somente dois arquivos de instrumenta??o opt-in foram acrescentados ao snapshot SDK: searchpath e roteiro observador de captura, preservados como `.txt`; n?o s?o c?digo da main nem foram integrados como testes novos.

## Isolamento e comandos

Cada suite SDK foi um processo separado e **sequencial**, com savedir pr?prio em X. O SDK tamb?m cria `game/saves`; esse destino secund?rio pertence a `sdk-main`, n?o ao checkout real. O clone de assets continuou sem `game/saves`. O checkout can?nico n?o foi iniciado no SDK. Seus 116 arquivos de saves foram preservados; todos os mtimes finais s?o anteriores ao manifesto de in?cio deste ensaio. A compara??o registra metadados, sem copiar conte?do de saves reais.

Comandos efetivamente usados est?o integralmente em `sdk-resultados.json`, `run-sdk-sequential.py.txt` e logs. Forma equivalente:

```powershell
& 'C:/Program Files (x86)/renpy-8.5.3-sdk/lib/py3-windows-x86_64/python.exe' 'C:/Program Files (x86)/renpy-8.5.3-sdk/renpy.py' 'X:/dev-tmp/Requirements-Whisper/sol-e8-main-20261115a/sdk-main' lint --savedir 'X:/dev-tmp/Requirements-Whisper/sol-e8-main-20261115a/saves-lint'
# Depois, uma chamada por suite, na ordem da tabela:
& 'C:/Program Files (x86)/renpy-8.5.3-sdk/lib/py3-windows-x86_64/python.exe' 'C:/Program Files (x86)/renpy-8.5.3-sdk/renpy.py' 'X:/dev-tmp/Requirements-Whisper/sol-e8-main-20261115a/sdk-main' test portal_integracao --savedir 'X:/dev-tmp/Requirements-Whisper/sol-e8-main-20261115a/saves-portal_integracao' --hide-execution all --overwrite-screenshots
python 'X:/dev-tmp/Requirements-Whisper/sol-e8-main-20261115a/run-python-once.py'
# cwd: snapshot main-python; executado uma vez, sem reconciliar o produto:
python tools/check_catalog_preservation.py --repo . --report 'X:/dev-tmp/Requirements-Whisper/sol-e8-main-20261115a/catalogo-main.json'
```

O runner Python chama **uma ?nica** descoberta `unittest discover -s tools -p test_*.py` pela API `unittest.main(..., exit=False)`. Redireciona somente TEMP/TMP/tempfile e o diret?rio de fixtures do cat?logo para a pasta exclusiva em X; n?o muda asser??es, insumos do produto nem resultado esperado. O `finally` restaura os helpers e verifica fontes/status/tempor?rios. N?o houve repeti??o global para tentar obter verde.

## Matriz SDK

Casos s?o aprovados / falhos; assertions ? o total executado. Os milhares de casos de outras suites aparecem como `skipped` porque o filtro ? por suite, n?o como cobertura realizada.

| Suite | Resultado | Casos PASS / FAIL | Assertions | Segundos |
|---|---|---:|---:|---:|
| lint | PASS | ? | ? | 9,406 |
| portal_integracao | PASS | 3 / 0 | 6 | 16.078 |
| portal_vagas | PASS | 16 / 0 | 78 | 34.641 |
| tutorial_preferencias | PASS | 2 / 0 | 6 | 6.453 |
| tutorial_guiado | PASS | 9 / 0 | 35 | 20.375 |
| dispositivos | PASS | 10 / 0 | 32 | 20.157 |
| dispositivos_feedback | PASS | 5 / 0 | 10 | 12.0 |
| dispositivos_emote | PASS | 3 / 0 | 7 | 9.469 |
| dispositivos_sem_duplicacao | PASS | 2 / 0 | 4 | 7.25 |
| dispositivos_mute_emotes | PASS | 2 / 0 | 5 | 7.672 |
| revisao_aprendizagem | FAIL | 38 / 2 | 196 | 120.125 |
| documentos_estudos | PASS | 17 / 0 | 49 | 42.969 |
| audio_local | PASS | 10 / 0 | 25 | 23.093 |
| audio_reacoes | PASS | 10 / 0 | 34 | 21.985 |
| e8_main_abertura_real | PASS | 4 / 0 | 26 | 21.297 |
| observa??o adicional de camadas, in?cio real | PASS de execu??o | 1 / 0 | 0 | ver sdk-camadas-estaveis.txt |

Runner principal: **131 casos PASS, 2 FAIL, 513 assertions aprovadas**; inclui 4 casos e 26 assertions da instrumenta??o de abertura. A observa??o adicional apenas espera e captura, sem assertions de qualidade visual. N?o se deve transformar o seu PASS de execu??o em aprova??o do layout.

### Duas falhas de aprendizagem: diagn?stico pontual

`revisao_aprendizagem::destaque_real_no_legado_com_foco_em_outra_alternativa(maior=False/True)` para em `game/tests/revisao_aprendizagem.rpy:205`, `advance until screen "choice"`, timeout de 35 s. A pilha mostra a execu??o aguardando **`av_documento_tela`** em `co_02_ciclo_legado.rpy:23`, acrescentada ? cena antes da quest?o. O fixture espera a choice sem interagir com o material modal. N?o ? uma falha das 196 assertions executadas; os dois casos n?o chegam ? compara??o do destaque.

Corre??o proposta **P1 de integra??o de teste**, owner Sol com contrato de documento Terra: fazer o fixture abrir/conferir/fechar o material pelo fluxo real antes de esperar a choice, em ambos os tamanhos. N?o aumentar timeout nem saltar a etapa pedag?gica para obter verde. Nenhum teste foi corrigido nesta tarefa. Os outros 38 casos da suite passaram, incluindo aprendizagem com/sem apoio, primeira tentativa/revis?o, oficinas/Enter, prefer?ncia/guia opcional e persist?ncia abrangidos pela suite; isso n?o substitui os dois casos pendentes.

## Abertura real e inspe??o das capturas

A instrumenta??o usa **Start**, coleta notebook/celular, alcan?a `curriculo_inicial`, digita `Ana Beatriz de Oliveira`, escolhe Feminino e confirma; passa pela apresenta??o da Joice, portal, detalhe da vaga, confirma??o, convite, guia e chegada. Texto maior ativado, texto instant?neo e transi??es desligadas durante o caso, com restaura??o posterior. Os labels observados e estado final est?o nos tr?s `fluxo_real_*.json`.

| Rota | Curr?culo / portal / convite / guia | Chegada | Labels antigos na nova partida |
|---|---|---|---|
| Sa?de | PASS | 13h30 | nenhum dos dois |
| Startup | PASS | 09h00 | nenhum dos dois |
| Corporativo | PASS | 08h50 | nenhum dos dois |

O fallback foi comparado separadamente: slot **sint?tico criado nesta mesma revis?o** no label legado, MainMenu, load, input antigo, g?nero Outro e menu antigo de vagas, escolhendo Sa?de. PASS. N?o ? save hist?rico de outra vers?o e n?o comprova toda migra??o de saves antigos; nenhum save real foi tocado.

Foram inspecionados os PNGs de curr?culo preenchido Sa?de, curr?culo ap?s espera, lista do portal Sa?de, portal ap?s espera, convite Sa?de e input legado ap?s load. Outras capturas de detalhe/convites/guia foram coletadas e preservadas como contexto, sem alegar inspe??o visual individual de todas elas. PNGs originais 2880?1620; JPEGs dur?veis 1280?720, qualidade 88, com hashes de ambos no manifesto.

**Finding visual P1:** o bot?o **?Objetos desta sala? cobre t?tulo/instru??o** do curr?culo, portal e convite. No portal a sobreposi??o permanece ap?s seis segundos no curr?culo mais seis segundos no portal, quando o aviso transit?rio j? desapareceu. A causa est? delimitada: `interior_exploracao_entrada` em `interiores_exploracao.rpy`, zorder 65; `interior_exploracao_overlay_visivel()` n?o exclui as telas `curriculo_inicial`, `portal_vagas` e `convite_resposta`, que usam zorder 60. Owner da abertura/portal Sonnet em coordena??o com owner da explora??o de interiores; corrigir a visibilidade compartilhada, sem ajustar coordenadas para ocultar o sintoma. N?o foi editado c?digo de outro owner.

**Finding visual P2:** notifica??es de coleta (`hud_avisos`, zorder 150) cobrem parte dos campos/texto durante a abertura em leitura instant?nea. A captura de curr?culo ap?s seis segundos ainda mostra a ?ltima notifica??o da fila: a espera n?o prova que toda a fila j? acabou. O bot?o de objetos ? persistente e tem causa separada. Owner HUD/abertura, coordena??o define se as telas de tarefa suspendem avisos ou reservam ?rea. N?o descartar feedback nem inferir problema exclusivamente pela velocidade da captura.

Evid?ncia principal: `capturas/main_real_curriculo_preenchido_saude_maior.jpg`, `capturas/main_real_portal_estavel_maior.jpg`, `capturas/main_real_convite_saude_maior.jpg`. O input legado aparece como caixa antiga apenas no ensaio de slot fallback; os tr?s Starts seguem o curr?culo novo.

## Descoberta Python: FAIL real, sem ocultar cat?logo

Sa?da completa em `python-discover.txt`: **548 testes, failures=23, errors=1, skipped=1** (76,725 s no unittest; 77,141 s no runner). As 23 entradas incluem 19 subtests de um mesmo m?todo; n?o s?o 23 m?todos independentes. Skip existente `test_manifestos_e_monitor_na_entrega_final`, condicionado a `RW_CGS_FINAL=1`.

| Grupo | Resultado e diagn?stico | Owner / prioridade proposta |
|---|---|---|
| Figurinos | 3 falhas em npc_roommate; fixture `scene()` extrai s? o primeiro label de `st_03_casa_sem1`, agora despachante para sublabels. Espera `show npc_roommate retorno` num trecho que n?o cont?m o encontro. N?o prova aus?ncia de roupa no fluxo completo. | Terra + respons?vel pelos testes de arte, P1 teste de integra??o; conferir encontro real e preservar assertions de continuidade |
| Explora??o de interiores | 1 erro `INVENTARIO_MOVIMENTOS` n?o definido ao chamar `emprestar_caneta` ? `caneta_evento`. Fixture n?o carrega depend?ncia nova do estado de movimentos do invent?rio. Suites SDK de dispositivos passaram. | Sonnet / owner do fixture de interiores, P1 teste; carregar depend?ncias reais, sem fallback no produto |
| Localiza??o, ?rf?os | 19 subtests de `test_orfaos_recuperaveis_ficam_fora_do_runtime`; IDs recuper?veis agora encontrados em fallback/cenas novamente presentes. Lista exata no JSON/log. | Coordena??o/i18n com Sonnet e Terra, P1 reconcilia??o expl?cita da classifica??o; n?o apagar IDs por conveni?ncia |
| Localiza??o, placeholders | 1 falha `test_placeholders_narrativos_ainda_correspondem_ao_roteiro`, 32 IDs recuperados sem correspond?ncia exigida pelo teste. | Coordena??o/i18n, P1 revis?o de correspond?ncia/tradu??o; n?o regenerar cegamente nem remover hist?rico |
| Cat?logo unit?rio | N?o produziu falha nesta descoberta: seus contratos sint?ticos n?o representam aceite dos assets/fontes do produto. Checker real abaixo mant?m pend?ncias. | N?o confundir fixture isolado com produto aprovado |

Nenhum desses testes foi alterado ou repetido globalmente. Os hashes finais do c?digo Python e o status rastreado do snapshot continuam sem mudan?as.

## Checker real de preserva??o: FAIL / revis?o pendente

**Exit 1, status FAIL, 546 checks, 2 errors e 31 ocorr?ncias de revis?o**, n?o os 30 de uma base anterior. Agrupamento: 13 `asset.drift`, 9 `source.review_drift`, 9 `manifest.reference_drift` (refer?ncias duplicadas n?o equivalem a nove fontes adicionais). Sa?da completa e diagn?stico de padr?es preservados.

- `intro.inventory`: ainda exige tr?s atribui??es literais `chosen_job = "..."` dentro de `scene_1_quarto.rpy`; o fluxo integrado migrou a candidatura ao portal. Asser??es de itens e salto continuam casando. Owner checker/coordena??o com Sonnet: revisar o contrato de despacho efetivo sem aceitar ramo falso.
- `inventory.hover`: ainda exige sprite hover literal antigo e a??o isolada; o produto usa `mochila_hover_imagem()` e lista de a??es com dica + `ShowMenu`. Owner checker/coordena??o com Sonnet: revis?o est?tica espec?fica e regress?es negativas antes de atualizar esse contrato.
- Fontes `.rpy` com revis?o pendente: `logic/intermissao.rpy`, **`data/items.rpy`**, `story/intermissoes/startup/mentoria.rpy`, `story/intermissoes/saude/mentoria_encontros.rpy`, `data/friends_data.rpy`, `data/mapa_cidade.rpy`. H? ainda as tr?s fontes PNG co_supervisora (neutral/portrait/thinking) e drift de assets relacionado, discriminado no JSON.
- `items.rpy` ? a ocorr?ncia adicional de fonte em rela??o ao quadro anterior de 30. N?o houve aceite de hash, atualiza??o de baseline, ?ndices gerados ou mudan?a de status para PASS.

Os dois erros de sentinela requerem manuten??o ap?s revis?o do comportamento novo; os drifts requerem o procedimento de revis?o editorial/proveni?ncia j? separado pela coordena??o. S?o trabalhos distintos.

## Limites, pend?ncias e limpeza

| Escopo | Estado |
|---|---|
| SDK direcionado solicitado | Executado sequencialmente; FAIL nos dois casos descritos |
| Abertura real nas tr?s rotas e fallback sint?tico | PASS funcional; FAIL visual por sobreposi??o |
| Descoberta unittest | Uma execu??o; FAIL, detalhes acima |
| Checker real do produto | Executado; FAIL + revis?o pendente |
| Inspe??o de todos os screenshots, audi??o, web/mobile, campanha completa, save hist?rico real | N?o executado; nenhum aceite inferido |
| Produ??o / testes existentes / cat?logo / ?ndices / main / push | N?o alterados por esta tarefa |

Os runners registram `try/finally` antes dos ensaios e isolamento de sa?das. Evid?ncias pequenas necess?rias foram copiadas para este diret?rio antes da limpeza; logs normalizados para UTF-8/LF sem whitespace final. Capturas reproduz?veis grandes, fontes congeladas e saves sint?ticos pertencem exclusivamente ? pasta de execu??o em X. Nenhum Docker foi criado/usado; nenhum worktree adicional registrado. O clone local destacado ? um snapshot de teste, n?o uma branch de trabalho a integrar.

**Limpeza bloqueada pela pol?tica da ferramenta:** a tentativa ?nica de `Remove-Item -LiteralPath X:\dev-tmp\Requirements-Whisper\sol-e8-main-20261115a -Recurse -Force`, com alvo absoluto conferido e `try/finally`, foi rejeitada antes da execu??o com `blocked by policy`. N?o houve tentativa por outro mecanismo. A pasta fica preservada para a??o do coordenador, **5.401.166.028 bytes**, sem processos Python/Ren'Py usando o caminho e sem reparse points na confer?ncia anterior. O commit testado ? ancestral da main atual e as evid?ncias ?nicas foram preservadas; n?o h? c?digo novo exclusivo no snapshot. Respons?vel pela libera??o/limpeza: coordena??o, pr?xima revis?o desta entrega. N?o foram tocados res?duos anteriormente bloqueados.

Espa?o antes da tentativa: C livre 75.759.337.472 bytes; X livre 330.577.637.376 bytes. Worktree e branch deste worker permanecem sob propriedade do coordenador, sem integra??o/remo??o nesta tarefa. A entrega documenta a valida??o e n?o declara fechamento da limpeza bloqueada nem aprova??o da main.

Confer?ncia p?s-tentativa em `2026-11-15T05:04:05Z`: pasta ainda presente; C livre 75.750.608.896 bytes e X livre 330.515.095.552 bytes. Registro estruturado em `limpeza.json`. Verifica??o das 47 evid?ncias contra o manifesto SHA256 e igualdade da c?pia compartilhada: PASS; nenhum whitespace final nos artefatos textuais. O ?nico diff desta tarefa cont?m documenta??o e capturas pequenas neste diret?rio.
