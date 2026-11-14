# Execução da trilha dos favores e tocador

Plano: `docs/superpowers/plans/2026-11-14-evolucao-trilha-favores.md`.
Parecer: `docs/design/audio-trilhas-parecer-fable-5.2.md`.
Responsável: worker Codex, tarefa Orca `task_a70bd72079d7`.

## Estado inicial — 14/11/2026

Base: `8db3507`, branch local `main`. O coordenador autorizou trabalhar no
checkout atual, preservando mudanças preexistentes e fazendo commits seletivos.
Há alterações anteriores em convenções, documentação, uma amostra de áudio e
arquivos não rastreados; nenhum deles pertence a esta execução.

TodoWrite não está disponível nas ferramentas desta sessão (busca por nome e
descrição sem resultado). A lista abaixo serve de registro enquanto essa
ferramenta estiver indisponível; exatamente uma etapa fica em andamento.

- Concluído: levantamento inicial, decisões e matriz, com limites abaixo.
- Concluído: gerar seis candidatas separadas e preparar comparações revisáveis.
- Concluído: implementar seleção por história e tocador conforme decisões.
- Concluído: verificações técnicas no escopo abaixo, com uma falha preexistente.
- Concluído: documentação e commit seletivo na main; limpeza bloqueada registrada para o coordenador.
- Em andamento: decisão artística do piloto, com material concreto para avaliação.
- Pendente: revisão artística das demais histórias e eventual segundo lote.

## Evidências iniciais

- O resolvedor só recupera explicitamente os donos de Prova e Cineclube pelo
  arquivo de origem; as demais histórias dependem do label conservado. Não há
  tabela geral de tema por história em `rw_audio_direction`.
- Prova no evento e Cineclube no evento fora da roda devolvem música ausente;
  a projeção possui condição própria. Não generalizar ausência de música para
  todas as conversas.
- O tick atual só reconcilia música ao mudar contexto ou detectar legado novo.
  Um override manual precisa de reconciliação adicional com a fila real.
- `rw_audio_music_play` já consulta `get_loop` e mantém o mesmo arquivo sem
  reinício. A cauda tem mixer musical próprio e limpeza em skip/rollback/load.
- O plano contém quatro casos de piloto; sua revisão posterior especifica seis
  candidatas: Joice cover e nova, Feira, Nara, Sérgio sintético e acústico.
  Registrar seis candidatas em quatro comparações, sem instalar nenhuma antes
  da decisão artística, é a interpretação proposta ao coordenador.
- A produção original e suas subpastas de revisão existem em
  `X:\audio-local\producao\requirements-whisper-20261111`; preservar tudo.
  Os ambientes locais já existem; nenhum Docker foi criado ou necessário.
- RTX 5070 Ti, 16.303 MiB totais e 4.293 MiB usados no levantamento inicial.
  Isso não demonstra disponibilidade: verificar processos/dono antes de gerar.
- Espaço inicial: C: 99,05 GiB livres; X: 325,26 GiB livres.

Verificação inicial executada com Python existente do Chatterbox, sem GPU:
`python -B -m unittest discover -s tools -p test_audio_music_direction.py`:
10 testes passaram. Isso valida regras puras existentes, sem executar Ren'Py,
escutar músicas ou comprovar percursos.

## Decisões recebidas

O coordenador confirmou os defaults em `msg_43df7649c53d`:

- Recompensa opcional depois do primeiro favor concluído, sem amizade ou troca;
  recusa conserva acesso posterior pela mochila. Saves anteriores com um favor
  concluído também podem reclamar a recompensa.
- Override até fim do dia; retorno imediato ao automático disponível.
- Silêncio narrativo suspende e retoma a escolha; fim do dia a limpa.
  Tensão/celebração não suspendem por si.
- Coleção por partida, desde antes da aquisição, com save/rollback; sem persistent.
  Confirmar início real inclusive em mute; excluir menu, skip, previews e legados.

Ruling: o piloto usa seis candidatas em quatro comparações, conforme a revisão
posterior do plano e a confirmação do coordenador; nenhuma será instalada antes
da decisão artística. O custo de uma escolha inadequada limita-se a candidatas
revisáveis, preservadas à parte.

Ruling: reusar o arquivo atual `joice` nas três histórias e `patio_animal` em
Animais é a base técnica provisória para comparação, sem declarar aprovação
estética. O custo de discordância é reverter uma entrada de seleção, sem trocar
arquivos anteriores.

## Registro de implementação e verificação

- Seleção explícita para as 15 histórias; dono dinâmico no despachante conserva
  identidade pelos helpers e restaura ao sair. Jardim tem identidade independente.
- Gain Joice: concurso 0,45; campus 0,40; foto 0,35. As prioridades técnicas e
  silêncios existentes continuam anteriores à música de história.
- Testes de direção: RED observado nos casos de Joice entre salas, Animais e
  recuperação de dono; GREEN com 13 testes após a implementação.
- Testes CPU do tocador: RED observado antes do runtime; GREEN com quatro casos.
- Piloto: seis raws gerados em três processos sequenciais, pelo ambiente ACE-Step
  existente. Modelo cacheado revision `19671f406d603126926c1b7e2adc169acbcade22`;
  checkout do gerador `ca1e85fe9430179831e6bc6be790c332190a3866`. README dos pesos
  declara MIT; LICENSE do código também MIT. Nenhuma instalação ou download novo.
- Destino próprio: `X:\audio-local\producao\requirements-whisper-20261111\favores-piloto-20261114`.
  Os raws e a referência original de Joice permanecem intactos. Plano permanente:
  `docs/design/audio-favores-piloto-jobs.json`.
- Lint do SDK 8.5.3 limpo após UI/runtime: 6.511 blocos, 415 menus, 565 imagens,
  139 screens. Esses números incluem o checkout atual, não a baseline histórica.
- SDK `music_player`: oito casos passaram, 26 assertions, 8,699 s. Inclui mute
  antes da aquisição, recompensa adiada, fonte normal/maior e Enter/Esc, save e
  load na mesma visita real por ShowMenu, reconciliação de play/stop legado,
  restauração da intermissão, pausa/retomada, fim do dia e rollback.
- Primeiro teste SDK revelou que retornar True de uma Function Action fechava
  a interação; wrappers sem retorno corrigiram o defeito. RED observado no SDK,
  seguido de GREEN. Não se atribui aprovação humana a esses testes.
- A bateria CPU ampliada encontrou 26 falhas em âncoras de áudio por número de
  linha. A comparação com `git show HEAD:<fonte>` confirmou a defasagem anterior
  a esta execução. Foram corrigidos 27 endereços de linha (16 voz, nove efeitos,
  dois transições), sem trocar texto, reação ou áudio. Os 59 testes de áudio
  passaram depois da correção.

O SDK documenta que `get_playing` pode devolver só a fila. O registro exige
posição positiva; o canal musical usa `stop_on_mute=False` para conservar o
decodificador funcionando e silencioso no mute. `retain_after_load` preserva
mudanças da mesma visita ao menu; o teste SDK confirmou o contrato de seleção.

## Temporários e limpeza

Pasta exclusiva: `X:\dev-tmp\Requirements-Whisper\favores-piloto-20261114`.
Contém logs de geração e SDK, saves sintéticos e capturas reproduzíveis. Uma
tentativa de executar teste com limpeza PowerShell em finally foi rejeitada
pela política da ferramenta antes da execução. Não houve tentativa de contornar
a exclusão por outra ferramenta; a remoção fica para o coordenador, com esse
caminho exato. Responsável pela revisão e limpeza: coordenador desta tarefa.

Não há aprovação artística nem alegação de escuta humana nesta execução.

## Resultado técnico revisável

As cinco suítes finais no SDK 8.5.3 passaram, com saves isolados no X:.
Comando: Python do SDK, `renpy.py <repo> test <suite> --savedir <pasta exclusiva>`.

| Suíte | Casos | O que comprova |
| --- | ---: | --- |
| `audio_favores_percursos` | 45 | Primeira etapa real das quinze histórias, nas três rotas; espera pelo início real da faixa antes de avançar; restauração ao sair |
| `music_player` | 10 | Posse opcional e retirada posterior, mute, teclado/fonte maior, mesmo menu/save/load, save anterior à recompensa, rollback, legados/intermissão, prova/projeção/roda e fim do dia |
| `audio_direction` | 10 | Foco, tensão, celebração, silêncio, redução de volume e cauda |
| `audio_cenarios` | 19 | Contextos dinâmicos, projeção/save/load e mixer |
| `audio_favor_piloto` | 6 | Candidatas e acervo iniciam no mixer real com redução durante voz; previews não entram na coleção |

Total: 90 casos SDK. O [relatório de percursos](audio-favores-percursos-evidencias.json)
preserva os 45 traces, resumos das suítes e hashes do runtime. A
[matriz](../guia/audio-favores-matriz.csv) tem 318 linhas calculadas: etapas,
rotas, tarde/noite e variantes de Cineclube. Minutos são custos narrativos,
não duração de escuta medida. Não se declara campanha inteira nem todas as
recusas, cancelamentos e continuações percorridas.

A instrumentação inicial era rápida demais para comprovar início: os traces
mostravam ainda a música anterior durante o fade. A versão final espera
explicitamente a faixa esperada e uma posição positiva. Isso também expôs o
dono musical conservado depois do return: `rw_audio_label` agora tem o mesmo
escopo dinâmico da história no despachante, sem alterar nenhum label salvo.

CPU: 59 testes de áudio, 64 de favores e 45 de estado/agenda/Joice passaram.
A suíte de produção passou 39 de 40. A falha restante é
`test_bindings.BindingTests.test_every_declared_scenario_has_existing_production_paths`:
o gerador lê `docs/design/audio-inventario.md`, que não lista todos os aliases
atuais. Esse gerador, seu teste e as declarações de fundos não foram alterados
por este trabalho. Fica registrada a defasagem; não foi gerado áudio para
preencher um inventário antigo. Não se declara a suíte inteira verde.

Lint final limpo: 6.516 blocos, 415 menus, 565 imagens e 139 telas. Não houve
build de distribuição nem teste no navegador da edição web do jogo.

Revisão final feita pelo próprio executor, em passagem separada pelo diff,
escopo de estado, callbacks e evidências. A instrução do despacho proíbe
subagentes; não há revisão independente nesta entrega. Pendência técnica
preexistente: defasagem do inventário de produção descrita acima. A decisão
artística é um gate obrigatório separado, ainda em aberto.

## Audição preparada, ainda sem escolha

[Abrir comparações](../catalogo/audio-favores-piloto.html). São seis loops
completos e doze prévias de 18 segundos, com hashes e receitas em
[evidências do piloto](audio-favores-piloto-evidencias.json). Cada comparação
tem opções A/B/C sem identidade visível e revelação posterior; há comando para
três voltas completas. As prévias CPU incluem ambiência do lugar e reação real,
ganho musical 0,45 e redução para 44% durante a voz. Não são gravação de percurso.

O catálogo foi aberto no navegador do Orca: os 23 elementos de áudio carregaram
metadados e duração sem erro. Não foi feita avaliação subjetiva por esse teste.
A geração pediu 88 s; o editor existente alinha compassos e sobrepõe uma barra,
produzindo loops de 82,11–84,88 s. Essa diferença fica explícita para a revisão
de fadiga, sem gerar um lote novo por poucos segundos. Loudness decodificado
próximo de −20 LUFS, sem clipping, não aprova equilíbrio percebido, emenda ou
ausência de vocalizações. Esses itens, reconhecimento de Joice e contraste
Nara/Sérgio continuam pendentes de audição.

Ruling: manter as músicas atuais no manifesto até uma decisão artística
registrada. Custo: a variedade proposta ainda não chega ao jogo, enquanto o
runtime e as comparações ficam disponíveis. Não há segundo lote automático.

As capturas reais foram inspecionadas: [tocador com texto maior](audio-favores-ui-20261114/tocador-texto-maior.png)
e [mochila com texto maior](audio-favores-ui-20261114/mochila-texto-maior.png).
Controles e textos cabem; foco, seleção textual, rolagem e retorno foram
exercitados no SDK, também com texto normal.

## Recursos ao encerrar a rodada técnica

Nenhum worktree, branch auxiliar, ambiente Python, imagem ou container Docker
foi criado. Trabalho direto na `main` local, conforme autorização do despacho.
Docker Desktop estava indisponível na conferência (`dockerDesktopLinuxEngine`
ausente); não foi iniciado. Não se removeram recursos compartilhados.

Os seis raws, masters, referências e metadados ficam preservados na pasta de
produção do piloto para audição e reprodução, sob responsabilidade desta
tarefa. Os acervos anteriores e caches/ambientes preexistentes foram preservados.
Os dois processos Python de retratos de outras sessões foram identificados e
preservados; não pertencem à geração de áudio. Uso da GPU voltou a cerca de
3.997 MiB. Espaço conferido: C: 98,74 GiB e X: 324,57 GiB livres.

A pasta temporária exclusiva permanece por bloqueio de exclusão descrito
acima; as evidências úteis já estão nos documentos permanentes. O coordenador
pode remover seus logs, saves sintéticos e capturas depois de conferir que
nenhum processo desta tarefa a usa. O catálogo do Orca fica aberto para revisão
artística, página `62523312-5d87-4f29-92f3-76b0b0844d78`.

Entrega técnica integrada diretamente na `main`: `b5a28d9` —
`Adiciona trilha por favor e tocador de recompensa`. O índice ficou vazio após
o commit e os arquivos próprios ficaram limpos; alterações de outras sessões
continuam no checkout. Não houve push nem nova branch/worktree a remover.

Conferência posterior: produção própria preservada com 40 arquivos e
440.208.550 bytes (~420 MiB); temporários aguardando limpeza com 174 arquivos e
27.135.870 bytes (~25,9 MiB). Espaço: C: 98,66 GiB; X: 324,49 GiB. Responsável
pelos temporários bloqueados: coordenador; revisão em 14/11/2026 na próxima
resposta. Nenhum processo de áudio desta execução ficou ativo.
