# Compactação do áudio na primeira visita

**Decisão de 19/11/2026. Manter o áudio PCM no build padrão.** O Chromium rejeitou a codificação IMA ADPCM na voz e no efeito testados.

## Exportações

Dois builds locais do Ren’Py 8.5.3 partiram da revisão `014911803819e4848ca53f349ce62a66e65f6147`, em staging no X:. A opção experimental `--experimental-audio-sample CAMINHO_DO_FFMPEG` recodificou um em cada três WAVs, por caminho em ordem alfabética, nas pastas de vozes e de efeitos. O FFmpeg 6.0 preservou caminhos, canais e frequências de amostragem, com blocos ADPCM de 128 bytes. Foram 279 vozes e 24 efeitos.

Nas duas exportações, `--reuse-media` reaproveitou apenas PNGs do ZIP publicado. Conferimos o SHA-256 do ZIP e a igualdade dos PNGs em Git entre a revisão da publicação (`0cae6d9`) e a do experimento. Ambos os builds passaram pelo lint e pela verificação dos ZIPs e contêm 672 arquivos externos. Os prefixos SHA-256 dos novos ZIPs são `bb3f740e36b0` (padrão) e `3e9c928a0af5` (ADPCM). [Registro da publicação](../../itch-release.md)

| Bytes | Padrão | IMA ADPCM |
|---|---:|---:|
| ZIP de distribuição | 394.791.897 | 385.248.243 |
| `game.zip` baixado na abertura | 94.479.562 | 84.935.908 |
| 303 WAVs da amostra comprimidos no `game.zip` | 14.790.309 | 5.247.414 |

O arquivo inicial encolheu 9.543.654 bytes (10,1%). Os 978 WAVs continuaram dentro dele, e os 675 fora da amostra conservaram o conteúdo original.

## Navegador

Chromium 156.0.8078.4 no mesmo computador Windows, janela de 1280 × 720, servidor HTTP local. Cada visita abriu um perfil vazio, com cache HTTP desativado e service worker bloqueado. A rede emulou 32 Mbit/s de download, 8 Mbit/s de upload e latência de 60 ms. Cronometramos desde a navegação até “Começar” aparecer entre os controles acionáveis e até a tela de fala mostrar “BIP BIP BIP”. Um clique no canvas habilitou o áudio e o teste acionou o próprio botão pela interface de automação do Ren’Py. Dois cliques sintéticos haviam se perdido no piloto, que ficou fora da comparação. A transferência soma os bytes de rede informados pelo Chromium até cada marco, incluindo downloads em andamento.

Cada célula mostra **padrão / ADPCM**. A ordem das visitas foi padrão primeiro nos pares 1 e 3, ADPCM primeiro no par 2. Amplitude é a diferença entre máximo e mínimo. MB corresponde a um milhão de bytes.

| Marco | Par 1 | Par 2 | Par 3 | Mediana | Amplitude |
|---|---:|---:|---:|---:|---:|
| “Começar” (s) | 51,63 / 49,99 | 49,75 / 48,89 | 50,51 / 47,02 | 50,51 / 48,89 | 1,88 / 2,96 |
| Primeira fala (s) | 54,36 / 52,71 | 52,36 / 51,52 | 52,85 / 49,81 | 52,85 / 51,52 | 2,00 / 2,90 |
| Até “Começar” (MB) | 135,02 / 125,44 | 134,97 / 125,39 | 134,83 / 125,40 | 134,97 / 125,40 | 0,19 / 0,05 |
| Até a primeira fala (MB) | 144,41 / 133,46 | 143,96 / 134,69 | 143,55 / 134,65 | 143,96 / 134,65 | 0,87 / 1,22 |

**Áudio.** Após a primeira fala, cada sessão solicitou a voz `developer_requirements/risada_aberta.wav` e o efeito `elevator_arrive.wav` nos canais do jogo. Nas três referências, o Web Audio iniciou a voz de 1,429 s e o efeito de 4,743 s. O efeito manteve a posição durante a pausa, retomou do ponto interrompido e reiniciou do zero no loop. Nas três sessões ADPCM, o navegador retornou `Unable to decode audio data` para ambos os arquivos. Os canais ficaram sem posição de reprodução. A redução de tempo nos três pares veio acompanhada da perda desses sons.

**Sincronismo em cena.** Em uma visita adicional por build, a automação entrou na conversa sobre o README e avançou até “Hum.”. Na referência, o Web Audio iniciou `developer_coding/duvida.wav` 48 ms após o evento `show_done` da fala. Na variante, o roteiro solicitou o mesmo arquivo e a decodificação falhou. Uma sondagem anterior na rubrica “Ela ri da sua cara de surpresa” chegou ao texto sem disparar voz em nenhum dos builds. [Fala do README](../../../game/story/intermissoes/saude/s02.rpy#L29)
