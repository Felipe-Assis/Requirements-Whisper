# N3 fix1 — fila de `rw_notice` entre interações, rollback e load

Evidência da correção dos achados I1 e I2 do parecer `e8-audiovisual-ressalvas-fix-review-report.md` (escopo `f065f4f..0a26828`). Os logs e JSON pequenos ficam versionados aqui para revisão independente. Os caminhos da máquina aparecem como `<worktree>` e `<tmp>`.

- **Código corrigido:** `8a919ec` ("Mantém fila de avisos entre interações e após rollback"), sobre `0a26828`.
- **Blobs testados no GREEN** (iguais aos do commit `8a919ec`):
  - `game/logic/audio_local.rpy` `f196e18a`;
  - `game/tests/audio_local.rpy` `2188eb5c`;
  - `tools/test_audio_sfx_runtime.py` `fefc7ed3`;
  - `tools/test_audio_music_direction.py` `0af2f871`.
- **Produção no RED:** `0a26828:game/logic/audio_local.rpy` (blob `44a92a4e`).
- SDK Ren'Py 8.5.3.26051504, Python 3.12.7, Windows 11. Todos os savedirs ficaram fora do repositório.
- Nada foi ouvido. As sequências são o que `renpy.music.get_playing(channel="rw_notice")` informou, amostrado por `config.periodic_callbacks`.

## Contrato

- **I1:** todo `renpy.music.queue` do decisor passa `clear_queue=False`. No 8.5.3 o padrão (`clear_queue=True`) esvazia a fila, exceto o que foi enfileirado na mesma interação (`keep_queue`). Um aviso enfileirado em outra interação apagava o anterior.
- **I2:** o registro de avisos (`_rw_audio_notice_fila`, fora do save e do rollback) não tem mais início/fim estimados por relógio e duração de WAV.
  - Antes de cada decisão, o registro é conferido com `renpy.music.get_playing`: o que veio antes do som corrente sai, e canal parado esvazia o registro.
  - Rollback e load param os canais sem loop (`renpy/audio/audio.py`, `rollback()`), então um aviso desfeito não volta.
  - O load também limpa o registro em `rw_audio_after_load`.
- **Fade:** logo depois de `play()`, durante `config.fadeout_audio` (0,016 s), o SDK ainda informa o som cortado. O decisor guarda qual som cortou (`_rw_audio_notice_cortado`) e não confunde esse som com o canal ter andado. A sonda `logo_apos_play` em `green/n3_mesmo_passo.json` registra esse comportamento no SDK real: `fb_registro.wav` logo após o `play()` de `favor_complete`.
- **Mantidos:**
  - prioridade maior toca já;
  - ganhos não iniciados voltam em ordem;
  - o interrompido volta só se perdeu para prioridade maior;
  - par não se repete;
  - prioridade 1 é descartável;
  - rajada de 0,22 s e dedup de 1 s por evento e linha;
  - silêncio em skip e rollback (`rw_audio_allowed`);
  - mudo (o SDK para o canal; o registro esvazia).

  O tempo do jogo não é tocado. `voice_variants_ativas` continua `false`.

## RED (produção `0a26828`)

| Prova | Resultado |
|---|---|
| `red/python.txt`: SDK falso com semântica real (`CanalFalso`: `clear_queue`/`keep_queue`, `play` esvazia, rollback para) | 15 testes, **2 falhas**: `test_fila_sobrevive_a_interacoes_separadas`, `test_rollback_nao_ressuscita_aviso_desfeito_e_preserva_o_novo` |
| `red/sdk-audio_reacoes.txt` + `red/n3_*.json`: SDK real | 13 passed, **2 failed** (`n3_fila_sobrevive_a_interacoes_separadas`, `n3_rollback_nao_ressuscita_aviso_desfeito`) |
| `red/n3_interacoes_separadas.json` | tocou `fb_adequado`, `contact_unlocked`: a **conquista sumiu** |
| `red/n3_rollback.json` | depois do rollback (marca 1): `fb_adequado`, `achievement_unlocked`, `contact_unlocked`: a **conquista desfeita voltou** |

Os casos `n3_load` e `n3_preempcoes_repetidas` passaram no RED. O load já era limpo em `0a26828`; as preempções aconteceram dentro da mesma interação de cada `play()`.

**Reprodução a partir de fontes versionadas.**
- `red/fontes/*.txt` são os testes da fase RED, reconstruídos por `scripts/reconstruir_red.py.txt`, que inverte as trocas de `scripts/testes_green.py.txt`. A única diferença para o arquivo usado no RED original é a palavra de um comentário.
- Com eles e a produção de `0a26828`:
  - `red/python-reproducao.txt` dá os mesmos veredictos do RED original;
  - `red/sdk-reproducao/` foi rodado num worktree destacado de `0a26828`, com o teste reconstruído (2 failed, mesmas linhas).
  - Os JSON de rollback, mesma interação e interações separadas são byte a byte iguais aos do RED original.

## GREEN (`8a919ec`)

| Prova | Resultado |
|---|---|
| `green/python-n3.txt` (`test_audio_sfx_runtime` + `test_audio_music_direction`) | 30 OK |
| `green/mutacao-fade.txt`: tira a guarda do som cortado | `test_dois_avisos_no_mesmo_passo_durante_o_fade_do_cortado` **falha**; arquivo restaurado com hash igual |
| `green/python-regressao.txt` (11 módulos de áudio, emotes, localização) | 93 OK |
| `green/sdk-audio_reacoes.txt` | **16/16** |
| `green/sdk-audio_local.txt` | 10/10 |
| `green/sdk-emotes_personagens.txt` (N2, sem mudança) | 27/27 |
| `green/lint.txt` | sem erro/aviso |

Sequências observadas no SDK real (`green/n3_*.json`):

| Caso | Tocou (sem lacunas) |
|---|---|
| interações separadas (4 tocando; 3 e 2 em interações novas) | `fb_adequado`, `achievement_unlocked`, `contact_unlocked` |
| mesma interação | `fb_adequado`, `achievement_unlocked`, `contact_unlocked` |
| preempções repetidas | `achievement_unlocked`, `fb_adequado`, `achievement_unlocked`, `fb_adequado`, `achievement_unlocked`, `contact_unlocked` |
| dois avisos no mesmo passo durante o fade | `fb_registro`, `fb_adequado`, `favor_complete`, `fb_registro`, `achievement_unlocked` |
| rollback e outro caminho | depois da marca: `contact_unlocked`, `fb_adequado`, `contact_unlocked` (sem a conquista desfeita) |
| load e outro caminho | depois da marca: `contact_unlocked`, `fb_adequado`, `contact_unlocked` |

## Limites

- **Arquivo repetido no registro:** se o mesmo arquivo está duas vezes no registro, o sincronizador assume a primeira ocorrência. No pior caso um ganho toca de novo, mas não some.
- **Som cortado que volta:** se o som cortado volta à fila e toca enquanto ainda é o "cortado" registrado (nenhum aviso novo no meio), o registro só avança no próximo som diferente. Um aviso novo de prioridade menor espera no fim da fila em vez de cortar.
- **Escopo da amostragem:** a amostragem prova a sequência de arquivos no canal, não a audição, a mixagem real nem o fade em si.

## Hashes (sha256, LF)

| Arquivo | sha256 |
|---|---|
| `red/python.txt` | `433f19e5baff910f52fca9a16e966d14697e08fed8917ee4f3248263c80d5a9b` |
| `red/python-reproducao.txt` | `adf0860caaad263952962714335460109acc94f8e50a6a7ce746c39ccb6dd134` |
| `red/sdk-audio_reacoes.txt` | `b13345a4a341e1d33ac5b23baf4141772e8349b6fb558228e1e01d5f1446d044` |
| `red/sdk-reproducao/sdk-audio_reacoes.txt` | `2d86d5614feb7dc69d860e6cbc5ef92e28be5ee7f1aeaf74592efb65b5933c5c` |
| `red/fontes/test_audio_sfx_runtime.py.txt` | `d064764089cf206bf511c02dfc3b8ff8c6f732b1d09083738f0b25bfeb3572bb` |
| `red/fontes/audio_local_testes.rpy.txt` | `00a3d1dd6c1d1e6e720f76334c37057ecc627a569bde584f3408d6231e88aecb` |
| `green/python-n3.txt` | `dc4a7516443421a83803fdbb52515b9d49e7c3e159fcbd928bb50fac3864fec7` |
| `green/python-regressao.txt` | `6da98a62845de242016486c2c5688bd9df33ef2a561d5e9703b6bf3f6ffefe02` |
| `green/mutacao-fade.txt` | `bbf7f512ef4b0f17e8a42cda4810da274c819c7f0a01ffb923d5cdf9c030303f` |
| `green/sdk-audio_reacoes.txt` | `71921ceb5d03148dacdc076292f36fcab73b6d4b63449aec44bbb884c356e61d` |
| `green/sdk-audio_local.txt` | `d515b11e7332f90f2c3618b8e014d61dcfd118ef53eada1d08dce28865a53a8d` |
| `green/sdk-emotes_personagens.txt` | `261c7a609a6744e2af3bea2681d03c1f9f04b39d44025546a90a771a810715c2` |
| `green/lint.txt` | `7a376a964354ff57438878dd42b72a410e72ec4ff43c0834c42c41fc8d00d937` |
| `scripts/testes_green.py.txt` | `3919853d671b2eceabec205af43e16675ae53c0566d19f9530078759a73468ff` |
| `scripts/reconstruir_red.py.txt` | `b5a86a93c63f6dba9012fb5aa58db27581da98ece95ae6c54e972b272489f89d` |
| `scripts/mutacao_fade.py.txt` | `d8cc447c3a76003a674f093672f877a2c1446fe88bca0f0368a29449068200c6` |
| `red/n3_interacoes_separadas.json` | `0a9f5f594b18f03a39fc9570f0249b0071dfda5721828b3f5456f0c760b1da16` |
| `red/n3_load.json` | `178de0b888154d36b9e461b4b893e71f8d93787a634eb593088fad9bf5236d32` |
| `red/n3_mesma_interacao.json` | `979b983cbc622b0912a826869c486f7f4a8cae1315581606349df882fc205d85` |
| `red/n3_preempcoes_repetidas.json` | `95573c678b271132290cbb0bd670a03207a83e030646db372660acb506fd7777` |
| `red/n3_rollback.json` | `8eae3531f2475f3ed0ac9d399d57972a7fd84c0f83c23e76bda56de110e51d34` |
| `red/sdk-reproducao/n3_interacoes_separadas.json` | `0a9f5f594b18f03a39fc9570f0249b0071dfda5721828b3f5456f0c760b1da16` |
| `red/sdk-reproducao/n3_load.json` | `66d5456541db41b96c5dd3662622962aa1fee7dbf1fe1fb6116d57d2cc0cad45` |
| `red/sdk-reproducao/n3_mesma_interacao.json` | `979b983cbc622b0912a826869c486f7f4a8cae1315581606349df882fc205d85` |
| `red/sdk-reproducao/n3_preempcoes_repetidas.json` | `5dc7798bd4841a6932bf344451ded3b5ccefd478abe9d3d37af9c26aea24b48e` |
| `red/sdk-reproducao/n3_rollback.json` | `8eae3531f2475f3ed0ac9d399d57972a7fd84c0f83c23e76bda56de110e51d34` |
| `green/n3_interacoes_separadas.json` | `2e991cab1d86cb9d6fbfff28c858cdd9493fa83b94bd382f1c2ab627ae7e21b9` |
| `green/n3_load.json` | `7efea64813f24af9b1b53a7fc22a6919dea0ec5bcd89bb9fc0d69572de96d3af` |
| `green/n3_mesma_interacao.json` | `de4a30a3496cd650d6286765d3b65bfad201a360537910e98211590e3289a595` |
| `green/n3_mesmo_passo.json` | `81a96d9c05a341fde7f9b725e0878b9748ffeab673c404704e944fdd3a1918ae` |
| `green/n3_preempcoes_repetidas.json` | `2d4eb1a60efcf2f293f7db7aad06e95dd6081f61e88807efcf3cd0386d65eadc` |
| `green/n3_rollback.json` | `93c50187414266d8cecc48eca58088bcaa0abed5f29e996a6703905bc7cba228` |
