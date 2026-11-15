# Re-revisão independente — fila de avisos sob modais

Escopo `5aed170..be817cd1497793579d9c1f4aa73a2fe1d3e416c4`, branch Sonnet, ainda fora da main. Revisão somente leitura, sem editar fontes ou executar fixtures legadas de saída fixa. A decisão de coordenação é manter a fila transitória, limpa no load/rollback, garantindo preservação durante suspensão somente na mesma sessão.

## Veredictos

- **I1: ADDRESSED por decisão de contrato.** O load continua limpando avisos, sem reemissão; os testes e documentos deixam explícito que não há persistência da fila, preservando itens e contatos do save.
- **I2: ADDRESSED na implementação.** O teto e o truncamento foram retirados, com limite de três cartões visíveis e teste dirigido de dez avisos em ordem.
- **SPEC: aprovado** conforme o contrato explicitamente decidido para esta revisão.
- **QUALIDADE: reprovado**, pois a remoção de `HUD_FILA_MAX` deixa um teste Python existente comprovadamente falhando.

## Achados

- **Critical:** nenhum.
- **Important I3 — `tools/test_favores_avisos_sala.py:74-77`: teste existente exige constante removida.** A asserção `test_chips_tempos_e_fila_nao_mudaram` ainda procura `define HUD_FILA_MAX = 8` no arquivo da HUD. Executei somente esse teste estático e sem gravação, `python -B -m unittest tools.test_favores_avisos_sala.AvisosEBotaoDeObjetosTests.test_chips_tempos_e_fila_nao_mudaram`: saída 1, uma falha por constante ausente. O lote ajusta o teste Ren'Py `game/tests/hud_faixa.rpy`, mas não este consumidor Python. Atualizar a regressão para verificar o novo contrato de fila sem descarte e limite de visíveis, preservando as demais verificações de posição e tempo; não restaurar o teto para satisfazer o teste.
- **Minor — `game/scripts/mechanics/hud_faixa.rpy:143-144`:** o atraso de cada voo é calculado uma vez pelo número de voos já pendentes. Sem teto, sequências longas podem acumular atrasos cada vez maiores mesmo quando os avisos anteriores já saíram; o teste novo usa avisos de texto, não voos. O relatório reconhece o risco. Conferir comportamento em uma sequência realista de avisos com imagem na integração; a finitude dos eventos não estabelece um limite pequeno para todas as interações repetíveis.
- **Minor — `game/tests/hud_modal.rpy`:** testes que dependem de pausas curtas tiveram três falhas intermitentes na primeira execução sob carga e passaram na repetição. O histórico foi informado e não deve ser apresentado como execução inicial integralmente verde.

## Evidências

- O diff remove `del hud_fila.itens[:-HUD_FILA_MAX]` e a constante; `hud_visiveis` segue limitando a apresentação. Não adiciona persistência nem altera callbacks de load, itens ou contatos. O teste rebatizado verifica fila vazia após load, aguarda e verifica não reemissão, além de comparar itens e contatos. Não é teste de preservação de avisos entre saves.
- O novo caso com dez avisos cobre tamanhos normal/maior, IDs únicos, ordem, suspensão por cinco segundos, três visíveis e drenagem por grupos até o fim. Os logs em `sonnet-hud-modal-fix1-evidencias/` mostram RED dos dois parâmetros com o teto anterior e GREEN da suíte controlada 10 casos/55 asserções. Avisos sintéticos são de texto; o teste não mede atrasos dos voos.
- A adaptação em `game/tests/hud_faixa.rpy` troca a asserção do teto antigo por `len(hud_visiveis()) <= HUD_VISIVEIS`; verifica o limite de cartões, enquanto o caso novo cobre preservação dos pendentes. Os documentos foram retificados para a mesma sessão e para limpeza no load. O reinício integral da duração após modal continua comportamento declarado.
- O autor relata ainda partida real 2/2, interior 1/1, regressões de salas 4/4 e 24/24, mochila 2/2 e lint sem diagnósticos. `hud_faixa_colisoes` mantém falha anterior e a suíte legada aborta antes/depois; não há suíte global verde. Não repeti o SDK nem alego audição, foco observado ou campanha integral. `git diff --check 5aed170 be817cd` não indicou problemas.

## Próximo passo

Corrigir I3 no teste estático e rodar essa regressão e as verificações relacionadas; manter os resultados e as limitações de tempo/voo transparentes. O lote permanece fora da main até integração coordenada.
