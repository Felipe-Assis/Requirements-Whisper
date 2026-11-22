# Levas de interações e direção da interface

A [primeira leva](execucao-primeira-leva.md) entregou o Catálogo, o Kanban, a bancada da Saúde, a projeção, a rolagem por toque e exploração em dois cenários. O notebook da Saúde foi a única ilustração nova dessa etapa. As [texturas de projeção](../../../game/images/favores/cinema/fx/cinema_fx_halo.png) são máscaras feitas por código. O [mapa das campanhas e dos favores](../2026-11-22-demonstracoes-visuais-em-cena.md) e os [cadernos](README.md) registram as outras oportunidades.

## Levas e decisões

Todo pacote começa com brainstorming. O worker compara ao menos duas formas de encenar o mesmo ponto e escolhe o gesto mais claro e interessante. Antes de aprovar, deve conseguir dizer o que a pessoa pode fazer, o que a cena mostra em resposta e se o gesto muda algo na partida. Onde já há uma boa interação, a escolha pode ser preservar ou encurtar a cena. Não transformar toda fala ou todo cenário numa atividade.

| Leva | Pacote | Resultado que precisa aparecer em jogo | Referência |
| --- | --- | --- | --- |
| 2 | PAL · Paletas e ações reconhecíveis | Brainstorming, auditoria de contraste e direção validada por Claude. Aplicar primeiro à caixa de diálogo, ao menu, ao notebook da Saúde e à Prova. Registrar o que outros módulos devem preservar. | [Paletas e ações](../../guia/paletas-interface.md) |
| 2 | OBJ · Mais lugares exploráveis | Estender a exploração do quarto e dos dois pilotos a outros pontos da história. Um objeto visível precisa reagir ou revelar algo e a saída continua livre. | [Repertório](repertorio-de-interacoes.md) |
| 2 | COMP · Compasso em cena | O jogador consulta no monitor um chamado coerente com a história e compara o que aconteceu no ensaio. As provas vêm da partida e as simulações têm rótulo próprio. | [Campanhas](campanhas-e-atuacao.md) |
| 2 | CAMP · Montar uma série | No Campus Avesso, o jogador muda a ordem dos três quadros olhando a série. O destino continua separado e respeita a autorização. | [Mesa de montagem](escolhas-e-favores.md#piloto-3--campus-avesso-a-mesa-de-montagem) |
| 3 | QUA · Quadros da Startup e da Saúde | Fazer os post-its mudarem durante a classificação e a projeção acompanhar a decisão de arquitetura. Reaproveitar quadros e fundos que já funcionam. | [Quadros e Kanban](quadros-e-kanban.md#suportes) |
| 3 | FAV · Escolhas e consequências pela cidade | Começar pelas duas aberturas do Portfólio, pelo caminho da panela no Jantar e por um aviso visível na Copa ou pela ordem dos cartões na Mostra. Após cada intervenção, conferir a reação e o retorno. | [Expansões dos favores](escolhas-e-favores.md#expansões) |
| 3 | PRO · Prova manipulável | Resolver a primeira questão atualizando o registro e conferindo o que o balcão mostra. Manter os resultados aceitos, a entrega e a devolutiva. Depende da linguagem de superfície da Prova. | [Questão jogável](escolhas-e-favores.md#questão-1-com-o-suporte-na-mão) |
| 3 | CIN · Cabine opcional | Comparar enquadramentos com Celina e ver onde um corte perde parte do quadro. A sessão principal mantém o ritmo, o custo e as saídas. | [Cabine](cinema-e-projecao.md#piloto-cin-2--janela-da-projeção-na-cabine) |
| 3 | NOV · Experimentos jogáveis | Comparar mecânicas novas e encaixar um protótipo curto que responda ao gesto do jogador. O experimento deve caber numa cena existente com saída fácil. | [Repertório](repertorio-de-interacoes.md) |
| 3 | SAÚDE · Telas do ByeByeFumo | Trocar as três capturas antigas das cenas de implementação por uma ficha DEMO e uma listagem coerente com a prática da partida. Conferir os dois ramos. | [Correção C-2](campanhas-e-atuacao.md#correções-de-coerência) |
| 3 | GRANAGO · O café duplicado | Reproduzir a perda de sinal no fluxo de sincronização e observar a diferença entre reenviar o mesmo gasto e registrar outro de mesmo valor. | [Piloto 4](campanhas-e-atuacao.md#piloto-4-o-fluxo-do-duplicado-granago) |
| 3 | COMPASSO · A fila de sábado | Mudar a ordem dos chamados na retrospectiva e conferir quem espera, com a lógica de prazos já usada no jogo. | [Piloto 3](campanhas-e-atuacao.md#piloto-3-a-fila-de-sábado-compasso) |
| Final | REV · Ritmo e integração | Jogar trechos no contexto, conferir texturas, leitura, toque, saída, consequências e o contraste entre escolhas reais e exercícios. Documentar a decisão sobre as oportunidades que sobraram. | [Validação da primeira leva](execucao-primeira-leva.md) |
| Final | DOC · Guia e HTML | Registrar no guia onde se encontra cada interação, o que o jogador faz e o que foi efetivamente validado. Usar um modelo leve para a edição do HTML e preservar a estrutura do guia. | [Guia HTML](../../catalogo/integral.html) |

O Orca coordena esta execução no run `run_ea8dd1f78626`. Claude Code Opus 5.5 conduz direção, UI e encenação. Codex integra, confere a lógica e gera arte raster com ImageGen onde houver espaço e propósito definidos. Executores usam checkouts isolados para patches simultâneos, com responsabilidade por arquivos definida no despacho.

## Revisão de cores como etapa do pipeline

Primeiro reconhecer em que superfície o jogador está. O diálogo precisa funcionar sobre cenários claros e escuros. Menu e preferências podem usar base neutra. Notebook e celular podem carregar o acento do produto dentro de uma moldura reconhecível. Prova e documento podem usar papel fosco e tinta escura. Estados de escolha, foco e saída conservam contorno, peso, palavras e posição coerentes. Um acento de cor identifica a superfície, e um estado ganha rótulo ou forma mesmo sem cor. Evitar preencher a tela toda com a cor de marca.

Antes de incorporar cada tela, verificar:

1. Mostrar capturas com e sem texto maior, por teclado e toque quando possível. Conferir também o caso com fundo claro, escuro e movimento reduzido.
2. Medir contraste de texto, foco e controles sobre a cor efetiva composta. Ler a tela em cinza para perceber se os estados continuam distintos.
3. Reconhecer uma ação principal, como voltar e como confirmar numa primeira olhada. Com o polegar a leitura e a ação precisam caber no mesmo fluxo de rolagem.
4. Em um teste curto, perguntar o que a pessoa tentou, o que mudou e o que quis fazer em seguida. Separar execução técnica, avaliação editorial e evidência obtida com jogadores.

As alternativas que exigem fotos novas, mudanças amplas de elenco ou novos minigames passam primeiro pelo protótipo. A decisão final deve indicar o que entrou, o que a mecânica existente já cobre e o que depende de outra proposta.

## Imagens da série do Campus Avesso

O Codex gerou oito imagens com a ferramenta ImageGen integrada para que as três séries tenham material visual distinto. A [foto do banco](../../../game/images/favores/artefatos/campus_foto_banco.png) e a [foto existente do corredor](../../../game/images/favores/artefatos/campus_foto_corredor.png) definiram traço, campus e acabamento da borda. O prompt pediu impressões ilustradas em proporção 3:2, de arquitetura universitária brasileira, sem interface nem pessoas, com borda branca fina e cada enquadramento centrado no detalhe descrito abaixo. Os originais têm 1536 × 1024 e ficam no commit `97bf2e6f`. As versões de jogo mantêm o PNG em 960 × 640 e somam 8,15 MiB (22,73 MiB nos originais). Os quadros novos aparecem conforme os registros dos passeios.

- Lugares cuidados · [corrimão](../../../game/images/favores/artefatos/campus_foto_corrimao.png) e [sala](../../../game/images/favores/artefatos/campus_foto_sala.png).
- O que quebra a rotina · [placa de silêncio](../../../game/images/favores/artefatos/campus_foto_silencio.png), [cadeiras](../../../game/images/favores/artefatos/campus_foto_cadeiras.png) e [cartaz](../../../game/images/favores/artefatos/campus_foto_cartaz.png).
- Linhas e luz · [janelas](../../../game/images/favores/artefatos/campus_foto_janelas.png), [sombra](../../../game/images/favores/artefatos/campus_foto_sombra.png) e [reflexo](../../../game/images/favores/artefatos/campus_foto_reflexo.png).

## Decisões e verificações

- **Paletas.** Claude Code Opus 5.5 comparou um painel único escuro com superfícies de acento próprio. A direção escolhida mantém petróleo e latão na navegação, azul no conteúdo do ByeByeFumo e papel fosco com grafite na Prova. A caixa de fala já sustentava a leitura e virou referência. Na Prova, seleção tem barra lateral e texto. No menu rápido, foco e estado ligado passaram a ser distinguíveis. Capturas com texto maior e em cinza orientaram correções no foco e no contorno de cartão. [Guia das paletas](../../guia/paletas-interface.md)
- **Monitor do Compasso.** A consulta de Wellington abre no chamado correto. Na janela de implantação, o monitor mostra somente o que a partida observou no ensaio, com comparação opcional. Passaram nove casos da suíte em tela pequena, incluindo dado pendente, retorno e leitura sem gravar estado. [Monitor](../../../game/scripts/mechanics/co_ensaio_monitor.rpy)
- **Quadros vivos.** A parede de vidro do GranaGo acumula decisões da triagem. A Saúde desenha no quadro o caminho daquela arquitetura e mostra o que ficou para depois. A leitura ampliada é opcional. Passaram seis testes em computador e em tela pequena. [Quadros](../../../game/scripts/mechanics/quadros_cena.rpy)
- **Mais lugares para explorar.** A chegada ao Compasso ganhou calendário, manual e plaquinha com o nome do jogador. No refeitório da Saúde, dá para conferir no celular a hora do relógio da cozinha. Na noite de estudo, o botão “Olhar a sala” permite, entre outras coisas, marcar uma página e reencontrar a tira amarela em outra noite. Os três lugares reaproveitam a arte e a tela de exploração, com enquadramento ajustado a cada cenário. [Objetos e lugares](../../../game/data/interiores_exploracao.rpy)
- **Varal.** Antes de decidir o que cabe no abrigo, o jogador pode pendurar três impressões, testar sua ordem e ver como ficam ao vento. Iara comenta a sequência e a saída descarta o ensaio. O protótipo adotou seleção por toque em vez de arrastar para funcionar com teclado e em tela pequena. [Experimentos](mecanicas-experimentais.md)
- **Portfólio e Jantar.** Na preparação do Portfólio, dá para comparar duas vitrines feitas com as obras de Nara e ensaiar o percurso de um visitante. No Jantar, o jogador testa a passagem com uma panela e recolhe a mesa para liberar espaço. A confirmação aplica a escolha que já fazia parte do favor. [Telas](../../../game/story/favores/gestos_portfolio_jantar.rpy)
- **Campus Avesso.** As três fotos feitas na partida entram na mesa. É possível testar as seis ordens, trocar pelo toque, teclado ou botões e conferir o que fica na abertura e no fim. Joice comenta a montagem e o retorno do mural cita a imagem que fechou a série. A confirmação da montagem fica separada do destino das fotos. [Mesa de montagem](../../../game/story/favores/08_campus_avesso.rpy)
- **Continuidade no Compasso.** Na definição de histórias, o cartão de Edson é um exemplo identificado. Na revisão de código, os campos da tela e da gestão interna deixam visível a diferença entre uma alteração de interface e uma regra no servidor. A fila de sábado continua na retrospectiva da implantação e dispensa outra triagem no meio da campanha. [Cartão do chamado](../../../game/scripts/mechanics/co_cartao_chamado.rpy)
- **Cinema.** A cabine compara três quadros de *Maré de Estrada* em “Imagem inteira” e “Preencher a tela”, com a área perdida pelo corte marcada. Dá para sair da comparação ou guardar o enquadramento para a sessão. As imagens e texturas da primeira leva continuam em uso. [Cabine e projeção](../../../game/scripts/mechanics/cinema_projecao.rpy)
- **Prova.** Na primeira questão, retirar um guarda-chuva, atualizar a ficha e conferir o balcão mostra a diferença entre alterar um registro e verificar se ele corresponde à situação. O jogador também pode responder por escrito ou pedir orientação. A entrega, a revisão e a nota usam as mesmas respostas de antes. [Mesa da Prova](../../../game/scripts/mechanics/prova_mesa.rpy)
- **Saúde.** As cenas de implementação passaram das três capturas antigas para uma ficha DEMO e a listagem do ensaio do próprio ByeByeFumo. A listagem distingue a cópia inicial dos resultados da sequência atual. Quando o caso não foi ensaiado nessa sequência, a tela indica que falta executar. O cartão acompanha a conversa e sai com ela. [Telas de demonstração](../../../game/scripts/mechanics/sa_cadastro_demonstracao.rpy)
- **A fila de sábado.** Na retrospectiva do Compasso, a TV da central mostra o prazo e o horário previsto de cada chamado. Trocar a ordem de dois cartões muda quem termina a tempo. Edson reage quando a VPN do Wellington atrasa. A ordem pode ficar registrada na retrospectiva, sem alterar o chamado em produção nem a avaliação. [TV da central](../../../game/scripts/mechanics/co_fila_tela.rpy)
- **Copa e Mostra.** Na Copa, Renato lê cada modelo de aviso e a tela marca onde se chega ao novo horário. Isso ajuda a escolher o formato da proposta. A publicação continua sendo uma ação separada. Na Mostra, tocar em um cartão põe sua peça na abertura. A ordem confirmada vira a sequência da projeção e muda o que a plateia pergunta primeiro. [Avisos e cartões](../../../game/story/favores/gestos_copa_mostra.rpy)
- **GranaGo.** No notebook da arquitetura, o jogador corta o sinal na ida ou na volta e confere o que aconteceu com o pedido, a resposta e o total. Testa três propostas no túnel, em dois cafés legítimos do mesmo preço e num gasto salvo sem rede. A primeira tentativa mantém o registro de aprendizagem. Se a resposta se perde, impedir gravação offline também falha, porque o reenvio acontece quando a rede voltou. [Bancada de sincronização](../../../game/scripts/mechanics/st_fluxo_duplicado.rpy)

### Propostas avaliadas

| Proposta dos cadernos | Decisão nesta revisão |
| --- | --- |
| Usar o gesto de arrastar como principal forma de ordenar | No Campus, no Varal e na fila, tocar, selecionar com o teclado e usar botões produz o mesmo tipo de ação. O arraste fica como alternativa a testar caso as pessoas o procurem instintivamente. |
| Acrescentar uma segunda triagem de chamados antes da implantação | A fila manipulável entra na retrospectiva de sábado, onde o desempate já é discutido e Edson pode reagir à espera. Concentrar o gesto ali preserva o ritmo da campanha. |
| Regerar quadros de cinema, a cabine ou os personagens apontando | O recorte do filme e a composição da cabine funcionam com as artes do cineclube. A Joice reage à montagem com a expressão existente. Arte ou pose nova deve resolver uma necessidade que a cena ainda não mostra. |
| Repetir o túnel do ônibus na arquitetura da Startup | O incidente original dá contexto. No notebook, escolhe-se em que ponto o sinal cai e confere-se o resultado de cada proposta. |
| Expandir todos os reencontros com novas poses e objetos | Nesta leva, o retorno da série do Campus usa a foto final e a noite de estudos guarda a marca no livro. A montagem da cozinha no reencontro e o restante dos objetos de bairro continuam como propostas dos cadernos. |

### Revisão da experiência

O Opus 5.5 revisou roteiro, código e capturas. Na Prova, a resposta ao gesto podia ficar abaixo da área visível com texto maior. Os gestos e o retorno ficam agora fixos. A Mostra passou a indicar que o jogador escolhe a abertura e mostra a sequência antes de confirmar. Campus Avesso, Mostra e cabine receberam o mesmo contraste de forma e posição entre voltar e confirmar. [Prova](../../../game/scripts/mechanics/prova_mesa.rpy) · [Mostra](../../../game/story/favores/gestos_copa_mostra.rpy) · [Paletas](../../guia/paletas-interface.md)

A autoria visual, a implementação das telas e a revisão no Orca usaram Claude Opus 5.5 (`claude-opus-5-5`). O texto inicial do guia HTML foi atualizado com Claude Haiku 4.5 (`claude-haiku-4-5`). O Codex fez a integração, conferiu o motor, sincronizou os dados do guia e gerou as oito fotos com ImageGen.

Na revisão integrada, passaram 39 casos de Prova, Campus Avesso, Copa/Mostra e cabine com a variante pequena e de toque do SDK. Os percursos focados também conferiram a bancada do GranaGo, a fila de sábado, os cartões da Saúde, os objetos exploráveis, o Varal e o Portfólio/Jantar. O aviso de prioridade em `tests/playtest_campus.rpy` também aparecia na base. A suíte legada desativada da Copa apresenta timeouts na base e no candidato; a suíte dos novos avisos passou.

As três campanhas chegaram ao epílogo com o piloto automático. Os percursos foram reexecutados em cópias isoladas depois que a limpeza de temporários interrompeu a rodada anterior. No Compasso, o piloto passou a usar a ação de voltar da TV da fila. O teste completo do Corporativo e os sete casos da fila passaram após o ajuste. O ramo da Saúde em que se trabalha até tarde também chegou ao epílogo.

O [guia HTML](../../catalogo/integral.html#novidades) foi aberto no Chromium em computador e em perfil móvel. Nas três campanhas, carregou a linha do tempo das oito semanas, as âncoras novas e as duas fotos de amostra. Os testes de interface e o piloto automático verificam o que se consegue fazer e ver. Engajamento com estreantes e uso em aparelhos físicos ainda exigem observação com jogadores.
