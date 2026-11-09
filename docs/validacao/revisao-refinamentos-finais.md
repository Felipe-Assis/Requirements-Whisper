# Revisão visual dos refinamentos finais

Data: 2026-11-09. Seis capturas abertas individualmente com `view_image`, todas em 1920 × 1080. Esta revisão alterou somente este relatório; não executou SDK nem testes.

**Resultado:** nenhum problema P2 observado neste conjunto. Textos, frames, controles de saída, foco e aviso de contato permanecem legíveis. A comparação da casa conserva os objetos nas mesmas posições entre dia e noite.

Raiz: `X:/dev-tmp/requirements-whisper/continuidade-qa/capturas/`.

| Captura relativa | SHA-256 | Observação |
| --- | --- | --- |
| `ciclo14/faculdade_capacidade_maior.png` | `d1fc0234777eb79b53a7a056aecd1fd6f559bd6e39aca1d80a63a2467b73ac92` | 75/90 min e 15 min livres concordam com 45 + 30. Linha de prazo, cartões e instrução legíveis; botões de saída expostos. |
| `ciclo14/faculdade_capacidade_excedente_maior.png` | `c043a47dcb428d059bb28c59d1f017d8002014e2426d2572d778f1531c47b08d` | 105/90 min e 15 min excedentes concordam com os três cartões. O excedente também é escrito, sem depender apenas da cor. |
| `ciclo14/joice_casa_props_dia_maior.png` | `263ff62dfe7280a35f2a89860fc4f2109a753ef61db42aa493007d6b87628fc7` | Garrafinha, caderno e cartão de referências ocupam a mesa central; lista e retorno não se cortam. |
| `ciclo14/joice_casa_props_noite_maior.png` | `26695e762a9067d8e056195a53dafc3ca96eabb927c6b98f03848dba3513849f` | Mesma arquitetura, mobília e posição dos objetos. Janela noturna e luz interna quente são coerentes; painel compacto cabe. |
| `ciclo14/joice_casa_referencias_chuva_maior.png` | `12ae39a7409cbd27ce276546b14936582704ed0d3f9d6c8c71a3c09808ddf85e` | Cartão ampliado corresponde às três amostras na mesa; ocre, terracota e verde correspondem à legenda. Foco azul com texto escuro legível; continuação tem barra de rolagem. |
| `ciclo15/joice_mensagem_abertura.png` | `f6a08c2c82ccc03ffe6d1dcd21f5aa27c9bcfe4853d58914803d75c98529c20f` | Retrato, anexo do caderno e transcrição estão separados. Aviso de contato acima do frame, sem cobrir cabeçalho; relógio 07:00 e fundo diurno coerentes. Diálogo inteiro dentro da caixa. |

Observação menor: no exemplo de 105 minutos, a linha vertical do prazo cruza o rótulo do último segmento da linha do tempo. A tarefa aparece inteira no cartão abaixo e o resultado continua claro. Se houver novo polimento, a marca pode ficar atrás do rótulo ou fora da faixa de texto; nenhuma mudança foi feita nesta revisão.

Limites: são estados preparados por fixtures, não um playthrough. As imagens não comprovam clique, persistência, permissão de acesso à casa, tempo efetivamente debitado, som da mensagem ou comportamento do HUD fora desse instante. A parte inferior do texto das referências continua em viewport com barra visível; a imagem não comprova a rolagem. Os resultados SDK citados pelo coordenador são evidência separada.
