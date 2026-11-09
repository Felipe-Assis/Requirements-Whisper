# Integração das duas versões

## Base e diagnóstico

A entrega é a cópia completa em `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`. A edição 1.3 parte de `d76f97b`, que já continha a abertura, três rotas, mapa com agendas, mochila, transições e atlas. O desenvolvimento desta rodada ocorre em `X:/dev-tmp/Requirements-Whisper/evolucao-mundo/worktree`, ligado a esse repositório. O diretório inicial da ferramenta, `Documents/GitHub/Requirements-Whisper`, é outra cópia: não é o destino.

O doador mais rico é `X:/dev-tmp/requirements-whisper/campanha-completa/worktree`: HEAD `c934289`, mas com 108 alterações locais na varredura. Seu conteúdo útil não está todo no commit nem no pacote Windows antigo. Não apagar esse worktree após a integração seletiva. O inventário legível por ferramentas está em [worktrees-2026-11-09.json](worktrees-2026-11-09.json); a avaliação complementar está em [revisao-doador.md](revisao-doador.md).

A divergência não foi apenas visual. O doador usa campanha/agenda/projetos próprios, arquivos `.rpy` na raiz e outra identificação dos personagens. A base completa usa `game/`, três fluxos de história, estado de intermissão por rota e semana, contatos e registros próprios. Trocar a entrada ou copiar as telas sem adaptar o estado produz exatamente as regressões relatadas: começar no escritório, perder circulação e mostrar recursos que não refletem a história.

## Decisões de integração

| Elemento | Conflito ou risco | Decisão nesta entrega |
|---|---|---|
| Abertura e escolha do estágio | O doador começa por uma campanha curta | Preservar quarto, coleta, currículo, escolha de Saúde/Trocado/Farol e encadeamento original. |
| Mapa e deslocamento | Navegação do doador substitui mapa por listas | Manter mapa ilustrado, NPCs/agendas, viagens e alternativa por lista. Acrescentar circulação interna depois de entrar. |
| Interiores | Duas escalas e modelos de estado | Usar os POIs e custos existentes. Mudar de sala no mesmo prédio não cobra uma nova viagem. Não criar calendário paralelo. |
| Faculdade | Doador tem planejamento próprio de noites | Adaptar aula/grupo opcionais ao tempo livre existente, com tempo/energia explícitos e histórico por semana. Não substituir a narrativa por agenda automática. |
| Relógio e mapa | Fundo fixado no início do bloco; quarto noturno às 15h52 | Escolher mapa pela hora atual; novas artes tarde/noite preservam geografia. Retornos que dizem ser noturnos avançam até 18h sem voltar um relógio já adiantado. |
| Escrita de requisitos | Painel genérico; entrada podia perder texto ao carregar | Folha de documento, campos, pedido de origem, revisão e checklist. Texto em edição revertível; testar save/load e reescrita. Autoavaliação não é correção semântica automática. |
| Plano de entrega | Menu narrativo pouco parecido com trabalho real | Quadro de backlog e seleção com capacidade visível. Manter IDs, escolhas, primeira tentativa e efeitos posteriores de cada rota. |
| Rastreabilidade | Blocos densos e navegação difícil | Matriz com requisito, critério e teste, lacunas explícitas e invalidação ao editar. Preservar teclado e julgamento existente. |
| Protótipos/documentos | Estado independente da campanha curta | Manter oficinas adaptadas a cada rota, documentos do notebook e protótipo Trocado que já lê o estado do jogador. Não importar flags homônimas da campanha. |
| Figurinos | Nomes/rostos distintos no doador | Não transformar Sabrina em Emily nem Júlio em Joseph. Gerar alternativas a partir das referências canônicas; 23 personagens com sprite têm ocasião explícita. Os seis contatos sem sprite permanecem descritos como tal. |
| Objetos | Arte antiga e transform de NPC colocando notebook no chão | Reutilizar laptop/celular compatíveis do doador; gerar caderno, garrafa e caneta. O caderno do doador foi descartado após a inspeção do fundo opaco. Imagens em novos caminhos, escala própria e apoio na mesa. Mochila/relógio aprovados permanecem. |
| Diálogo | Moldura removida e nome no limite superior | Reutilizar a arte da moldura, recalcular bordas e margens; nome dentro da caixa, texto maior e menu rápido com espaço próprio. |
| Monólogos | Reflexão somente em texto | Notebook na mesa e caderno visual com registros efetivamente descobertos nas três rotas; nunca inventar uma decisão. |
| Celular | Histórico zerado e respostas sem etapa | Histórico por contato, respostas locais por marcos reais e proteção contra resposta tardia em outro contato. Preservar contrato remoto, sem alegar validação de um serviço externo não testado. |
| Catálogo | Mockups podiam parecer prova de implementação | Atlas gerado dos arquivos, descrição de funcionamento, limites e capturas do motor. Atualizar manifesto e registrar revisões intencionais, sem apagar baseline histórico. |

## Portas de verificação

1. Lint compilado sem problemas e testes de estado das três rotas.
2. No motor: escrita/save/load/rollback, planejamento, matriz, circulação, campus, horários, encontros com roupas e abertura.
3. Capturas normais e com texto maior: verificar nome, rodapé, foco, botões, objetos e proporções.
4. Preservação: confrontar mudanças intencionais com contrato histórico e atualizar apenas hashes revisados, com justificativa.
5. Atualizar atlas, commit e fast-forward na `main` local; conferir que mudanças preexistentes do autor continuam intactas.

## Evitar nova confusão

Na cópia principal, abrir `Jogar.cmd`. Ele resolve e exibe projeto, revisão Git e SDK, e recusa abrir uma cópia em outro caminho. A janela e o menu mostram `1.3-integrada`. Para diagnóstico sem abrir o jogo: `Jogar.cmd -Verificar`. Worktrees são ambientes de implementação/QA, não uma instalação nova a entregar ao jogador. O pacote antigo da campanha e o doador continuam identificados como referência; nenhuma deleção nem reset foi autorizado para eles.
