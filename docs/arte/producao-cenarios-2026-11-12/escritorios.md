# Escritórios Saúde e Compasso — produção de 12/11/2026

**Entregue: arte de nove fundos, inspecionada visualmente.** Cinco substituições Saúde e quatro arquivos novos Compasso, pelo `image_gen` built-in, uma chamada por PNG. As duas âncoras foram avaliadas antes das sete derivações. Sem mudanças de runtime, HTML, áudio ou CGs; sem SDK ou commit nesta frente.

## Arquivos

| Família | Caminhos em `game/images/bg/` | Uso confirmado |
| --- | --- | --- |
| Saúde/Polo | `escritorio_interior_manha.png`, `escritorio_interior_tarde.png`, `escritorio_interior_noite.png` | Atos 1–5 e mesa Saúde/intermissões |
| Saúde/Polo | `escritorio_interior_festa.png` | `scene_15_aniversario_surpresa` |
| Saúde/Polo | `escritorio_interior_vazio.png` | Mantido no escopo solicitado; referência legada em `MAPA_MEIOS.elevador.fundo` não torna a sala um elevador |
| Compasso/Torre | `compasso_escritorio_manha.png`, `compasso_escritorio_tarde.png`, `compasso_escritorio_noite.png` | Chegada, trabalho e janela de implantação Corporativo; baia em `intermissoes_corporativo` |
| Compasso/Torre | `compasso_escritorio_festa.png` | `co_14_comemoracao`, às 17h30 |

Não foi produzido `compasso_escritorio_vazio.png`: nenhum consumidor próprio foi encontrado. As quatro variantes foram confirmadas com o integrador `ctx_025ed6959295`. Os caminhos Saúde permanecem familiares; os corporativos precisam do remapeamento por localidade.

[escritorios.json](escritorios.json) registra prompts integrais, referências, nativos do gerador, dimensões, hashes e avaliação de cada saída. Os cinco originais anteriores estão em [escritorios-originais](_deprecated/escritorios-originais/), com hashes próprios; sua origem é anterior a esta sessão. Todos os nove ativos têm **1536×1024**, bytes idênticos aos nativos, sem filtros, recortes ou upscale local. Não se declara Full HD nativo.

## Decisões de arte e QA

**Saúde:** refinamento da geometria existente. Mantidos enquadramento, pilares, caixilhos à direita, teto, quadro de duas folhas ao fundo, estante, café lateral, mesas e corredor. Piso de madeira com brilho contido, tecido azul das cadeiras, gaveteiros metálicos e laminado se distinguem. A vista passa a vegetação e blocos baixos, coerente com Polo. Pessoas fixas e dashboards genéricos foram removidos em todas as variantes: elenco e conteúdo do trabalho pertencem à cena. A tarde agora é diurna, aproximadamente 14h30, sem sol enorme de pôr do sol. Manhã é mais suave; noite tem downlights e reflexos internos; vazio tem luz difusa e luminárias apagadas.

**Compasso:** nova arquitetura de andar corporativo alto, com baias, divisórias baixas, carpete, laminado claro, estrutura metálica e sala de vidro ao fundo. O caixilho e a faixa de concreto dialogam com a fachada da Torre e o acabamento com o saguão aprovado. Telhados de outros edifícios aparecem abaixo da vista; não há copas de árvores ao nível dos olhos. Corredor central e porta ao fundo esquerdo preservam circulação. Não reutiliza literalmente a sala pequena da Saúde nem o coworking do Casarão. Manhã/tarde/noite mantêm os mesmos móveis e vista, com sombras e fontes próprias. A noite serve à janela de mudança sem antecipar resultado algum.

**Festas:** sem trabalhadores concentrados em dashboards. Saúde recebe bandeirolas, balões e bolo de chocolate em carrinho lateral, com corredor livre; uma cadeira intermediária esquerda foi retirada nesse estado para acomodar o carrinho. Compasso recebe decoração contida, carrinho lateral e bolo retangular com topo neutro; luz geral apagada e luz de fim de tarde seguem a surpresa das 17h30. O elenco entra via sprites/CGs, sem pessoas genéricas permanentemente desenhadas.

Todas as referências usadas foram abertas com `view_image` antes da geração: originais Saúde, academia manhã, fachada Polo, fachada Torre e saguão/elevador. S1/S4/C1/C2/C3 também foram inspecionadas para continuidade. A aceitação visual conferiu arquitetura, circulação, materiais, luz, ausência de resultados fictícios e estabilidade entre variantes. Não é prova de alinhamento pixel a pixel: pequenos detalhes de textura e traço podem variar.

## Telas e objetos dependentes da cena

Monitores estão neutros/escuros. Isso elimina dashboards fictícios, **mas ainda não representa o produto funcionando**. A integração deve mostrar o artefato da etapa em camada ou abrir a UI existente quando a fala focaliza uma tela:

| Contexto | Conteúdo controlado necessário |
| --- | --- |
| Saúde, preparação/requisitos/testes/implantação | Artefato ByeByeFumo correspondente ao caso e ao estado real, sem sucesso ou aprovação antecipados |
| Compasso, chegada | SGC legado; C1 já possui composição própria e não deve usar coordenadas do novo BG |
| Compasso, trabalho | Chamado/fila/auditoria/Compasso conforme a etapa; não repetir pizza/gráfico genérico |
| Compasso, implantação | Resultado real e sequência de mudança; pizza fria e roteiro CAB são props da cena/CG, não permanentes no BG noturno |
| Festa Saúde | Slides/fotos/cartões se escolhidos; velas acesas só durante o momento apropriado |
| Festa Compasso | Imagem comestível do SGC no topo do bolo e eventual inscrição quando aplicável; caneca branca/faixa azul e cartão conforme escolha. Não gerar texto de sucesso dentro do fundo |

O bolo corporativo tem topo deliberadamente neutro: esta entrega **não resolve** a fala sobre chamado 48213, Solução vazia e “Resolvido”. Usar artefato controlado em camada ou plano de inspeção/CG; a perspectiva e o tamanho pequeno do carrinho não permitem prometer texto legível no BG. O mesmo vale para props recebidos/consumidos: o carrinho é base de festa, não motor de estado.

## CGs afetadas — lista exata

Nenhuma destas cinco imagens foi editada; hashes de referência estão no JSON.

| Arquivo | Cena | Dependência encontrada visualmente |
| --- | --- | --- |
| `game/images/cgs/s1.png` | `scene_2_escritorio` | Conserva sala Saúde e elenco, mas tem dashboards repetidos e skyline urbano antigo. Atualizar telas/vista preservando personagem, pose e câmera da CG |
| `game/images/cgs/s4.png` | `scene_15_aniversario_surpresa` | Festa em contracampo mantém linguagem da Saúde; monitores têm gráficos, vista ainda antiga e bolo/decor diferem da base refinada. Compatibilizar sem recriar elenco |
| `game/images/cgs/c1.png` | `co_01_chegada` | Mostra sala da Saúde, madeira e estante. Precisa de fundo corporativo com baias/carpete/vista elevada, preservando pessoa e monitor composto; retângulo atual `(960,175,540,360,1671,941)` pertence somente a esta CG |
| `game/images/cgs/c2.png` | `co_14_comemoracao` | Já possui divisórias, mas conserva piso/estante/vista antiga e luzes acesas. Compatibilizar com arquitetura Compasso e surpresa; manter elenco e props narrativos validados |
| `game/images/cgs/c3.png` | `co_18_implantacao_avaliacao` | Mesa de trabalho noturna aparece na sala antiga; atualizar entorno corporativo e vista alta preservando as duas pessoas, pizza, roteiro e papel das telas |

S6 é sala de validação médica, **não afetada** por esta separação. U2 pertence a outro contexto; nenhuma CG adicional foi encomendada por esta entrega. Alterar uma CG com tela composta exige revalidar a geometria própria antes de reaplicar seu retângulo.

## Dependências externas reportadas

- `sala_reunioes_manha/tarde` ainda aparece em `co_02_ciclo_legado`, `co_05_entrevista`, `co_13_arquitetura` e `co_15_gestao`. Separar os escritórios não resolve a identidade desses ambientes; coordenação deve conferir lugar/andar real, sem transformar a sala de vidro incidental do BG numa substituição automática de CAB.
- O campo legado `MAPA_MEIOS.elevador.fundo` menciona escritório vazio; o seletor novo usa saguão. Não promover o fundo Saúde a elevador nem produzir Compasso vazio para disfarçar essa referência.
- `logic/audio_local.rpy` e `data/audio_local.json` têm regras pelo prefixo/nome antigo, inclusive festa e noite. Integrador/responsável de áudio devem acompanhar aliases novos; nenhuma alteração feita aqui.
- `tests/reacoes_visuais.rpy` ainda mapeava Corporativo para escritório Saúde durante a leitura. Deve seguir o novo local no QA.

## Composição e verificação pendentes

Aprovação de arte não equivale a QA no motor. O encaixe `fit cover` de 3:2 para 1920×1080 corta verticalmente; medir hotspots e áreas de tela depois dessa transformação. No Compasso, a mesa frontal direita encobre parte de um sprite posicionado ali: preferir corredor central ou máscara própria, nunca apoiar pessoa em pé sobre tampo. Na Saúde, preservar transformações existentes e verificar a cadeira removida no estado festa. Fundo sem pessoas não dispensa poses sentadas/oclusão quando a cena pede alguém numa estação.

Restam ao integrador: aliases e consumidores, conteúdo de tela, props variáveis, captura com sprites/HUD/fonte ampliada, teste de alternância entre festa/horários e restauração, coordenação de CGs e áudio. Não foi iniciado SDK, Docker, helper ou commit. Não foram criados temporários; nativos permanecem no destino padrão do image_gen e os originais arquivados são documentação permanente. TodoWrite não está disponível; o JSON registra três etapas desta frente.
