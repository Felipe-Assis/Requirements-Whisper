# Auditoria e direção de arte dos cenários

**Objetivo:** apresentar problemas e propostas antes de gerar imagens, usando as oito referências aprovadas pelo usuário como padrão de qualidade.

**Arquitetura:** revisão documental dos PNGs e dos aliases/cenas atuais. Separar acabamento, identidade, função do ambiente, conteúdo de telas e comportamento de iluminação. HTML local com exemplos existentes e planos ainda não executados; nenhum runtime ou asset será alterado nesta etapa.

**Tecnologia:** arquivos Ren'Py e PNG existentes, Markdown e HTML/CSS/JavaScript locais sem dependências externas.

**Especificação:** solicitação do usuário em 11/11/2026: luz, reflexos, detalhe, profundidade, diferenciação entre prédios, consultório mais plausível, telas coerentes, praia real, espaços universitários e fachadas com passagem de tempo.

## Acompanhamento

1. Concluído: comparar referências e cenários; conferir compartilhamentos e filtros; consolidar parecer visual e rastreio técnico inicial.
2. Concluído: ampliar a diretriz e o plano por cenário com integração nas três rotas, transições, fachadas, quantidades e dependências de CGs e objetos. Ajustes finais de redação e consistência continuam na revisão do documento.
3. Concluído: HTML com 24 fichas, oito referências, cinco módulos de novos ambientes e matrizes de rotas e produção; revisão cruzada e navegador em desktop/celular, incluindo fonte raiz de 32 px, sem bloqueadores restantes.
4. Concluído: evidências e limites registrados; conjunto documental verificado para registro na main local e abertura no Firefox. Nenhuma imagem ou lógica foi alterada por esta entrega.

## Responsabilidades paralelas

- Direção técnica: `docs/design/auditoria-cenarios-mapeamento-2026-11-11.md` e eventual JSON; aliases, usos, transformações, telas e locais existentes.
- Parecer visual independente: `docs/design/auditoria-cenarios-parecer-visual-2026-11-11.md`; observações das imagens reais e propostas.
- Documento visual: os quatro arquivos `docs/catalogo/cenarios-direcao-arte*.js`, HTML e CSS; síntese visual e ligação ao atlas.
- Versão e transições: `docs/validacao/auditoria-versao-transicoes-2026-11-11.md`; leitura de branches, pacote e condições do fluxo.
- Composição: `docs/validacao/auditoria-composicao-cenas-2026-11-11.md`; notebook, retratos e planos junto às mesas.
- Novos lugares: `docs/design/novos-cenarios-integracao-rotas.md` e `novos-cenarios-composicao-interacao.md`; roteiro, navegação, objetos e matriz de produção proposta.
- Coordenador: síntese, diretriz geral, conferência do HTML, preservação das alterações de terceiros e commit.

## Restrições

- Usar apenas a cópia canônica em `GitHub/Renpy Projects/Requirements-Whisper`.
- Não gerar, substituir nem retocar imagens nesta entrega.
- Não presumir que um arquivo é ativo, antigo ou errado apenas pelo nome ou pela data.
- Manter geometria e hotspots como padrão; propor separações de salas somente de forma explícita, com função e dependências.
- Telas precisam corresponder ao roteiro e à etapa; arte ilustrativa estática não equivale a um protótipo operável.
- Preservar trabalho preexistente e a entrega 1.7.0-cenas.
- TodoWrite não está disponível no ambiente; este acompanhamento manteve uma única etapa coordenadora em andamento até o encerramento.

## Encerramento

- HTML: 24 fichas, oito referências, cinco módulos de novos ambientes, 15 linhas de integração por rota e 15 linhas de produção.
- Revisão independente sem bloqueadores; navegador em 1440×900 e 390×844, fonte normal e raiz de 32 px, filtros, imagens, âncoras, modal, Escape e foco conferidos.
- Inventário, produção e substituições condicionais separados: 17/27 caminhos novos, 26/36 no recorte, R de 0 a 9 bases existentes eventualmente refeitas. Ônibus passa por avaliação da âncora antes das variantes.
- Problemas de composição e limites das transições registrados em relatórios próprios, sem alegar correções no motor.
- 97 hashes de assets e 63 arquivos preexistentes do autor preservados na conferência.
- Temporários próprios de QA retidos em `X:/dev-tmp/requirements-whisper/auditoria-cenarios-html/` após rejeição da limpeza pela revisão automática. Não houve tentativa de contornar o bloqueio. Nenhum worktree foi criado por esta rodada.

## Complementos pedidos pelo usuário

- Investigar o pacote 1.7.0-cenas e possíveis transições sem imagem; não confundir roteiro sem chamada com asset ausente ou branch não integrada.
- Conferir composição do quarto, retratos de mensagens sob a caixa de diálogo e NPCs em ambientes com mesas. Registrar causas confirmadas e hipóteses separadamente.
- Detalhar integração de praia, laboratório, biblioteca, salas clínicas e fachadas em cenas concretas, com escolhas, retornos e consequências propostas nas três rotas.
- Contar separadamente vistas-base, variantes de horário/clima, imagens adicionais e usos no roteiro; registrar o que cada transição ou fachada precisa refletir.
- Não presumir que uma imagem existente já serve como base aprovada: revisar desenho e acabamento, incluindo o ônibus, antes de derivar horários. Separar também o trabalho de refazer bases existentes da contagem de caminhos novos.
- As novas investigações são documentais nesta rodada. Correções no motor e geração de arte permanecem fora do conjunto de arquivos alterados.
- Três workers paralelos, sem responsabilidades de edição sobrepostas; nenhuma duplicação de worker existente.
