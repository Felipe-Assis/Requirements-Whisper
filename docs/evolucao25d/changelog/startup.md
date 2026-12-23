# Registro da branch evolucao25d-startup

Base: `26e1753e` (evolucao25d-integracao). O mais novo fica no topo. O SHA de cada linha entra no commit
seguinte, porque um commit não contém o próprio SHA.

Data e hora | SHA | cenas | arquivos compartilhados tocados | pendências
---|---|---|---|---
2026-12-23 01:26 -03 | (este) | st_15 | nenhum | suítes e piloto da rota
2026-12-23 01:25 -03 | `1457ecdd` | st_05 | nenhum | suítes e piloto da rota
2026-12-23 01:25 -03 | `ab012eea` | st_14 | nenhum | suítes e piloto da rota
2026-12-23 01:25 -03 | `c621fb72` | st_17 | nenhum | suítes e piloto da rota
2026-12-23 01:25 -03 | `00d8e596` | st_16 | nenhum | suítes e piloto da rota
2026-12-23 01:25 -03 | `b3aaad4a` | st_11 | nenhum | suítes e piloto da rota
2026-12-23 01:25 -03 | `16abf6e2` | st_09 | nenhum | suítes e piloto da rota
2026-12-23 01:25 -03 | `30742c65` | st_04 (coworking aberto, parede de vidro e mesa); base de todas as cenas em `game/data/planos_startup.rpy` | `audio_local.rpy`: o plano próximo usa o som do lugar aberto (2 linhas em `rw_audio_resolve`); `quadros_cena.rpy`: a triagem desenha no vidro do plano em cena; `conteudos_localidades.rpy`: "coworking" aceita todos os planos do coworking; `informacoes_cenarios.rpy`: telão visto da coxia; `rostos.json` e `emotes_cabecas.json`: 10 poses novas; `tests/cenario_frente.rpy`: 2 fundos novos na lista esperada | suítes e piloto da rota
2026-12-23 00:30 -03 | `136efb8d` | nenhuma; escolhas por cena em `docs/evolucao25d/startup.md` | nenhum | produzir

## Aprendizados

Data | contexto | o que aconteceu | regra prática
---|---|---|---
