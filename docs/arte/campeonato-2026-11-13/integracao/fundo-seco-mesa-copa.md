# Fundo seco da mesa da Copa (F2) — integração, QA e áudio

13/11/2026 · Ren'Py 8.5.3.26051504 · pasta canônica, HEAD `619e2be` + árvore de trabalho. Sem commit, sem HTML.
Origem: achado F2 de [`docs/reviews/2026-11-13-elenco-copa-final.md`](../../../reviews/2026-11-13-elenco-copa-final.md): a mesa da Copa usava o fundo pós-chuva do Varal.

## O que entrou

- **Arte** (da sessão de arte, conferida por hash): `game/images/favores/bg/copa_aterro_dia.png` `5954aa0d…3f90e` e `copa_aterro_noite.png` `b09669b5…3190a`, 1536×1024, e `docs/arte/campeonato-2026-11-13/arte/fundo-seco/manifesto.json` `5eb0e46f…9461`. Os três PNG originais do Varal estão intactos (hashes fixados em teste).
- **Seletor** (`game/logic/favores_mundo.rpy`, `_copa_mesa_bg_seco`): `copa_mesa` usa `copa_aterro_dia` ou `copa_aterro_noite` só pelo relógio (`time_period()`). Não olha mais o estado do Varal, então a chuva e a exposição não trocam o fundo. `favor_aterro` segue o caminho antigo.
- **Registro das imagens** (`game/data/favores_mundo.rpy`): duas linhas `image bg copa_aterro_dia/noite`, como os outros fundos.
- **Exposição do Varal**: continua como camada (`localidade_camadas_visita` → `varal_exposicao_material`), sem edição. A arte deixou a corda nua de propósito para isso.
- **Áudio**: dois bindings novos, cópia exata dos cues de Aterro já existentes e adequados (`bg aterro_parque_dia` e `_noite`): música `orla_parque`; ambiente `orla_parque` de dia e `orla_noite` à noite. Nenhum arquivo de áudio novo, nenhuma música nova, nenhuma escuta artística. A chuva (`chuva_abrigo`, `after_rain_shelter`) fica só no abrigo do Varal.
- **Cue de voz de Joice** (causa do `test_audio_local` falho): ver abaixo.

## Áudio: pipeline e limites

- Alterados: `game/data/audio_local.json` (2 bindings inseridos após `bg aterro_parque_noite`; os 168 anteriores comparados um a um, nenhum mudou) e `docs/design/audio-ligacoes-cenarios.json` (a fonte do gerador, +2 entradas no fim; as 87 anteriores intactas).
- **O gerador `tools/audio/install_game.py` não foi executado e não deve ser, por enquanto**: o `audio_local.json` tem 81 bindings que não estão na fonte (parque, cafés, escritórios, laboratório…). Regenerar a partir da fonte os perderia. Com as 2 entradas na fonte, a Copa sobreviveria a uma regeneração, mas as outras 81 não. Reconciliar fonte e JSON é decisão do dono do áudio; não mexi em bindings alheios.
- Resolvedor (`audio_local.rpy`) sem edição: o nome novo não contém `favor_aterro_abrigo`, então a linha que força `after_rain_shelter` não o atinge.
- Prévia de áudio externa e a fonte privada externa: não tocadas.

### `test_audio_local` e o cue de Joice

Causa: `game/data/audio_voice_cues.json` guardava dois gestos de voz de Joice ancorados em falas que não existem mais. O commit `2e59e29` ("amplia cenas de Joice") reescreveu `joice.rpy` depois do commit que criou os cues (`cb9d801`):

- `"Fechado. Vamos dar nome para essas nuvens. Aquela parece uma bolsa…"` (âncora `joice.rpy:235`) virou dois trechos; hoje só existe `"Aquela parece uma bolsa que eu teria vergonha de vender."`.
- `"Perfeito. Minha primeira pergunta sem importância: essa cadeira é confortável…"` (âncora `joice.rpy:143`) virou `"Essa cadeira é confortável ou a gente está com medo de levantar?"`.

O texto antigo não aparece em nenhum `.rpy`; como `rw_audio_cue` compara o texto exato, os dois cues já estavam inertes no jogo. Removi só essas duas entradas (106 → 104; o teste exige ≥ 55). A validação não foi enfraquecida: cada cue restante continua exigindo o texto literal no arquivo. O roteiro de Joice não foi tocado e nenhum cue novo foi inventado (as falas novas não são mais de aceite; um gesto para elas seria decisão de direção de áudio). `test_audio_local`: 7 OK.

**Atualização posterior**: as 34 âncoras de `tools.test_audio_npc_direction` foram corrigidas numa tarefa seguinte (só o número de linha de `source` em `audio_voice_cues.json` e `audio_sfx_cues.json`, texto e áudio idênticos; delta em `ancoras-audio-npc.patch`). O teste exige `arquivo:linha` exato e pode voltar a falhar se alguém inserir linhas nessas histórias.

## Testes e resultados (esta janela, 15h22–15h55)

CPU: `unittest` de campeonato (20), favores, integração, portas, avisos e `test_audio_local` (7), 91 testes em conjunto, e `test_full_catalog` (32): OK. Lint: limpo; 6.352 blocos, 384 menus, 134 telas (iguais ao baseline) e 565 imagens (563 + as 2 novas).

**Correção durante a janela**: a primeira versão registrava as imagens num `init python` condicional (`renpy.loadable`). Com os PNG presentes ele passou a rodar nos harnesses de CPU de outras suítes e quebrou `test_favores_integracao` e `test_favores_portas` (`NameError: Transform`). Troquei por `image` estático e tirei o guard `has_image` do seletor (a arte já existe) e o teste de fallback que dependia dele. Lint, CPU e as suítes do SDK abaixo foram repetidos sobre as fontes finais; as capturas listadas no fim foram tiradas antes dessa troca, com o mesmo fundo exibido (o código de seleção não mudou de comportamento).

Nova suíte `game/tests/fundo_seco_copa.rpy` (58/58 também na segunda rodada) (`testsuite fundo_seco_copa`, `enabled False`, como as outras de favores): **58 casos / 220 asserções, aprovados**.

- `mesa_seca_periodo_rota_e_exposicao`: 3 rotas × 11h/16h/19h × fonte normal/ampliada × Varal aberto, concluído com rodízio (3 folhas) e concluído com história (1 folha). Afirma que o fundo exibido é `copa_aterro_dia` ou `_noite`, que nenhum fundo do abrigo aparece, que `im_poi_bg` bate e que o áudio resolvido é `orla_parque` / `orla_noite`.
- `abrigo_do_varal_continua_como_antes`: 11h/19h × normal/ampliada; `favor_aterro` continua em `favor_aterro_abrigo_exposicao` de dia e `_noite` à noite, com a chuva do abrigo.

Regressão (suítes existentes; os resultados abaixo são da segunda rodada, sobre as fontes finais; a primeira, antes da simplificação do registro, deu os mesmos números):

| Suíte | Casos | Asserções | Resultado |
|---|---|---|---|
| `campeonato` | 28 | 207 | aprovada (igual ao baseline) |
| `corpos_favores` | 62 | 308 | aprovada (igual) |
| `corpos_favores_isolamento` | 11 | 36 | aprovada (igual) |
| `avatares_favores` | 16 | 79 | aprovada (igual) |
| `colega_jantar` (F1) | 12 | 70 | aprovada (igual) |
| `favores_portas` | 52 | 196 | aprovada |
| `favores_avisos_sala` | 10 | 32 | aprovada |
| `audio_local` | 10 | 25 | aprovada |
| `audio_favores` | 4 | 8 | aprovada |
| `cgs_favores_sete` | 96 | 504 | **1 falha** (abaixo) |
| `localidades_finais` | 11 | 16 | 10 falhas só de captura (abaixo); asserções 16/16 — **só na 1ª rodada, não repetida** |
| `audio_cenarios` | 19 | 55 | 4 falhas só de captura (abaixo); asserções 55/55 — **só na 1ª rodada, não repetida** |

Falhas, com causa:

1. `cgs_favores_sete::varal_noite_save_load_rollback`, linha 183 (`cg_ativa == "favor_varal_chuva_noite"` depois de `Rollback()`): o `Rollback` cai agora na fala "Se não couber hoje…", acrescentada por `07_varal.rpy` na integração dos corpos (três falas depois do `cg_retirar`), e a CG já saiu. É fixture desatualizada em relação a essa história. **Confirmado independente do F2**: repeti a suíte com os dois PNG secos fora da pasta e o resultado foi idêntico (95 passam, a mesma asserção falha). Não alterei o teste nem o Varal.
2. `localidades_finais` (10) e `audio_cenarios` (4: capturas `copa_*` do escritório): `RenpyTestScreenshotError: size mismatch` — o `screenshot` desses testes compara com capturas antigas do X (1866×1049 e 1731×973) e a janela atual é 2880×1620. Todas as asserções dessas suítes passam. Os arquivos antigos não foram sobrescritos. Não foram renovadas; são checks **históricos** de captura, não atuais.
3. Um `OSError` ao reabrir `copa_seca_startup_h11_aberto_maior.png` na primeira rodada de `fundo_seco_copa` (o arquivo existia); na rodada final, 58/58.

## O que a QA mostrou

Capturas inspecionadas: mesa de dia (rodízio), de noite (rodízio ampliado, história ampliada), Varal de dia e de noite ampliado.

- A mesa mostra o Aterro seco, sem poças, pingos nas palmeiras nem piso molhado; à noite, luzes quentes e chão fosco. O abrigo do Varal continua molhado, com a exposição.
- A camada da exposição (1, 2 ou 3 folhas, conforme a escolha) aparece nas mesmas posições na mesa e no abrigo.
- **Observação preexistente, não corrigida**: nas duas telas (`im_interior`) as folhas e as presilhas ficam acima da corda (folhas em y≈390–520 do canvas 1920×1080; corda desenhada em y≈580). É o mesmo deslocamento do abrigo antes de F2, porque a arte seca preservou a geometria. Ajustar `varal_exposicao_material` mexe no Varal e na mesa; fica para decisão do coordenador.
- Painéis do fundo seco estão vazios (sem os cartazes do `aterro_abrigo_exposicao`); a exposição só existe pela camada.

## Limites

Estados de entrada controlados, não campanha inteira. Áudio com o driver dummy: nenhuma audição; o binding foi conferido pelo resolvedor. Sem Web, sem build executável, sem Docker/WSL. Os 20 PNG finais da Copa e os 60 sprites: hashes conferidos pelo teste de CPU contra `arte/manifesto-final.json`; as suítes de corpos/avatares/colega acima seguem aprovadas.

## Snapshot corrente e baselines

`snapshot-f1-f2-corrente.json` (nesta pasta) registra o SHA-256 atual das fontes de F1 e F2, do áudio, da arte e das demais fontes que sustentam as provas de favores/corpos, ao lado do hash do baseline antigo quando existe. **Não substitui** `snapshot-final.json`, `fontes-sha256.txt`, `registros-sha256.txt` nem `qa-motor.md`: esses seguem como histórico do momento em que foram feitos, e descrevem a mesa no fundo molhado. As provas anteriores que dependem de `game/data/favores_mundo.rpy` ou `game/logic/favores_mundo.rpy` (as 62 de corpos, 11 de isolamento, 16 de avatares, 12 do colega, o F1 aprovado antes do F2) foram **repetidas** nesta janela, contra as fontes finais; as demais da lista acima também. Nenhuma prova foi renovada sem execução: as capturas de `localidades_finais` e `audio_cenarios` e a falha de `cgs_favores_sete` estão marcadas acima como não atuais.

## Evidências em X (responsável: esta sessão, até o coordenador mover ou apagar)

`X:/dev-tmp/requirements-whisper/f2/` (≈21 MB): `logs/` (lint, `fundo_seco.txt`, `_resumo.txt` e um log por suíte) e `capturas/seco/` com 7 capturas selecionadas.

| Arquivo | SHA-256 |
|---|---|
| `copa_seca_saude_h11_rodizio.png` | `2dd8f43b2fd047d2e3687b7c4f952377347e4b7b0ae746bbe201c07f81d3db0d` |
| `copa_seca_saude_h16_aberto.png` | `625121e2d62c42f459ec9c9fbb4b341fcfaaf9f478a4980373c4b72cb4af7616` |
| `copa_seca_saude_h19_rodizio_maior.png` | `63276514f339dacc3e2fdf6341460a181a26fdf6c487f8bfd7b92a5009883a37` |
| `copa_seca_startup_h19_historia.png` | `fcb0a27166807e8527d1f52f9a3be24bc11497ed8af7e926746d95687e1acda4` |
| `copa_seca_corporativo_h19_historia_maior.png` | `0388f3c6ca2d035107af0671b827ad925b73a14b25529ee6dd4989901424967f` |
| `abrigo_varal_h11.png` | `4f07fa03ff55125e074dde73d2fec092a1448103cb5a0f60afef1cbeac3a57bd` |
| `abrigo_varal_h19_maior.png` | `e5f59d1875e3825d86976b9be60a1c1d9b91993e39313e7cf841bfef042e26e1` |

Apaguei os meus saves (11 MB), as capturas de regressão e do teste sem arte (≈2 GB). Saves retidos de outras janelas não foram tocados. Sobras no repo (ignoradas pelo git): `log.txt`, `traceback.txt` (das falhas acima) e `.rpyc` gerados pelo SDK.

## Lista seletiva de F2

Ver `snapshot-f1-f2-corrente.json`, grupos `f2_*`: `game/data/favores_mundo.rpy`, `game/logic/favores_mundo.rpy`, `game/tests/fundo_seco_copa.rpy`, `tools/test_campeonato.py`, `tools/test_audio_local.py`, `game/data/audio_local.json`, `game/data/audio_voice_cues.json`, `docs/design/audio-ligacoes-cenarios.json`, `game/images/favores/bg/copa_aterro_dia.png`, `copa_aterro_noite.png`, `docs/arte/campeonato-2026-11-13/arte/fundo-seco/manifesto.json`, este documento e o snapshot. Os dois primeiros arquivos também levam as mudanças da integração dos sete e da Copa (lista seletiva anterior).
