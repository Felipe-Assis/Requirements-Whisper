# Revisão visual de campus, Joice e entrega

Data: 2026-11-09. Inspeção independente de 15 PNGs, abertos individualmente com `view_image`. Nenhum runtime ou teste foi alterado e nenhum SDK foi iniciado nesta revisão.

**Resultado:** não foi observado corte involuntário de texto, colisão de controles, perda de contraste que impedisse leitura ou objeto deslocado para fora da mesa nas imagens escolhidas. As continuações cortadas pelo limite dos viewports têm barras de rolagem visíveis; não foram contadas como desaparecimento de conteúdo.

## Conjunto inspecionado

Raiz dos arquivos: `X:/dev-tmp/requirements-whisper/continuidade-qa/capturas/`. As prévias, aulas e mapas usam o ciclo 12, já disponíveis durante a inspeção. A casa usa o ciclo 11; agenda e entregas usam o ciclo 9 solicitado. Todos os arquivos abaixo têm 1920 × 1080 pixels.

| Arquivo relativo | SHA-256 | Observação visual |
| --- | --- | --- |
| `ciclo12/faculdade_hierarquia_maior.png` | `c4ed1bda06cb1521658e08091e181fad0dbc16d1c74f89667447d32bb304f340` | Fonte maior; tarefa, resposta e lista distinguíveis. As duas áreas têm rolagem visível; ações finais ficam fora das áreas roláveis. |
| `ciclo12/faculdade_criterio_maior.png` | `3dd0b4c1167035836305f765673fb3b052e4bb863290c2d6e90cf60a6f52e9f1` | Fonte maior; Antes/Depois e três lembretes legíveis. A continuação dos controles fica no viewport, sem sobrepor a escolha da ideia. |
| `ciclo12/faculdade_capacidade_maior.png` | `81d8ebb1c888325b016a89997cde7b0f34dbc1cd05ae9596626f2e846ee939e5` | Fonte maior; 75/90 minutos e os três cartões aparecem juntos. A seleção também usa texto, não apenas cor. |
| `ciclo12/joice_previa_saude_maior.png` | `341581b30754e321832f283b0efc7237903ba62772c818b2f27dbb1c150108cd` | Fonte maior; ficha com labels e caixas de presença dos dados. Origem/revisão e botões visíveis; campos seguintes continuam com barra de rolagem. |
| `ciclo12/joice_previa_startup.png` | `c81bc8c879c4b04ec4db46817527664b33209a57e4917c0e4d1570cf04fda960` | Fonte normal; composição do Trocado, IDs, valores e total legíveis. Recorte de ensaio identificado e retrato separado do produto. |
| `ciclo12/joice_previa_corporativo_maior.png` | `495765adc252fdbf73dec3e344af3b25395dcdec850ea99e31c9ac8cdd14aa79` | Fonte maior; portal, número do chamado, badge textual e ausência de descrição legíveis. Próximos chamados continuam no viewport. |
| `ciclo11/joice_casa_props_dia.png` | `173bbbf9f729947a4ec4eb55da4d927732bf1507cafaf841984896eb902689a4` | Fonte normal; garrafinha, caderno e referências ficam apoiados na mesa central, sem deslocamento para o piso. Lista e saída visíveis. |
| `ciclo11/joice_casa_props_noite_maior.png` | `54338fd9cb628fa93926c67733c5d511e79b4d1de94bb93dd3a0fcbfad5077a6` | Fonte maior; a lista usa três linhas de botões e cabe no painel compacto. Janela noturna e luz interna quente conservam a mesma mobília e posição dos objetos. |
| `ciclo12/mapa_casa_joice_startup_9h.png` | `be9dde6d638b91b60ad84b378459ed34c38e83a8c490ae37471cf17fcb69081c` | HUD 09:00/Manhã e fundo diurno. Balão de Joice, localização e instruções não se cortam; nomes têm contraste sobre o mapa. |
| `ciclo12/mapa_casa_joice_startup_15h.png` | `39dd9e1c873227cbe8007cce1cd06f93b5ae9ceb4b53c0f88bf2a1a4254b2428` | HUD 15:00/Tarde e fundo quente. POIs e balões conservam posição; saída e lista permanecem expostas. |
| `ciclo12/mapa_casa_joice_startup_19h.png` | `ce77bfc95ba5d0fb9e0431384405f3558a8da0762934d09fc45cf3981b615ed5` | HUD 19:00/Noite, céu escuro e iluminação urbana. Nomes, retratos e controles continuam legíveis; não reaparece fundo diurno. |
| `ciclo9/agenda_renegociacao_maior.png` | `f0c830615190b30164fac176f6bc899667bcd053176f3870f44cf9cf4298f445` | Fonte maior; reserva, última combinação e presença têm rótulos distintos. Quinta livre diverge do curso combinado sem sugerir presença; continuação no viewport. |
| `ciclo9/entrega_startup.png` | `e382337fb952a2e87df9a318730731a3a12980a2358876e38afd36cd71bf5225` | Fonte normal; três colunas distinguem comportamento, aprendizagem e vínculos. Estado consistente e revisão demonstrada estão legíveis; saída/salvar expostos. |
| `ciclo9/entrega_saude_maior.png` | `e30288b72220e5cf89c97c2a545aa6f817e28eb06e8417be66428f598a6fc675` | Fonte maior; falha observada, revisão e limites da demonstração legíveis. Rodapé quebra em duas linhas sem colidir com botões. |
| `ciclo9/entrega_corporativo_maior.png` | `a99422451a38de67141d5d4fcee8bd5ee28f10744d2e7083580636b5f1d1358a` | Fonte maior; pendências e casos não observados ficam explícitos. O vínculo social não aparece como aprovação do produto; ações e rodapé cabem. |

## Leitura das telas

A ficha de Saúde e o portal do Farol agora têm forma reconhecível de produto: campos, caixas, cabeçalho e badge de estado. A prévia do Trocado preserva a composição de módulos. Origem e revisão aparecem antes do conteúdo; o retrato e o convite de Joice ficam separados do recorte. O aviso de demonstração e não publicação está legível, sem dominar a conversa.

As três aulas mostram exemplos distintos, com resultado visual: confirmação e lista; comparação Antes/Depois; cartões com tempo acumulado. Na fonte maior, os botões de guardar ideia/adiar continuam expostos, enquanto os exemplos e explicações podem rolar. Esta captura não comprova que a barra responde a teclado ou que todos os controles abaixo dela são alcançáveis.

Na casa, a variante noturna conserva arquitetura, móveis e objetos da variante diurna. A garrafinha está na borda da mesa, e os dois elementos de papel ficam sobre o tampo. O painel sem seleção deixa a maior parte do ambiente visível, inclusive na fonte maior. A imagem parada não comprova hover, alvo clicável, posse da garrafa ou permissão para reabastecer.

No mapa, manhã, tarde e noite têm tratamento de luz diferente sem mudar os pontos de navegação. O relógio e o período escritos concordam em cada imagem. A luz da tarde é estilizada e bastante quente; esta revisão não avaliou posição solar ou geografia física. A agenda distingue reserva, acordo e presença. A entrega distingue resultado técnico, trajetória e relação com a equipe, inclusive nos exemplos com falha e pendências.

## Limites da evidência

- As capturas vêm de fixtures. Não provam uma campanha completa, duração humana, deslocamento real entre os horários mostrados ou acesso legítimo à casa naquele estado.
- Os três mapas são da mesma rota Startup em horários preparados. A revisão visual não afirma cobertura das três rotas em todos os horários.
- A imagem da agenda é do ciclo 9. Ela comprova a composição visual daquele ciclo; não substitui testes atuais de horário, reservas ou renegociação.
- Foram vistas prévias em três rotas, mas não todos os cruzamentos de origem bancada/entrega, estado vazio, pendências e idioma. As imagens usam português.
- A presença de barras de rolagem e botões é visível. Teclado, Esc, foco, save/load, efeitos de confirmação e acesso ao conteúdo completo dependem da execução no motor.
- Não houve comparação automática com golden files nem medição instrumental de contraste. O resultado é uma leitura manual das imagens identificadas pelos hashes acima.
