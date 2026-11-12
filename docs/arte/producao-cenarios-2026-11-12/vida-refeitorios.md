# Vida nos refeitórios — produção e revisão

12/11/2026 · task_fe9adeb08097 · image_gen built-in.

Seis variantes ocupadas entregues, sem substituir as bases vazias. Referências foram abertas com view_image; cada âncora diurna foi revisada antes da variante noturna, que usa a base noturna como alvo e a âncora apenas para continuidade dos acréscimos. Prompts integrais, hashes, referências e originais estão em [vida-refeitorios.json](vida-refeitorios.json). Backups das seis bases ficam em vida-refeitorios/originais; saídas originais do gerador permanecem nos caminhos registrados.

## Consumidores e contrato

Caminhos confirmados antes da geração pelo integrador ctx_025ed6959295, mensagem msg_0515f647fcb5. Rastreio: [refeitorios-consumidores-runtime.md](refeitorios-consumidores-runtime.md), dados de intermissões Saúde/Corporativo/Startup e cenas scene_11_almoco_equipe/co_10_almoco.

| Arquivo em game/images/bg/ | Consumidor/estado | Ocupação |
| --- | --- | --- |
| bandejao_universitario_tarde_ocupado.png | POI bandejao, Startup semanas 2/3/4/5/7/8, durante acesso aberto diurno | 4 estudantes adultos, 2 funcionários |
| bandejao_universitario_noite_ocupado.png | Startup semana 5 pode alcançar 19h30 aberta | 2 estudantes, 1 funcionária, oferta reduzida |
| refeitorio_tarde_ocupado.png | Polo: scene_11 às 13h12 e POI Saúde diurno | 4 usuários, 2 funcionários |
| refeitorio_noite_ocupado.png | Polo: semanas 2/5/6 alcançam 19h30 | 2 usuários, 1 funcionária, oferta reduzida |
| refeitorio_torre_tarde_ocupado.png | Torre: co_10 às 12h30 e POI Corporativo diurno | 6 usuários, 2 funcionários |
| refeitorio_torre_noite_ocupado.png | Torre: semana 2 alcança 19h30 aberta | 2 usuários, 1 funcionário, oferta reduzida |

Fechamentos específicos (bandejão Startup semana 6; Torre Corporativo semana 8) mantêm bases vazias e gates narrativos. Não transformar esses fechamentos em regra global. Nenhum fundo novo sem consumidor foi produzido. Copa Casarão e cafés estão excluídos.

## Critérios da auditoria atendidos

- Serviço visível: arroz, feijão e legumes em cubas existentes, utensílios de servir, louça/bandejas e talheres. Funcionários em atividade atrás do balcão em todas as versões abertas.
- Ocupação contextual: figurantes adultos anônimos com variação de aparência e tons de pele, discretos e distantes. Não foram usados sprites ou referências do elenco nomeado.
- Noite com oferta e público reduzidos; parte das cubas aparece tampada. Bases vazias originais não foram editadas.
- Decoração extra: bandejão tem gravuras educativas de plantas/alimentos e vaso pequeno; Polo tem duas gravuras botânicas e vaso alto; Torre tem gravuras geométricas e vasos estreitos. Mantida identidade distinta dos três espaços.
- Apoios livres: mesa central e mesa da janela da Torre, mesas frontais do Polo e bancos/mesas próximos do bandejão não receberam refeições. Corredores não têm filas ou personagens.
- Não foi pintada a refeição do jogador, item de inventário, resultado de missão, tela ou texto mutável.
- Câmera, arquitetura principal, materiais, paleta e iluminação foram comparados visualmente com cada base e preservados em composição. Não se promete identidade pixel a pixel de uma edição generativa.

## QA e evidências

As seis saídas foram abertas e inspecionadas; também foram inspecionadas individualmente as seis provas em vida-refeitorios/recortes. Essas provas reproduzem a fórmula de bg_cobrir e são reduzidas para 960 × 540 apenas para inspeção documental. Não são capturas do motor e não alteram os PNG do jogo.

Cinco saídas medem 1672 × 941, com crop nativo (0,0,1672,940). Polo noturno mede 1671 × 941, com crop (0,1,1671,939), igual à dimensão da base. Geometria e serviço permanecem visíveis após recorte. Cada PNG foi decodificado; hash da cópia corresponde ao original gerado e hash do backup corresponde à base preservada.

As áreas principais de diálogo e circulação continuam vazias. A prova não valida sobreposição efetiva com sprites, poses sentadas ou caixa de diálogo ampliada: cabe ao integrador testar no SDK em sua janela exclusiva.

## Limites e dependências

A edição reorganizou detalhes do carrinho de louça da Torre para talheres/bandejas e ajustou pequenos utensílios; não mudou arquitetura, posição das mesas ou circulação. Figurantes, mãos e louça distante são detalhes ilustrativos, não personagens interativos. As refeições de fundo não devem representar escolhas do jogador.

Menu do dia legível e sinalização textual de devolução sugeridos na auditoria permanecem como dependências de camada contextual do runtime; não foi fixado cardápio no PNG. O acréscimo de decoração existe apenas nas variantes ocupadas para preservar as bases vazias pedidas: se houver troca visível entre vazio/ocupado no mesmo evento, quadros e vasos também mudarão. Integrador deve usar transição apropriada; continuidade decorativa absoluta entre estados exigiria futura variante vazia decorada, que não foi criada sem consumidor.

Presença de NPC nomeado responsável deve impedir duplicação de atendente se um roteiro futuro o introduzir. No rastreio atual não foi identificado responsável nomeado pelo bufê; os atendentes são figurantes.

Nenhum runtime, HTML, áudio, SDK ou commit foi alterado/executado. Sem temporários novos descartáveis; provas e backups são evidências finais. TodoWrite indisponível na sessão; execução acompanhada por este relatório e manifesto.

Etapas concluídas: rastreio e contrato; produção das três âncoras e três noites; revisão visual/crop e verificação de proveniência. Integração e QA no motor permanecem com o integrador.

## Complemento: placas físicas no mundo

Solicitação posterior do integrador msg_3b89f149743c: compor oferta e devolução nas superfícies reais, sem gerar outro fundo. Quads nativos estimados visualmente, ordem TL/TR/BR/BL, válidos como proposta para os pares dia/noite:

| Local | Oferta | Devolução |
| --- | --- | --- |
| Bandejão | (1000,220),(1180,220),(1180,295),(1000,295) | (1545,540),(1640,545),(1640,600),(1545,592) |
| Polo | (580,245),(695,245),(695,292),(580,292) | (1460,470),(1550,493),(1550,540),(1460,515) |
| Torre | (170,525),(295,525),(295,580),(170,580) | (566,435),(625,435),(625,461),(566,461) |

Propostas usam parede ou frontal do serviço, sem cobrir comida/atendente. Validar perspectiva, sentido da sinalização e tamanho legível no compositor; a área de devolução Torre é pequena. São contrato de apoio físico, não prova de integração nem autorização para fixar cardápio que contradiga horário. Encaminhadas na mensagem msg_881495b58839; nenhum PNG foi modificado neste complemento.
