# Minigames, perguntas e oficinas

As atividades usam três formas de resposta: escolhas com feedback escrito, manipulação de uma amostra e redação com autoavaliação. Elas não têm o mesmo tipo de gabarito. Uma escolha pode ser inadequada segundo o roteiro; uma decisão de arquitetura pode ser um trade-off; um texto livre não recebe correção semântica automática.

O inventário [perguntas-e-respostas.csv](perguntas-e-respostas.csv) relaciona menus de trabalho a enunciado anterior, pergunta, opção, feedback literal, efeito, label e linha. O enunciado preserva, por exemplo, o item concreto antes de “Como você classifica?”. Feedbacks e efeitos aninhados mantêm possibilidades condicionais; não significam que todos ocorram juntos. [minigames-dados.md](minigames-dados.md) contém todas as reescritas de ambiguidade e os quadros completos de requisitos, critérios e testes. As [fichas das campanhas](../roteiros/README.md) mostram onde cada atividade entra e o que acontece antes e depois.

No guia HTML, dá para localizar as demonstrações pela cena. Na Startup, corte o sinal no [notebook do GranaGo](../catalogo/integral.html#nov-duplicado). No Corporativo, compare ordens de atendimento na [fila de sábado](../catalogo/integral.html#nov-compasso-fila). Nos favores, confira uma mudança no balcão da [Prova](../catalogo/integral.html#nov-prova) ou descubra como muda a leitura de uma [série de fotos](../catalogo/integral.html#nov-campus-avesso).

## Ajuda para continuar

**Resolver comigo** fica disponível desde o começo dos desafios com solução definida. O botão aplica uma solução válida pelas mesmas regras da atividade e apresenta o resultado; não exige tentativas erradas nem cria penalidade por pedir ajuda. Um erro anterior permanece registrado como primeira tentativa. Nas oficinas, a ajuda executa os ensaios reais; incorporar ou publicar a entrega continua sendo o passo explícito do projeto.

Na Saúde, uma confirmação clínica ausente é obtida em conversa com a doutora antes de resolver a bancada. Na GranaGo, a demonstração do defeito precisa partir da amostra correta; uma operação parcial não vale como evidência completa. Na Copa, a ajuda reaproveita a revisão da equipe. Escolhas pessoais ou profissionais sem gabarito universal preservam suas alternativas.

Escrita livre e organização visual oferecem **Ver uma sugestão**. Ver o exemplo e adotá-lo são ações diferentes: o texto próprio não é substituído silenciosamente e a autoavaliação continua com o jogador. Nas aulas, o botão usa a demonstração já existente. Fontes: [atividades](../../game/scripts/mechanics/learning_activities.rpy), [ajuda pela interface](../../game/tests/ajuda_desafios.rpy).

## Escolha orientada e classificação

Nas entrevistas, classificação, inspeção e testes, `decisao(id, adequada)` guarda a primeira escolha. A revisão orientada pode ensinar a resposta e deixar a história seguir; ela não converte a tentativa inicial em acerto. As consequências ficam nas cenas, não em uma pontuação global genérica.

Na classificação da Saúde, calcular carga tabágica é funcional; abrir o prontuário em menos de dois segundos com cem pessoas é não funcional; deixar a tela verde sem necessidade identificada é desejo a confirmar. As opções inadequadas explicam a diferença e oferecem a revisão correspondente. Os três IDs são `saude_d7_carga_tabagica`, `saude_d7_desempenho` e `saude_d7_tela_verde`. Consulte os textos e distratores em [scene_7](../roteiros/saude.md#cena-7) e no CSV.

Startup e Corporativo aplicam a distinção ao domínio próprio. Os quadros de perguntas não devem ser copiados trocando apenas nomes: uma necessidade, sua condição e a consequência da resposta precisam fazer sentido no novo projeto.

## Quiz técnico da Saúde

| Pergunta | Resposta que soma um acerto | Feedback da resposta aceita |
|---|---|---|
| O que é um critério de aceitação eficaz para um requisito? | Deve ser objetivo, mensurável e validável | Critérios claros facilitam os testes |
| O que significa code review? | Revisão do código por um colega para identificar melhorias e evitar bugs | Revisão colaborativa aumenta a qualidade |
| O que é TDD? · extra opcional | Desenvolver testes antes do código de produção | TDD orienta o desenvolvimento pela validação constante |
| Qual métrica mede a facilidade de manter o software? · extra opcional | Manutenibilidade | Manutenibilidade está entre os fatores de qualidade apresentados |

As duas primeiras perguntas usam `acertos_quiz`; as extras só criam `acertos_extra = 0` quando aceitas. Sem extras, o total é dois; com extras, quatro. Acertar todas as perguntas efetivamente respondidas concede `medalha_estudioso`; não é obrigatório fazer as extras para obter a medalha. Distratores têm feedback e somam zero. A conversa posterior com qualidade pode dar checklist; escolher IA pode dar um notebook de exemplo. Essas escolhas não executam testes da oficina. Fonte: [scene_17](../../game/story/act4_arquitetura/scene_17_tarde_estudos_tecnicos.rpy).

## Caça à ambiguidade

Cada rota apresenta um rascunho com três termos vagos e termos-isca. Primeiro o jogador marca o que considera vago. A primeira conferência guarda acertos e iscas; se faltarem termos, uma nova conferência é oferecida. Depois, cada termo recebe três reescritas: uma adequada e dois distratores com consequências concretas. A ordem é embaralhada de forma determinística pelo ID.

| Rota | Atividade | O que precisa ficar observável |
|---|---|---|
| Saúde | `saude_amb_historico` | Tempo e condição de registro, campos relevantes, evento e destinatário do alerta |
| Startup | `st_amb_total` | Prazo de atualização, caminho de exclusão e comportamento do gasto sem rede/reenvio |
| Corporativo | `co_amb_termo` | Desempenho sob carga, informação da consulta e descrição de solução |

Os IDs exatos e todos os textos estão no [gabarito em dados](minigames-dados.md). O estado é `amb_resultados` por atividade e `amb_atual` durante a interação. Reescrever corretamente não apaga `primeira_ok`; consultar o resultado não comprova implementação. Fonte: [ambiguidade.rpy](../../game/scripts/mechanics/ambiguidade.rpy).

## Rastreabilidade

O jogador liga cada critério ao requisito de origem e ao teste que o cobre; também pode escolher **nenhum teste cobre**. Há uma lacuna intencional em cada rota. Todos os requisitos, critérios, testes e ligações corretas estão em [minigames-dados.md](minigames-dados.md).

| Rota | Lacuna real | Por que a outra evidência não basta |
|---|---|---|
| Saúde | C3 · recepção impedida de abrir histórico clínico | Testar a trilha de alteração não testa a recusa de acesso |
| Startup | C4 · total atualizado após sincronização de vários gastos | Exclusão e duplicidade não comprovam a composição do total sincronizado |
| Corporativo | C6 · atendente abre por URL reabertura de outro setor | Botão oculto não comprova autorização na operação |

Na primeira conferência, `decisao` registra separadamente ligações e identificação da lacuna. Ligações incorretas ficam marcadas para revisão. O quadro pode fechar após a segunda conferência com as ligações regulares certas mesmo sem a lacuna identificada; nesse caso, o save não ganha crédito retroativo pela descoberta. O estado fica em `rast_quadros[qid]`, com ligações, conferências, primeira análise e `lacuna_achada`. Selecionar o nome de um teste não o executa. Fonte: [rastreabilidade.rpy](../../game/scripts/mechanics/rastreabilidade.rpy).

## Escrita livre e planejamento

| Rota | Pedido da escrita | Plano de duas vagas: necessidades prioritárias |
|---|---|---|
| Saúde | Avisar a profissional no mesmo dia em que o paciente faltar ao retorno | Autosave do histórico; cálculo da HAD com aviso de resposta incompleta |
| Startup | Corrigir valor de gasto para valor maior que zero, atualizando lista e total ao confirmar | Exclusão confirmada que preserve o gasto ao cancelar; atualização da lista e do total após exclusão/sincronização |
| Corporativo | Reabrir chamado resolvido com motivo, voltando a Em atendimento e preservando solução no histórico | Consulta com estado/atendente/solução; bloqueio de resolução sem descrição com exceção RN-07 registrada |

Os outros candidatos do plano são gráficos 3D e integração com Adeus Cigarro na Saúde; medalhas de frequência e compartilhamento em redes na Startup; tema de cores e relatório PDF no Corporativo. São quatro candidatos e duas vagas. O gabarito de cobertura usa os dois primeiros, mas o jogo permite selecionar, conferir e revisar. `primeira_cobertura` permanece guardada. A conversa de escopo pode acrescentar contexto ao que ficou adiado; não cria uma terceira vaga.

Na escrita, os dois campos recebem requisito e critério. As quatro marcas perguntam quem age, condições, resultado observável e exceção/recusa. **Confirmado** exige os dois textos não vazios e quatro marcas; isso é confirmação da autoavaliação, sem leitura semântica automática. **Pendente** guarda o rascunho. Retomar preserva textos e marcas. Fontes: [learning_activities.rpy](../../game/scripts/mechanics/learning_activities.rpy), [learning.rpy](../../game/logic/learning.rpy).

## Oficina ByeByeFumo

A sequência inicial grava antes de validar. O jogador move **conferir obrigatórios**, **conferir duplicidade** e **gravar ficha**, executando cada caso numa cópia. Para todos os casos passarem, as duas conferências precisam preceder a gravação; sua ordem relativa pode variar. Uma recusa depois da gravação não desfaz a ficha indevida e não conta como sucesso.

| Caso | Resultado esperado na configuração adequada | Evidência observável |
|---|---|---|
| `nome_ausente` | Recusar nome vazio | Lista antes = depois |
| `duplicata` | Recusar documento já cadastrado | Nenhuma nova ficha |
| `valido` | Aceitar cadastro completo novo | Uma ficha candidata acrescentada |
| `sem_documento` | Aceitar apenas com acordo provisório confirmado e dados completos | Sem acordo, fica requisito pendente; com acordo, uma ficha nova |
| `provisorio_incompleto` | Recusar provisório sem nome da mãe | Nenhuma nova ficha; acordo não dispensa obrigatórios |

O acordo provisório vem de `saude_p_cpf` em `pistas_usadas`. Trocar a ordem incrementa revisão e limpa resultados. Mudar a condição do acordo torna evidência antiga incompatível. O relatório conserva antes/depois, candidato, resultado esperado, rastro e indicador de gravação indevida. [sa_cadastro_pronto](../../game/logic/oficina_saude.rpy) exige todos os casos atuais e sem gravação indevida; a avaliação publicada ainda confere a cópia da entrega.

## Oficina GranaGo

A amostra inicial tem quatro linhas que somam R$100: almoço AL-17 R$20; outro lançamento do mesmo recibo AL-18 R$20; livros LI-04 R$40; transporte TR-09 R$20. O patch **abrir** é defeituoso: remove AL-18 ao abrir a confirmação. O patch **confirmar** preserva os dados até a decisão.

| Ensaio | Operações sobre AL-18 | Gabarito |
|---|---|---|
| Cancelar | Abrir → cancelar | Quatro linhas na mesma ordem; R$100 |
| Confirmar | Abrir → confirmar | Só AL-18 sai; três linhas; R$80 |
| Desfazer | Abrir → confirmar → desfazer | Quatro linhas, valores e ordem restaurados; R$100 |

Ensaiar usa cópias da amostra atual. Editar valor, repor amostra e mudar patch invalidam a revisão anterior. Se a amostra editada divergir do fixture, os testes continuam esperando os valores e IDs originais: repor ou desfazer é necessário para a comparação. Concluir a oficina exige observar o defeito anterior e os três testes atuais do patch correto. A composição visual de total/lista/ações é outro estado (`st_interface_ordem`), sem alterar resultados financeiros. Fonte: [oficina_trocado.rpy](../../game/logic/oficina_trocado.rpy).

## Oficina Compasso

Os três patches são **tela** (não resolve publicação/autorização), **atômico** (valida e altera só o chamado alvo) e **todos** (atualiza indevidamente outros chamados). A amostra contém VPN #48213, impressora #48214 e reset de senha #48215. O jogador compara estado interno, consulta pública e histórico.

| Caso | Critério de sucesso |
|---|---|
| `normal` | #48213 publicado como Resolvido, com descrição não vazia e solução visível |
| `vazio` | Resolver com espaços é recusado; antes = depois |
| `outro` | Resolver o alvo sem alterar os demais chamados |
| `rotina72` | RN-07 grava descrição padrão, autor sistema e preserva eventos anteriores |
| `solicitante_alheio` | Edson não consulta #48214 de Marina; dados inalterados |
| `atendente_setor` | Atendente de Campo não reabre #48214 do Financeiro pela URL |
| `atendente_trilha` | Atendente não consulta a trilha restrita à supervisão |

Negativas de acesso geram auditoria. Reabrir um chamado permitido exige motivo e estado público Resolvido; volta a Em atendimento, conserva a solução anterior no histórico e não comprova que o problema de VPN foi corrigido. Trocar patch limpa evidências e incrementa revisão. [oficina_farol.rpy](../../game/logic/oficina_farol.rpy) executa os casos; [avaliacao_projeto.rpy](../../game/logic/avaliacao_projeto.rpy) valida o resultado publicado, incluindo alterações indevidas e preservação do histórico.

## Jogos dentro das cenas

Cada jogo começa dizendo quem pediu, o que fazer e quando acaba. Mouse, toque e teclado fazem as mesmas jogadas, e o Voltar do jogo desfaz uma por vez. Dá para recusar ou deixar com a equipe, sem perder a cena.

| Jogo | Onde | O que você faz | O que fica |
|---|---|---|---|
| Fita e fio | Saúde, semana 6, em Catorze resumos | Tapa o que identifica a pessoa numa ficha inventada, escolhe um lugar seguro para ela e liga cada frase do resumo ao trecho de onde veio. | O Fio da Meada |
| Passa o celular | Startup, semana 6, em Programei em duas noites | Entrega o app de Vinícius a três pessoas, uma de cada vez, e muda a regra até cada uma ver só o próprio telefone. | De Mão em Mão |
| Porta fechada, luz acesa | Corporativo, semana 6, em Foi o Edson que ligou? | Manda Kauã e Jorge aos lugares certos, rodada por rodada: copiar o registro, trocar a senha e encerrar a sessão. | Plantão das Sete e Quinze e uma nota no notebook |
| Recortes | Três rotas, semana 6, no cartaz da sopa | Cola, move e gira os recortes até o cartaz dar o recado e mostrar os dois nomes. | Dois Nomes no Cartaz; o cartaz fica na cozinha |
| O tapa certo | Corporativo, semana 2, no café da sexta | Descobre onde bater na máquina de expresso e risca do bilhete os passos que não ajudam, até Kauã conseguir sozinho. | Tapa documentado e o bilhete no notebook |
| Só a lanterna | Três rotas, semana 5, no sofá de Joice | Move a luz do celular pela sala escura para achar a vela, os fósforos e o caderno. | Meia hora sem luz e o desenho no notebook |
| O que ainda não secou | Três rotas, com 4 de afinidade com Joice, antes do convite | Mistura dois tubos de tinta por vez até achar verde, laranja e rosa. | A sua cor, que decide a [roupa dela no encontro](../roteiros/favores/22-um-convite.md#a-cor-e-a-roupa) |
| Shiu! | Saúde, semana 4, no aniversário surpresa | Esconde seis peças da sala vista de cima e confere pelos olhos de Mateus, da porta e do bebedouro. | Shiu! e uma legenda na foto da festa |
| A lâmpada que apagou | Startup, semana 4, na festa dos mil estudantes | Prende a garra no meio das suspeitas e corta o problema pela metade a cada teste. | Metade por vez e a lâmpada no quarto final |
| Sombra na tela | Três rotas, no favor do cineclube | Cobre contornos com a sombra de seis objetos. Perto da luz, a sombra cresce. | Depois dos créditos e a silhueta de Ademar no programa |
| Todo mundo de olho aberto | Três rotas, na última cena | Corre uma tira de 24 fotos e escolhe a da equipe. Qualquer uma serve. | Foto da equipe, que pode ir para o mural do quarto |
| Feche a saída | Três rotas, fim da semana 7 e laboratório | Liga camadas de segurança para parar a saída de fichas. | Saída fechada |

As conquistas desses jogos ficam na lista de cenas e tempo livre. Elas não mudam os oito registros nem a avaliação da entrega; no [ranking](ranking-e-finais.md), entram só na parte de extras.

**Feche a saída** tem três salas: a porta, por dentro e o rastro. Dá para jogar em tempo real ou passo a passo, sem relógio. O tiro de luz só afasta o invasor; quem segura são as camadas. A chave de acesso resiste à página falsa, mas não protege uma sessão já aberta. O que já saiu não volta. Depois, o painel continua no Laboratório didático, aberto até 22h.

**Uma página para os desenhos** reúne sete encontros com jogos próprios; as regras estão na [ficha do favor](../roteiros/favores/21-pagina-joice.md).

Fontes: [Fita e fio, Passa o celular e Recortes](../../game/logic/mj_base.rpy), [Porta fechada, luz acesa](../../game/logic/co_porta_luz.rpy), [tapa, lanterna e foto](../../game/scripts/mechanics/jogos_convivencia_base.rpy), [Shiu!, lâmpada e sombra](../../game/scripts/mechanics/jogos_ludicos_base.rpy) e [rede](../../game/logic/rede.rpy).

## Aulas e sistemas dos favores

As três aulas aceitam debater, experimentar ou ver exemplo. Hierarquia permite reorganizar enfeite/lista/resposta e guardar um lembrete. Critério compara cancelamento com três lembretes preservados ou dois na versão defeituosa; “funcionar bem” continua impressão. Capacidade permite cartões de 45, 30 e 30 minutos numa janela de 90: todos somam 105; amostra + rótulos somam 75. Uma ideia e ao menos uma interação são necessárias para guardar a aula. Preparar apoio não executa a oficina do estágio. Fontes: [universidade.rpy](../../game/data/universidade.rpy), [motor da aula](../../game/logic/universidade.rpy).

A Copa tem inscrições, testes de limites, quadro de horários e avisos versionados próprios; consulte [A tabela também joga](../roteiros/favores/15-campeonato-proposta.md). Os outros favores usam folhas com seleção, prévia e confirmação, regras de posse e resultados narrativos: seus gabaritos de interação e cancelamento ficam nas [fichas individuais](../roteiros/favores/README.md). Escolher uma prévia não equivale a confirmar nem a executar uma entrega.
