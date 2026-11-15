# Re-revisão independente — teste da fila e escalonamento de voos

Escopo `be817cd..bc1a5452e46df9e2ae4fcfa626bdcff345a80a2f`, branch Sonnet. Revisão somente leitura; não alterei produto ou testes, nem executei fixtures de caminhos fixos, saves da main ou suíte SDK global.

## Veredictos

- **I3: ADDRESSED.** O teste Python não exige mais o teto removido e preserva as verificações das posições, limite de visíveis e tempos.
- **Minor dos voos: resolvido para o crescimento ilimitado do atraso, com limites de medição.** O atraso fixado é limitado ao escalonamento de três cartões; pausas entre rodadas e amostras curtas de leitura continuam observações para validação integrada, não defeitos comprovados por si só.
- **SPEC: aprovado** conforme o contrato transitório já decidido para I1/I2.
- **QUALIDADE: aprovada** para este lote e integração coordenada, sem representar aprovação visual humana ou audição.

## Achados

- **Critical:** nenhum.
- **Important:** nenhum.
- **Minor — limites declarados da medição:** a sequência é sintética, com dez avisos com imagens; o autor observou intervalos sem cartão de até aproximadamente 1,7 s e algumas leituras estimadas próximas de 2 s, antes e depois, com incerteza do método de amostragem. Observar ritmo em situação real na integração, sem afirmar que a amostra comprova um defeito de legibilidade ou cobre todos os padrões de eventos.

## Evidências

- Executei independentemente `python -B -m unittest tools.test_favores_avisos_sala`: **8 testes passaram**, saída 0. O caso anterior mantém os checks de `HUD_TOPO`, `HUD_ALTURA`, `HUD_VISIVEIS`, `HUD_MAPA_SLOT` e `HUD_TEMPO`; o novo verifica ausência de teto/corte no trecho de enfileiramento e seleção de visíveis no mapa e na cena. O limite de oito não foi restaurado.
- `hud_avisar` agora limita a contagem usada no atraso a `HUD_VISIVEIS - 1`, mantendo a ordem de entrada e 0, 0,4 e 0,8 para os três primeiros com `HUD_TEMPO=1`. A fila continua sem truncamento. O caso novo verifica os três primeiros, teto de atraso e ordem dos dez; o relatório e os arquivos de medição distinguem esse teste das amostras temporais.
- Examinei `antes_voos10_meio_maior.jpg` e `depois_voos10_meio_maior.jpg`: na amostra anterior não há cartão visível naquele instante; na posterior itens 5 e 6 estão legíveis. Imagens estáticas não medem duração nem provam todas as rodadas. O autor registra 0–3,6 s antes e limite 0,8 s depois para o atraso fixado, com lacunas e leituras estimadas explicitamente limitadas.
- O snapshot do teste de load passa do `store` para `renpy._rw_hm_snap`, sobrevivendo ao retorno de checkpoint; a asserção continua comparando itens e contatos e a fila continua vazia sem reemissão por decisão de contrato. Nenhum mutador de itens ou contatos mudou neste diff.
- Logs compartilhados registram RED do novo caso, GREEN `hud_modal_controlado` **11 casos/58 asserções**, além de partida real 2/2, interior 1/1 e regressões R30; lint relatado limpo. A falha anterior de `hud_faixa_colisoes::escolha_esconde_avisos` e o aborto da suíte legada permanecem, portanto não há alegação de suíte global verde. `git diff --check be817cd bc1a545` não apontou problemas.

## Limites para integração

Os testes RED/GREEN de motor e as medições foram executados pelo autor e não repetidos aqui; o teste Python foi repetido independentemente. Não houve escuta, foco de teclado observado, campanha completa ou aprovação visual humana. O reinício integral dos timers e a fila transitória no load permanecem conforme a decisão registrada.
