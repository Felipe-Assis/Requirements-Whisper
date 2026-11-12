# Auditório exclusivo da mostra

12/11/2026 · task_60e520b825ea. Entrega: game/images/bg/mostra_auditorio.png, 1536 × 1024. [Manifesto com prompts e hashes](mostra-auditorio.json).

Roteiro favor_historia_mostra e captura X:/dev-tmp/requirements-whisper/cenarios-integracao/capturas/vida5/projetor_mostra.png foram lidos/inspecionados, assim como demo_day_auditorio.png. A captura confirmava texto projetado sem mesa física e sem persiana. Contratos msg_c9bb3c9917e4 e msg_be01fa5606e3 confirmaram variante exclusiva, mesa à direita, Helena à esquerda, três suportes acima de y650 lógico e mesma luz da âncora. Não foi produzida noite sem consumidor.

Produção via image_gen built-in em duas tentativas: primeira rejeitada por faces muito pequenas; segunda ampliou apenas mesa/suportes. As duas fontes e prompts estão registrados; saída original preservada. Demo day permanece intacto, com backup em mostra-auditorio/demo_day_auditorio-original.png e hash correspondente. O gráfico ascendente foi retirado somente da variante da mostra para receber conteúdo contextual, sem insinuar sucesso do jogador.

## Inspeção e recorte

Saída final e prova mostra-auditorio/recorte.png inspecionadas. Câmera, cadeiras/público, palco, madeira, concreto, luminárias e luz diurna mantidos visualmente. Mesa estreita no palco à direita, três bases físicas separadas e vazias; persiana parcial lateral deixa luz entrar. A posição desigual sugere travamento, sem animar defeito. Escada/eixo central e lateral esquerda estão livres.

Crop bg_cobrir: (0,80,1536,864), escala 1,25 para 1920 × 1080. Faces internas terminam em y552 nativo, isto é y590 lógico; tampo termina em y568 nativo, isto é y610 lógico. Ambos ficam acima de y650. Pernas podem ficar sob a interface; os suportes não. Prova de 960 × 540 é inspeção documental, não screenshot de SDK.

PNG decodificado, hash da cópia igual à fonte; base igual ao backup. SHA-256 final: 6f90a326a163d7268297fd1f67e3cde88788cbd1bd147fdfddd9383eaf3fc784.

## Superfícies de aplicação

Pontos TL/TR/BR/BL em pixels nativos, com margem interna conservadora, estimados visualmente:

| Superfície | Quad |
| --- | --- |
| Suporte 1 | (1036,484),(1093,484),(1087,552),(1027,552) |
| Suporte 2 | (1126,484),(1185,484),(1180,552),(1119,552) |
| Suporte 3 | (1217,484),(1275,484),(1269,552),(1210,552) |
| Tampo completo | (1004,553),(1302,553),(1320,568),(989,568) |
| Projeção livre acima dos suportes | (620,198),(1285,198),(1285,465),(620,465) |

Faces têm cerca de 60 × 68 pixels úteis nativos; são maiores que a primeira tentativa, mas não comportam parágrafos legíveis. Usar títulos curtos e resumo, mantendo consulta ampliada para corpo/crédito detalhado. Título Observado pode exigir quebra em duas linhas. A arte não fixa textos, ordem, crédito, resultado, seta nem escolha do jogador.

O monitoramento do roteiro e a captura inicial não são QA da integração final: cabe ao integrador conferir os quads com texto real, Helena à esquerda, fonte ampliada e fases evento/continuidade. Projeção deve respeitar a oclusão pelos suportes na parte inferior direita ou usar o quad seguro. Público já existente foi preservado; não representa número factual de participantes.

Nenhum roteiro, runtime, HTML, áudio ou SDK foi alterado/executado; nenhum commit. Sem temporários descartáveis novos. TodoWrite indisponível: contrato, produção, revisão/crop e documentação concluídos.
