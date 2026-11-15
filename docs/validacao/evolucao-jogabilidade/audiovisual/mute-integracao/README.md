# Mudo do sfx e fila de `rw_notice`, na main integrada

Caso novo `n3_mudo_nao_ressuscita_aviso_e_preserva_ganho_novo`, na suíte `audio_reacoes` de `game/tests/audio_local.rpy`. Ele cobre a transição de mudo com o sincronizador de `8a919ec`.

- **Base:** `main` `d2180f3`, com a produção sem mudança: `game/logic/audio_local.rpy` é o blob `f196e18a`, o mesmo de `8a919ec`.
- **Ambiente:** SDK Ren'Py 8.5.3.26051504. Todos os savedirs ficaram fora do repositório.
- **Caminhos:** os da máquina aparecem como `<worktree>` e `<tmp>`.
- **Escopo da prova:** nada foi ouvido. A prova é o que `renpy.music.get_playing(channel="rw_notice")` e o registro de decisões (`RW_AUDIO_LOG`) informaram.

## API conferida no SDK local

- `rw_notice` é registrado com `mixer="sfx"` e o `stop_on_mute=True` padrão (`renpy/audio/audio.py`, `register_channel`).
- Com o mixer no mudo, `Channel.periodic` usa `force_stop`: para o som e esvazia a fila do canal.
- O mudo é ligado e desligado pela preferência existente, `_preferences.set_mute("sfx", ...)` / `get_mute` (`renpy/preferences.py`). Não há SDK falso nem estado novo.

## Caso de mudo

Label `rw_n3_mudo`, em interações separadas:
1. resultado (4) tocando e conquista (3) na fila;
2. `set_mute("sfx", True)` → o canal fica vazio;
3. contato (2) chega no mudo → o canal continua vazio;
4. o mudo volta ao valor original → o canal continua vazio, nada ressuscita;
5. registro (2) novo, depois resultado (4) novo.

**Asserções:**
- canal `None` nos três pontos;
- depois da marca não aparecem a conquista nem o contato;
- a sequência a partir do resultado novo é `fb_adequado`, `fb_registro` (o registro cortado volta);
- o registro novo foi decidido como `feedback` e não como `feedback_queued`, ou seja, nenhum aviso antigo do registro o fez esperar;
- `get_mute("sfx")`, `volumes`, `mute`, `skip_unseen`, `skip_after_choices` e `config.skipping` iguais aos de antes;
- `after testcase` devolve o mudo original se o caso falhar no meio.

**Resultado:** passou nas **9 de 9** execuções. Em todas, a decisão de reenfileirar foi só `['registro']`.

O JSON registra `registro_ao_desmutar = 1`: ao desmutar, o registro ainda guarda a entrada do contato que tocou no mudo. Ela sai na decisão seguinte, porque o canal está vazio. Por isso o registro novo tocou na hora e nada antigo voltou.

## Achado nos casos N3 já existentes: rollback intermitente

As mesmas execuções mostram falha **intermitente** em `n3_rollback_nao_ressuscita_aviso_desfeito` (execuções 01, 02 e 07) e em `n3_load_nao_ressuscita_aviso_desfeito` (01 e 07). As sondas de teste (`rw_n3_sondar`, a partir da execução 04) registram o que o SDK informa na marca, depois do rollback ou load, e no instante em que o contato chega:

| Exec. | Casos | Falhas | mudo: reenfileirado | rollback: reenfileirado [sondas] | load: reenfileirado [sondas] |
|---|---|---|---|---|---|
| 01 | 15 passed | 2 failed | ["['registro']"] | ["['achievement_unlocked', 'contact_unlocked']"] | ["['contact_unlocked']"] |
| 02 | 16 passed | 1 failed | ["['registro']"] | ["['achievement_unlocked', 'contact_unlocked']"] | ["['contact_unlocked']"] |
| 03 | 17 passed | 0 failed | ["['registro']"] | ["['contact_unlocked']"] | ["['contact_unlocked']"] |
| 04 | 17 passed | 0 failed | ["['registro']"] [('marca', None)] | ["['contact_unlocked']"] [('marca', None), ('no_contato', None)] | ["['contact_unlocked']"] [('marca', 'achievement_unlocked.wav'), ('no_contato', 'achievement_unlocked.wav')] |
| 05 | 17 passed | 0 failed | ["['registro']"] [('marca', None)] | ["['contact_unlocked']"] [('marca', None), ('no_contato', None)] | ["['contact_unlocked']"] [('marca', None), ('no_contato', None)] |
| 06 | 17 passed | 0 failed | ["['registro']"] [('marca', None)] | ["['contact_unlocked']"] [('marca', 'achievement_unlocked.wav'), ('no_contato', 'achievement_unlocked.wav')] | ["['contact_unlocked']"] [('marca', 'achievement_unlocked.wav'), ('no_contato', None)] |
| 07 | 15 passed | 2 failed | ["['registro']"] [('marca', None)] | ["['achievement_unlocked', 'contact_unlocked']"] [('marca', 'achievement_unlocked.wav'), ('no_contato', 'achievement_unlocked.wav')] | ["['contact_unlocked']"] [('marca', 'achievement_unlocked.wav'), ('no_contato', 'achievement_unlocked.wav')] |
| 08 | 17 passed | 0 failed | ["['registro']"] [('marca', None)] | ["['contact_unlocked']"] [('marca', None), ('no_contato', None)] | ["['contact_unlocked']"] [('marca', 'achievement_unlocked.wav'), ('no_contato', 'achievement_unlocked.wav')] |
| 09 | 17 passed | 0 failed | ["['registro']"] [('marca', None)] | ["['contact_unlocked']"] [('marca', 'achievement_unlocked.wav'), ('no_contato', 'achievement_unlocked.wav')] | ["['contact_unlocked']"] [('marca', 'achievement_unlocked.wav'), ('no_contato', None)] |

**Causa no rollback.** `audio.rollback()` chama `fadeout(config.fadeout_audio)` nos canais sem loop, mas `get_playing("rw_notice")` continuou informando a conquista desfeita depois do rollback. Isso aconteceu na marca e no contato nas execuções 06, 07 e 09; nas demais (04, 05, 08), o SDK já informava `None`. No load, a sonda da marca também a informou em 04, 06, 07, 08 e 09.
- **Mecanismo:** o contato chega com a conquista ainda informada. O sincronizador a mantém como som corrente, e o contato espera atrás dela (`ui_queued`).
- **Quando falha:** se a conquista ainda é informada quando o resultado (4) chega, ela entra como "interrompida por prioridade maior" e volta: execução 07, `notice_requeued ['achievement_unlocked', 'contact_unlocked']`.
- **Quando passa:** se a conquista já saiu do canal, o resultado reenfileira só o contato.

A janela é de décimos de segundo depois do rollback (sondas a 0,218–0,219 s do ponto anterior ao rollback) e depende de quando o SDK tira o som. O teste dirigido clica no menu nesse intervalo; um jogador dificilmente clica tão rápido, mas o efeito é concreto.

**Load.** O decisor fica correto: só o contato volta, porque `rw_audio_after_load` limpa o registro. As falhas 01 e 07 vêm da asserção sobre o canal, porque o SDK ainda informa a conquista desfeita logo depois do load, antes de o contato a cortar.

**Proposta mínima, não aplicada** (pedido: não alterar a produção sem decisão). Limpar o registro, e o som cortado, quando uma interação começa em rollback, como já se faz no load. Por exemplo:

```python
config.interact_callbacks.append(lambda: renpy.in_rollback() and (_rw_audio_notice_fila.clear(), _rw_audio_notice_cortado.__setitem__(0, None)))
```

- Não cria estado de save.
- Durante o rollback o decisor está mudo (`rw_audio_allowed`), então a limpeza não descarta nada que possa tocar.
- Um teste de rollback sem a janela (asserção nas decisões, não na amostra do canal) cobriria isso de forma determinística.

Para o load, ajustar a asserção para as decisões (`notice_requeued` sem a conquista) e o canal depois do contato, em vez da amostra logo após o load. Nada disso foi aplicado aqui.

## Versões do teste por execução

- 01–03: só o caso de mudo (`scripts/teste_mudo.py.txt`).
- 04–07: mais as sondas `antes_do_rollback`, `marca` e `no_contato` (`scripts/sonda_rollback.py.txt`).
- 08–09: mais a sonda em cada troca do canal (`troca`). Esta é a versão do commit.

As sondas só leem o estado; as asserções são as mesmas em todas as versões.

## Brutos e whitespace

Os logs do SDK são cópias brutas, só com os caminhos substituídos: `git diff --check` aponta espaço no fim da linha e a linha final em branco que o próprio rpytest escreve. Mantive como está, de propósito, para não alterar o conteúdo nem os hashes. O código (`game/`, `tools/`) passa limpo no `--check`.

## Hashes (sha256, LF)

| Arquivo | sha256 |
|---|---|
| `lint.txt` | `1888e9a3b93c415223f34ec1bb549d7a9b50973c8a2face24bf19152f484fb5c` |
| `scripts/teste_mudo.py.txt` | `2e7d297d777191b5774c78b614599abc74cad110b5a2d4adc0bc9ad64f0527a5` |
| `scripts/sonda_rollback.py.txt` | `eca205b1c0fa55a8b1a075a7b30323f4964f3b2c4d4d55f95ef98c04b0fb6cf2` |
| `execucoes/01/sdk-audio_reacoes.txt` | `b377e29ee9cea4d21e24efdb02e37b1169df5b3c9d34a225259b9e3c84bd8173` |
| `execucoes/01/n3_mudo.json` | `0ea90ca4637ec34b6d9253e9b72869b62c0fc1e9862e632cbf5ebc8d9502dd60` |
| `execucoes/01/n3_rollback.json` | `fcafa0febc3221b8130a6c7ac44a7477ecb3dc4fce401edeec3f9b1dc2aafa16` |
| `execucoes/01/n3_load.json` | `b09a9c8a307ba799a42d35d4b28de5632f622fee410a5ec226db344ee83f590c` |
| `execucoes/02/sdk-audio_reacoes.txt` | `fd63eb823272e572bc32b490b9ba982881cda09db997f6495cc45226150df9af` |
| `execucoes/02/n3_mudo.json` | `0ea90ca4637ec34b6d9253e9b72869b62c0fc1e9862e632cbf5ebc8d9502dd60` |
| `execucoes/02/n3_rollback.json` | `3a6945506338f515f76e712a06ca860eaa2f6441a597f0da0babe1b9697641bb` |
| `execucoes/02/n3_load.json` | `c124fc4cf045a9220adfcafc35ffc97723e5b69f89c471c53002989671a045ea` |
| `execucoes/03/sdk-audio_reacoes.txt` | `90de011a92bfae4e2ee24aff5fbb969502680f2cdd8b50334e6062faee88be9a` |
| `execucoes/03/n3_mudo.json` | `0ea90ca4637ec34b6d9253e9b72869b62c0fc1e9862e632cbf5ebc8d9502dd60` |
| `execucoes/03/n3_rollback.json` | `21be8616ea33d2db7831e2407e60937a984d1e9583a68aecea800518b9b0a1d5` |
| `execucoes/03/n3_load.json` | `af2f0d329fc87e778f4c9b09fed8343ef5c31a7d09c2d90f37390e8e3eeebb3c` |
| `execucoes/04/sdk-audio_reacoes.txt` | `78f28c125bc18e555bb15d971df092865c5cc6fdc58de6ec093317ca761a463f` |
| `execucoes/04/n3_mudo.json` | `e5c1eedee4d9ed2ddc64e25f8acabb65d3057d84a6d0bd2f6f11f316dc8070c2` |
| `execucoes/04/n3_rollback.json` | `65dffc998b8d3877c1c083d183ab0f2c6f9b194c8e076dcc60a1157c80940c11` |
| `execucoes/04/n3_load.json` | `190aee8b9fce90a3b4a99d8672407b3707ae9b883bbe3e5c38a629f03081af82` |
| `execucoes/05/sdk-audio_reacoes.txt` | `7e4b1f9c35c5bf36251008be628d21187e045232e62c5fcf732c139a1cc6245a` |
| `execucoes/05/n3_mudo.json` | `e5c1eedee4d9ed2ddc64e25f8acabb65d3057d84a6d0bd2f6f11f316dc8070c2` |
| `execucoes/05/n3_rollback.json` | `4bd73013bfce7bedebab4a957593d339499edbe2ef6d9a64c3d2273a95ab711f` |
| `execucoes/05/n3_load.json` | `9aadb6574da857ed83a54bb2e6b45a15a74bc7fd10a9d5460428c45cbf4cf617` |
| `execucoes/06/sdk-audio_reacoes.txt` | `bae37a09fe516c2252a8d1e51c9a6e72f3a6a02cb9756028ef7190ba7cc8346e` |
| `execucoes/06/n3_mudo.json` | `63b95bfe00d0c35e25b6b2d614030e8b9292b2690a848555742025d95a69510a` |
| `execucoes/06/n3_rollback.json` | `8125b020094b5f2c5b5cf6cb19d71d92035a715ef8a263aa2a76906fd277a2ff` |
| `execucoes/06/n3_load.json` | `1714c54d38b624b2e7a78921c0fdd4b6f65e312a6025cb0d09a0e20a10bf6bb3` |
| `execucoes/07/sdk-audio_reacoes.txt` | `ef5a64a0ae4765f2026e8a5d0ad0a0eccd0cfd514566806dd0ce178d9f56659e` |
| `execucoes/07/n3_mudo.json` | `63b95bfe00d0c35e25b6b2d614030e8b9292b2690a848555742025d95a69510a` |
| `execucoes/07/n3_rollback.json` | `a1aa7a51a21e336227bc68a32cdc2cfe9497e860e139cb8590f1850a9da2c00e` |
| `execucoes/07/n3_load.json` | `0792e35df646060e25a4e83cd360344a9429ead08681596f62bcb77b9dfffc78` |
| `execucoes/08/sdk-audio_reacoes.txt` | `75252d50116b17e374d3f3afd790cb31a3b3c7b4cf935a919eb529bf90b22f64` |
| `execucoes/08/n3_mudo.json` | `a974d3198e3f58aff4609d1332f676cb5e7bd5e7296ffba81c1a9022475aae50` |
| `execucoes/08/n3_rollback.json` | `0679d2321c2ffc27de471b68fdf83eb1dc31b21233e17ca92ebbfe2c7c4d1ef9` |
| `execucoes/08/n3_load.json` | `c864182aa0dfb24837b229a4dc3fbfce2b428df29f27c32e0199d666bd091710` |
| `execucoes/09/sdk-audio_reacoes.txt` | `cde93a7d2a72bc8ae670b0017cff0a210cf9e9134a4f60fd36a1ae63929efb77` |
| `execucoes/09/n3_mudo.json` | `5f4cd848294a95f7b2f7aa13861222b50f935ed5bbe592ed1b7b6e17dc79e361` |
| `execucoes/09/n3_rollback.json` | `3d192503fea8f11a612ff0e0fb0f081e3e66a62f68d331c26f6f5b6c7a70de28` |
| `execucoes/09/n3_load.json` | `ebf0e0d4d55c567064de890136418911ca7e9eb550e2d96027c67812e654269f` |
