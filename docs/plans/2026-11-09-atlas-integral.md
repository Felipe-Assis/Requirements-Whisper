# Atlas integral — execução

Objetivo: apresentar todo o jogo integrado, com referências verificáveis ao código e aos arquivos, sem alterar as mecânicas. A apresentação anterior de melhorias e o atlas histórico continuam disponíveis.

Arquitetura: HTML/CSS/JavaScript locais; inventário reproduzível em Python sem dependências; guia narrativo revisado separadamente. Funciona por arquivo no Firefox. O catálogo não chama o backend do chat nem lê saves do jogador.

Direção visual: preservar azul, menta e âmbar do catálogo; imagens reais do jogo como foco. Navegação por capítulos, galeria filtrável, ficha de cada arquivo e mapas com atividades. O usuário deve reconhecer o jogo e distinguir arquivo disponível, referência estática, captura real e demonstração documental.

TodoWrite não está disponível nesta sessão. Este registro mantém um único passo em andamento.

- [x] completed — Confirmar a base integrada e isolar trabalho em X:, preservando mudanças locais do autor.
- [x] completed — Inventariar arquivos e enriquecer histórias, mecânicas, documentos, elenco e mapa com três agentes em paralelo.
- [x] completed — Montar o atlas completo com navegação, filtros, visualização ampliada e referências.
- [x] completed — Revisar cobertura, caminhos, consistência dos dados e interação no navegador em desktop e celular.
- [x] completed — Integrar na main local, remover worktree e abrir o HTML no Firefox.

## Responsabilidades

- atlas_inventario: gerador, inventário atual e testes de integridade.
- atlas_historia: guia das três rotas, mecânicas, artefatos, finais e limites comprovados.
- atlas_revisao: cobertura independente e revisão final, sem editar jogo.
- coordenador: HTML/CSS/JS, navegação, verificação visual, documentação e integração.

## Critérios de aceitação

- Todos os arquivos de mídia rastreados em game/ aparecem no inventário, inclusive sem referência literal encontrada.
- Expressão, alias e figurino são conceitos distintos. Personagem sem sprite tem estado explícito.
- Mapa apresenta localidades, pontos de interesse, agendas e deslocamentos, sem inferir abertura em tempo real de uma partida.
- Guias das três rotas incluem escolhas e finais com fontes. Propostas não são apresentadas como implementadas.
- Navegação funciona offline, por teclado, com foco visível, retorno de modal e filtros com contagens e estado vazio.
- Inventário pode ser regenerado e checado; metadados estáticos não são prova de alcançabilidade nem de diversão.
- Arquivos do jogo e manifests históricos não mudam nesta entrega.

## Entrega

Implementação em `a138536`; ajuste de LF/CRLF em `cde4af8`. Ambos integrados à main local. O inventário passou novamente na pasta principal, assim como as 389 verificações de preservação. Worktree e branch de trabalho removidos pelo Git; alterações locais preexistentes do autor preservadas. Firefox aberto em `docs/catalogo/integral.html`, com título confirmado.

A remoção de temporários foi recusada pela política automática. O diretório `X:/dev-tmp/Requirements-Whisper/atlas-integral` conserva capturas e logs desta validação e uma pasta de testes vazia; não há servidor de validação ativo nem worktree nele. Não foi usada outra ferramenta para contornar a recusa.
