# Mundo, rotina e relógio — 9 de novembro de 2026

A cidade mantém os doze lugares e sete bairros. Cada rota conserva suas oito semanas. A sala do campus é um POI dentro do Polo de Tecnologia, que já existia no mapa. Os locais de estágio e seus acessos continuam nos dados das rotas.

Após uma ação, o jogador permanece no interior. O painel mostra as ações originais da sala, as pessoas presentes e outras salas abertas do mesmo prédio. A mudança de sala usa `im_trajeto`, com zero minutos, e não exige abrir o mapa. Entrar pelo mapa cobra somente o trajeto existente; salas futuras ou fechadas não podem ser visitadas. O mapa e sua alternativa em lista continuam disponíveis.

Uma chegada que consome o saldo exato também mantém o interior aberto. Ações que não cabem ficam indisponíveis, mas o jogador pode olhar a sala, consultar o mapa ou encerrar. O mapa com zero minutos continua consultável. Os botões de saída ficam fora das duas rolagens. PgUp/PgDn rola as ações; Alt + ↑/↓ rola as salas. A área de ações termina em y=878, as salas ficam dentro do painel que termina em y=900, e o rodapé começa em y=930, inclusive com texto maior.

A aula aberta custa 60 minutos e uma unidade de energia; o grupo custa 45 minutos e uma unidade de energia. As duas opções usam o bloco atual, mostram sua janela e podem ser deixadas de fora. A conclusão entra em `im_feitas`, sem calendário paralelo, nota ou alteração dos registros pedagógicos. O grupo conversa com Bia, César ou Kauã, conforme a rota, e aplica o teto de amizade existente. O acesso ao notebook indica mensagens não lidas e a proporção de registros do projeto.

A janela usa o início real do bloco, calculado pelo fim e pela duração registrados. Por exemplo: na semana 2 do Corporativo, quando a cena termina às 17h, a janela mostra 17h–19h30 e o bloco tem 150 minutos, em vez de mostrar o início previsto de 16h30.

## Relógio e retomada da história

O mapa usava a hora inicial fixa da intermissão para escolher a luz; agora lê o relógio corrente: manhã das 06h às 11h59, tarde das 12h às 17h59 e noite nos demais horários. A base original é a manhã; tarde e noite usam as imagens próprias, com fallback para a original. Interiores também escolhem variantes de horário disponíveis.

Os retornos noturnos da Saúde podiam executar `scene bg quarto_noite` após sair cedo do tempo livre. O relógio ainda marcava tarde. As retomadas das semanas 1, 2, 3, 5, 6 e 7 passam por `time_at_least(18, 0)`, que avança o restante do expediente e preserva a noite narrada. Se a hora já passou de 18h, esse ajuste não altera o relógio. Nenhuma fala ou escolha narrativa foi removida.

## Origem das imagens do campus

Foram copiadas, sem alteração, do donor somente leitura `X:/dev-tmp/requirements-whisper/campanha-completa/worktree/images/bg/`. A integração usa o padrão cenário com lista acessível de `lab_location_screen` e `student_location_screen`, adaptado aos dados e custos originais deste jogo.

| Imagem entregue | SHA-256 |
| --- | --- |
| `game/images/evolucao/campus/campus_mesa.png` | `a7b67b597395edecf0678c8be2fa7e8e7c5515a2d8e8042c297c1d722d27cd25` |
| `game/images/evolucao/campus/campus_noite_mesa.png` | `ff16b1b15e89b0ba302ecdab29881e1a3006e36bfc455a0323daa10bbc88e10f` |

## Verificações

`python -B tools/test_world_routine.py` passou dez testes: limites dos períodos, retomada noturna sem voltar hora, lista de salas respeitando acesso, custo de trajeto, conclusão e repetição da aula, rejeição sem tempo ou energia, luz dos prédios independente da base, fallback da arte por horário, janela real após atraso da cena e aliases do interior nos três períodos. Junto dos doze testes do chat, são 22 testes Python passando. A tintura alcança somente os sprites e a base de fallback; balões, nomes, marcador e controles conservam sua legibilidade. `git diff --check` passou.

`game/tests/mundo_rotina.rpy` passou no Ren'Py 8.5.3: vinte casos e 89 assertions para mapa e horário, troca de salas com mouse/teclado e texto maior, custos de aula e grupo, save/load, oito semanas e três rotas. Os testes antigos de intermissão foram ajustados para sair do novo interior antes de esperar o mapa. O autopiloto sabe fechar o interior e reconhece as duas ações novas. Log: `X:/dev-tmp/Requirements-Whisper/evolucao-mundo/qa-root/mundo_rotina.log`. A revisão visual fica registrada na rodada central de capturas do coordenador.

A suíte `intermissoes` também passou: 28 casos e 162 assertions, incluindo as oito semanas das três rotas em percursos diretos, pulados e aleatórios, além do mapa gráfico e da lista. Tempo de execução: 137,969 segundos. Log: `X:/dev-tmp/Requirements-Whisper/evolucao-mundo/qa-root/intermissoes.log`. As execuções foram seriais, com áudio dummy e a janela do SDK fora da área visível; o processo encerrou com código zero.

A rodada global encontrou uma expectativa antiga na fixture de interiores: às 06h, o Farol agora seleciona `central_atendimento_manha`, enquanto o teste exigia `central_atendimento_tarde`. Os dois aliases declaram exatamente o mesmo `bg_cobrir` do PNG diurno com geometria 1672×941; a comparação sintática das declarações confirmou a equivalência. O alias de noite usa outro PNG. O runtime não foi alterado: a fixture passou a declarar manhã explicitamente, conservando o alias diurno dos interiores sem essa variante, e acrescentou as fronteiras 11h/12h. A regressão unitária confere 05h, 06h, 11h, 12h, 17h, 18h e 23h.

Após essa correção, `interiores_integracao` passou 36 casos e 111 assertions no SDK, em 8,816 segundos, com exit zero. Log: `X:/dev-tmp/Requirements-Whisper/evolucao-mundo/qa-root/interiores_integracao.log`. Esta repetição foi seletiva; não equivale a uma nova execução global.

As capturas finais `campus_interior.png` e `campus_interior_maior.png`, em `qa-root/capturas/depois`, foram inspecionadas: a sala única não recebe painel vazio de outras salas; custos, agenda e ações ficam legíveis à direita; Mapa e Encerrar permanecem fora da rolagem e acima do menu rápido.

O caso `trajeto_usa_saldo_exato_e_mantem_interior_e_saidas` entra pelo fluxo real de `im_intermissao`, visita o campus a partir da mesa da Startup com trinta minutos disponíveis, confirma a chegada com saldo zero e nenhuma atividade cobrada, e encerra pelo mapa ou pelo interior. As quatro variantes de saída e tamanho de texto passaram. Outro caso verifica que PgDn move somente as ações e que Alt + ↓ move somente as salas, usando a mesa da Startup na semana 6 com texto maior e quatro ações reais. A fixture anterior usava uma sala cujo conteúdo cabia inteiro, sem faixa para rolar.

Não foram criados containers, imagens Docker, dependências ou arquivos temporários de teste. As imagens copiadas são assets entregáveis.
