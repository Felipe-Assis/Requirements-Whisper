# Revisão do guia e validação do jogo

**Objetivo:** documentar a campanha, as ramificações, as mecânicas e os recursos do checkout atual como guia e blueprint, com evidências separadas de interpretação artística.

**Fontes:** pedido do usuário; código em `game/`; inventários de `tools/`; documentação existente. A versão declarada em `game/options.rpy` é `1.8.0-trilhas`. Documentos históricos não são a especificação do runtime.

## Restrições

- Preservar alterações locais anteriores, saves, originais de arte e identificadores persistentes.
- Preservar o balanceamento e os assets. O usuário acrescentou nomear o colega de república e o instituto, documentar minijogos e falas por personagem e criar uma linha do tempo visual com ramificações.
- Usar `X:/dev-tmp/requirements-whisper/revisao-documental-20261114-01` para saídas descartáveis; conferir o caminho e limpar ao concluir.
- Não criar worktree ou ambiente Docker para leitura, documentação e testes disponíveis no SDK local.
- Commitar apenas a entrega desta tarefa na `main` local, sem trailers.
- TodoWrite não está disponível nas ferramentas desta sessão; esta lista registra o andamento, com um único passo ativo.

## Trabalho

- [x] Inventariar código, documentos, ferramentas, alterações prévias e resíduos; definir fontes e limites de validação.
- [x] Revisar roteiros das três campanhas, Joice e favores a partir dos labels, escolhas e estados reais.
- [x] Produzir guia de mecânicas, mapa, recursos, direção artística e contrato de expansão; revisar o HTML expositivo.
- [x] Executar lint, testes estáticos e percursos no motor; registrar resultados, falhas e cobertura real das ramificações.
- [x] Demonstrar acesso pelo mapa a todos os favores e localidades; separar fixtures de campanha, janelas incompatíveis e ramos exclusivos.
- [x] Documentar minijogos, perguntas/respostas, artefatos e identidades dos produtos; contar falas e aparições de todos os personagens.
- [x] Dar nomes ficcionais ao colega e ao instituto; criar linha do tempo HTML com cenas, ramos e eventos.
- [x] Medir gastos e recuperações de energia para revisão futura, sem rebalancear parâmetros nesta entrega.
- [x] Conferir links e navegação do guia; revisar consistência, limpar resíduos comprovados e ajustar `.gitignore`.
- [x] Integrar os arquivos da revisão na `main` local e conferir limpeza, alterações preservadas e espaço em disco.

## Divisão de responsabilidades

- `roteiros`: `docs/roteiros/` e bíblias de `docs/rotas/`.
- `blueprint`: `docs/guia/`.
- `guia_html`: páginas, scripts, estilos e instruções do catálogo HTML.
- Coordenador: índices, validação, relatório de consistência, limpeza, revisão cruzada e commit.

## Critérios de revisão

Os guias precisam distinguir recursos usados, recursos apenas disponíveis e propostas. Cada história deve permitir localizar início, condições, escolhas, consequências e recursos. Métricas de densidade são sinais para revisão, não medição de qualidade nem duração. Testes automáticos completos por rota não equivalem a todas as combinações de decisões nem a uma partida humana. Falhas preexistentes devem permanecer visíveis no relatório.

## Fechamento

Lint limpo; 434 testes Python aprovados (um ignorado), percursos e suites dirigidas registrados no relatório. Código integrado em `ff3b687`; documentação integrada no commit seguinte da `main`. A limpeza recursiva da pasta exclusiva e a remoção de arquivos temporários individuais foram bloqueadas pela política automática da ferramenta; os caminhos e tamanhos preservados estão no relatório. Nenhum contorno foi usado.
