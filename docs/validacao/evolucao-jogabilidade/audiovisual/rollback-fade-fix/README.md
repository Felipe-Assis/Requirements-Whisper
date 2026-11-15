# Rollback com fade em `rw_notice`: limpeza do registro de apresentação

Correção do defeito intermitente do rollback em N3, registrado em `cb01735` e `98b38f8` (3 de 9 execuções). Ao começar uma interação em rollback, o registro de avisos é esquecido, como já acontecia no load. Os caminhos da máquina aparecem como `<worktree>`/`<tmp>`. Nada foi ouvido: as provas são o que `renpy.music.get_playing(channel="rw_notice")`, o registro do decisor e `RW_AUDIO_LOG` informaram.

## Fontes

| Fase | Produção `game/logic/audio_local.rpy` | Testes |
|---|---|---|
| RED | `75a1991` (merge da `main` `98b38f8` sobre `cb01735`), blob `f196e18a`, igual ao integrado `d2180f3` | blobs de `74aa276`: `game/tests/audio_local.rpy` `35d64627` e `tools/test_audio_sfx_runtime.py` `8c2e5f5d` (não mudaram depois do RED) |
| GREEN | `74aa276`, blob `d9b324c6` | os mesmos, mais `tools/test_audio_music_direction.py` `2241375c` (o harness recebeu os globais que a limpeza zera) |

SDK Ren'Py 8.5.3.26051504. Os savedirs ficaram fora do repositório. Os casos do SDK rodaram um a um, com o seletor dirigido `audio_reacoes::<caso>`, e não como a suíte inteira.

## Contrato da correção

- `_rw_audio_notice_limpar()` esquece só a apresentação de `rw_notice`:
  - o registro de avisos;
  - o som cortado;
  - a rajada de 0,22 s (`_rw_audio_ui_time`/`_rw_audio_ui_priority`);
  - a repetição de 1 s de `rw_audio_feedback`.
- `rw_audio_after_load` passa a usar esse helper. O resto do load não mudou.
- `config.interact_callbacks` recebe `_rw_audio_notice_ao_interagir`, que chama a limpeza quando `renpy.in_rollback()` é verdadeiro. A API foi conferida no SDK local: `renpy/display/core.py` chama `config.interact_callbacks` ao começar cada interação, e `renpy/exports/rollbackexports.py` define `in_rollback` como `log.in_rollback() or game.after_rollback`.
- **O que não muda:**
  - não há `default`, save, canal nem SDK novo;
  - estado do jogador, música e `voice_variants_ativas` (`false`) intactos;
  - nenhum som novo, nada fora do rollback ou do load;
  - durante o rollback o decisor já fica mudo (`rw_audio_allowed`), então a limpeza não descarta aviso que pudesse tocar.
- **Por que zerar a rajada:**
  - logo depois do rollback, o primeiro aviso novo toca na hora (`ui`), em vez de esperar atrás do som antigo (`ui_queued`);
  - a partir daí, a guarda do som cortado já cobre o fade do antigo;
  - a mutação que mantém a rajada derruba os dois testes falsos.

## Fixture com janela de fade controlada

Nos casos `n3_rollback_com_fade_aberto` e `n3_load_com_fade_aberto`, `rw_n3_fade_abrir(3.0)` aumenta `config.fadeout_audio` só durante o rollback ou o load, e `rw_n3_fade_fechar()` restaura o valor logo depois. O `after testcase` também restaura se o caso falhar.

A precondição é afirmada: no instante em que o contato chega, o SDK ainda informa a conquista desfeita (sonda `no_contato`).

**Afirmações:**
- nenhuma decisão toca ou reenfileira a conquista depois da marca;
- o registro depois do resultado é `fb_adequado`, `contact_unlocked`;
- o canal, depois da amostra inicial do som antigo, termina em `fb_adequado`, `contact_unlocked`.

Não há pausa até o fade acabar, nem asserção de canal descartada. Nos casos antigos de rollback e load, a amostra do fade anterior passou a ser separada da reemissão real: decisões, mais o canal depois do antigo.

## RED (produção `75a1991`)

| Prova | Resultado |
|---|---|
| `red/python.txt`: SDK falso (rollback com fade; load com contato na rajada) | 18 testes, **2 falhas** |
| `red/python-reproducao.txt`: testes de `74aa276` + `git show 75a1991:game/logic/audio_local.rpy` | mesmos veredictos |
| `red/sdk-n3_rollback_com_fade_aberto.txt` | **failed**: `rw_n3_sem_desfeito`. No contato o SDK informava a conquista; contato `ui_queued`; `notice_requeued ['achievement_unlocked', 'contact_unlocked']`; registro depois do resultado `fb_adequado, achievement, contact`; canal `fb_adequado`, **`achievement_unlocked`**, `contact_unlocked` |
| `red/sdk-n3_rollback_nao_ressuscita_aviso_desfeito.txt` (caso antigo, janela natural aberta nesta execução) | **failed**, mesma reemissão |
| `red/sdk-n3_load_com_fade_aberto.txt` | passed. O load já limpava o registro; no SDK real o contato não caiu na rajada. A perda pela rajada aparece no SDK falso, com load imediato |
| mudo, skip, load antigo | passed |

## GREEN (`74aa276`)

| Prova | Resultado |
|---|---|
| `green/python.txt` (`test_audio_sfx_runtime` + `test_audio_music_direction`) | **32 OK** |
| `green/mutacoes.txt`: sem limpeza no rollback | rollback com fade **falha** |
| `green/mutacoes.txt`: limpeza sem zerar a rajada | os dois testes novos **falham**; produção restaurada com hash igual |
| `green/r1`, casos dirigidos | `n3_rollback_com_fade_aberto`, `n3_load_com_fade_aberto`, `n3_rollback_nao_ressuscita_aviso_desfeito`, `n3_load_nao_ressuscita_aviso_desfeito`, `n3_mudo_nao_ressuscita_aviso_e_preserva_ganho_novo` e `feedback_tem_dono_prioridade_e_skip`: **6/6** |
| `green/r2`, `green/r3` | os dois casos de rollback, **2/2** em cada rodada |
| `green/lint.txt` | sem erro/aviso |

**Rollback com fade (GREEN):**
- no contato, o SDK ainda informava a conquista;
- o contato foi decidido `ui` (tocou na hora);
- só ele foi reenfileirado: `notice_requeued ['contact_unlocked']`;
- registro depois do resultado: `fb_adequado, contact`;
- canal: `fb_adequado`, `contact_unlocked`, sem a conquista.

O caso antigo de rollback tinha a janela natural aberta em r1 (conquista informada no contato) e passou.

## Limites

- A janela natural do SDK depois do rollback varia (cerca de 0,2 s nas medições anteriores). A fixture a alarga para torná-la reproduzível, sem mudar o que o decisor faz.
- A rajada e a repetição de antes do rollback ou load não seguram avisos novos depois dele. Um aviso legítimo repetido logo depois do load toca de novo.

## Brutos e whitespace

Os logs do SDK são cópias brutas, só com os caminhos substituídos. Espaços no fim da linha e a linha final em branco vêm do rpytest e foram mantidos para não alterar os hashes. As evidências anteriores não foram tocadas. O `git diff --check` de `game/` e `tools/` está limpo.

## Hashes (sha256, LF)

| Arquivo | sha256 |
|---|---|
| `red/n3_load.json` | `887833105b02c16e0ac9e938ece387ba048a0919813ce3f5383cbe589514de76` |
| `red/n3_load_fade.json` | `9967b10005cd92ecf734387fdb30d9701b1b161289a931db9dfc5b13d5d05b31` |
| `red/n3_mudo.json` | `d23679d3b514d465a315713df91fed744dea9be33841d40c1fb8c8d3b452709d` |
| `red/n3_rollback.json` | `8b0213c004c77bcd89fc6ee197e158943cc47fb3597c63771df869ee8852b578` |
| `red/n3_rollback_fade.json` | `c4f5eb5e81e42ef01112221f6e3239a30bd4b93cded14c257f526fb8dc86a8f3` |
| `red/python-reproducao.txt` | `227cc9542f61e92f6c7f10d1aefd60acc815ae5643d7dbdffa54b2f7ed113b2a` |
| `red/python.txt` | `e2ca42d8d1c3ea93625db024538066029059d209a4e5d6618dde6de3a8d78b02` |
| `red/sdk-feedback_tem_dono_prioridade_e_skip.txt` | `b1b9028d4bd95c90a18da98c76afa1120c4339e570616b8a14a8a239acaf0b39` |
| `red/sdk-n3_load_com_fade_aberto.txt` | `33222d95106141aaf09cc6d12ea7056db9aa17738b19239b003f36a47b08c906` |
| `red/sdk-n3_load_nao_ressuscita_aviso_desfeito.txt` | `b2e5c3aa1f56e978663f06bcfa41f0ede05291dd0249906f9ef26edcd7cc0e48` |
| `red/sdk-n3_mudo_nao_ressuscita_aviso_e_preserva_ganho_novo.txt` | `a38b4ff287779f907e9f601e002053317e66213e206f9506b0b5d161fd1b19ee` |
| `red/sdk-n3_rollback_com_fade_aberto.txt` | `b740aab9d008df8d141642e1f65be0c1819ea94bbff02dd79c3cb6c6fe6c28f2` |
| `red/sdk-n3_rollback_nao_ressuscita_aviso_desfeito.txt` | `aa632f7ad832b1fc15df60caf9faf2b3afaeb5d05c970e4dc5f5ff4ca1e69a05` |
| `green/lint.txt` | `7d6cc4657de9a2d9e2f77327756cbec79b4aa824c424a2586987eb77e2dc799d` |
| `green/mutacoes.txt` | `7c37489b291e4863d0d483d36f6fe769f8ef90ed23a67296c3c412af5a897dab` |
| `green/python.txt` | `cc138ce77c6da5c0c1cd87275036c183e5c17a360bd2c9500da6f70eec840a29` |
| `green/r1/n3_load.json` | `619a8250b69fa828aa18bd4fa8bb35950d9730426bed0020de5dcc1d9e9f7381` |
| `green/r1/n3_load_fade.json` | `9953753301493fae1f02d1bf947a1fa6e078b02814f167b162ff0335e7e4ce95` |
| `green/r1/n3_mudo.json` | `0040f7bb74803c2d23fd7f0492c03cc6bcc4fc4968bd6ed6d9fa2bf22f35577d` |
| `green/r1/n3_rollback.json` | `f688e768d2084c9771286d7b8297fec7924a8a9d75ca987bc10248396a172dd7` |
| `green/r1/n3_rollback_fade.json` | `fa0fe619f1a09780e5519465d5d0ce24ed46518fbd79d78de63a082187a28d5f` |
| `green/r1/sdk-feedback_tem_dono_prioridade_e_skip.txt` | `f1b106c0ad2217b0a5b37270fbae2310268dfd43ccfef56248732290aacc285c` |
| `green/r1/sdk-n3_load_com_fade_aberto.txt` | `fda82204f4e91d50c8d22a03a0766adb7e80860a8cdf2eb38a2168af8c7868a6` |
| `green/r1/sdk-n3_load_nao_ressuscita_aviso_desfeito.txt` | `d76c566627c39cbe889c8f54bb82cbe6d51cf152cc7cc83d05a784d7e1d77e6a` |
| `green/r1/sdk-n3_mudo_nao_ressuscita_aviso_e_preserva_ganho_novo.txt` | `ab61d8b1c4606fc23799b1aa71ce1eedf8052d4f4be8e283f93c1b91c062e49f` |
| `green/r1/sdk-n3_rollback_com_fade_aberto.txt` | `e59a60c777f98c72313dd6a7db748fa5445ee31c7c44a81300ee5c7533eb7d3f` |
| `green/r1/sdk-n3_rollback_nao_ressuscita_aviso_desfeito.txt` | `b37138ddf3baba602f4f16ff8d978c45d8ebc21f5da4a52cd05a83299bf65c89` |
| `green/r2/n3_rollback.json` | `af827bd98fcf25a708611b6f68c40643f9ad15423234f9a9f8b93a0de96a5824` |
| `green/r2/n3_rollback_fade.json` | `5c4727e30bb14882026a8ac3719decebb5e5100002b673838fa519ae744298ef` |
| `green/r2/sdk-n3_rollback_com_fade_aberto.txt` | `12266440ea3d3878293f43435fdb33e8779747e6993de57a2e50fec1135f63e2` |
| `green/r2/sdk-n3_rollback_nao_ressuscita_aviso_desfeito.txt` | `943ff7ba26bf3cdc0f6847671234efbf13396204e90ca2404325416ec510bad2` |
| `green/r3/n3_rollback.json` | `0399d1aa0b50077d3ab8a0803fa74a3ae6bf3b7d17aebffd16eaf81fedcd0f54` |
| `green/r3/n3_rollback_fade.json` | `279efe5088b25b22ee84fcf75fe8cd35934f63ed21880ff5fcf369244b7a56c3` |
| `green/r3/sdk-n3_rollback_com_fade_aberto.txt` | `dda66ea2f39aa50c51a1dfb307ac823b7996ce2c83d3801826063ea737b81177` |
| `green/r3/sdk-n3_rollback_nao_ressuscita_aviso_desfeito.txt` | `e8c265fc309527200f08802e296a0e150e4a3eb40eadb2522451e9a60de8d419` |
| `scripts/testes_fade.py.txt` | `fd1df9634437269bcee9012f5cebc77f31bc32487c6754e4a6b8ad9c917437a0` |
| `scripts/producao.py.txt` | `d9696e3a3592043382a61f6a3182a7d36b7d92f57722411ca4b3f0be74c64df7` |
| `scripts/mutacoes.py.txt` | `24dcbabdd85548f52b7062eea75936f81d58e763824c12401dff0faf61f4a205` |
