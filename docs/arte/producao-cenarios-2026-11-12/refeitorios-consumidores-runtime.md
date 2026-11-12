# Refeitórios e copa GranaGo — consumidores para produção

Inspeção visual de `game/images/bg/refeitorio_tarde.png` por view_image em 12/11/2026. A imagem atual mostra restaurante pequeno com toalhas, tapete, balcão de bar e muitas garrafas; não mostra fila de bandejas ou distribuição de refeições. Nenhum dos quatro usos abaixo corresponde integralmente a essa função. Preservar o original como proveniência; escolher Polo para refinamento do caminho legado evita remapear seu alias histórico, mas exige retirar a linguagem de bar. Isso é uma decisão de compatibilidade de consumidor, não aprovação da arquitetura atual como refeitório.

| Localidade | Consumidor | Hora confirmada | Necessidade |
| --- | --- | --- | --- |
| Polo, refeitório térreo | `intermissoes_saude.rpy` POI refeitorio; `scene_11_almoco_equipe` | cena 13h12→13h24; POI dinâmico | Mesas e bandejas, refeição de equipe; preservar caminho legado se refeito; variantes somente conforme janela real |
| Torre, refeitório 2º andar | `intermissoes_corporativo.rpy` POI refeitorio; `co_10_almoco` | 12h30→13h30; intermissões 1–7 dinâmicas | Andar amplo, fila de bandejas/bufê; mesa perto da janela e mesa do meio; família própria |
| Universidade, prédio bandejao | `intermissoes_startup.rpy` POI bandejao; observações semanas 2/3/4/5/7/8 | blocos existentes, selector por relógio | Distribuição de refeições universitárias, bandejas, circulação; família própria, sem assumir mesmo prédio do Polo |
| Casarão, copa do coworking | `st_10_almoco` | 12h30→13h30 | Marmita coletiva, mesa comprida e bufê improvisado; não é café público térreo, nem bandejão; família/ângulo interno próprio |

Não alterar o almoço Startup para bandejão: isso mudaria o roteiro. Não alterar o café do andar Corporativo para térreo. A definição dos nomes finais pertence à coordenação/produtor; o integrador remapeará consumidores somente após arte entregue e verificada.

Testes de identidade previstos: os três POIs precisam resolver famílias distintas; almoço Startup precisa da copa interna; visitantes de diferentes rotas no mesmo lugar conservam a mesma família. Capturas devem conferir apoios das mesas e pessoas com diálogo normal/ampliado, sem desenhar comida/pessoas obrigatórias na base quando pertencem ao estado da cena.
## Contrato enviado ao produtor

Terminal `term_d62f31c2-f890-4d78-91c5-107d6df048b9`: quatro bases confirmadas em `game/images/bg/`: `refeitorio_tarde.png` (Polo refinado), `refeitorio_torre_tarde.png`, `bandejao_universitario_tarde.png`, `copa_casarao_tarde.png`. Apesar do sufixo tarde, luz diurna neutra para almoço; Polo também abre 9h30 na semana 8.

Variantes necessárias por janelas efetivas: `refeitorio_noite.png`, `refeitorio_torre_noite.png`, `bandejao_universitario_noite.png`. Polo semanas 2/5/6 chega 19h30; Torre semana 2 vai 16h30–19h30 sem fechamento; bandejão semana 5 vai 16h–19h30 aberto. Os fechamentos explícitos Torre semana 8 e bandejão semana 6 não são regras globais para as demais semanas. Nenhum gate será inventado para cobrir ausência de arte. Copa Casarão só tem consumidor 12h30, sem variante noturna solicitada.

Nenhum dos três almoços consta como momento de CG em `data/cgs.rpy`. Sprites atuais usam posições left/right_zoom; produtor alertado para piso e mesa sem interseção. Integração e QA aguardam entrega; nenhum alias remapeado nesta preparação.