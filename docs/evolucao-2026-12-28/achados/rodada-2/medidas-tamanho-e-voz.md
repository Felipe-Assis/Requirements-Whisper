# Medidas de tamanho e de voz

28/12/2026, versão 1.8.2 na máquina. Nada foi alterado em `game/`: as conversões foram feitas em cópias, já apagadas.

## Tamanho

| Item | Medido |
|---|---|
| Pacote Windows publicado (1.8.1) | 1,59 GB: 1.292 MiB em 899 PNG, 186 MiB de áudio, 29 MiB de motor |
| Pacote web publicado (1.8.2) | 397 MB em 739 arquivos |
| Arte atual | 1.209 PNG (1.666 MiB) e 1.554 WebP (92 MiB) |
| Próximo pacote Windows, sem mudança | cerca de 2,09 GB (soma dos arquivos) |

| Conversão | Arte PNG vira | Pacote | Com efeitos em OGG |
|---|---|---|---|
| WebP 80 | 135 MiB | 494 MB | 459 MB |
| **WebP 85** | 162 MiB | 523 MB | **488 MB** |
| WebP 92 | 233 MiB | 597 MB | 562 MB |

Os 1.030 efeitos em WAV passam de 43 para 10 MiB em OGG. Arquivos repetidos somam só 2 MB. O pacote compactado não foi gerado: é soma de arquivos. A versão web já converte para WebP 85 em `tools/build-itch-web.py`.

## Voz

| Item | Medido |
|---|---|
| Falas de personagens | cerca de 5.570, com 472 mil caracteres e 46 personagens |
| Falas com partes variáveis | cerca de 510 |
| Tudo, com narração e jogador | cerca de 8.500 falas, 751 mil caracteres |
| Amostra gerada | 15 falas, 5 vozes, 103 s de áudio, Qwen3-TTS local |
| Ritmo | 12,56 caracteres por segundo |
| Tempo de geração | 1,4 vez a duração do áudio |
| Peso | 5,39 KiB/s em OGG; 3,98 KiB/s em Opus |

**Projeção para todas as falas de personagens:** 472 mil ÷ 12,56 = 10,4 horas; × 5,39 KiB/s = 207 MB em OGG (153 MB em Opus); × 1,4 = 15 horas de geração, ou 22 com metade a mais para refazer.

A amostra é pequena e não foi ouvida por quem a mediu. As horas de escuta e as 600 falas das cenas importantes são suposições.
