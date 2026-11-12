# Produção das transições — 12/11/2026

Escopo entregue: sete variantes novas e um refinamento da base do ônibus (R=1 nesta frente). Todas as oito saídas foram geradas com `image_gen` built-in, inspecionadas visualmente e copiadas sem recorte, filtro ou reamostragem. São PNGs nativos de 1536×1024, como as bases. Prompts completos, referências, origem das saídas e SHA-256 estão em `transicoes.json`.

## Avaliação das seis bases antes das variantes

| Base | Decisão | Evidência visual e limite |
| --- | --- | --- |
| Ônibus | Refinar | Preservada câmera do corredor, bancos azuis, barras amarelas e passageiros de costas. A antiga paisagem afirmava uma viagem pela orla e o acabamento tinha névoa/grão uniforme. Nova âncora redesenha tecido com costuras, metal, vidro com reflexos e asfalto/borracha; avenida urbana discreta substitui mar e marcos costeiros. Âncora inspecionada antes de gerar dia/noite. |
| Metrô | Manter | Perspectiva longitudinal coerente, barras com brilho direcional, assentos foscos e reflexos de luz do túnel. A iluminação artificial permite usar a mesma imagem em qualquer horário. Diagramas de linha são incidentais, sem valor de mapa navegável. |
| Calçada | Manter | Árvore em primeiro plano, mosaico e fachadas dão profundidade; sombras acompanham o piso. É vista residencial carioca específica, não rua genérica de todo destino. |
| Campus | Manter | Portão, blocos de concreto, alameda e palmeiras mantêm escala e separação de planos. Usar como circulação/entrada universitária, não porta da clínica. |
| Elevador | Manter | Vidro, inox e pedra respondem de maneira distinta; catracas e recepção identificam saguão térreo. Não representa cabine em movimento nem andar superior. |
| Escada | Manter | Madeira usada, azulejo e reboco, janela arqueada e sala visível mantêm identidade do casarão. Base existente representa fim de tarde, não qualquer horário diurno. |

As seis bases e as referências academia manhã/tarde, galeria e coworking tarde foram abertas com `view_image` antes da produção. A linguagem adotada conserva ilustração 2D, textura e profundidade; não migra para fotografia. O hall foi referência adicional explícita de materiais na geração da âncora do ônibus.

## Arquivos entregues e seleção recomendada

Todos os caminhos abaixo pertencem a `game/images/bg/`. A seleção deve considerar o horário do segmento da viagem; estas faixas são recomendação para a integração, não alteração de relógio ou regra já aplicada.

| Família | Dia / manhã e início da tarde | Fim de tarde | Noite |
| --- | --- | --- | --- |
| Ônibus | `transicao_onibus_dia.png` (novo) | `transicao_onibus.png` (refinado) | `transicao_onibus_noite.png` (novo) |
| Metrô | `transicao_metro.png` | Mesmo arquivo | Mesmo arquivo |
| Calçada | `transicao_calcada.png` | Mesmo arquivo, enquanto compatível com luz natural | `transicao_calcada_noite.png` (novo) |
| Campus | `transicao_campus.png` | Mesmo arquivo, enquanto houver luz diurna | `transicao_campus_noite.png` (novo) |
| Hall térreo | `transicao_elevador.png` | Mesmo arquivo diurno | `transicao_elevador_noite.png` (novo) |
| Escada | `transicao_escada_dia.png` (novo) | `transicao_escada.png` | `transicao_escada_noite.png` (novo) |

Como ponto de partida: dia 06h–16h, fim de tarde 16h–18h e noite 18h–06h, alinhando a fronteira ao sistema temporal existente. Não usar sol dourado às 13h30 apenas porque o período se chama tarde. Não há variante de chuva; chuva expressa no roteiro exige seleção contextual ou cartão. Não cobrar tempo novamente por mostrar arte.

Para deslocamento entre andares superiores, usar cartão quando o saguão térreo seria falso. A escada só serve ao acesso compatível do casarão. A calçada conserva seu marco carioca; preferir cartão se o trajeto exigir outra geografia. O ônibus novo não afirma orla, ponte ou destino específico. Não sobrepor NPCs de conversa ou hotspots à viagem modal.

## QA visual das saídas

| Saída | Conferência realizada |
| --- | --- |
| Ônibus refinado | Preservados câmera, passageiros, corredor e organização dos bancos. Reflexos nas janelas, costuras, bordas de metal e sombras de contato mais legíveis. Avenida urbana sem mar. |
| Ônibus dia | Céu claro, luz neutra e sombras menos alongadas; luminárias internas apagadas. Mesmos bancos, barras e vista urbana da âncora. |
| Ônibus noite | Céu escuro, luminárias do teto acesas, reflexos internos nas janelas, postes e janelas urbanas. Corredor visível sem feixes solares. |
| Calçada noite | Postes e luz da banca criam áreas locais no mosaico seco; fachadas e árvore continuam reconhecíveis. Sem sombra solar de folhas. |
| Campus noite | Lanternas dos pilares, balizadores e salas iluminadas diferenciam fontes; percurso, portão, palmeiras e edifícios preservados. |
| Hall noite | Exterior escuro, downlights e cabine aberta iluminam pedra e metal; removidas faixas diagonais do sol. Catracas e recepção preservadas. |
| Escada dia | Janela com céu claro e folhagem verde, reboco neutro, degraus e corrimão mantidos; removido banho de pôr do sol. |
| Escada noite | Janela escura, pendentes da sala e arandela localizada no alto da parede direita iluminam os degraus. Madeira permanece distinta do azulejo. |

As variantes noturnas acrescentam luminárias discretas onde a base não tinha fonte artificial suficiente: postes/arandela na calçada, balizadores no campus e arandela na escada. São pequenas diferenças permanentes entre horários, registradas como limite de continuidade; não alteram circulação, vãos ou câmera. Não usar dissolução perfeitamente alinhada de dia para noite como se os arquivos fossem camadas idênticas. Não foram adicionadas placas, textos essenciais ou personagens nomeados.

Aceite desta frente: inspeção visual das oito imagens produzidas e comparação com suas âncoras, mais validação de dimensões e igualdade de hashes entre saída nativa e arquivo entregue. Integração, crop/escala no canvas 1920×1080, HUD, texto ampliado, restauração de contexto, áudio e comportamento de pular ainda precisam de QA no motor pela frente responsável. Nenhum SDK foi lançado por este worker; nenhuma alteração em runtime/HTML/áudio e nenhum commit foram feitos.

## Preservação e proveniência

O ônibus anterior foi copiado antes da substituição para `_deprecated/originais-transicoes/transicao_onibus.png`, com SHA-256 `1867CA98B46A9A1512D7B3512DDF3B82432B9AED6538A7BFFC33B3EC6A1DC6A8`. As outras cinco bases permanecem nos caminhos originais com bytes mantidos. A primeira referência do prompt do ônibus aponta para o caminho ativo de então; seu insumo histórico é a cópia preservada, não a nova âncora. Dia/noite do ônibus derivam da nova âncora `AB56AA85240E967F4B062C1FD7C4F1FEDC9779ADE6E19AF29ADA07F394B104B9`.

Origem anterior das bases: acervo preexistente do projeto; autor/modelo/data original não foram inferidos. Saídas novas: ferramenta built-in nesta sessão, fontes nativas listadas no JSON. Arquivos do gerador no diretório gerenciado do Codex foram mantidos por orientação da ferramenta; todas as entregas estão copiadas no repositório. A remoção da pasta temporária vazia `X:\dev-tmp\requirements-whisper\transicoes` foi bloqueada pela política da ferramenta; fica para limpeza pelo coordenador. Sem Docker ou dependências instaladas.

## Controle do trabalho

TodoWrite não estava disponível nesta sessão. Etapas concluídas: leitura e inspeção das bases/referências; produção e inspeção da âncora e sete variantes; preservação, manifesto e verificação de arquivos. Integração e commit pertencem ao coordenador, conforme a divisão de trabalho.
