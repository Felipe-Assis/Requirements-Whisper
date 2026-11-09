# Objetos e notas em seis ambientes

## Extensão: residência de Joice

A residência acrescenta uma sétima sala à base abaixo, usando os quatro fundos
da casa e a mesma tela de exploração. Exige convite, Joice conhecida e presente,
além da abertura real do POI. Nada concede acesso só pelo fundo da cena.

O caderno aberto fica separado sobre a mesa e abre a screen `joice_caderno`
existente. Voltar fecha somente o exame e retorna à inspeção da casa. As
referências de cores usam um recorte das amostras desenhadas no próprio caderno;
são observáveis, sem novo item ou recompensa. A garrafa só aparece se pertencer
ao jogador. Reabastecer reutiliza a operação existente e exige um pedido a Joice,
respondido na visita. A permissão salva continua dependendo da presença e do
convite em cada acesso. O empréstimo de caneta continua nas cenas de Joice;
nenhum segundo empréstimo foi acrescentado à inspeção.

A seleção de objeto fica salva para permitir receber a caneta de volta após
load. A entrada usa `Call(..., from_current=True)`: fechar a inspeção volta ao
mesmo statement e não avança minutos do diálogo que ficou por baixo.

Esta entrega usa as salas e imagens que já pertencem à campanha. Não cria um
cenário novo. A entrada **Objetos desta sala** abre a inspeção sobre o ambiente;
fechar devolve à mesma sala. A lista de outras salas do prédio continua no
interior existente, sem exigir retorno ao mapa da cidade.

## Mapa de interações

São 21 operações no conjunto, incluindo leitura. O limite de 24 é teto de
produção, não meta para repetir botões. Ler ou escrever a nota não cobra de novo
os minutos da atividade que produziu a observação.

| Sala real | Operações | Pré-condição | Consequência e retomada |
| --- | --- | --- | --- |
| Ambulatório, Saúde | Ler prancheta; guardar pergunta; beber água | A nota do formulário em papel precisa ter sido guardada na observação original; itens pessoais pertencem ao jogador | Pergunta sobre recuperar respostas vai ao notebook. A primeira médica retoma a diferença entre continuar o atendimento e conferir a recuperação. A garrafa fica vazia sem sair da mochila. |
| Sala de vidro, Trocado | Ler pasta; guardar pergunta aberta; emprestar caneta; recebê-la de volta | Estudo original do roteiro para a nota; mentora presente para o empréstimo | O roteiro pessoal troca aprovação de uma solução por um episódio. Tainá retoma a pergunta na conversa seguinte. A caneta sai da mochila até a devolução e o mesmo empréstimo não se repete. |
| Central, Farol | Ler terminal; guardar pergunta; beber água | Observação original das três ligações; garrafa pertencente ao jogador | Pergunta confronta estado Resolvido e explicação ausente, sem alterar chamado. A supervisora retoma essa distinção. Não generaliza a amostra de três ligações. |
| Quarto | Conferir kit; guardar checklist; beber água | Tela do quarto realmente aberta; itens já coletados na abertura | Checklist conserva o estado dos itens naquele momento. A escolha da rota não apaga essa nota pessoal; o mentor pode retomá-la quando o jogador a mostrar. Nenhum item é coletado duas vezes. |
| Sala de estudo da faculdade | Consultar mural; guardar pergunta de estudo; beber água | Presença real no campus e itens pessoais | Mural lê o calendário salvo. Pergunta é retomada pelo colega durante um grupo efetivamente executado; não registra presença por consultar o mural. |
| Café/copa | Beber; reabastecer; guardar pergunta; emprestar caneta; recebê-la de volta | Café aberto e visitado; mentor presente para empréstimo | Água muda cheia/vazia; não concede energia. Pergunta separa o que precisa ser registrado do que ainda está em aberto. O mentor retoma a nota; empréstimo e devolução usam o inventário existente. |

## Acesso e estado

- Os três materiais de projeto só aparecem depois de suas observações originais
  estarem em `interior_inspecoes` ou comprovadas no histórico da ocasião exata.
  Seguir sem guardar a nota não apaga a observação feita. Antes disso, o bloco não revela o conteúdo da
  nota futura. Inspecionar não substitui a ação de observar ou estudar.
- A sala precisa ser o `im_local` atual, estar aberta em `im_pois()` e pertencer
  à rota. Durante as noites, somente a sala do campus passa nesse filtro.
- O quarto exige `quarto_ambiente` aberto; o nome da imagem de fundo não prova
  que o jogador está lá.
- Escrever exige notebook, bloco e caneta. Emprestar a caneta desabilita novas
  anotações até a devolução. Ler notas anteriores continua permitido.
- As funções de água e empréstimo são as existentes. Não são criadas cotas de
  amizade, moeda, energia, presença ou recompensas para inspeção.
- Notas são dados simples salvos em `interior_exploracao_notas`. A resposta de
  um NPC só entra no documento depois de uma conversa realmente encenada.
  `interior_exploracao_retornos` impede repetir a mesma retomada.

## Arte e interação

Os três materiais, o bloco, a caneta e a garrafa reutilizam sprites separados
com alfa. As bases vazias de ambulatório, sala de vidro e central já removem o
material correspondente. Quarto usa os itens pessoais depois da coleta. No
campus, a garrafa plástica e o bloco do jogador são diferentes da garrafa térmica
e do livro aberto pintados no cenário; não representam cópias desses objetos.

Mouse e teclado usam o mesmo `imagebutton`, imagem hover e rótulo. Há também uma
lista textual dos objetos visíveis. Documento longo tem rolagem e folha maior;
Esc fecha primeiro essa folha, depois a inspeção. Fonte maior usa 32 px no
conteúdo. Emprestar remove a imagem da caneta e mantém um marcador escrito para
receber o item de volta.

## Integração das conversas

O fluxo comum deve chamar `interior_retornos_oferecer(im_op)` durante a execução
de conversa, ajuda ou mentoria. O grupo do campus chama `interior_retomo_campus`
depois de apresentar o colega. Ambos leem notas existentes e presença factual;
não criam contato nem recompensa. `interior_documentos(rota)` já inclui as notas
novas na mesma entrada usada pelo notebook.

## Verificação

`python -m unittest tools.test_interiores_exploracao tools.test_world_routine
tools.test_agenda_semanal` verifica acesso, isolamento entre rotas, necessidade da
observação, repetição sem ganhos, água, empréstimo/devolução, notas pessoais e
cópia dos dados salvos. A suíte opt-in `interiores_exploracao` cobre telas,
retorno à sala, Esc por camada, fonte maior e save/load durante empréstimo.

A revisão no SDK é feita pelo coordenador. Testes Python não demonstram posição
dos objetos, perspectiva, leitura visual ou navegação real por teclado; essas
verificações e capturas ainda precisam do motor.

## O que é explorável e o que continua como cenário

| Ambiente | Objetos e acesso efetivos | Elementos que continuam estáticos |
| --- | --- | --- |
| Ambulatório | Prancheta depois da observação da semana 4; bloco e garrafa do jogador quando estão na mochila | Livros, armários, quadros, cadeiras e outros materiais do fundo |
| Sala de vidro | Pasta depois do estudo da semana 2; bloco e caneta própria, incluindo o marcador de empréstimo | Vidros, janelas, vasos, cadeiras e mesa como mobília |
| Central | Terminal de demonstração depois da observação da semana 1; bloco e garrafa próprios | Outras baias, cadeiras, mural e painel do fundo; a inspeção não abre um sistema de produção |
| Quarto | Durante a abertura com `quarto_ambiente`: bloco e garrafa depois de coletados. Notebook e celular já têm a coleta escrita na abertura | Cama, armários, quadros e outros móveis; as voltas narrativas ao quarto não recebem exploração por inferência da imagem |
| Campus | Mural que lê a agenda salva, bloco e garrafa próprios, durante a visita ao interior | Livro aberto, térmica, estojo e outros objetos pintados no fundo não são novos itens da mochila |
| Café/copa | Bloco, garrafa e caneta próprios. Reabastecimento pela ação da garrafa; empréstimo apenas com o mentor presente | Cafeteira, pia, copos, micro-ondas e armários não têm hotspots individuais |
| Casa de Joice | Caderno que abre o exame existente, referência de cores e garrafa própria, com convite e presença | Sofá, arara, roupas, cortinas, estantes e mural de tecidos do fundo; não há coleta nem reorganização da mobília |

O botão de objetos só aparece se houver ao menos um objeto disponível. Antes da
coleta do bloco ou da garrafa, o quarto continua com a abertura original, sem
convidar para um painel vazio. Itens pessoais ausentes não são desenhados. Uma
caneta emprestada tem marcador com o nome da pessoa, em vez de uma segunda
caneta física sobre a mesa.

## Teclado, camadas e horário

Os nomes da lista são a alternativa aos props pequenos; Enter ativa o item com
foco. A fonte ampliada também aumenta esses nomes. Enquanto a folha maior está
aberta, os controles da inspeção deixam de ser desenhados e não recebem foco ou
cliques por baixo dela. Esc/Backspace fecham a folha primeiro; depois fecham a
inspeção e devolvem o jogador à mesma sala. A navegação entre salas permanece na
tela do interior, com a regra existente de distância e abertura.

O campus tem uma base diurna entre 6h e 17h59 e uma noturna a partir de 18h
(também antes de 6h). Os objetos usam as mesmas posições nas duas variantes. A
inspeção é acessada na visita ao interior; a escolha curta das noites do campus
continua com sua tela própria de atividades, sem uma segunda navegação livre.

A casa de Joice usa dia entre 6h e 11h59, tarde entre 12h e 17h59 e noite nas
demais horas. A ocasião de chuva da semana 5 usa a variante de chuva prevista
pela rotina de Joice; não existe um novo simulador de clima ou uma combinação
separada de chuva noturna. Convite e presença continuam obrigatórios em qualquer
variante. Alterar o relógio nunca concede acesso à residência.

A rodada `interiores-a11y-texto` no SDK passou 13 casos e 68 asserções, incluindo
fala visível de Joice, posse da garrafa, retorno à inspeção e save/load da caneta.
As regras de acesso, histórico e fundos também têm testes Python. Os últimos
ajustes de tamanho dos botões e disponibilidade seguem para a nova captura do
coordenador; teste de estado não substitui essa revisão visual.
