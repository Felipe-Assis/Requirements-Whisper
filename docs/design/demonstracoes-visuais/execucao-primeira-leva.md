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
| FIX | ESC, para evitar concorrência em folhas de favores | Separar fases da folha da Prova e fazer o Campus Avesso mostrar lugares e fotos consistentes com o que aconteceu. | Claude Opus 5.5 para UX e roteiro. GPT-6.2 Sol para conferências pontuais. [Correções](escolhas-e-favores.md) |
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
