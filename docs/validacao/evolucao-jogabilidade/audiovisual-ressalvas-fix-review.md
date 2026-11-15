# Revisão independente — ressalvas audiovisuais N2/N3

Escopo `f065f4f..0a26828efeb981d8cc2b2361215785f9d2de8f8e`, branch Opus. Revisão somente leitura, sem alterar produto/testes, executar SDK na main ou acessar saves reais. Os experimentos abaixo usaram apenas o harness Python e dados em memória; não comprovam audição.

## Veredictos

- **SPEC: reprovado para N3.** A reprodução e a inspeção do SDK apontam perda de eventos pendentes entre interações e repetição de evento interrompido por rollback, apesar de a sequência dirigida relatada passar.
- **QUALIDADE: reprovado para N3.** O simulador da fila diverge do comportamento padrão da API Ren'Py em um caso relevante; N2 tem evidência favorável e não apresenta achado bloqueador neste diff.

## Achados

- **Critical:** nenhum.
- **Important I1 — `game/logic/audio_local.rpy:87,104`: `renpy.music.queue` limpa fila por padrão.** No SDK 8.5.3 local, `renpy/audio/music.py:173-195,238-247` define `clear_queue=True` e documenta que `False` acrescenta ao final; `renpy/audio/audio.py:687-690` zera a proteção das entradas ao iniciar interação. As chamadas novas não passam `clear_queue=False`. Num cenário de resultado prioridade 4 tocando, conquista 3 enfileirada e contato 2 enfileirado em outra interação antes do resultado terminar, a segunda chamada pode substituir a primeira na fila do canal, embora o deque interno registre ambas. Reproduzi em memória com o harness de `NoticePreemptionQueueTests` adaptado à semântica documentada de limpeza: canal ficou com apenas `contact_unlocked.wav`, enquanto o deque continha `adequado`, `achievement_unlocked`, `contact_unlocked`. O falso SDK atual sempre acrescenta e o teste real faz as chamadas numa sequência curta; isso não verifica múltiplas interações. Ajustar a chamada de fila conforme o contrato SDK e testar eventos pendentes em interações distintas, inclusive repetida preempção e ordem.
- **Important I2 — `game/logic/audio_local.rpy:75-107,541-545`: registro de apresentação pode ressuscitar som anterior após rollback.** A fila `_rw_audio_notice_fila` fica fora do rollback e só é limpa no callback de load; `rw_audio_allowed()` impede disparos *durante* rollback, mas não remove o registro depois. O SDK local em `renpy/audio/audio.py:1392-1401` interrompe canais não loop no rollback. Em simulação com o harness, reproduzi conquista prioridade 3, parada do canal pelo rollback e novo resultado prioridade 4 antes do fim previsto: a conquista anterior reapareceu na fila de reprodução, embora pertencesse ao estado anterior. O teste existente verifica limpeza no load, não este caso. Sincronizar ou invalidar estado e fila ao atravessar rollback/load e testar que um evento desfeito não seja reemitido nem apague um novo ganho legítimo.
- **Minor — duração/ordem estimadas:** o deque usa relógio monotônico e durações WAV previstas, sem verificar diretamente o término real do canal; pausas, restauração e discrepâncias de agendamento podem desalinhar o modelo. I1/I2 já exigem testes de canal real em múltiplas interações e estados; ampliar a avaliação somente onde esses testes mostrarem necessidade.

## Evidência examinada

- N2 remove o cache global e lê o displayable atual da tag `favor_pessoa` na cena. Os novos testes no motor verificam Helena/Malu após save/load e rollback, a medida da cabeça e a primeira reação de Helena. O uso de `scene_lists.get_displayable_by_tag` é interno do SDK e limitado ao padrão de arte atual; falha para outros wrappers/caminhos não é descartada. Não inspecionei as imagens no motor nesta revisão.
- N3 preserva a intenção de preemptar 3 por 4, recolocar ganhos pendentes, descartar prioridade 1 e não repetir um par de mesma prioridade. O autor relata RED/GREEN da sequência `adequado → conquista → contato` em SDK real, 89 Python, 27 emotes, 11 áudio reações, 10 áudio local e lint limpo; os logs e JSON de execução foram removidos pelo autor junto da pasta temporária, portanto esses números são **relato**, não logs independentes inspecionados aqui. Não alego escuta humana nem validação de mixer real.
- `voice_variants_ativas` não é alterado no diff. O relato informa que `audio_favores` e `audio_direction` abortaram em `cgs.rpy:73` também em worktree destacado de `f065f4f`; a prova de execução foi removida, portanto a igualdade com a main fica **relatada, não verificada independentemente**, e não transformo o abortamento em suíte aprovada. A suíte `audio_reacoes` tem casos alternativos de conclusão de favor segundo o relatório.
- `git diff --check f065f4f 0a26828` não apresentou problemas. Não reexecutei suítes completas ou SDK em checkout compartilhado.

## Próximo passo

Corrigir I1/I2 e acrescentar regressões em SDK real com interações separadas e rollback/load, confirmando sequência efetiva e ausência de repetição após retorno. Preservar deduplicação, prioridade, mute, skip e estado do jogo; reavaliar o lote sem exigir audição humana para a afirmação da sequência do canal.
