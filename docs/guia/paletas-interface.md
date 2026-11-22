# Paletas e ações reconhecíveis

Leva 2, pacote PAL ([execução](../design/demonstracoes-visuais/execucao-demais-levas.md)). Este guia registra a direção escolhida, o que entrou no jogo, as medidas de contraste e o que os outros módulos devem preservar ao adotar a mesma linguagem.

## O problema visto nas capturas

As capturas anteriores à mudança mostravam três pontos:

- **A Prova não tinha superfície própria.** A folha usava o mesmo painel escuro do notebook e das atividades. Em `prova_questao`, foco, alternativa marcada e "Solução possível" eram três azuis diferentes (`#99ccff`, `#285a85`, texto `#99ccff`). Em cinza, a alternativa marcada e a ociosa ficavam com 1,8:1 entre os fundos.
- **Confirmar, Desfazer e Voltar tinham o mesmo peso.** Os três botões eram iguais e ficavam na mesma linha. A ação que entrega a resposta não se distinguia da saída.
- **Produto e navegação se misturavam.** No notebook da Saúde, "Seguir a conversa" usava o azul do ByeByeFumo. Parecia um botão do sistema clínico, não a saída da cena.

A caixa de fala já funcionava sobre fundo claro e escuro (texto `#f5f0e7` sobre `#192c32`, 12,8:1). Ela virou a referência da camada de navegação e não mudou.

## Alternativas comparadas

| | A · Camadas com acento próprio (escolhida) | B · Reforçar o painel escuro único |
|---|---|---|
| Ideia | Navegação em petróleo e latão, a família da moldura da caixa de fala. O produto mantém a cor da marca. A Prova vira papel fosco, com grafite para o rascunho e a caneta verde da Helena para a orientação. | Mantém o painel `nb_*` em todas as telas e corrige só os estados: contorno de foco e botão principal cheio. |
| O que a pessoa reconhece | Onde está: conversa, tela de um produto ou folha avaliada. Também identifica, em qualquer camada, qual botão confirma e qual volta. | O que está focado e qual botão confirma. A superfície continua igual em todo lugar. |
| Custo | Estilos novos e tema opcional na folha. Os outros módulos migram aos poucos. | Menor, mas exigiria mexer em `nb_botao`, compartilhado por Kanban, Mochila, contatos e chat. |
| Por que sim ou não | Atende ao pedido de separar produto, navegação e avaliação. Não sobrescreve identidades existentes, porque cada tela adota a linguagem por opção. | Não separa as camadas. Uma mudança global em `nb_botao` atingiria telas de outras frentes. |

A opção A foi escolhida. A metáfora da Prova vem da própria cena: Helena termina "COM CONSULTA" com outra cor de caneta, e a folha passa de rascunho a lápis para entrega e devolutiva. O verde foi escolhido porque o vermelho daria um tom punitivo à orientação, que no jogo é uma ajuda.

## Regras por camada

1. **Foco é contorno.** No cromo escuro, o contorno é latão ou creme. No papel, é petróleo de 5 px. Em superfície clara de produto, o botão fica latão com contorno escuro. Nenhum foco depende apenas da troca de cor.
2. **Marcado é barra lateral e texto.** A alternativa marcada ganha barra de grafite, fundo grafite claro e peso. O leitor de tela ouve "marcada, ainda não confirmada". A ficha aberta no notebook ganha a barra azul do produto.
3. **Ação principal é cheia e fica à direita.** Sobre o cromo escuro, usa latão com tinta escura (`pal_acao_primaria`). Sobre superfície clara, usa petróleo com texto branco (`pal_acao_primaria_clara`).
4. **Voltar tem só contorno e fica à esquerda** (`pal_acao_voltar`). O mesmo desenho marca o "Voltar" dos menus do jogo.
5. **A ação secundária é discreta** (`pal_acao_secundaria`). Ela fica ao lado da principal, sem contorno nem preenchimento forte.
6. **O acento identifica a superfície.** Ele não deve ocupar a tela inteira. O azul do ByeByeFumo continua no cabeçalho e nos dados; a navegação não o usa.

## O que entrou no jogo

| Superfície | Mudança | Arquivo |
|---|---|---|
| Tokens e estilos | `PAL`, `pal_caixa` (contorno e barra em pixels fixos), `pal_sublinhado`, `pal_margem`, estilos `pal_acao_*` e `prova_*` | [paletas.rpy](../../game/ui/styles/paletas.rpy) |
| Folha dos favores | Parâmetro opcional `tema`. Sem tema, o layout continua o mesmo. Com `tema="prova"`, a folha usa papel com margem, alternativas em cartão, orientação "de Helena" em caneta verde e prévia em grafite. Voltar fica à esquerda; Desfazer e Confirmar, à direita. Ids, retornos e `alt` padrão foram preservados. | [00_comum.rpy](../../game/story/favores/00_comum.rpy) |
| Prova | Só formatação: `tema="prova"` nas duas folhas da cena e em `prova_questao`. Regras, `favor_escolher`, notas e saídas não mudaram. | [02_prova.rpy](../../game/story/favores/02_prova.rpy) |
| Notebook da Saúde | "Seguir a conversa" usa a ação principal da navegação, não o azul do produto. A ficha aberta ganha barra lateral. | [evidencia_notebook_saude.rpy](../../game/scripts/mechanics/evidencia_notebook_saude.rpy) |
| Menus do jogo | "Voltar" tem contorno e ganha latão no foco. | [screens.rpy](../../game/screens.rpy) (`return_button`) |
| Menu rápido | No foco, o texto fica latão sobre um fundo levemente claro. Em Auto ou Pular ligado, aparece sublinhado de latão com texto branco. Antes, os dois estados tinham a mesma cor. | [screens.rpy](../../game/screens.rpy) (`quick_button`) |

A caixa de fala, o menu de escolhas e as cores das marcas ficaram como estavam.

**Movimento e avanço rápido:** a mudança não acrescenta animação nem transição. O pulo e o avanço não passam por telas novas.

**Texto maior:** a folha usa o tamanho de texto da tela, e as colunas rolam por roda, arrasto, setas e Page Up/Down. O texto da Prova cabe sem cortar os botões; uma prévia longa rola dentro do papel.

## Contraste medido

Relação WCAG 2.1 sobre a cor efetiva. Em composições translúcidas, a medida considera a cor composta sobre o fundo informado. O mínimo é 4,5:1 para texto e 3:1 para contornos e formas que identificam o estado.

| Par | Frente | Fundo | Contraste |
|---|---|---|---|
| Fala: texto sobre a caixa | `#f5f0e7` | `#192c32` | 12,8:1 |
| Menu rápido: texto | `#dae7e7` | `#142b30` | 11,7:1 |
| Menu rápido: indisponível | `#819699` | `#142b30` | 4,8:1 |
| Menu rápido: foco (latão sobre fundo claro composto) | `#f7cc7e` | `#314549` | 6,7:1 |
| Menu rápido: sublinhado de ligado | `#d4ad5a` | `#142b30` | 7,0:1 |
| Menus: texto do Voltar | `#f3eee2` | `#0f1a1e` | 15,3:1 |
| Menus: contorno do Voltar | `#8ea3a4` | `#0f1a1e` | 6,7:1 |
| Menus: contorno de foco | `#d4ad5a` | `#0f1a1e` | 8,4:1 |
| Prova: título no cromo | `#f3eee2` | `#172a30` | 12,9:1 |
| Prova: origem no cromo | `#b9c6c4` | `#172a30` | 8,5:1 |
| Prova: tinta no papel | `#22292d` | `#f3eee2` | 12,7:1 |
| Prova: nota no papel | `#535b5e` | `#f3eee2` | 6,0:1 |
| Prova: alternativa no cartão | `#22292d` | `#fbf8f1` | 13,9:1 |
| Prova: borda do cartão contra a coluna | `#857c68` | `#e6dfcf` | 3,1:1 |
| Prova: contorno de foco contra a coluna | `#173d47` | `#e6dfcf` | 8,8:1 |
| Prova: texto da marcada | `#22292d` | `#e1dccf` | 10,8:1 |
| Prova: barra de grafite da marcada | `#4b5459` | `#e1dccf` | 5,7:1 |
| Prova: caneta verde no cartão | `#2e6a4e` | `#fbf8f1` | 6,0:1 |
| Prova: caneta verde na anotação | `#2e6a4e` | `#e4ede4` | 5,3:1 |
| Prova: caneta verde em alternativa marcada | `#2e6a4e` | `#e1dccf` | 4,7:1 |
| Ação principal: tinta no latão | `#1b2326` | `#d4ad5a` | 7,5:1 |
| Ação principal no foco | `#1b2326` | `#ecd08a` | 10,6:1 |
| Ação principal: anel de foco contra o cromo | `#fff6dc` | `#172a30` | 13,8:1 |
| Ação secundária: texto | `#f3eee2` | `#22393f` | 10,5:1 |
| Ação secundária indisponível | `#8a9b9e` | `#1d2d32` | 4,9:1 |
| Voltar: contorno contra o cromo | `#8ea3a4` | `#172a30` | 5,6:1 |
| Notebook: texto da saída | `#ffffff` | `#1f4a52` | 9,7:1 |
| Notebook: saída contra a tela clara | `#1f4a52` | `#f3f6fa` | 9,0:1 |
| Notebook: saída no foco (tinta no latão) | `#1b2326` | `#d4ad5a` | 7,5:1 |
| Notebook: contorno de foco contra a tela | `#163a41` | `#f3f6fa` | 11,3:1 |
| Notebook: texto da ficha aberta | `#203044` | `#d6e0ec` | 10,0:1 |
| Notebook: barra da ficha aberta | `#173b74` | `#d6e0ec` | 8,2:1 |

Dois pares foram corrigidos durante a medição. O anel de latão sobre a tela clara do notebook tinha 2,0:1; agora o botão fica latão com contorno escuro. A borda dos cartões da Prova tinha 1,4:1 e passou para `#857c68`.

## Como foi verificado

- Fiz capturas pelo motor antes e depois, com e sem texto maior. Elas mostram a fala sobre o quarto de manhã e à noite, a escolha, as Preferências, a Questão 1 da Prova com orientação aberta e uma alternativa marcada, o foco em "Confirmar escolha", o notebook da Saúde com uma ficha aberta e o foco na saída, além de uma folha de favor sem tema. Também converti as capturas para cinza. A suíte é [paletas_interface.rpy](../../game/tests/paletas_interface.rpy); as imagens ficam fora do repositório, em `RW_INSPECAO_DIR`.
- Em cinza, os estados continuam distintos na Prova: foco tem contorno grosso, marcada tem barra lateral e fundo, a solução possível é indicada por texto e peso, e a alternativa ociosa é um cartão claro. Confirmar fica claro e cheio, e Voltar tem só contorno.
- Os testes da Prova, do notebook, da rolagem por toque e dos favores continuam passando. Eles cobrem os mesmos ids, retornos e regras.
- **Lacunas:** não houve sessão com jogadores; a avaliação foi feita por captura e execução da tela. O toque foi coberto pelos testes de rolagem existentes, não por um aparelho. A variante `small` do notebook não foi capturada.

## Migração para outros módulos

Cada módulo adota a linguagem quando for tocado. Use os estilos `pal_*`, não os valores copiados, para manter a mesma relação de foco e estado.

- **Kanban do GranaGo** ([kanban_granago.rpy](../../game/scripts/mechanics/kanban_granago.rpy)): o quadro é produto e mantém o roxo e o lima do GranaGo. "Continuar com este plano" é a ação principal; "Fechar o post-it" e "Fechar o celular" são saídas. Hoje o foco do cartão (`st_kanban_cartao`) só troca a cor para lima. Quando o módulo for alterado, acrescente contorno no foco e barra lateral no cartão escolhido. Coloque a saída à esquerda com `pal_acao_voltar` e a principal à direita com `pal_acao_primaria_clara`, sobre a tela clara.
- **Compasso** ([oficina_farol.rpy](../../game/scripts/mechanics/oficina_farol.rpy)): a ameixa `#42283f` é a marca. "Reabrir com este motivo" é a ação principal da bancada, e "Limpar motivo" é secundária. A navegação que sai da bancada deve usar `pal_acao_*`; o hover cheio em ameixa continua dentro da tela do produto. Mantenha "Gestão interna" e "Consulta pública" como alternância de visão, não como ação principal.
- **Favores** ([00_comum.rpy](../../game/story/favores/00_comum.rpy)): outra folha pode criar o próprio tema passando `tema="<nome>"`. Copie o bloco `prova_*` com outro prefixo e acrescente o nome em `favor_folha`. Não altere o tema `None`: várias histórias e testes dependem do layout atual. A leva PRO (Prova manipulável) deve reaproveitar `prova_opcao`, `prova_anotacao` e `prova_rascunho`, para que o registro e o balcão pareçam parte da mesma folha.
- **O que preservar em qualquer tela:** o foco precisa ter forma; o estado marcado precisa de barra ou rótulo; Voltar fica à esquerda com contorno; a ação que confirma fica à direita e cheia. A cor da marca fica dentro da superfície do produto.
