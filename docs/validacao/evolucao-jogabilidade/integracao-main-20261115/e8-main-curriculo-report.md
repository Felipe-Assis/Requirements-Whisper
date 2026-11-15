# Main integrada: currículo, portal, guia, dispositivos e aprendizagem

Validação executada em 15/11/2026 por Sol para `task_b48efa006ff8`. **O fluxo inicial funciona nas três rotas, mas esta revisão não recebe aprovação global:** há sobreposição visual, dois timeouts SDK, falhas Python e pendências reais de preservação. Nenhum código de produção, teste existente, catálogo, hash aprovado, índice ou histórico foi alterado nesta tarefa.

## Revisão realmente executada

- Branch de origem: **main**, commit exato `1ef35e044abe088e23949bdfdd8fe0ad148d3fdc` (merge do currículo/portal/dispositivos `a244687`). Não inclui a evolução posterior de Sônia.
- A branch do worker ficou em `1427fd34cd3d8936548cafe1b271c0bd62e82e86` antes de adicionar somente estas evidências; ela **não** foi usada como jogo testado. Não foi feito merge nem push.
- Snapshot completo local e destacado em `X:/dev-tmp/Requirements-Whisper/sol-e8-main-20261115a/main-python`, obtido com `git clone --shared --no-checkout`, `core.autocrlf=true` e `checkout --detach 1ef35e0`. Necessário para testes Python que verificam Git, arquivos de mídia e hashes físicos. Nenhuma rede ou worker auxiliar.
- SDK em snapshot fino `.../sdk-main`: 393 arquivos rastreados de fonte/dados copiados do checkout exato, SHA256 conjunto `e0bdfee2bb9002a55ddaeabf9f32f8cda257073408ebed3f22202f431046e078`. Asset searchpath aponta ao `main-python/game` congelado, nunca ao jogo vivo de uma branch que avançou durante o ensaio.
- SDK Ren'Py **8.5.3.26051504 / Python 3.12.7**. Descoberta Python usa Python **3.10.5** instalado no ambiente; não é apresentada como execução Python 3.12. Hash conjunto das fontes game/tools desse ensaio: `96e47257f069cfe2601f8ea1f6d08e2ea2e3ba5c9e4693d9e0df4b290d89a438`.
- Fonte SDK DejaVuSans SHA256 `3fdf69cabf06049ea70a00b5919340e2ce1e6d02b0cc3c4b44fb6801bd1e0d22`. Manifesto inclui também Bold, Twemoji e OpenDyslexic; não havia fontes personalizadas rastreadas.

`proveniencia-main.json` registra caminhos, 393 hashes físicos, fonte/fontes e savedirs; cada saída do runner registra a revisão e o comando. Conferência final: **393 fontes SDK sem alteração**, fontes Python sem alteração, status rastreado do clone Python vazio. Somente dois arquivos de instrumentação opt-in foram acrescentados ao snapshot SDK: searchpath e roteiro observador de captura, preservados como `.txt`; não são código da main nem foram integrados como testes novos.

## Isolamento e comandos

Cada suite SDK foi um processo separado e **sequencial**, com savedir próprio em X. O SDK também cria `game/saves`; esse destino secundário pertence a `sdk-main`, não ao checkout real. O clone de assets continuou sem `game/saves`. O checkout canônico não foi iniciado no SDK. Seus 116 arquivos de saves foram preservados; todos os mtimes finais são anteriores ao manifesto de início deste ensaio. A comparação registra metadados, sem copiar conteúdo de saves reais.

Comandos efetivamente usados estão integralmente em `sdk-resultados.json`, `run-sdk-sequential.py.txt` e logs. Forma equivalente:

```powershell
& 'C:/Program Files (x86)/renpy-8.5.3-sdk/lib/py3-windows-x86_64/python.exe' 'C:/Program Files (x86)/renpy-8.5.3-sdk/renpy.py' 'X:/dev-tmp/Requirements-Whisper/sol-e8-main-20261115a/sdk-main' lint --savedir 'X:/dev-tmp/Requirements-Whisper/sol-e8-main-20261115a/saves-lint'
# Depois, uma chamada por suite, na ordem da tabela:
& 'C:/Program Files (x86)/renpy-8.5.3-sdk/lib/py3-windows-x86_64/python.exe' 'C:/Program Files (x86)/renpy-8.5.3-sdk/renpy.py' 'X:/dev-tmp/Requirements-Whisper/sol-e8-main-20261115a/sdk-main' test portal_integracao --savedir 'X:/dev-tmp/Requirements-Whisper/sol-e8-main-20261115a/saves-portal_integracao' --hide-execution all --overwrite-screenshots
python 'X:/dev-tmp/Requirements-Whisper/sol-e8-main-20261115a/run-python-once.py'
# cwd: snapshot main-python; executado uma vez, sem reconciliar o produto:
python tools/check_catalog_preservation.py --repo . --report 'X:/dev-tmp/Requirements-Whisper/sol-e8-main-20261115a/catalogo-main.json'
```

O runner Python chama **uma única** descoberta `unittest discover -s tools -p test_*.py` pela API `unittest.main(..., exit=False)`. Redireciona somente TEMP/TMP/tempfile e o diretório de fixtures do catálogo para a pasta exclusiva em X; não muda asserções, insumos do produto nem resultado esperado. O `finally` restaura os helpers e verifica fontes/status/temporários. Não houve repetição global para tentar obter verde.

## Matriz SDK

Casos são aprovados / falhos; assertions é o total executado. Os milhares de casos de outras suites aparecem como `skipped` porque o filtro é por suite, não como cobertura realizada.

| Suite | Resultado | Casos PASS / FAIL | Assertions | Segundos |
|---|---|---:|---:|---:|
| lint | PASS | — | — | 9,406 |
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
| observação adicional de camadas, início real | PASS de execução | 1 / 0 | 0 | ver sdk-camadas-estaveis.txt |

Runner principal: **131 casos PASS, 2 FAIL, 513 assertions aprovadas**; inclui 4 casos e 26 assertions da instrumentação de abertura. A observação adicional apenas espera e captura, sem assertions de qualidade visual. Não se deve transformar o seu PASS de execução em aprovação do layout.

### Duas falhas de aprendizagem: diagnóstico pontual

`revisao_aprendizagem::destaque_real_no_legado_com_foco_em_outra_alternativa(maior=False/True)` para em `game/tests/revisao_aprendizagem.rpy:205`, `advance until screen "choice"`, timeout de 35 s. A pilha mostra a execução aguardando **`av_documento_tela`** em `co_02_ciclo_legado.rpy:23`, acrescentada à cena antes da questão. O fixture espera a choice sem interagir com o material modal. Não é uma falha das 196 assertions executadas; os dois casos não chegam à comparação do destaque.

Correção proposta **P1 de integração de teste**, owner Sol com contrato de documento Terra: fazer o fixture abrir/conferir/fechar o material pelo fluxo real antes de esperar a choice, em ambos os tamanhos. Não aumentar timeout nem saltar a etapa pedagógica para obter verde. Nenhum teste foi corrigido nesta tarefa. Os outros 38 casos da suite passaram, incluindo aprendizagem com/sem apoio, primeira tentativa/revisão, oficinas/Enter, preferência/guia opcional e persistência abrangidos pela suite; isso não substitui os dois casos pendentes.

## Abertura real e inspeção das capturas

A instrumentação usa **Start**, coleta notebook/celular, alcança `curriculo_inicial`, digita `Ana Beatriz de Oliveira`, escolhe Feminino e confirma; passa pela apresentação da Joice, portal, detalhe da vaga, confirmação, convite, guia e chegada. Texto maior ativado, texto instantâneo e transições desligadas durante o caso, com restauração posterior. Os labels observados e estado final estão nos três `fluxo_real_*.json`.

| Rota | Currículo / portal / convite / guia | Chegada | Labels antigos na nova partida |
|---|---|---|---|
| Saúde | PASS | 13h30 | nenhum dos dois |
| Startup | PASS | 09h00 | nenhum dos dois |
| Corporativo | PASS | 08h50 | nenhum dos dois |

O fallback foi comparado separadamente: slot **sintético criado nesta mesma revisão** no label legado, MainMenu, load, input antigo, gênero Outro e menu antigo de vagas, escolhendo Saúde. PASS. Não é save histórico de outra versão e não comprova toda migração de saves antigos; nenhum save real foi tocado.

Foram inspecionados os PNGs de currículo preenchido Saúde, currículo após espera, lista do portal Saúde, portal após espera, convite Saúde e input legado após load. Outras capturas de detalhe/convites/guia foram coletadas e preservadas como contexto, sem alegar inspeção visual individual de todas elas. PNGs originais 2880×1620; JPEGs duráveis 1280×720, qualidade 88, com hashes de ambos no manifesto.

**Finding visual P1:** o botão **“Objetos desta sala” cobre título/instrução** do currículo, portal e convite. No portal a sobreposição permanece após seis segundos no currículo mais seis segundos no portal, quando o aviso transitório já desapareceu. A causa está delimitada: `interior_exploracao_entrada` em `interiores_exploracao.rpy`, zorder 65; `interior_exploracao_overlay_visivel()` não exclui as telas `curriculo_inicial`, `portal_vagas` e `convite_resposta`, que usam zorder 60. Owner da abertura/portal Sonnet em coordenação com owner da exploração de interiores; corrigir a visibilidade compartilhada, sem ajustar coordenadas para ocultar o sintoma. Não foi editado código de outro owner.

**Finding visual P2:** notificações de coleta (`hud_avisos`, zorder 150) cobrem parte dos campos/texto durante a abertura em leitura instantânea. A captura de currículo após seis segundos ainda mostra a última notificação da fila: a espera não prova que toda a fila já acabou. O botão de objetos é persistente e tem causa separada. Owner HUD/abertura, coordenação define se as telas de tarefa suspendem avisos ou reservam área. Não descartar feedback nem inferir problema exclusivamente pela velocidade da captura.

Evidência principal: `capturas/main_real_curriculo_preenchido_saude_maior.jpg`, `capturas/main_real_portal_estavel_maior.jpg`, `capturas/main_real_convite_saude_maior.jpg`. O input legado aparece como caixa antiga apenas no ensaio de slot fallback; os três Starts seguem o currículo novo.

## Descoberta Python: FAIL real, sem ocultar catálogo

Saída completa em `python-discover.txt`: **548 testes, failures=23, errors=1, skipped=1** (76,725 s no unittest; 77,141 s no runner). As 23 entradas incluem 19 subtests de um mesmo método; não são 23 métodos independentes. Skip existente `test_manifestos_e_monitor_na_entrega_final`, condicionado a `RW_CGS_FINAL=1`.

| Grupo | Resultado e diagnóstico | Owner / prioridade proposta |
|---|---|---|
| Figurinos | 3 falhas em npc_roommate; fixture `scene()` extrai só o primeiro label de `st_03_casa_sem1`, agora despachante para sublabels. Espera `show npc_roommate retorno` num trecho que não contém o encontro. Não prova ausência de roupa no fluxo completo. | Terra + responsável pelos testes de arte, P1 teste de integração; conferir encontro real e preservar assertions de continuidade |
| Exploração de interiores | 1 erro `INVENTARIO_MOVIMENTOS` não definido ao chamar `emprestar_caneta` → `caneta_evento`. Fixture não carrega dependência nova do estado de movimentos do inventário. Suites SDK de dispositivos passaram. | Sonnet / owner do fixture de interiores, P1 teste; carregar dependências reais, sem fallback no produto |
| Localização, órfãos | 19 subtests de `test_orfaos_recuperaveis_ficam_fora_do_runtime`; IDs recuperáveis agora encontrados em fallback/cenas novamente presentes. Lista exata no JSON/log. | Coordenação/i18n com Sonnet e Terra, P1 reconciliação explícita da classificação; não apagar IDs por conveniência |
| Localização, placeholders | 1 falha `test_placeholders_narrativos_ainda_correspondem_ao_roteiro`, 32 IDs recuperados sem correspondência exigida pelo teste. | Coordenação/i18n, P1 revisão de correspondência/tradução; não regenerar cegamente nem remover histórico |
| Catálogo unitário | Não produziu falha nesta descoberta: seus contratos sintéticos não representam aceite dos assets/fontes do produto. Checker real abaixo mantém pendências. | Não confundir fixture isolado com produto aprovado |

Nenhum desses testes foi alterado ou repetido globalmente. Os hashes finais do código Python e o status rastreado do snapshot continuam sem mudanças.

## Checker real de preservação: FAIL / revisão pendente

**Exit 1, status FAIL, 546 checks, 2 errors e 31 ocorrências de revisão**, não os 30 de uma base anterior. Agrupamento: 13 `asset.drift`, 9 `source.review_drift`, 9 `manifest.reference_drift` (referências duplicadas não equivalem a nove fontes adicionais). Saída completa e diagnóstico de padrões preservados.

- `intro.inventory`: ainda exige três atribuições literais `chosen_job = "..."` dentro de `scene_1_quarto.rpy`; o fluxo integrado migrou a candidatura ao portal. Asserções de itens e salto continuam casando. Owner checker/coordenação com Sonnet: revisar o contrato de despacho efetivo sem aceitar ramo falso.
- `inventory.hover`: ainda exige sprite hover literal antigo e ação isolada; o produto usa `mochila_hover_imagem()` e lista de ações com dica + `ShowMenu`. Owner checker/coordenação com Sonnet: revisão estática específica e regressões negativas antes de atualizar esse contrato.
- Fontes `.rpy` com revisão pendente: `logic/intermissao.rpy`, **`data/items.rpy`**, `story/intermissoes/startup/mentoria.rpy`, `story/intermissoes/saude/mentoria_encontros.rpy`, `data/friends_data.rpy`, `data/mapa_cidade.rpy`. Há ainda as três fontes PNG co_supervisora (neutral/portrait/thinking) e drift de assets relacionado, discriminado no JSON.
- `items.rpy` é a ocorrência adicional de fonte em relação ao quadro anterior de 30. Não houve aceite de hash, atualização de baseline, índices gerados ou mudança de status para PASS.

Os dois erros de sentinela requerem manutenção após revisão do comportamento novo; os drifts requerem o procedimento de revisão editorial/proveniência já separado pela coordenação. São trabalhos distintos.

## Limites, pendências e limpeza

| Escopo | Estado |
|---|---|
| SDK direcionado solicitado | Executado sequencialmente; FAIL nos dois casos descritos |
| Abertura real nas três rotas e fallback sintético | PASS funcional; FAIL visual por sobreposição |
| Descoberta unittest | Uma execução; FAIL, detalhes acima |
| Checker real do produto | Executado; FAIL + revisão pendente |
| Inspeção de todos os screenshots, audição, web/mobile, campanha completa, save histórico real | Não executado; nenhum aceite inferido |
| Produção / testes existentes / catálogo / índices / main / push | Não alterados por esta tarefa |

Os runners registram `try/finally` antes dos ensaios e isolamento de saídas. Evidências pequenas necessárias foram copiadas para este diretório antes da limpeza; logs normalizados para UTF-8/LF sem whitespace final. Capturas reproduzíveis grandes, fontes congeladas e saves sintéticos pertencem exclusivamente à pasta de execução em X. Nenhum Docker foi criado/usado; nenhum worktree adicional registrado. O clone local destacado é um snapshot de teste, não uma branch de trabalho a integrar.

**Limpeza bloqueada pela política da ferramenta:** a tentativa única de `Remove-Item -LiteralPath X:\dev-tmp\Requirements-Whisper\sol-e8-main-20261115a -Recurse -Force`, com alvo absoluto conferido e `try/finally`, foi rejeitada antes da execução com `blocked by policy`. Não houve tentativa por outro mecanismo. A pasta fica preservada para ação do coordenador, **5.401.166.028 bytes**, sem processos Python/Ren'Py usando o caminho e sem reparse points na conferência anterior. O commit testado é ancestral da main atual e as evidências únicas foram preservadas; não há código novo exclusivo no snapshot. Responsável pela liberação/limpeza: coordenação, próxima revisão desta entrega. Não foram tocados resíduos anteriormente bloqueados.

Espaço antes da tentativa: C livre 75.759.337.472 bytes; X livre 330.577.637.376 bytes. Worktree e branch deste worker permanecem sob propriedade do coordenador, sem integração/remoção nesta tarefa. A entrega documenta a validação e não declara fechamento da limpeza bloqueada nem aprovação da main.

Conferência pós-tentativa em `2026-11-15T05:04:05Z`: pasta ainda presente; C livre 75.750.608.896 bytes e X livre 330.515.095.552 bytes. Registro estruturado em `limpeza.json`. Verificação das 47 evidências contra o manifesto SHA256 e igualdade da cópia compartilhada: PASS; nenhum whitespace final nos artefatos textuais. O único diff desta tarefa contém documentação e capturas pequenas neste diretório.
