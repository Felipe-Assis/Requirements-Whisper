# Origem e licença do que vai no jogo

Conferido em 31/12/2026. O texto que o jogador lê está em [creditos.rpy](../../game/data/creditos.rpy) (tela Sobre) e em [descricao.html](descricao.html) (página da loja). Mudou um, mude o outro.

## Resolver antes de publicar

1. **Onze MP3 antigos, dez músicas.** O projeto não guarda a licença de nenhuma. Quatro arquivos trazem a Artlist na etiqueta: "This Will Work Out" e "Moving On" dizem *Licensed for video by Artlist.io*; "Crossing" e "Elastic Vibe" dizem *All Rights Reserved to www.Art-list.io*. O jogo toca as dez. É preciso ter a licença em nome do projeto e confirmar que ela cobre jogo distribuído ao público, não só vídeo. Sem isso, a saída é trocar as dez por trilhas do próprio jogo.
2. **"Opening"** está sem autor no arquivo e no nome. Na tela aparece só o título.
3. **"Elastic Vibe"**: o nome do arquivo diz Ziv Moran; a etiqueta diz "Elastic Vibe by Possible Light". Os créditos usam o nome do arquivo.
4. **Despertador.** `game/audio/local/sfx/alarm_clock.ogg` é cópia de `game/audio/effects/alarm_clock.ogg`, som antigo sem origem registrada. É o único dos efeitos antigos que ainda toca.
5. **Higgs Audio v3 e jogo aberto ao público.** A licença permite pesquisa e uso não comercial e exige contrato para uso comercial. A seção III inclui na lista de usos comerciais "any use made available to end users outside Your organization", com a condição de o fim principal ser comercial. O jogo é gratuito e educativo. Mantenha sem preço, anúncio ou doação, e na dúvida escreva para contact@boson.ai antes de publicar.
6. **Stable Audio 3 Small-SFX.** A licença dos pesos não veio com o modelo; o MIT da pasta vale só para o código. Leia em https://huggingface.co/stabilityai/stable-audio-3-small-sfx e veja se ela pede uma frase de crédito.

## Vozes

| O quê | Programa | Licença | Onde conferir |
|---|---|---|---|
| Falas das cenas | Higgs Audio v3, Boson AI | Research and Non-Commercial, 21/05/2026 | [cópia no jogo](../../game/licencas/higgs-audio-v3.txt), igual à que veio com o modelo em `multimodalart/higgs-audio-v3-tts-4b-transformers`, revisão `30f01593` |
| Áudios da Claire | Maya1, Maya Research | Apache 2.0, segundo as [diretrizes de voz](../vozes/diretrizes-higgs.md) | ficha do modelo em https://huggingface.co/maya-research/maya1. A pasta baixada, revisão `b1b9b38c`, veio sem o arquivo de licença |
| Reações curtas, 540 | Qwen3-TTS 1.7B Base | Apache 2.0 | `LICENSE` do programa em `X:/audio-local/repos/Qwen3-TTS` |
| Reações curtas, 339 | Chatterbox Turbo, Resemble AI | MIT | `LICENSE` em `X:/audio-local/repos/chatterbox` |
| Voz de partida, 32 pessoas | Qwen3-TTS VoiceDesign | Apache 2.0 | [elenco.json](../vozes/elenco.json), campo `origem` |
| Voz de partida, 20 pessoas | VoxCPM2, OpenBMB | Apache 2.0 | [elenco.json](../vozes/elenco.json), campo `origem` |

A frase *Built with Higgs Audio v3 licensed from Boson AI USA, Inc.* e o aviso de `NOTICE.txt` são exigidos pela seção IV.a. A IV.b.vii pede que o áudio público seja identificado como sintético. Os dois aparecem na primeira página da tela Sobre e na loja.

A linha da Claire aparece sozinha quando `game/audio/voz/st_claire/st_15_audio_claire_72158326.ogg` entrar no jogo. Se a voz dela mudar de programa, troque a linha em `creditos.rpy` e aqui. O teste é `evo_sobre`.

## Música e sons

| O quê | Origem | Licença |
|---|---|---|
| `audio/local/music` | ACE-Step 1.5 2B Turbo | MIT, em `X:/audio-local/repos/ACE-Step-1.5/LICENSE` e na ficha dos pesos |
| `audio/local/ambience` e `audio/local/sfx` | Stable Audio 3 Small-SFX ou programas do projeto | ver item 6 |
| `audio/local/ui`, `audio/joguinhos` | `tools/audio/` e `tools/joguinhos/`. A exceção é `epilogo_interruptor`, do Stable Audio | próprios |
| `audio/music` | Ziggy, Shinto, Ian Post, Kyle Preston, Ziv Moran, Evgeny Bardyuzha, Evert Z, Peter Spacey, Loya e a faixa sem autor | sem registro, item 1 |
| `audio/effects` | efeitos de 2025, sem origem registrada | sem registro. O jogo toca outros no lugar, mas os arquivos vão no pacote porque `intermissao.rpy` confere se eles existem |

## Imagens e letras

- Imagens geradas com a ferramenta `image_gen` do Codex, da OpenAI, como registra a [pasta de arte](../arte/README.md). Papéis da geladeira, letra à mão e desenhos dos joguinhos foram feitos por programas do projeto.
- DejaVu Sans: licença Bitstream Vera, em `game/fonts/letreiros/DejaVuSans.txt`.
- Quicksand Bold, Andrew Paglinawan, 2011: OFL 1.1, em `game/fonts/letreiros/OFL.txt`.
- Young Serif, The Young Serif Project Authors, 2023: OFL 1.1, em `game/fonts/lugares/OFL.txt`.
- Source Sans 3 foi aprovada para os aparelhos e ainda não está em `game/fonts`. Quando entrar, some a letra aos créditos: Adobe, OFL 1.1.

## Quem fez

O nome e a frase "inspirados em vivências reais" vieram dos créditos do fim da história, em `scene_epilogo_conquistas_final.rpy`. O `README.md` chama a disciplina de Projeto de Jogos; `CLAUDE.md` e a página publicada, de Game Design. Os créditos seguem a página publicada.

Os roteiros de código e parte dos textos também tiveram ajuda de IA. A tela Sobre fala de imagens, vozes, trilhas e efeitos. Se a loja perguntar por texto e código, quem publica responde pelos dois.
