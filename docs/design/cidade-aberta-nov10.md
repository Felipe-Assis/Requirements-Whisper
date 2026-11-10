# Cidade aberta — 10 de novembro

O emprego escolhe o projeto e os colegas do estágio. Ele não deve impedir uma visita a um café ou uma atividade universitária aberta. A mudança acrescenta espaços públicos às três rotas, sem trazer os dados de trabalho de uma rota para outra.

## O que já existe

- `im_interior` permite mudar entre salas abertas do mesmo prédio, sem voltar ao mapa e sem gastar minutos. A lista tem rolagem e atalhos próprios; servidores e salas que ainda não abriram não entram nela.
- A exploração de objetos já é clicável no quarto, nas salas específicas do estágio, na sala do campus e na casa de Joice. Não existe uma caminhada livre do personagem por todos os cenários.
- A aula aberta já tem folhas interativas e o grupo de estudo usa um colega da rota. Ambos respeitam as reservas no calendário existente. Não foi criado outro calendário.
- A chuva existente aparece na casa de Joice e no encontro da semana 5. Não há simulação de clima global nem chuva em todos os interiores.
- Há testes Python em `tools/` e testes no motor em `game/tests/`. As afirmações antigas de ausência de testes no AGENTS/CONVENTIONS não descrevem o checkout atual.

## Opções consideradas

Abrir todas as salas de todas as rotas revelaria contatos e materiais antes da hora. Criar cursos com matrícula, certificados e horários próprios acrescentaria sistemas sem necessidade. Uma feira com vários NPCs exigiria novas artes e mais ramificações.

A escolha desta entrega é menor: entradas públicas com ações diferentes e uma oficina na Aceleradora, aproveitando o auditório existente. Os espaços ficam na lista e no painel do mapa com nomes e ações explícitos. Não inventamos visitantes como se fossem contatos nos balões, nem duplicamos a agenda privada de uma pessoa.

## O que muda

- Instituto: entrada e orientações públicas de atendimento; sem prontuários, pacientes ou consultórios.
- Casarão: mesa aberta do café para uma proposta do bairro; sem reuniões ou dados do Trocado.
- Torre: café e orientação do saguão; sem central, arquivo, CAB ou servidores para quem é de outra rota.
- Cada visita pública leva 15 minutos, além do trajeto. Pode ser feita uma vez por local na semana. Não concede amizade, contatos, pistas ou registros da rota.
- A Aceleradora recebe a oficina opcional “ideias para o bairro” a partir da semana 2. O auditório privado da startup continua abrindo na semana 6. São POIs diferentes no mesmo lugar.
- A oficina custa 45 minutos e 1 energia, além do trajeto, dentro do bloco principal de tempo livre. Não ocupa as noites já reservadas de aula/grupo.
- A escolha entre ouvir uma dúvida e experimentar cartazes fica salva por rota e semana. Na próxima visita, a facilitadora retoma a escolha anterior. A repetição é impedida pelo registro semanal existente.
- Daiana conduz a oficina e a aula como convidada, com nome e sprites já existentes. Isso não afirma que ela é professora permanente e não desbloqueia seu contato em outras rotas.

Relógio, energia, deslocamento, save e rollback continuam no motor existente. Nenhum default ou label foi renomeado; a cadeia das três histórias não foi alterada. Não há certificação, nota, vantagem no final ou acesso ao material privado de outra rota.

## Verificação

`tools/test_cidade_aberta.py` cobre as três rotas, acesso público separado do privado, abertura na semana 2, noites reservadas, falta de tempo/energia, custo único, repetição e memória da escolha. `game/tests/cidade_aberta.rpy` cobre as entradas no mapa e execução com save/load nas três rotas. As suites existentes `mundo_rotina` e `universidade` verificam navegação entre salas, acessibilidade, custos da aula e suas folhas interativas.

Na verificação de 10/11 com Ren'Py 8.5.3, lint sem avisos; `cidade_aberta` passou 6 casos/51 asserções, `universidade` 6/21 e `mundo_rotina` 20/92. A suite opcional `capturas_cidade_aberta` gerou sete capturas, incluindo as três entradas com as duas fontes e Daiana na oficina. Os 27 testes Python desses três assuntos passaram.

A verificação também corrigiu uma condição do teste antigo de salas: só é preciso rolar antes de clicar em Café com a fonte maior. Com a fonte normal, rolar a mesma distância recortava o botão acima do viewport; a mudança não altera a navegação do jogo.
