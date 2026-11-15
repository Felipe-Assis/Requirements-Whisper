# Piloto de feedback sonoro (E7)

`tools/audio/feedback_family.py` gera os sons de forma determinística, com semente 20261114 e WAV mono de 48 kHz. Os motivos são próprios, em Ré maior, com timbre de lâmina de madeira por síntese aditiva e textura de papel/madeira por ruído filtrado. Não há sample, melodia de terceiros, serviço pago ou síntese durante a partida. Duas gerações seguidas produziram bytes idênticos.

Identidade comum e intensidades: confirmação é um toque. Adequado resolve na tônica (3ª, 5ª e 8ª). Revisar é um gesto suspenso (2ª e 4ª), sem descida punitiva. Apoio é uma díade calma. Conclusão faz o arpejo completo e abre em acorde. Fim do dia desce até a tônica grave. Mensagem tem duas vibrações e um toque.

| Piloto | s | pico dBFS | pico real 4x dBTP | RMS dBFS | Atual comparado | s | pico | RMS |
|---|---:|---:|---:|---:|---|---:|---:|---:|
| `fb_confirmacao` | 0.16 | -18.0 | -17.9 | -31.6 | `ui_confirm` | 0.12 | -16.5 | -26.0 |
| `fb_adequado` | 0.62 | -12.0 | -12.0 | -25.8 | `minigame_check` | 0.12 | -19.2 | -26.4 |
| `fb_revisar` | 0.46 | -15.0 | -15.0 | -26.8 | `minigame_revise` | 0.16 | -20.0 | -29.7 |
| `fb_apoio` | 0.42 | -17.0 | -17.0 | -31.1 | — | | | |
| `fb_registro` | 0.40 | -16.0 | -15.9 | -30.6 | `document_check` | 0.10 | -19.2 | -26.4 |
| `fb_item_recebido` | 0.48 | -14.0 | -14.0 | -27.4 | `item_receive` | 0.22 | -17.7 | -27.4 |
| `fb_item_emprestado` | 0.44 | -15.0 | -15.0 | -27.7 | `item_lend` | 0.18 | -20.0 | -29.8 |
| `fb_item_devolvido` | 0.52 | -14.0 | -14.0 | -28.1 | `item_return` | 0.22 | -19.2 | -29.0 |
| `fb_missao` | 0.38 | -15.0 | -15.0 | -27.4 | `objective_update` | 0.28 | -17.7 | -27.5 |
| `fb_conclusao` | 1.25 | -11.0 | -11.0 | -25.7 | `favor_complete` | 1.08 | -17.1 | -25.6 |
| `fb_fim_dia` | 1.75 | -15.0 | -15.0 | -27.4 | `day_end` | 1.20 | -18.4 | -27.0 |
| `fb_mensagem` | 0.70 | -14.0 | -13.9 | -29.7 | `message_new` | 0.28 | -18.4 | -28.2 |

As medições confirmam duração dentro das faixas da direção, ausência de clipping (pico real ≤ −11 dBTP) e loudness RMS na mesma faixa dos avisos atuais. Os resultados ficaram mais longos e um pouco mais fortes que `minigame_check`/`minigame_revise`, de 0,12–0,16 s. Esses dois arquivos existiam, mas nenhum chamador os tocava.

**Uso no runtime (após a revisão):** `adequado`, `revisar`, `apoio`, `registro`, `mensagem` e `confirmacao` usam o piloto, porque antes não havia som tocando nesses eventos. `item_recebido`, `item_emprestado`, `item_devolvido`, `missao` (etapa de favor), `conclusao` e `fim_dia` mantêm os sons já integrados (`item_receive`, `item_lend`, `item_return`, `favor_update`, `favor_complete`, `day_end`), com o piloto registrado em `pilot` no manifesto. `acesso` e `kit` usam `reward_access`. A troca exige comparação humana em trecho jogável, com música e ambiência, em fone e alto-falante. **Essa escuta não foi feita.**
