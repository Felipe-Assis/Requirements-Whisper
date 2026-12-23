# Changelog do grupo corporativo

- Branch: `evolucao25d-corp`, criada de `bf52e0ae` (`evolucao25d-integracao`) em 23/12/2026. O código e a arte da base
  são os de `26e1753e`; `bf52e0ae` só acrescenta documentação.
- Mais novo no topo. Um commit não contém o próprio SHA: a linha mais nova diz "este commit" e recebe o SHA no seguinte.

## Entradas

| Data e hora (-03) | SHA | Cenas | Arquivos compartilhados tocados e o quê | Pendências |
|---|---|---|---|---|
| 2026-12-23 01:18 | este commit | co_06 | nenhum | conferir o título Não funcional menor no quadro |
| 2026-12-23 01:18 | `63546ac6` | co_04 | nenhum | demais cenas |
| 2026-12-23 01:17 | `57a27637` | co_02; base visual do grupo: cenários próximos, poses à mesa, rostos, quadro sobre rodas e ferramenta de planos | `game/logic/audio_local.rpy` (2 linhas no início de `rw_audio_resolve`: a festa próxima usa o som da festa); `game/data/rostos.json` (só entradas novas) | demais cenas |
| 2026-12-23 00:25 | `573e12ac` | nenhuma: brainstorming de todas (`../corporativo.md`) e este changelog | nenhum | produzir as cenas |

## Aprendizados

Só o que foi confirmado; o coordenador consolida em `docs/APRENDIZADOS.md`.

| Data | Contexto | O que aconteceu | Regra prática |
|---|---|---|---|
| 2026-12-23 | início do trabalho em paralelo | o worktree deste grupo não existia, e outros estavam em criação naquele minuto (`locked: initializing`) | antes de criar o que falta, veja `git worktree list` e se há `git worktree add` rodando; espere terminar e só então crie, da ponta da branch indicada |
