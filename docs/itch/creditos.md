# Origem e licença do que vai no jogo

Conferência local de 01/01/2027. O texto que o jogador lê está em [creditos.rpy](../../game/data/creditos.rpy) (tela Sobre) e em [descricao.html](descricao.html) (página da loja). Mudou um, mude o outro.

## Decisões e conferência dos pacotes

1. **Dez músicas antigas em onze MP3.** Em 31/12 o dono informou que foram geradas por IA e pediu para mantê-las. Em 01/01, ciente das etiquetas da Artlist, [autorizou a publicação com elas](../evolucao-2026-12-28/votos.md#músicas-antigas-na-publicação-01012027). A licença para uso em jogo continua sem comprovação no projeto. Na leitura de 31/12, quatro etiquetas diziam *Licensed for video by Artlist.io* e sete *All Rights Reserved to www.Art-list.io*. Os créditos mantêm os artistas. Os onze originais permanecem no repositório. Nos pacotes, [a regra de distribuição](../../game/options.rpy) exclui a segunda cópia idêntica de “Stay Focused” (`office_focused_2*`), preservando as dez músicas.
2. **"Opening". Resolvido em 31/12/2026.** A etiqueta do arquivo traz Magiksolo, álbum Kamugi, 2021.
3. **"Elastic Vibe"**: o nome do arquivo diz Ziv Moran; a etiqueta diz "Elastic Vibe by Possible Light". Os créditos usam o nome do arquivo.
4. **Despertador. Resolvido em 31/12/2026.** O som antigo, sem origem registrada, deu lugar a um bip feito por `tools/audio/despertador.py`. O antigo continua em `game/audio/effects`, fora dos pacotes.
5. **Higgs Audio v3.** O projeto é de pesquisa, gratuito e educativo. A seção III conta como comercial "any use made available to end users outside Your organization" quando o fim principal é comercial; na dúvida, escreva para contact@boson.ai. Na página e no jogo, conferir a identificação das vozes sintéticas e o crédito da Boson AI. Manter a página sem preço, anúncio nem pedido de doação. Rever a seção III da licença antes de mudar a finalidade do projeto.
6. **Stable Audio 3 Small-SFX.** A conferência de 01/01 registrou a [Stability AI Community License](https://stability.ai/community-license-agreement) para os pesos. O código local do programa tem licença MIT. O jogo distribui os sons. “Powered by Stability AI” aparece em Sobre e na página da loja. [NOTICE.txt](../../game/licencas/NOTICE.txt) traz o aviso e o link para o acordo. A [cópia do acordo](../../game/licencas/StabilityAI-Community-License.txt), versão de 5 de julho de 2024, entrou em 01/01/2027, tirada do repositório público `Stability-AI/stable-fast-3d`. Pela seção IV.c, os sons gerados pertencem a quem os gerou.

## Vozes

| O quê | Programa | Licença | Onde conferir |
|---|---|---|---|
| Falas das cenas | Higgs Audio v3, Boson AI | Research and Non-Commercial, 21/05/2026 | [cópia no jogo](../../game/licencas/higgs-audio-v3.txt), igual à que veio com o modelo em `multimodalart/higgs-audio-v3-tts-4b-transformers`, revisão `30f01593` |
| Áudios da Claire | Maya1, Maya Research | Apache 2.0, segundo as [diretrizes de voz](../vozes/diretrizes-higgs.md) | ficha do modelo em https://huggingface.co/maya-research/maya1. A pasta baixada, revisão `b1b9b38c`, veio sem o arquivo de licença |
| Decodificação dos quatro áudios da Claire | SNAC 24 kHz, Hubert Siuzdak | MIT no pacote Python `snac` 1.2.1 | [receita usada](../vozes/claire.py), modelo `hubertsiuzdak/snac_24khz` e arquivo `snac-1.2.1.dist-info/LICENSE` |
| Reações curtas | Qwen3-TTS 1.7B Base | Apache 2.0 | `LICENSE` do programa em `X:/audio-local/repos/Qwen3-TTS` |
| Reações curtas | Chatterbox Turbo, Resemble AI | MIT | `LICENSE` em `X:/audio-local/repos/chatterbox` |
| Voz de partida, 32 pessoas | Qwen3-TTS VoiceDesign | Apache 2.0 | [elenco.json](../vozes/elenco.json), campo `origem` |
| Voz de partida, 20 pessoas | VoxCPM2, OpenBMB | Apache 2.0 | [elenco.json](../vozes/elenco.json), campo `origem` |

A frase *Built with Higgs Audio v3 licensed from Boson AI USA, Inc.* e o aviso de `NOTICE.txt` são exigidos pela seção IV.a. A IV.b.vii pede que o áudio público seja identificado como sintético. Os dois aparecem na primeira página da tela Sobre e na loja.

Os quatro áudios da Claire já estão no jogo, e a linha dela aparece na tela Sobre e na loja. Se a voz dela mudar de programa, troque a linha em `creditos.rpy` e aqui. O teste é `evo_sobre`.

## Música e sons

| O quê | Origem | Licença |
|---|---|---|
| `audio/local/music` | ACE-Step 1.5 2B Turbo | MIT, em `X:/audio-local/repos/ACE-Step-1.5/LICENSE` e na ficha dos pesos |
| `audio/local/ambience` e `audio/local/sfx` | Stable Audio 3 Small-SFX ou programas do projeto | ver item 6 |
| `audio/local/ui`, `audio/joguinhos` | `tools/audio/` e `tools/joguinhos/`. A exceção é `epilogo_interruptor`, do Stable Audio | próprios |
| `audio/music` | Ziggy, Shinto, Ian Post, Kyle Preston, Ziv Moran, Evgeny Bardyuzha, Evert Z, Peter Spacey, Loya e Magiksolo | sem registro, item 1 |
| `audio/effects` | efeitos de 2025, sem origem registrada | sem registro. O jogo toca outros no lugar, e os arquivos ficam fora dos pacotes |

## Imagens e letras

- Imagens geradas com a ferramenta `image_gen` do Codex, da OpenAI, como registra a [pasta de arte](../arte/README.md). Papéis da geladeira, letra à mão e desenhos dos joguinhos foram feitos por programas do projeto.
- DejaVu Sans: licença Bitstream Vera, em `game/fonts/letreiros/DejaVuSans.txt`.
- Quicksand Bold, Andrew Paglinawan, 2011: OFL 1.1, em `game/fonts/letreiros/OFL.txt`.
- Young Serif, The Young Serif Project Authors, 2023: OFL 1.1, em `game/fonts/lugares/OFL.txt`.
- Atkinson Hyperlegible Next, The Atkinson Hyperlegible Next Project Authors, 2020–2024. Quatro estilos e [OFL 1.1](../../game/fonts/atkinson/OFL.txt).
- RWTela, adaptação de Source Sans 3 da Adobe para os aparelhos. Quatro estilos e [OFL 1.1](../../game/fonts/rwtela/OFL-SourceSans3.txt).
- Letra à mão do jogo em `game/fonts/mao/escrita.ttf`.

## Quem fez

O nome e a frase "inspirados em vivências reais" vieram dos créditos do fim da história, em `scene_epilogo_conquistas_final.rpy`. A disciplina é Game Design no jogo, na página publicada e, desde 01/01/2027, também no `README.md`.

Os roteiros de código e parte dos textos também tiveram ajuda de IA. A tela Sobre fala de imagens, vozes, trilhas e efeitos. Se a loja perguntar por texto e código, quem publica responde pelos dois.
