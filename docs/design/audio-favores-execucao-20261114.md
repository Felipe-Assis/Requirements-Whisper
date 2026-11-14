# Execução da trilha dos favores e tocador

Plano: `docs/superpowers/plans/2026-11-14-evolucao-trilha-favores.md`.
Parecer: `docs/design/audio-trilhas-parecer-fable-5.2.md`.
Responsável: worker Codex, tarefa Orca `task_a70bd72079d7`.

**Estado atual:** quatro escolhas explícitas do autor e oito produções delegadas
instaladas como doze famílias para quinze histórias. O mesmo master de Joice
serve suas três histórias; Helena compartilha Mostra/Prova. As pendências de
audição descritas nas seções iniciais são históricas; a autorização posterior
dispensou aprovação individual das oito faixas adicionais, sem atribuir a elas
escuta humana que não ocorreu nesta execução.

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
- Concluído: escolhas do autor para as quatro famílias do piloto, recebidas em `msg_821fdf40c99d`.
- Concluído: produção das oito famílias adicionais e instalação das doze famílias por história.
- Concluído: verificações finais e audioteca instalada, com limites registrados.
- Concluído: commits seletivos e conferência final de resíduos; limpeza bloqueada encaminhada ao coordenador.

## Continuação autorizada — escolhas e produção das demais histórias

O autor escolheu Joice B (`favor_piloto_joice_novo`), Feira A
(`favor_piloto_feira`), Nara A (`favor_piloto_nara`) e Sérgio A
(`favor_piloto_sergio_sintetico`). Isso é seleção explícita do autor, sem
atribuir a ele verificações individuais de cada critério que não registrou.

O mesmo retorno autorizou gerar e integrar oito famílias novas, sem novo A/B
nem gate artístico individual: Helena (Mostra e Prova compartilhadas), Jantar,
Cineclube fora dos silêncios, Varal, Academia, Voluntariado, Animais e Campeonato.
Essa instrução substitui a recomendação anterior de conservar algumas dessas
faixas. A inferência autorizada de gosto é por temas próprios e contrastantes;
não se infere preferência universal por novidade ou por um timbre específico.

O master aprovado de Joice será reutilizado sem cover novo nas três histórias.
O novo lote usa IDs, seeds e pasta próprios, preservando raws e entregas
anteriores. Para 3/4 e 6/8, a geração recebe o campo `timesignature` existente
no ACE-Step local e a emenda usa o tamanho real de compasso solicitado, sem
mudar o padrão 4/4 das receitas anteriores. Teste CPU novo observou RED e GREEN.
Tempos e compassos no brief não constituem identificação musical por audição.

Novos temporários: `X:\dev-tmp\Requirements-Whisper\favores-complemento-20261114`.
A exclusão anteriormente bloqueada não será tentada por outro caminho. Não
há processo Python de áudio preexistente na retomada; a GPU tinha ~4.076 MiB
usados pelo ambiente geral, sem outro gerador local identificado.

As receitas adicionais e seeds `2026111420`–`2026111427` ficam em
`audio-favores-complemento-jobs.json`; a seleção com autoridade e mensagem do
coordenador fica em `audio-favores-selecao.json`. Produção nova:
`X:\audio-local\producao\requirements-whisper-20261111\favores-trilhas-20261114`.
Não houve nova variante de Joice, reedição dos quatro masters escolhidos ou
substituição global dos arquivos de lugar.

Oito jobs foram gerados em quatro processos sequenciais. Modelo/revisão e
licença continuam os já verificados. Ambiente real: Torch `2.7.1+cu128`, NumPy
`2.3.5`, SoundFile `0.13.1`, Transformers `4.57.6`; revisão do ACE-Step e hashes
de seus arquivos usados estão no relatório de entrega. Os masters e OGGs
passaram nos limites técnicos; os oito loops têm aproximadamente 85–90 s.
Academia ficou em −21,16 LUFS por prioridade do limite de pico. Isso não foi
tratado como indicação de preferência artística.

Os doze temas somam 56 famílias musicais e 1.013 arquivos instalados no total.
Foi comparado o manifesto com `11321d4`: todos os bindings, caminhos de assets
anteriores e registros originais de arquivo permanecem iguais. O instalador
específico recusa sobrescrever arquivo divergente; duas execuções confirmaram
idempotência. O instalador geral reaplica a seleção dos favores ao terminar,
para não perder essas famílias numa reconstrução futura.

A [audioteca final](../catalogo/audio-favores.html) usa os doze OGGs instalados,
sem exigir A/B. O navegador do Orca carregou os doze players e suas durações,
sem erro. [Entrega e receitas](audio-favores-entrega-20261114.json) preservam
seeds, prompts, modelo/revisão, raw/master/OGG e hashes; seis comparações
espectrais são apoio descritivo, sem escolher músicas por pontuação. O piloto
anterior está identificado como histórico. Os metadados marcam separadamente
escolha do autor e produção delegada, além de integração efetiva.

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

## Verificação final da integração completa

| Suíte SDK | Casos aprovados |
| --- | ---: |
| `audio_favores_percursos` | 45 |
| `audio_favores_entrega` | 12 |
| `music_player` | 10 |
| `audio_direction` | 10 |
| `audio_cenarios` | 19 |

Total: **96 casos aprovados**. Os 45 percursos agora esperam início real tanto
do tema da história quanto da faixa do lugar retomada após o return. Os doze
casos de entrega confirmam decodificação, descoberta antes da posse, IDs e
títulos novos no tocador, escolha manual e redução no mixer durante voz.
As regras de recompensa, modo automático, duração diária, silêncio, mute,
save/load anterior e na mesma visita ShowMenu, rollback e comandos legados
continuam cobertas. Texto normal e maior foram exercitados, incluindo PgDn,
rolagem até a última faixa nova, Enter e retorno ao automático.

Uma fragilidade da suíte antiga comparava posições antes de o arquivo sair da
fila, chegando a comparar `None`. A fixture agora espera início real da base
e posição positiva antes da comparação. O `RepeatCounter` do runner também
não reiniciou entre os parâmetros de tamanho de texto: a sequência explícita
de PgDn evita esse problema do teste, sem mudar o SDK. As execuções finais
passaram; não se atribuiu a essas falhas uma aprovação ou reprovação musical.

CPU: **60 testes de áudio e 109 de estado/agenda/Joice/favores passaram**.
Produção: **42 de 43 passaram**; a única falha é a mesma defasagem preexistente
do inventário de bindings, já descrita. O editor de compassos e os três testes
específicos de piloto/instalação passaram dentro dessa bateria. O verificador
do lote adicional retornou oito músicas esperadas, oito presentes, zero erros.
Os doze hashes de entrega e todos os registros/bindings anteriores foram
reconferidos por código. Não se declara a suíte de produção inteira verde.

Lint final no SDK 8.5.3 limpo: 6.517 blocos, 415 menus, 565 imagens e 139 telas.
O relatório de percursos e a matriz foram atualizados para as famílias finais.
As capturas atuais mostram a última faixa escolhida com fonte maior e os
controles fora da rolagem: [tocador](audio-favores-ui-final-20261114/tocador-texto-maior.png)
e [mochila](audio-favores-ui-final-20261114/mochila-texto-maior.png).

Revisão final feita pelo próprio executor, sem subagentes, conferindo escolhas,
arquivos preservados, precedência e receipts de instalação. Limites: percursos
dirigidos de primeira etapa nas três rotas, com retorno, e matriz calculada;
não é uma campanha completa em todas as ramificações, nem teste da edição web
ou distribuição empacotada. As oito músicas adicionais não têm escuta humana
individual ou teste cego/fadiga aprovados alegados; a integração é a produção
delegada autorizada pelo autor, sem seleção artística por métricas.

## Conferência de recursos da continuação

A produção adicional tem 35 arquivos, 562.147.985 bytes (~536 MiB), preservados
para reprodução em `X:\audio-local\producao\requirements-whisper-20261111\favores-trilhas-20261114`.
O piloto e suas alternativas continuam preservados, com aproximadamente
420 MiB. São entregas/fontes reais, não resíduos descartáveis.

A tentativa de remover **somente**
`X:\dev-tmp\Requirements-Whisper\favores-complemento-20261114` por PowerShell
foi rejeitada antes da execução com `blocked by policy`, assim como ocorrera
com a pasta do piloto. Não houve tentativa por outra ferramenta. Ambas ainda
existem: complemento com cerca de 7,1 MiB e piloto com cerca de 26 MiB de logs,
saves sintéticos e capturas reproduzíveis; os relatórios e capturas úteis já
estão no repositório. Limpeza encaminhada ao coordenador, responsável por
revisar esses caminhos em 14/11/2026. Nenhum processo Python/Ren'Py desta tarefa
ficou ativo; os journals de masterização terminaram vazios.

Não foram criados Docker, venv, branch ou worktree. A conferência final do
Docker falhou por ausência do `dockerDesktopLinuxEngine`; o serviço não foi
iniciado. Worktree existente: apenas o checkout principal; trabalhos alheios
e caches compartilhados foram preservados. Espaço final conferido antes do
commit: C: 98,77 GiB livres; X: 323,58 GiB livres. GPU com cerca de 4.180 MiB
usados pelo ambiente geral e sem gerador desta tarefa ativo. A audioteca final
permanece aberta no Orca para o autor; não exige comparar A/B novamente.

Integração completa na `main` local: `2d1969c` —
`Integra doze temas às histórias opcionais`, após os commits técnicos anteriores
`b5a28d9` e `11321d4`. Commit seletivo, sem incluir mudanças preexistentes;
nenhuma branch de trabalho ficou pendente de integração. O índice ficou vazio
após o commit. O fechamento não atribui aprovação humana às oito produções
delegadas e não oculta a falha preexistente do inventário nem os dois caminhos
de limpeza bloqueados acima.
