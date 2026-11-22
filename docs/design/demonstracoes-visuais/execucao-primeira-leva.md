# Primeira leva de demonstrações visuais

A primeira leva precisa dar vontade de mexer em alguma coisa. O jogador escolhe uma vitrine, monta um plano, examina objetos das cenas ou testa uma hipótese. O aprendizado vem da resposta do lugar, do aplicativo ou de alguém da história. A [revisão das campanhas e dos favores](../2026-11-22-demonstracoes-visuais-em-cena.md), os [cadernos](README.md) e o [repertório de interações](repertorio-de-interacoes.md) são a base.

## Despachos

| ID | Dependência | Entrega | Modelo e escopo |
| --- | --- | --- | --- |
| ESC | Nenhuma | Sérgio vira o notebook para duas aberturas clicáveis, ambas válidas. O jogador compara, confirma e vê a abertura escolhida na volta. | Claude Opus 5.5 `high`. Cena, tela e teste do Catálogo. [Escolhas e favores](escolhas-e-favores.md) |
| QAD | Nenhuma | Montar duas vagas no quadro do GranaGo e ver a consequência concreta do plano na fala e no celular da Bia. | Claude Opus 5.5 `high`. Tela, apresentação e testes. Integrador Codex confere primeira tentativa, progresso e saves. [Quadros e Kanban](quadros-e-kanban.md) |
| CIN | Nenhuma | Tela comum do cinema com cor, barras e legenda refinadas. O halo estático entra se o contraste e a fluidez permitirem. | Claude Opus 5.5 `high`. Composição e testes. Usar as ilustrações atuais. [Cinema](cinema-e-projecao.md) |
| OBJ | Nenhuma | Tornar perceptível a interação espacial fora do quarto. Pilotar pontos clicáveis em duas cenas, com objeto em contexto, resposta curta e saída imediata. | Claude Opus 5.5 `high`. Exploração, encenação e testes. Usar e ampliar as affordances da exploração que já existe. |
| IMG | Em paralelo com a preparação de ROT | Ilustração de notebook frontal em cena, com área ampla para encaixar a UI fictícia nativa. | Codex e ImageGen. Uma peça para o close de Emily ou César. Confirmar o encaixe em tela grande e pequena. |
| ROT | IMG se o enquadramento exigir a peça | A Saúde apresenta duas cópias verificáveis da ficha na bancada. Preparar o retorno visual da evidência apenas quando constar na partida. | Claude Opus 5.5 `high` na composição e no roteiro. Codex na integração e nos testes. [Campanhas e atuação](campanhas-e-atuacao.md) |
| FIX | Nenhuma, com Prova e Campus Avesso em arquivos próprios | Separar fases da folha da Prova e fazer o Campus Avesso mostrar lugares e fotos consistentes com o que aconteceu. | Claude Opus 5.5 `medium`. Corrigir as duas cenas e rodar as regressões do recorte. [Correções](escolhas-e-favores.md) |
| SCROLL | Nenhuma | Rolar o conteúdo das listas de lugares e visitas com o dedo. Um gesto sobre o botão rola e um toque curto seleciona. | Claude Opus 5.5 `high`. Diagnóstico de viewport, acessibilidade e regressão da lista, dos painéis e das visitas afetadas. [Mapa](../../../game/scripts/mechanics/mapa_screen.rpy#L803) |
| INT | Patches verificados | Teste cruzado, verificação visual, integração e entrega local. | Coordenação Codex. Claude Opus 5.5 para revisão de composição e texto quando precisar de outra rodada. |

O Compasso, a cabine opcional, a mesa de montagem completa e outros objetos pela cidade são expansões. O primeiro uso em cada contexto precisa comprovar que o gesto é legível e compensa o tempo de cena.

## Objetos e cenário

Usar um indício visível ou uma fala curta para chamar atenção. Destacar os pontos examináveis de forma discreta e exibir seu nome quando focados. O jogador pode passar direto. Uma lista equivalente permite explorar com toque, teclado e texto maior. Cada objeto precisa mostrar algo que a conversa guarda, dar contexto ao espaço ou reagir a uma decisão. A entrada da exploração precisa ficar clara mesmo para quem passou reto pela primeira vez.

Reaproveitar os dados e os padrões de [exploração de interiores](../../../game/scripts/mechanics/interiores_exploracao.rpy) e [objetos do quarto](../../../game/scripts/mechanics/quarto_objetos.rpy). Evitar uma segunda mecânica de inventário. Quando a interação só observa, ela não concede item, amizade ou avanço. Se a cena mostra um plano confirmado, o quadro se atualiza a partir dos dados do plano.

## Aceitação

- Jogável por toque e teclado com foco claro, texto maior e movimento reduzido. A saída permanece à vista.
- A ação tem resposta causal ou editorialmente distinta em pelo menos dois estados. Quem preferir seguir direto consegue fazê-lo nos trechos opcionais.
- Os testes do recorte cobrem cancelar, confirmar e revisitar quando aplicável. O carregamento e o rollback conservam as regras vigentes.
- Conferir lint do SDK, testes do recorte e a partida integrada. Documentar onde a observação foi por captura, execução da tela ou emulação.

## Imagem do notebook da Saúde

A [moldura ilustrada](../../../game/images/evolucao/jogabilidade/notebook_bancada_saude.png) foi feita no Codex com ImageGen, usando o [enquadramento da avaliação](../../../game/images/cgs/s6.png) e o [notebook da república](../../../game/images/evolucao/jogabilidade/notebook_mesa_manha.png) como referências de traço e material. O arquivo tem 1536 × 1024 px com transparência. O painel interno útil vai aproximadamente de (174, 54) a (1361, 769). Ele deve receber conteúdo nativo do Ren’Py. Se o tamanho da tela exigir, a variante compacta preserva a mesma informação e usa menos moldura.

O controle de implementação fica no run do Orca `run_750105403d39`. As evidências e os limites da leva são registrados na entrega.

## Percursos implementados

- **Objetos em cena.** Logo após conhecer a equipe da Saúde, Emily aponta o quadro e as pastas. O post-it pode ser recolocado e Robert percebe. Ao conhecer o GranaGo, Tainá aponta o mural, e o teste do aparelho mais velho tem um retorno de Davi. Em ambos os lugares, **Seguir** deixa a exploração para trás. O SDK passou os seis casos novos, os 13 casos das salas e os três do quarto. O autopiloto de desenvolvimento chegou ao epílogo nas três rotas. [Saúde](../../../game/story/act1_descoberta/scene_2_escritorio.rpy) · [Startup](../../../game/story/rota_startup/st_01_chegada.rpy) · [Testes](../../../game/tests/cena_olhar.rpy)
- **Cinema.** A cor, o preto e o halo são aplicados pelo motor. Os 13 quadros do filme e do curta conservam os arquivos originais. A sessão usa texto maior e alvos de toque ampliados. O Enter respeita o foco em **Encerrar exibição**. Os 50 casos de `cinema_localidades` passaram na variante de tela pequena. [Tela](../../../game/scripts/mechanics/cinema_projecao.rpy) · [Testes](../../../game/tests/cinema_localidades.rpy)
- **Bancada da Saúde.** César vira o notebook para mostrar as duas cópias da ficha. O jogador toca nos registros, vê a contagem antes e depois e pode seguir. A consulta mostra se a cadeia atual já tem evidência de bancada. Texto maior e tela pequena usam o enquadramento compacto com saída fixa. Foram 26 casos verdes em `evolucao_saude`, incluindo consulta sem gravar, fechamento e avanço rápido. [Cena](../../../game/story/act5_implementacao/evolucao_saude.rpy) · [Notebook](../../../game/scripts/mechanics/evidencia_notebook_saude.rpy)
- **Catálogo do Sérgio.** As duas imagens mostram jeitos diferentes de abrir a loja. Dá para ampliar cada página e simular uma ligação para ver onde a pessoa encontra a resposta. A escolha confirmada aparece na volta ao balcão. A suíte do Catálogo passou em 19 casos, incluindo teclado, cancelar, carregar, rollback, rotinas de manutenção e retorno. [Cena](../../../game/story/favores/11_catalogo.rpy) · [Páginas](../../../game/story/favores/11_catalogo_paginas.rpy)
- **Kanban do GranaGo.** Na semana 5, o jogador preenche duas vagas movendo cartões. O post-it recupera o relato da Bia. Quando o plano perde uma parte necessária, ela mostra o efeito no celular. O jogador pode retomar os cartões que escolheu e revisá-los. O quadro reflete a decisão confirmada. Passaram 21 casos com 86 asserções no código integrado em tela pequena. [Cena](../../../game/story/rota_startup/st_15_gestao.rpy) · [Quadro](../../../game/scripts/mechanics/kanban_granago.rpy)
- **Prova e Campus Avesso.** A folha aparece em branco durante a prova, com respostas na entrega e corrigida na devolutiva. Antes de fotografar, o Campus Avesso mostra cartões de lugar. Na seleção, ele mostra os quadros que a partida escolheu, usando uma foto existente quando ela corresponde ao quadro. O teste integrado passou nos 11 casos da suíte, incluindo texto maior, retorno e ordem da série. [Prova](../../../game/story/favores/02_prova.rpy) · [Campus Avesso](../../../game/story/favores/08_campus_avesso.rpy)
- **Rolagem.** No mapa, a falta do arraste nativo dos viewports fazia um gesto sobre o botão ser tratado como escolha. A lista, o painel e o resumo agora aceitam o gesto. A lista de salas internas já fazia isso e entrou na regressão. Também foi aplicado o arraste nativo às opções de folhas de favores, à mochila, ao seletor de rastreabilidade e às opções da revisão de escrita. No SDK, os 11 casos de `rolagem_toque` passaram com a variante de toque. [Mapa](../../../game/scripts/mechanics/mapa_screen.rpy) · [Regressão](../../../game/tests/rolagem_toque.rpy)

No candidato HTML5 local, o teste abriu a lista da semana 3 do Corporativo em um iframe no Chromium, perfil de toque Android, com texto maior. O gesto começou sobre **Conversar com Rosângela** e mudou a posição da lista de 0 para 205 em paisagem (844 × 390) e de 0 para 168 em retrato (390 × 844). A localização e o tempo ficaram iguais. Um toque breve abriu a opção do Edson. O código do mapa do candidato é o mesmo integrado à `main`. O teste usou emulação. A execução no Safari e em aparelhos físicos permanece sem evidência nesta rodada.

O lint integrado conservou apenas o aviso preexistente de prioridade de inicialização em `game/tests/playtest_campus.rpy`. O piloto de favores foi atualizado para reconhecer a tela da Prova e recolher a CG inicial sem abrir outra interação. Os nove percursos completos da Prova passaram nas três rotas e variantes de resposta. Os dois casos da suíte geral de revisão de aprendizado que falharam no percurso de Preferências também falham na base. A suíte de CGs dos favores teve timeouts fora do Catálogo e foi interrompida. A leitura de ritmo e de diversão com jogadores estreantes continua como parte do protocolo do projeto. [Piloto de favores](../../../game/tests/favores_historias.rpy)
