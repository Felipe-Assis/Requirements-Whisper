# Direção visual da integração

O mundo e as identidades do jogo completo são a referência. A arte nova melhora luz, materiais e composição, mantendo arquitetura, bairros e pessoas reconhecíveis. Os planos detalhados estão em `docs/plans/2026-11-09-integracao-arte-mundo.md` e `2026-11-09-execucao-acompanhamento.md`.

## Composição e interação

- Cenário ilustrado 2D, objetos com o mesmo contorno, acabamento e luz. Comparar o conjunto no motor, não somente PNGs separados.
- Objetos interativos em camadas com alfa e apoio físico; sem duplicata pintada no fundo. Recorte, posição e área de clique são revisados juntos.
- Destaque discreto no hover/foco, rótulo curto e alternativa por teclado. Inventário à esquerda, relógio à direita; personagens e nomes não podem ser cobertos.
- Variações de horário mantêm geometria e coordenadas. Figurino adicional mantém identidade e não sobrescreve a roupa atual.

## Documentos e instrumentos

As estruturas existentes `nb_*` organizam navegação e foco. Documentos usam superfície de papel claro, tinta escura, título, origem e estado; requisitos, critérios e revisão têm hierarquia própria. A área pode rolar e deve abrir pelo topo. Não comprimir texto para caber.

Oficinas representam instrumentos utilizáveis: aplicativo Trocado, formulário clínico e painel de chamados Farol. Botões e dados pertencem à interface simulada; orientação pedagógica fica fora dela. Mudanças no candidato afetam o resultado observado e invalidam evidência anterior.

A prévia da Trocado usa verde de produto (`#235949`), suporte `#dce8e1` e cartões claros `#fffdf7`. O componente `st_interface_previa` é a fonte dessa composição no organizador e na conversa final com Bia. A ordem usa `st_interface_ordem`; valores vêm da amostra atual. Não desenhar uma segunda versão estática que ignore as decisões.

## Feedback e limites

Item sai da mochila ao ser emprestado e volta ao ser devolvido. Garrafa permanece após beber; a condição cheia/vazia tem indicação visual e textual. Recusar ou repetir não concede recompensa extra. Animação complementa a informação e respeita movimento reduzido.

Usar nomes reais das rotas e NPCs. Não anunciar testes, integração bancária, entrega ou ganho de aprendizagem que o estado da partida não comprova. A ausência de informação tem texto próprio, sem preencher resultados fictícios.

## Aceitação visual

As bancadas mantêm os controles e a evidência em áreas com rolagem própria. Saúde usa três colunas: sequência e casos, ficha fictícia e rastro do ensaio. Farol mantém operações à esquerda e o painel SGC à direita, com seleção de chamado e alternância entre gestão e consulta pública. O rodapé de retorno fica fora dessas rolagens. A folha clara e os botões `nb_*` continuam como fontes de contraste e foco; a fonte maior usa 34 px no conteúdo funcional.

Inspecionar capturas reais em 1920×1080 e fonte maior, além de mouse/teclado. Confirmar nomes inteiros, leitura, foco, rolagem, retorno à cena, estado após salvar/carregar e alinhamento dos objetos. O verificador de frontend HTML não valida screens Ren’Py; lint também não comprova legibilidade.

## Agenda e autoria dos estilos

O calendário do campus usa duas páginas de papel, uma por noite disponível, com régua derivada da janela real da agenda (normalmente 18h30–20h). A extensão do bloco representa duração reservada, nunca presença nem tempo já gasto. Reserva, última combinação com a mentoria e presença são informações distintas. O rodapé de retorno permanece acessível fora da rolagem.

As consultas de artefatos vivos herdam os estilos `nb_*`. O Kanban separa escolhas do ciclo, itens adiados e evidências do ensaio. Cadastro e Farol mostram antes/depois somente quando a evidência corresponde à revisão e à amostra. Abrir o documento não executa teste, não publica uma entrega e não altera o estado do projeto.

Os estilos em `game/scripts/mechanics/notebook_screen.rpy` são a fonte de papel, tinta, títulos, foco e rolagem (`nb_documento*`, `nb_botao*`, `nb_vscrollbar`). A agenda e o painel de entrega herdam esses estilos. A faixa de duração usa as cores do produto já estabelecidas acima; não cria um segundo calendário nem relógio.
