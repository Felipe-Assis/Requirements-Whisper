# Revisão final de áudio dos cenários — 12/11/2026

## Resultado vigente — revisão das correções de contexto

**Os P1 técnicos abaixo foram corrigidos no escopo examinado. Nenhum bug concreto novo foi confirmado.** Este resultado supersede as afirmações históricas de bindings ausentes, identidade dinâmica não resolvida, predicados Compasso antigos e ausência de escopo no cinema. A auditoria anterior permanece abaixo para rastreabilidade; sua lista de ausências não representa o estado atual. Aceite artístico por audição continua separado e não foi realizado.

Conferidos [integração de contextos](integracao-audio-contextos.md), [manifesto](manifesto-audio-contextos.json), código, testes e logs de `evidencias-audio-contextos/`. Os oito hashes de código/metadados/testes e todos os hashes de evidências coincidem com o manifesto, sem divergência. Esta revisão não executou SDK ou reprodução; fez leitura e comparação independente de arquivos/dados. Somente este relatório foi alterado.

| Critério anterior | Resultado vigente | Evidência e limite |
|---|---|---|
| Novos aliases sem binding | **Fechado no recorte.** 87 → 150 bindings; nova busca das declarações `image bg` em `cenarios_novos.rpy`, `favores_mundo.rpy` e `cinema_projecao.rpy` encontrou zero ausências. | `audio_local.json`, caso CPU `test_novos_locais_resolvem` e testes de contexto. Não equivale a percorrer toda combinação da campanha. |
| Direção Compasso antiga | **Fechado.** Escritórios/festa novos participam de foco, silêncio, celebração, tensão e recuperação. | `audio_local.rpy:189`–`:226`; `test_compasso_silencio_tensao_recuperacao` e teste SDK `homenagem_e_recuperacao`: ganho zero/sem música e ambiente noturno no silêncio, depois arquivos corretos de celebração/tensão/foco. |
| Identidade dinâmica | **Fechado para o contrato.** `rw_audio_background` prioriza atributos nomeados; usa `cenario_local_ativo` somente se `bg` realmente estiver presente sem atributos. | `audio_local.rpy:273`; SDK `identidade_dinamica`, cinco locais × 10h/21h e retorno a fundo nomeado. Fixture noturna verifica resolução, não concede acesso narrativo. |
| Projeção dependente da etapa de favor | **Fechado em código; execução amostral comprovada.** Estado `rw_audio_projection` entra na chave de contexto e no resolvedor; três labels usam `renpy.dynamic` e desativam projeção nas saídas. | `cinema_sessao`, `cinema_abertura`, `cinema_curta`; `audio_local.rpy:265`/`:311`. SDK percorreu Maré em cancelar/encerrar/fim, save/load e rollback; projetor ativo durante e ausente após saída. |
| Evidência técnica atual ausente | **Fechado para a correção.** Logs: contextos 19 casos/55 asserções; direção 10/26; geral 10/25; CPU 55 testes, todos aprovados. | `contextos-verificado.txt`, `direction.txt`, `local.txt`, `cpu.txt`; lint final sem erros, 6.115 blocos/366 menus/493 imagens/129 screens. São resultados do executor, não reexecução pelo revisor. |
| Preservação do acervo | **Fechado por comparação independente.** 1.028 arquivos antes/agora: zero mudanças, adições ou remoções. Os 1.001 arquivos do catálogo também conferem. | Baseline `X:/dev-tmp/requirements-whisper/audio-contextos/assets-before.json`, SHA-256 `9811d971a0ba0acb83b810d77cee6bde25d19d8226582482881b4e153dd09892`. 1.028 é universo físico; 1.001 é catálogo, não 27 novas produções. |

Os três mapas de cues foram comparados com a baseline ignorando apenas o número da linha em `source`: conteúdo semântico idêntico. Não foram trocados textos, responsáveis ou sons.

### Reutilização atual por área e atividade

- Compasso, Saúde e coworking: motivos existentes e variantes de foco/tensão/celebração cobrem a direção funcional; preservar ar-condicionado sem música na homenagem e recuperação sem fanfarra automática.
- Casarão reunião, Torre equipe e CAB: manter famílias Startup/Corporativo e ambiente próprio de CAB somente onde corresponde. Novas salas não exigem novos temas.
- Cafés, copas e refeitórios: bindings agora explícitos reutilizam café/refeitório e ambientes internos menos povoados para copas/vazios. Chuva usa detalhe de janela. Adequação percebida da ocupação deve ser ouvida antes de pedir novo murmúrio.
- Biblioteca, laboratório, clínica, recepção e praia: identidade dinâmica agora seleciona os contextos existentes por local/período. Máquina, teclado ou procedimento só devem soar quando a ação ocorre, não porque aparecem no PNG.
- Pontes/ateliê e feira: reutilizar motivos do lugar, estados janela/plantão e ambiente feira/noite; acervo exposto não representa oficina em execução. As ocupadas da feira já têm binding; não duplicar voz inteligível de Nair na ambiência.
- Mostra/demo day, CGs e deslocamentos: reutilizar contexto de exposição/apresentação/resultado e canal de transporte existente. CG na camada própria preserva fundo master; não requer trilha própria por imagem. As correções não pedem novos efeitos por decoração.

### Quatro programas: entrada, saída e restauração

`cinema_sessao(filme)` cobre **Maré de Estrelas, A Ponte das Nuvens e Cidade Orbital** com o mesmo laço e contrato sonoro: recusa inicial não ativa projeção; aceite ativa o estado; cancelamento e fim o desativam, mostram sala acesa e chamam `rw_audio_tick`; retorno restaura o valor anterior do escopo. Maré por `cinema_abertura` também desativa e atualiza o áudio em suas duas saídas intermediárias e na última tela. **Quando a rua acorda**, cujo primeiro quadro é o portão, usa `cinema_curta`: encerra projeção antes da narração da tela escura e retorna à sala acesa. Não foi encontrado caminho concreto de saída sem limpeza nos labels revisados.

O resolvedor admite projeção explícita independente do favor e retira música durante ela. O estado falso prevalece sobre o momento narrativo antigo, impedindo que o projetor permaneça ativo por causa de `projecao` no chamador. Fora da exibição, a regra de silêncio do evento do cineclube pode legitimamente continuar; restauração correta não significa música obrigatória em toda conversa. Não há trilha épica/espacial certificada por esta revisão: ausência de tema exclusivo não é P1 funcional. Se a sessão de áudio julgar a apresentação silenciosa insuficiente após escuta, selecionar primeiro uma faixa instrumental existente; só então propor uma variante temática específica, não uma faixa por quadro.

O SDK documentado percorreu Maré pela entrada genérica; não percorreu cada quadro de Ponte/Cidade nem todas as entradas de Maré/curta nesta rodada. Código compartilhado e limpeza foram revisados, sem defeito concreto confirmado. Esse limite de amostragem não deve ser rotulado como bug nem exigir repetir toda a campanha sem nova mudança ou risco.

### Mixer e aceite artístico

`mixer.json` registra PCM inicializado, posição de 0,128 para 0,512 segundos, `SDL_AUDIODRIVER=null` e `RENPY_SOUND=null`. É evidência de execução/avanço, sem driver dummy explicitamente forçado nessas variáveis; **não identifica dispositivo físico, não prova som ouvido por uma pessoa e não aprova mix, loops, vozes ou transições artisticamente**. O registro mantém `subjective_listening=false`.

A pendência real restante é apreciação contextual pela sessão responsável, ainda sem resposta confirmada nesta revisão. Não é bug técnico residual nem autorização de geração paralela. As lacunas espaciais de copa/props citadas pelo integrador pertencem à frente visual e não invalidam o fechamento técnico sonoro. Resultado vigente: **integração técnica aceita no escopo evidenciado; audição artística não realizada/não certificada**.

---

## Auditoria anterior — histórico supersedido nos pontos técnicos acima

**Diagnóstico histórico:** o acervo permitia reutilização ampla, mas os novos contextos ainda não estavam integrados. Os bloqueadores listados abaixo motivaram as correções agora verificadas; não são a lista vigente de pendências.

Esta revisão somente leu arquivos e conferiu existência/hashes. Não gerou áudio, não alterou runtime/assets, não executou SDK e não ouviu as faixas. A sessão externa `db38d49b-70e3-46c8-9412-cdf2bc2dba63` permanece separada: conforme coordenação, foi contatada duas vezes sem resposta até esta tarefa. A conclusão deste documento não significa recebimento da tarefa nem aprovação pela sessão externa.

## O que já existe e pode ser reutilizado

`game/data/audio_local.json` contém 87 bindings, 44 músicas, 60 ambientes, 73 efeitos, 57 avisos e 767 vozes. Os **1.001 caminhos do manifesto existem e os 1.001 SHA-256 conferem** neste snapshot. Não foi feita nova análise de espectro, clipping, duração ou emenda: esses dados pertencem às evidências anteriores.

`docs/design/audio-trilhas-entrega.md` descreve motivos por lugar e variantes de foco/tensão/celebração por atividade, canais separados e ducking. `audio-paisagem-sonora.md` exige primeiro acertar contexto, arranjo e ambiente; geração adicional depende de lacuna percebida em situação. Isso atende à política de reutilização solicitada. Não certifica que os novos nomes de fundo herdam os motivos automaticamente.

Os manifestos de cenários, `cgs-escritorios.md`, `cgs-cafe-entrevista.md`, `cinema-abertura.md`, `filmes-alternativos.md`, `correcao-publico-festa-cinema.md`, `vida-pontes-feira.md` e o plano da rodada descrevem alterações visuais e consumidores; não são manifestos de entrega de trilhas novas. “Portão” é o primeiro quadro de **Quando a rua acorda**, não um quinto filme. Maré de Estrelas é sessão alternativa/revisita, não abertura obrigatória da missão.

## Bloqueadores concretos

1. **P1 — nomes novos sem binding.** `game/logic/audio_local.rpy:228`–`:231` consulta `RW_AUDIO["bindings"].get(bg)` e retorna `None` quando não encontra. `rw_audio_tick`, a partir de `:273`, aplica música/ambiente somente dentro de `if resolved`. Não existe normalização geral por família nem atualização adicional do mapa encontrada nos `.rpy`. Em fundo não mapeado, o código não estabelece a paisagem correta e pode conservar áudio anterior; não significa necessariamente silêncio. A lista exata de ausências do recorte está ao final.
2. **P1 — direção corporativa ainda usa identidades antigas.** `audio_local.rpy:190` define `office` sem prefixo `compasso_escritorio`; `:191` exige `escritorio_interior_festa` para o silêncio da homenagem. `game/story/rota_corporativo/co_14_comemoracao.rpy:51` agora mostra `compasso_escritorio_festa`, e `:67`/`:107` ainda emitem silêncio/celebração. `co_18_implantacao_avaliacao.rpy:14`/`:46` usa Compasso noite ocupado e `:57`/`:120` emite problema/recuperação. Adicionar só bindings não basta: as condições de direção precisam reconhecer esses locais. Priorizar preservação do silêncio, foco, tensão e recuperação já aprovados.
3. **P1 — filmes/projeção novos sem contrato de áudio completo.** Os cinco aliases de `cinema_projecao.rpy:3`–`:7` não têm binding, incluindo salas com público e projeção. `cinema_sessao` e `cinema_abertura` não emitem `rw_audio_direct("projecao")` nem delimitam/restauram contexto sonoro. `rw_audio_label:163` não trata prefixo `cinema_`; a condição de projetor em `rw_audio_resolve:264` exige dono `favor_historia_cineclube`, etapa `evento` e momento `projecao`. A continuidade e as sessões opcionais não satisfazem automaticamente esse contrato. O comentário em `cinema_sessao` sobre distinguir por `filme` é um ponto de integração, não implementação.
4. **P1 — fundos dinâmicos sem identidade para o resolvedor.** `game/logic/cenarios_novos.rpy`, função `cenario_exibir`, faz `renpy.show("bg", what=...)` e registra `cenario_local_ativo`. O áudio lê atributos do tag `bg` na camada master, não `cenario_local_ativo`. Sem atributos, produz `bg=None`, que também não resolve. Biblioteca, laboratório e interiores exibidos por esse caminho precisam de identidade sonora explícita, sem inferir o local apenas do PNG.
5. **P1 — fechamento artístico e runtime ainda ausentes para este conjunto.** As evidências anteriores não incluem estes aliases, filmes e hashes finais. Corrigir contratos e depois validar ida/volta, encerramento antecipado, save/load, rollback, skip, mute, duck e contexto restaurado. Audição em contexto pela sessão responsável continua necessária; teste dummy ou de fila não substitui isso.

## Matriz de cobertura e recomendação

| Escopo / hook atual | Reutilizar existente | Lacuna real / recomendação |
|---|---|---|
| Saúde ocupado, `cenarios_novos.rpy` | `saude_escritorio`, `saude_foco`, ambientes de escritório/noite | Três aliases `_ocupado` sem binding. Prefixo de direção Saúde já reconhece escritório; mapear mantendo vazio/ocupado e ouvir se ambiente coletivo condiz com poucas pessoas noturnas. |
| Compasso dia/noite/festa | `corporativo`, foco, tensão, plantão, celebração; `office_gathering` e ar-condicionado noturno | Bindings e predicados de direção ausentes para novo prefixo. Silêncio da homenagem é obrigatório; figurantes pintados não autorizam conversa coletiva nesse instante. |
| Casarão reunião / Torre equipe / CAB | Motivo Startup ou Corporativo e ambiente de reunião; `cab` somente no CAB | Quatro aliases novos sem binding. Não fazer toda reunião corporativa soar como CAB; distinguir local da atividade. Não gerar quatro músicas. |
| Cafés esquina/Casarão/Torre, copas internas | Música/ambiente `cafe`, efeitos `cup_place`, `coffee_pour` por ação | Novos aliases e chuva noturna sem vínculo. Café comercial pode ter murmúrio discreto; copa não pede atendimento comercial. Chuva só quando roteiro/estado a estabelece. |
| Refeitórios Polo/Torre/bandejão, ocupado/noite | `refeitorio`, `cutlery`, `plate_place` | Apenas antigo `refeitorio_tarde` está mapeado no recorte. Variantes novas precisam vínculo; vazio/fechado não deve soar como fila de almoço. Audicionar ambiente existente antes de pedir versão adicional. |
| Coworking e CGs U1/U2/U3 | Startup, foco/tensão, ambiente diurno/noturno | Família original mantém aliases; telas ligadas não precisam efeito contínuo de digitação. Reunião Casarão nova exige binding próprio; CG não corrige isso. |
| Clínica, recepção, validação, sala vidro, biblioteca/laboratório | `ambulatorio`, `saude_escuta`, `startup_vidro`, `estudo`, `campus_noite` | Caminho dinâmico `cenario_exibir` precisa identidade. Não tocar procedimento clínico não narrado; teclado/máquina só quando ação existe. |
| Mostra / demo day | `galeria`, `startup_apresentacao`, `epilogo_reflexivo` | `mostra_auditorio` não mapeado; não confundir mostra com celebração de sucesso. Demo day já tem direção por momento: manter apresentação versus resultado real. |
| Ateliê Mercado e sala de fazer | `mercado_atelie`, `pontes_sala_fazer`, música do lugar | Mesmos aliases: troca de imagem não exige música. Máquina de costura, ferramentas e desenhos fixos não demonstram operação presente; `sewing_handle`/papel apenas por evento. |
| Pontes comum janela/plantão/noite | Bindings existentes `favor_pontes_sala_janela*`/`plantao*`, ambientes de cada estado | PNGs novos preservam aliases: reutilização estrutural já possível. Noites usam ambiente da sala, não automaticamente `pontes_noite`; ouvir se há exterior diurno indevido, sem afirmar defeito por nome. |
| Feira ocupada dia/noite | `feira`, `feira_noite`, música `feira` | Novos `favor_praca_feira_ocupada*` sem binding; os vazios antigos têm. Não duplicar voz de Nair com fala inteligível de vendedor na ambiência. Multidão e lanternas não pedem novas melodias. |
| Aterro, fachadas, clima e horários | `orla_parque`, cidade/noite, `after_rain_shelter` | Aterro novo não mapeado; fachadas dinâmicas dependem do caminho de exibição. Não interpretar noite como tristeza nem abrigo pós-chuva como temporal. |
| Ônibus, metrô, elevador, campus, escada, calçada | Ambientes ônibus/metrô; `elevator_move`, `walk_campus`, `walk_stairs`, `walk_sidewalk` | `im_trajeto_telas` chama transporte em `:151` e encerra em `:162`, inclusive transições visuais desligadas. Esse canal é independente do PNG; conferir só chegada/restauração e não duplicar passos por nova imagem. `transito_botafogo_manha` direto precisa binding. |
| CGs S1/S4, C1/C2/C3, J2/J2noite/U2 | Contexto da cena e efeitos narrados existentes | `cgs.rpy:36`/`:60` entra/sai na camada `cg`, conservando fundo master. Continuidade musical é válida; não é falta ter zero música específica de CG. Conferir S4/homenagem e J2 chuva/noite com contexto correto antes de julgar timbre. |

## Cinema: os quatro programas

| Programa | Entrada e saída | Direção recomendada / condição |
|---|---|---|
| Quando a rua acorda (portão, toalha, frutas, ônibus) | `cinema_curta(publico=False)`, `cinema_projecao.rpy:98`; chamada do evento em `06_cineclube.rpy` com `rw_audio_direct("projecao")`, depois `conversa` | Preservar ausência de música do evento e projetor somente durante projeção; corrigir bindings primeiro. Não transformar portão/frutas/ônibus estáticos em efeitos repetidos por tela. O retorno à sala escura/acesa deve desligar o projetor no momento definido, sem prolongar até a fala seguinte por acidente. |
| Maré de Estrelas | `cinema_abertura` na continuidade e `cinema_sessao("mare_estrelas")` na sessão selecionável | Delimitar projeção mesmo fora de `etapa=evento`, restaurar no cancelamento e fim. Espaço/aventura pode justificar curadoria musical própria após ouvir o banco; não há faixa espacial aprovada neste relatório. Três quadros não são um longa de duração real. |
| A Ponte das Nuvens | `CINEMA_FILMES["ponte_nuvens"]`, `cinema_sessao` | Mesmo contrato de entrada/saída; comparar uma opção instrumental do banco ou silêncio deliberado com a sessão de áudio. Não encomendar três faixas por três imagens. |
| Cidade Orbital | `CINEMA_FILMES["cidade_orbital"]`, `cinema_sessao` | Mesmo contrato; arco problema/reparo/jardim recuperado é do filme, não aprovação do projeto do jogador. Evitar reaproveitar fanfarra de conclusão do favor como trilha universal do filme. |

Existem `projector_start`, `projector_stop` e `projector_loop` no acervo. Os dois efeitos de liga/desliga não aparecem como hooks no módulo atual de cinema nem na lista de SFX narrados examinada; sua adoção é decisão de direção, não necessidade de gerar novos arquivos. A roda de relatos continua sem projetor. Saída por “Encerrar exibição” e Esc deve restaurar ambiente e música do lugar e retirar detalhe, sem depender da próxima fala.

## Evidências anteriores e seus limites

- `docs/validacao/audio-trilhas/mastering.json`: `technical_pass=true`, mas `subjective_review="pending"`; métricas técnicas não são audição.
- `direcao-crossfade.log`: dez casos e 26 asserções passaram. `audio-transicoes-renpy.md` descreve confirmação de duas posições avançando no mixer real e término da cauda; isso supera teste puramente simulado, mas não julga a qualidade percebida da passagem.
- `audio-trilhas-entrega.md`: 123 testes CPU, 10 casos gerais/25 asserções, cinco atividades/26 asserções, 126 casos de favores/405 asserções e seis percursos de campanha. São resultados históricos, não reexecução nesta tarefa.
- `docs/validacao/audio-trilhas/final-ultima/audio-corporativo.json` ainda registra `bg escritorio_interior_manha` e `bg sala_reunioes_tarde` no Corporativo, evidenciando que não certifica os novos Compasso/Torre/CAB.
- `docs/validacao/audio-trilhas/pacote.json` confirma 1.001 arquivos no pacote 1.8.0-trilhas. Isso não equivale a todos tocados nem ao pacote final desta rodada.
- `docs/design/audio-auditoria-ambientes.md` já alerta que o mapa documental antigo de ligações não espelha a execução e que contagem de contexto não mede exposição. O resolvedor atual, hooks e logs por canal devem prevalecer.

Nenhum teste foi executado aqui com Ren’Py, dispositivo de áudio ou driver dummy. A conferência nova foi de arquivos/hashes e leitura de código. Não há avaliação de mix, duração percebida, conforto de repetição, voz de Celina ou adequação espacial/épica dos filmes.

## Entrega à sessão de áudio e critério de conclusão

Resolver primeiro bindings/identidades e condições narrativas acima usando arquivos existentes. Depois registrar por canal entrada, troca, saída, cancelamento e retorno dos casos afetados; conferir áudio realmente avançando, não somente enfileirado. Separar testes automatizados de escuta de um conjunto curto: homenagem corporativa, plantão com problema/recuperação, café chuva/noite, refeitório vazio/ocupado, Pontes/feira noite, quatro programas e retorno das CGs/transporte.

Só a audição contextual deve decidir se falta contraste de ocupação, uma ambiência noturna ou trilha específica de filme. Até resposta da sessão responsável e validação desses pontos, **direção final pendente**; acervo instalado e métricas técnicas estão conferidos, integração ampliada e aceite artístico não. Este relatório não substitui nem inicia produção paralela da sessão externa.

TodoWrite indisponível nesta sessão. Etapas concluídas: leitura da direção/evidências, rastreio dos consumidores, verificação dos 1.001 arquivos, matriz e relatório. Sem temporários, SDK, Docker ou alterações fora deste documento.

## Snapshot de aliases sem binding

Leitura UTC: 2026-11-12T19:37:45.3229374Z. Lista deste recorte, não inventário de todo caminho dinâmico; edição concorrente pode mudar linhas.

| Arquivo:linha | Alias sem binding exato |
|---|---|
| game/data/cenarios_novos.rpy:1 | bg compasso_escritorio_manha |
| game/data/cenarios_novos.rpy:2 | bg compasso_escritorio_tarde |
| game/data/cenarios_novos.rpy:3 | bg compasso_escritorio_noite |
| game/data/cenarios_novos.rpy:4 | bg compasso_escritorio_festa |
| game/data/cenarios_novos.rpy:5 | bg casarao_reuniao_dia |
| game/data/cenarios_novos.rpy:6 | bg torre_reuniao_dia |
| game/data/cenarios_novos.rpy:7 | bg torre_cab_dia |
| game/data/cenarios_novos.rpy:8 | bg torre_cab_noite |
| game/data/cenarios_novos.rpy:50 | bg mostra_auditorio |
| game/data/cenarios_novos.rpy:51 | bg cafe_esquina_manha |
| game/data/cenarios_novos.rpy:52 | bg cafe_esquina_tarde |
| game/data/cenarios_novos.rpy:53 | bg cafe_esquina_noite |
| game/data/cenarios_novos.rpy:54 | bg cafe_esquina_chuva |
| game/data/cenarios_novos.rpy:55 | bg cafe_casarao_tarde |
| game/data/cenarios_novos.rpy:56 | bg cafe_casarao_dia |
| game/data/cenarios_novos.rpy:57 | bg cafe_casarao_noite |
| game/data/cenarios_novos.rpy:58 | bg cafe_torre_terreo_dia |
| game/data/cenarios_novos.rpy:59 | bg cafe_torre_terreo_noite |
| game/data/cenarios_novos.rpy:60 | bg copa_torre_tarde |
| game/data/cenarios_novos.rpy:62 | bg refeitorio_noite |
| game/data/cenarios_novos.rpy:63 | bg refeitorio_torre_tarde |
| game/data/cenarios_novos.rpy:64 | bg refeitorio_torre_noite |
| game/data/cenarios_novos.rpy:65 | bg bandejao_universitario_tarde |
| game/data/cenarios_novos.rpy:66 | bg bandejao_universitario_noite |
| game/data/cenarios_novos.rpy:67 | bg refeitorio_tarde_ocupado |
| game/data/cenarios_novos.rpy:68 | bg refeitorio_noite_ocupado |
| game/data/cenarios_novos.rpy:69 | bg refeitorio_torre_tarde_ocupado |
| game/data/cenarios_novos.rpy:70 | bg refeitorio_torre_noite_ocupado |
| game/data/cenarios_novos.rpy:71 | bg bandejao_universitario_tarde_ocupado |
| game/data/cenarios_novos.rpy:72 | bg bandejao_universitario_noite_ocupado |
| game/data/cenarios_novos.rpy:73 | bg copa_casarao_tarde |
| game/data/cenarios_novos.rpy:74 | bg empresa_cafe_noite |
| game/data/cenarios_novos.rpy:75 | bg sala_reunioes_noite |
| game/data/cenarios_novos.rpy:76 | bg aterro_parque_dia |
| game/data/cenarios_novos.rpy:77 | bg aterro_parque_tarde |
| game/data/cenarios_novos.rpy:78 | bg aterro_parque_noite |
| game/data/cenarios_novos.rpy:79 | bg transito_botafogo_manha |
| game/data/cenarios_novos.rpy:80 | bg escritorio_interior_manha_ocupado |
| game/data/cenarios_novos.rpy:81 | bg escritorio_interior_tarde_ocupado |
| game/data/cenarios_novos.rpy:82 | bg escritorio_interior_noite_ocupado |
| game/data/cenarios_novos.rpy:83 | bg compasso_escritorio_manha_ocupado |
| game/data/cenarios_novos.rpy:84 | bg compasso_escritorio_tarde_ocupado |
| game/data/cenarios_novos.rpy:85 | bg compasso_escritorio_noite_ocupado |
| game/scripts/mechanics/cinema_projecao.rpy:3 | bg favor_cine_sala_projecao |
| game/scripts/mechanics/cinema_projecao.rpy:4 | bg favor_cine_sala_acesa_publico |
| game/scripts/mechanics/cinema_projecao.rpy:5 | bg favor_cine_sala_projecao_publico |
| game/scripts/mechanics/cinema_projecao.rpy:6 | bg favor_cine_sala_escura_publico |
| game/scripts/mechanics/cinema_projecao.rpy:7 | bg cafe_esquina_chuva_noite |
| game/data/favores_mundo.rpy:69 | bg favor_praca_feira_ocupada |
| game/data/favores_mundo.rpy:70 | bg favor_praca_feira_ocupada_noite |

## Hashes das fontes determinantes

| Caminho | SHA-256 |
|---|---|
| game/data/audio_local.json | 34af3d4387042463d6326801ec60b2a6fb73feb200359ab3fb7a201f605108cd |
| game/logic/audio_local.rpy | 0c23d438f73edf08254090a157b352972934c4c59c38121aef1f0fe124a82c11 |
| game/logic/audio_crossfade.rpy | 9fb19cf5ff866dbb057d426d23e1ea33af056691ba91adccd31ff8e242032bca |
| game/scripts/mechanics/cinema_projecao.rpy | e6b272fe2d6454b4e544a41732f46b20fb5ab2644b8797da118028d481132e50 |
| game/scripts/mechanics/cgs.rpy | 6a181932169564393dda3643513049a4886a36867211c932aad739b936d3a91c |
| game/logic/cenarios_novos.rpy | 98a1e06ae537458cd58ac0f15ccf7dd1d35bc5f7796af6aea6418c28eb1caca3 |
| game/data/cenarios_novos.rpy | 1011fd4c28f77cb95c188650384d15d0180fb727a538336734f794f27d767759 |
| game/data/favores_mundo.rpy | b9e06b53860126c23dd67a392f31bbf2d950356680dec2c5dbaa41a95f25fb69 |
| game/story/favores/06_cineclube.rpy | 1b493b7393d50c2f54f983e0fc94cbdecb954645dbec487837846bb3f7996e70 |
| docs/validacao/audio-trilhas/mastering.json | 8f20be1f032a506ff320fe589f6c2d7396577e779ac4c0861889d10a1b7644c1 |
| docs/validacao/audio-trilhas/pacote.json | f009707eea5bc657eecf7accfcc7d538c3c9e5116ff74ee3b6085b0bcaf51d11 |
