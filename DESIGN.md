# Direção visual da integração

O mundo e as identidades do jogo completo são a referência. A arte nova melhora luz, materiais e composição, mantendo arquitetura, bairros e pessoas reconhecíveis. Os planos detalhados estão em `docs/plans/2026-11-09-integracao-arte-mundo.md` e `2026-11-09-execucao-acompanhamento.md`.

## Composição e interação

- Cenário ilustrado 2D, objetos com o mesmo contorno, acabamento e luz. Comparar o conjunto no motor, não somente PNGs separados.
- Objetos interativos em camadas com alfa e apoio físico; sem duplicata pintada no fundo. Recorte, posição e área de clique são revisados juntos.
- Destaque discreto no hover/foco, rótulo curto e alternativa por teclado. Inventário à esquerda, relógio à direita; personagens e nomes não podem ser cobertos.
- Variações de horário mantêm geometria e coordenadas. Figurino adicional mantém identidade e não sobrescreve a roupa atual.

## Documentos e instrumentos

As estruturas existentes `nb_*` organizam navegação e foco. Documentos usam superfície de papel claro, tinta escura, título, origem e estado; requisitos, critérios e revisão têm hierarquia própria. A área pode rolar e deve abrir pelo topo. Não comprimir texto para caber.

Oficinas representam instrumentos utilizáveis: aplicativo GranaGo, formulário clínico ByeByeFumo e painel de chamados Compasso. Botões e dados pertencem à interface simulada; orientação pedagógica fica fora dela. Mudanças no candidato afetam o resultado observado e invalidam evidência anterior.

A identidade dos produtos fica em `game/ui/styles/produtos.rpy`; a moldura externa continua no notebook. As marcas são texto nativo em DejaVu Sans, com símbolos transparentes em 48 × 48 px sobre uma pequena superfície branca.

| Produto | Cores e tipografia | Composição |
| --- | --- | --- |
| GranaGo | Violeta `#5b3bc4`, seleção lima `#c9f27a`, papel quase branco `#f7f5ff`, tinta `#241b3d`; marca em caixa mista | Lista vertical de gastos, total destacado e cartões claros. O lima indica seleção, sem significar lucro ou ensaio aprovado. |
| Compasso | Ameixa `#42283f`, cobre `#a85532`, papel `#f4f1f4`, tinta `#29232c`; marca em maiúsculas | Identificação, estado, solução e histórico com marcas de cobre para eventos existentes. SGC continua sendo o legado. |
| ByeByeFumo | Azul `#2563eb`, título `#173b74`, papel frio `#f3f6fa`, tinta `#203044`; marca em caixa mista | Campos clínicos alinhados, ficha e rastro separados. |

O componente `st_interface_previa` é a fonte da composição do GranaGo no organizador, nos artefatos e nas cópias para Bia ou Joice. A ordem usa `st_interface_ordem`; valores vêm da amostra atual. `co_farol_chamado` conserva a mesma identidade Compasso na bancada e no antes/depois. Estilos e IDs internos anteriores continuam válidos. Não desenhar outra versão estática que ignore as decisões.

## Feedback e limites

Item sai da mochila ao ser emprestado e volta ao ser devolvido. Garrafa permanece após beber; a condição cheia/vazia tem indicação visual e textual. Recusar ou repetir não concede recompensa extra. Animação complementa a informação e respeita movimento reduzido.

Usar nomes reais das rotas e NPCs. Não anunciar testes, integração bancária, entrega ou ganho de aprendizagem que o estado da partida não comprova. A ausência de informação tem texto próprio, sem preencher resultados fictícios.

## Aceitação visual

O tocador é uma recompensa opcional após um favor concluído. Na Mochila usa uma
linha própria, sem um sexto tile; o corpo pode rolar e o fechamento fica fora da
rolagem. A lista do tocador também tem rolagem própria e nomes apenas de músicas
encontradas nesta partida. “Escolhida” aparece em texto, além do destaque visual.
Enter escolhe, Esc volta à mochila, e o retorno à trilha da história fica sempre
visível. Fonte maior mantém o mesmo fluxo e os estilos `nb_*`.

As bancadas mantêm os controles e a evidência em áreas com rolagem própria. Saúde usa três colunas: sequência e casos, ficha fictícia e rastro do ensaio. Compasso mantém operações à esquerda e o painel SGC à direita, com seleção de chamado e alternância entre gestão e consulta pública. O rodapé de retorno fica fora dessas rolagens. A moldura `nb_*` mantém navegação e rolagem; as superfícies e os botões dos produtos têm contraste e foco próprios. A fonte maior usa 34 px no conteúdo funcional.

Inspecionar capturas reais em 1920×1080 e fonte maior, além de mouse/teclado. Confirmar nomes inteiros, leitura, foco, rolagem, retorno à cena, estado após salvar/carregar e alinhamento dos objetos. O verificador de frontend HTML não valida screens Ren’Py; lint também não comprova legibilidade.

## Agenda e autoria dos estilos

O calendário do campus usa duas páginas de papel, uma por noite disponível, com régua derivada da janela real da agenda (normalmente 18h30–20h). A extensão do bloco representa duração reservada, nunca presença nem tempo já gasto. Reserva, última combinação com a mentoria e presença são informações distintas. O rodapé de retorno permanece acessível fora da rolagem.

As consultas de artefatos vivos usam a moldura `nb_*` e os estilos do produto por dentro. O Kanban separa escolhas do ciclo, itens adiados e evidências do ensaio. Cadastro e Compasso mostram antes/depois somente quando a evidência corresponde à revisão e à amostra. Abrir o documento não executa teste, não publica uma entrega e não altera o estado do projeto.

Os estilos em `game/scripts/mechanics/notebook_screen.rpy` são a fonte de papel, tinta, títulos, foco e rolagem (`nb_documento*`, `nb_botao*`, `nb_vscrollbar`). A agenda e o painel de entrega herdam esses estilos. A faixa de duração usa as cores do produto já estabelecidas acima; não cria um segundo calendário nem relógio.

## Catálogo HTML por localidade

O atlas é um guia expositivo, em português, da história, das rotas, das pessoas e das mecânicas. A galeria por lugares do mapa permite consultar os recursos do mundo descrito no guia; comparações antigas ficam em `_deprecated`. Os capítulos temáticos devem ser acessíveis diretamente sem redirecionamento para a versão histórica. Não traduzir contagem de arquivos em aprovação de campanha.

A linha do tempo organiza oito semanas por rota e liga decisões à cena que as contém. Marcos opcionais mostram janela, custo e condição, com links às fichas; não devem parecer uma agenda em que todos os eventos já aconteceram. A rota usa botões com estado textual, e as camadas de Joice, favores e recursos podem ser ocultadas. Em tela estreita, campanha e oportunidades ficam empilhadas. Os tokens são os mesmos do atlas; `timeline.css` não cria outro tema.

Os tokens canônicos permanecem em `docs/catalogo/integral.css`: tinta `--ink` #102a36, papel `--paper` #f1f5f1, destaque `--mint` #7dc7b5, âmbar `--amber` #edbe6b e foco `--focus` #954c00. `localidades.css` consome esses tokens; títulos editoriais e corpo Segoe UI preservam o atlas existente. Sem novo sistema de tema.

Lugar, busca, tipo e horário são restauráveis pela URL. Filtros vazios têm recuperação explícita; paginação usa Mostrar mais. Cada imagem abre diálogo nativo com Escape, retorno de foco e link original em tamanho completo. A galeria atual exclui `_deprecated`; o histórico preserva origem, hashes e links redirecionados. Verificar teclado, viewport estreito, estado sem resultados e falha de imagem.

| Capability | Canonical owner | Source of truth | Allowed variants | Verification |
|---|---|---|---|---|
| Select/Listbox | native | `integral.html` e `localidades.js` | Tipo e horário, sem escolhas obrigatórias | Teclado e URL |
| Form | filtros locais | `localidades.js` | Consulta sem envio e sem validação de dados | Vazio e limpar |
| Scrollbar | navegador | `localidades.css` | Rolagem de página e diálogo | Teclado e viewport estreito |

### Ocorrências e evidências — 13/11

O filtro Estado reutiliza o select nativo e a URL (`estado`). Cards e lightbox distinguem referência, reserva, proposta e execução amostrada. O check exige imagem, fontes, teste e captura com hashes correspondentes; mudanças invalidam a evidência, sem apagar o histórico. Cada ocorrência mostra label/cena, rota, semana, horário e condição, incluindo desconhecido explícito. Vazio intencional é atributo contextual separado do estado de execução. Não usar cor como única indicação nem tratar aprovação artística como execução.
