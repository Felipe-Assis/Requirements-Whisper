# Identidade dos projetos e seus artefatos

Cada campanha tem um produto reconhecível dentro do notebook. A identidade do produto organiza informação, mas não troca os controles gerais do jogo nem concede evidência técnica. As marcas são texto nativo e um símbolo; dados, estado, foco e confirmação continuam desenhados pelo motor.

## Tokens e tipografia

| Produto | Papel | Tinta | Marca/cabeçalho | Título | Seleção | Símbolo |
|---|---|---|---|---|---|---|
| ByeByeFumo | `#f3f6fa` | `#203044` | `#2563eb` | `#173b74` | `#d6e0ec` | `images/brands/byebyefumo_icon.png` |
| GranaGo | `#f7f5ff` | `#241b3d` | `#5b3bc4` | `#5b3bc4` | `#c9f27a` | `images/brands/granago_icon.png` |
| Compasso | `#f4f1f4` | `#29232c` | `#42283f` | `#42283f` | `#e7c5b4` | `images/brands/compasso_icon.png` |

O GranaGo usa total destacado, cartões claros e a ordem de módulos escolhida pelo jogador. Compasso enfatiza identificação, estado, solução e histórico, com cobre `#a85532` nos eventos. ByeByeFumo usa seções e campos clínicos alinhados sobre papel frio. Metadados usam `#52647a`, `#66577d` e `#655164`, respectivamente.

As três fontes gerais — diálogo, nome e interface — são **DejaVuSans.ttf**, em [gui.rpy](../../game/gui.rpy). A assinatura de produto usa `gui.interface_text_font`, negrito e tamanho relativo ao texto da tela. O símbolo tem área de 48×48 com `fit="contain"` sobre branco. Não há palavra-marca embutida nesse símbolo. Fontes, estados de botão e cores canônicas estão em [produtos.rpy](../../game/ui/styles/produtos.rpy); GranaGo preserva o prefixo técnico `miudo_*`.

Um componente novo deve usar esses estilos e distinguir repouso, foco, seleção e indisponibilidade com texto além da cor. Uma imagem ilustrativa pode mostrar um documento, mas números, versão e resultado que dependem da partida pertencem à UI nativa. Para expandir a identidade, confira contraste no componente real e fonte maior, não só uma amostra de paleta.

## Tipos de artefato

| Tipo | O que representa | O que não se pode inferir |
|---|---|---|
| Ilustração estática | Exemplo contextual mostrado durante a conversa | Que o conteúdo foi produzido ou validado pelo jogador |
| Documento dinâmico | Estado, anotação ou relatório construído da partida | Que abrir o documento realizou a ação descrita |
| Artefato vivo | Antes/depois da revisão atual da oficina | Que a revisão atual já foi incorporada à entrega |
| Cópia da entrega | Configuração e evidências publicadas no painel | Que mudanças posteriores na bancada atualizem a cópia |
| Prévia para Joice | Cópia compartilhada para comentário visual | Que a oficina passou nos casos técnicos |

## ByeByeFumo

| Recurso | Onde e como é usado |
|---|---|
| `cadastro_screen.png` | Tela ilustrativa de cadastro na implementação; não é a ficha editável |
| `main_screen.png`, `main_screen_old.png` | Ilustrações de listagem/estado do módulo; conferir cada ocorrência na [matriz por cena](recursos-por-cena.csv) |
| `listagem_screen.png` | Arquivo ilustrativo preservado sem referência literal encontrada no runtime atual; não equivale a uma tela demonstrada |
| Ficha de revisão Fagerström | Documento após o registro de inspeção: faixa 0–10, recusa de 11 e fronteiras propostas; conserva primeira análise |
| Requisito → critério → teste | Projeção das ligações escolhidas em `saude_rast_acesso`; não executa testes |
| Cadastro antes/depois | Sequência, acordo provisório, caso atual, candidato e rastro do último ensaio válido |
| Entrega | Cópia publicada e avaliação dos cinco casos da amostra |

A ficha de Fagerström é um exemplo didático de especificação. Seus valores no roteiro não são uma oficina clínica completa nem orientação de atendimento. O cadastro usa dados e identificadores de demonstração.

## GranaGo

| Recurso | Onde e como é usado |
|---|---|
| `st_app_gastos.png` | Ilustração de aplicativo; a bancada funcional usa lista e total nativos |
| `st_quadro_kanban.png` | Referência ilustrativa; quadro vivo separa itens no ciclo, adiados e evidências |
| `st_diagrama_arquitetura.png` | Apoio à conversa de arquitetura; acordo de integração continua no estado narrativo |
| `st_painel_metricas.png` | Material de apresentação; não é resultado calculado pela oficina de exclusão |
| Ficha de experimento | Distingue 22% em 30 dias de retenção semanal 41%→57%; 312 estudantes é relato da equipe, não cálculo da bancada |
| Composição do aplicativo | Ordem de total, lançamentos e ações escolhida pelo jogador |
| Entrega | Amostra, patch e três resultados de cancelar/confirmar/desfazer incorporados à demonstração |

O quadro vivo só aparece depois do planejamento. Ler o quadro não move cartões nem conclui itens. Lista, total e recuperação compartilham a identidade violeta/lima; lima não significa dinheiro recebido.

## Compasso e legado SGC

| Recurso | Onde e como é usado |
|---|---|
| `co_sgc_legado.png` | Referência do legado e composição do monitor na CG C1 |
| `co_farol_consulta.png` | Apoio ilustrativo da consulta; a operação nativa lê estado público da amostra |
| `co_farol_arquitetura.png` | Apoio ilustrativo; diagrama vivo detalha cliente → autorização → SGC/API → histórico |
| `co_farol_auditoria.png` | Referência de trilha; a tabela nativa usa eventos efetivamente gerados |
| Evolução da consulta | Último caso com revisão, patch, descrição e amostra compatíveis; compara antes/depois |
| Reabertura | Estado atual após operação permitida, motivo e solução anterior preservada |
| Entrega | Configuração e casos incorporados; uma consulta de outro setor não pode passar por ocultar botão |

O legado permanece dono do chamado; o módulo não deve escrever por fora da integração. Aparência da consulta e autorização do servidor são responsabilidades distintas. O texto apresentado ao solicitante omite nota interna e não lhe concede acesso à trilha.

## Fontes para ampliar documentos

[artefatos_vivos.rpy](../../game/logic/artefatos_vivos.rpy) define projeções e condições de abertura; [artefatos_vivos.rpy de telas](../../game/scripts/mechanics/artefatos_vivos.rpy) apresenta os dados; [correspondencia.rpy](../../game/logic/correspondencia.rpy) reúne documentos e mensagens; [joice_previa.rpy](../../game/logic/joice_previa.rpy) guarda cópias compartilhadas; [entrega_projeto.rpy](../../game/logic/entrega_projeto.rpy) conserva as entregas. Os arquivos ilustrativos ficam em [images/artifacts/](../../game/images/artifacts/).

Uma expansão deve declarar ID, origem, estado, corpo, dados usados, condição de disponibilidade e limite da evidência do novo documento. Se a informação for só um pedido ou uma pergunta, escreva isso no próprio conteúdo; não a apresente como correção já executada.
