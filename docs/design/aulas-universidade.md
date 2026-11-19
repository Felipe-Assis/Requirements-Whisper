# Aula aberta: três experiências curtas

A aula de 60 minutos já existente agora oferece três folhas interativas. Uma
folha é escolhida por encontro; as outras podem ficar para outra aula. A
intermissão continua cobrando o tempo e a energia uma única vez. A universidade
não cria relógio, calendário, professor ou nota final próprios.

| Folha | O que pode ser experimentado | Ideia que pode seguir para o estágio |
| --- | --- | --- |
| Hierarquia e feedback | Mudar a ordem de título, lista e resposta; guardar um lembrete e procurar a confirmação | Dar destaque à tarefa ou conferir feedback junto dos dados |
| Critério observável | Cancelar em duas versões: uma preserva três lembretes; outra diz Cancelado e perde um | Comparar situação, ação e dados antes/depois |
| Capacidade e prazo | Selecionar cartões de 45, 30 e 30 minutos numa tarde fictícia de 90 minutos | Escolher escopo e tornar a renegociação explícita |

Debater oferece uma pergunta com caminhos possíveis; experimentar permite mexer
na folha; ver um exemplo mostra uma configuração e sua consequência. Todos
continuam permitindo comparar e experimentar. Não há resposta obrigatória ou
certificação de competência. Adiar a folha depois de entrar conserva o custo
da aula. Na noite do campus, consultar folhas já guardadas e preparar uma
ideia são ações gratuitas. Com as três folhas guardadas, o jogo avisa antes
de cobrar uma nova aula. Abrir o menu e voltar conserva a noite e sua reserva.

## Registro e aplicação

Uma ideia só é guardada após escolher uma forma de participação, interagir com
a folha e escolher uma ideia. Abrir a tela não concede registro. A primeira
ocorrência conserva método, semana, ideia e uma cópia da experiência. Repetir
aula não sobrescreve essa ocorrência nem duplica o registro.

O registro usa `im_registrar_extra()` e o conjunto `registros` existente. São
três extras universitários por rota, acrescentados aos sete extras anteriores.
Os oito registros principais e os cálculos de aprendizagem/final permanecem
independentes. `universidade_documentos(rota)` oferece a mesma memória ao
notebook, filtrada pela rota.

**Guardar e levar ao projeto** prepara uma intenção. Nas bancadas, **Ideias da
aula** permite preparar o apoio depois. Ler a nota ou preparar o apoio não
altera o projeto e não registra aplicação. Só uma operação posterior faz isso:

- Saúde: executar um caso da ficha, observando resposta e gravação. Um caso que
  ainda falha conserva esse resultado; a aula não reorganiza as etapas.
- Startup: mover um módulo de verdade no organizador para hierarquia; executar
  os casos da exclusão para critério. Escolher a posição que já estava em uso
  não conta como mudança.
- Corporativo: executar um caso ou operação dos chamados e observar resposta,
  estado e histórico. Negação e falha continuam registradas como tais.
- Capacidade: conferir um planejamento real da rota. A folha de 90 minutos
  não muda a capacidade, o prazo ou a seleção do projeto.

A aplicação conserva a primeira operação acompanhada e sua revisão; não
certifica a versão atual. Editar depois continua invalidando os ensaios pela
regra existente das bancadas, sem apagar a memória da aula.

Na terça da semana 6 da Startup, é possível recuperar a pergunta da aula de
critério. Davi comenta o que aconteceu no primeiro cancelamento observado. O
recibo identifica o gasto e compara os dois totais, inclusive quando o ensaio
encontrou uma falha. Quem faltou à aula também pode resolver o mesmo caso.
[Percursos de presença, ausência e aplicação](../validacao/revisao-jogo-2026-11-19/implementacao.md)

## Integração e limites de validação

`campus_aula` chama `universidade_aula_aberta`. O grupo de estudos consulta
o histórico de participação para retomar conversas e convites. Joice não aparece por inferência de contato:
conhecê-la não prova que esteja presente numa aula. Seu arco e sua rotina são
integrados separadamente.

As folhas são screens Ren'Py com cartões, lista, barra de capacidade e feedback
textual. Navegação e foco usam `nb_*`; os dois painéis têm rolagem, inclusive com
fonte maior. O conteúdo de exemplo é fictício e separado das bancadas.

Testes Python em `tools/test_universidade.py` cobrem aquisição, repetição,
save/cópia, aplicação voluntária e operações reais das três bancadas. A suíte
opt-in `universidade` cobre os três caminhos de rota, custo de 60 minutos,
comparação visual, save/load dentro da folha e adiamento. Capturas e revisão de
composição pertencem à validação no SDK; Python não demonstra legibilidade.
