# Modelos de imagem para vídeo em dezembro de 2026

Pesquisa na web feita por agente (Claude Sonnet) em 28/12/2026. Nada foi instalado, baixado nem enviado.

**Conclusão:** para o jogo, animar chuva, vapor, piscar e respiração em camadas no próprio Ren'Py é mais seguro. O rosto não muda, o laço é exato e não há custo por tentativa. Vídeo gerado fica para um teste pequeno, em cabelo e tecido.

## Locais

| Modelo | Lançamento | 16 GB de VRAM | Uso comercial pequeno | Quadro inicial e final |
|---|---|---|---|---|
| [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5) | [11/08/2026, fonte secundária](https://llm-stats.com/blog/research/ltx-2.5-launch) | Incerto: o oficial pede [32 GB](https://docs.ltx.io/open-source-model/getting-started/system-requirements); há [versão reduzida da comunidade com 14 GB](https://huggingface.co/unsloth/LTX-2.5-GGUF) | Grátis abaixo de US$ 10 milhões por ano | [Sim](https://docs.comfy.org/tutorials/video/ltx/ltx-2-5) |
| [Kandinsky 6.0 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) | por volta de outubro de 2026 | A ficha não informa | MIT | Só o inicial documentado |
| [HunyuanVideo 1.5](https://huggingface.co/tencent/HunyuanVideo-1.5) | 20/11/2025 | Sim, 14 GB | [Proíbe distribuir os vídeos na UE, Reino Unido e Coreia](https://raw.githubusercontent.com/Tencent-Hunyuan/HunyuanVideo-1.5/main/LICENSE) | Só o inicial |
| [AnimeGen-I2V](https://huggingface.co/aidealab/AnimeGen-I2V) | julho de 2026 | Recomenda RTX 4090 ou melhor | Apache 2.0 | Não verificado; é baseado no Wan 2.2 |

## Pagos

Posições lidas em 28/12/2026 na [Arena](https://arena.ai/leaderboard/image-to-video) (ranking de 21/12) e na [Artificial Analysis](https://artificialanalysis.ai/video/leaderboard/image-to-video).

| Modelo | Arena / AA | Preço por segundo | Quadro inicial e final |
|---|---|---|---|
| Muse Video 2 | 1º / 4º | [US$ 0,08 em 720p](https://fal.ai/models/meta/muse-video-2/image-to-video) | Final não confirmado |
| Seedance 2.6 | 2º / 2º | [cerca de US$ 0,51 em 720p](https://fal.ai/models/bytedance/seedance-2.6/image-to-video) | Sim |
| Kling 4.0 | 5º / 12º | [US$ 0,157](https://fal.ai/models/fal-ai/kling-video/v4/image-to-video); [1080p pode ser 0,235](https://useapi.net/docs/articles/kling-4-api-pricing) | [Sim, oficial](https://kling.ai/quickstart/kling-4-model-user-guide?lang=en) |
| Wan 3.0 | 8º / fora dos 20 | [US$ 0,10 em 720p e 0,20 em 1080p](https://www.alibabacloud.com/help/en/model-studio/wan3-0-video) | Sim |

| Opção | Teste: 3 imagens × 3 tentativas × 5 s | 24 clipes × 3 tentativas × 5 s |
|---|---|---|
| Kling 4.0 | US$ 7 a 11 | US$ 57 a 85 |
| Seedance 2.6 (720p) | cerca de US$ 23 | cerca de US$ 182 |
| Wan 3.0 | US$ 4,50 a 9 | US$ 36 a 72 |

Sem impostos, câmbio nem pacote mínimo.

## Não confirmado

- Se o LTX-2.5 roda bem em 16 GB, e em quanto tempo.
- Os direitos comerciais nos termos de cada criador pago.
- Qualquer teste independente com rosto em traço 2D. Só um teste com a arte do jogo responde.
