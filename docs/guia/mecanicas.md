# Mecânicas e estado da partida

## Campanha e resultado

A abertura no quarto prepara os materiais e a vaga. `chosen_job` escolhe a campanha; valor vazio ou desconhecido conserva a Saúde como padrão. [script.rpy](../../game/script.rpy) encadeia a Saúde e encaminha para as cadeias de [Startup](../../game/story/rota_startup/rota_startup.rpy) e [Corporativo](../../game/story/rota_corporativo/rota_corporativo.rpy). As cenas se chamam por label, não pela ordem dos arquivos.

O resultado do projeto vem da **entrega publicada e dos casos observados nas oficinas**. [avaliacao_projeto.rpy](../../game/logic/avaliacao_projeto.rpy) distingue:

| Estado | Significado | Nota de compatibilidade |
|---|---|---|
| `consistente` | Todos os casos da amostra foram demonstrados com evidência atual | `excelente` |
| `pendente` | Há caso não observado, acordo pendente, falha não crítica ou evidência desatualizada | `bom` |
| `revisao` | Há falha crítica atual | `ok` |
| `nao_avaliado` | Não há entrega registrada para avaliar | Nenhuma |

Modificar a configuração invalida a evidência anterior. Experimentar, ensaiar e publicar são operações diferentes. [entrega_projeto.rpy](../../game/logic/entrega_projeto.rpy) conserva entregas e primeiro ensaio; voltar à bancada não reescreve automaticamente a cópia publicada.

A amizade produz uma dimensão separada da despedida: o vínculo é considerado próximo com soma de pelo menos 30 pontos da equipe da Saúde ou 15 nas outras equipes. Joice não entra nessa soma. Acolhimento não aprova um caso que falhou. O epílogo combina um final de carreira e um de vida, mostra a retrospectiva e dá uma letra de D a S+; pontos, limiares e finais estão em [Ranking e finais](ranking-e-finais.md). O namoro com Joice é opcional e não vale pontos.

O resumo de aprendizagem relata primeiras escolhas, apoio e demonstrações; não certifica domínio profissional.

## Oficina, decisão e aprendizagem

| Sistema | O que o jogador faz | O que fica guardado | Fonte |
|---|---|---|---|
| Saúde | Ordena gravação, validação e duplicidade; experimenta cinco casos fictícios e o acordo de cadastro provisório | Revisão, configuração e resultados por caso | [oficina_saude.rpy](../../game/logic/oficina_saude.rpy) |
| GranaGo | Opera lançamentos; compara cancelar, confirmar e desfazer exclusão; organiza módulos da interface | Amostra, patch, revisão e relatório do ensaio | [oficina_trocado.rpy](../../game/logic/oficina_trocado.rpy) |
| Compasso | Compara bloqueio na tela, publicação atômica e aplicação indevida a todos os chamados; ensaia RN-07/72h e perfis | Chamados fictícios, histórico, revisão, testes e auditoria | [oficina_farol.rpy](../../game/logic/oficina_farol.rpy) |
| Decisões orientadas | Escolhe, recebe feedback e pode revisar | `aprendizagem`: só a primeira tentativa por ID | [learning.rpy](../../game/logic/learning.rpy) |
| Escrita livre | Redige requisito e critério de aceitação e faz autoavaliação | `escritas`: texto, marcas e estado confirmado/pendente | [learning_activities.rpy](../../game/scripts/mechanics/learning_activities.rpy) |
| Planejamento | Seleciona trabalho e observa cobertura | `planejamentos`: seleção e primeira cobertura | [learning_activities.rpy](../../game/scripts/mechanics/learning_activities.rpy) |
| Aulas | Experimenta situações e prepara uma ideia para o estágio | Caderno, atividade e apoio aplicado | [universidade.rpy](../../game/logic/universidade.rpy), [dados](../../game/data/universidade.rpy) |

As oficinas são amostras limitadas. A Saúde não avalia toda a segurança clínica; GranaGo não comprova sincronização nem publicação nas lojas; Compasso não avalia toda a produção. [Artefatos vivos](../../game/logic/artefatos_vivos.rpy) apresentam estados da partida, distinguindo pergunta, intenção, ensaio e resultado.

## Mochila, notebook e objetos

A mochila abre pelo botão da HUD ou pelo atalho configurado no jogo. Dentro dela, setas escolhem, Enter usa e Esc ou I fecha. Os cinco itens básicos são:

| Item | Função implementada |
|---|---|
| Notebook | Abre Registros, Documentos, Mensagens, Conquistas, Favores e Agenda |
| Celular | Abre contatos; contatos desbloqueados e disponíveis podem conversar |
| Bloco de notas | Compõe o kit e as anotações de exploração; o tile básico só informa sua descrição |
| Caneta | Consulta posse e empréstimo; há encontros escritos com a mentoria para emprestar e devolver |
| Garrafinha | Bebe se estiver cheia; reabastece em contexto autorizado, sem perder a posse da garrafa |

[inventory_screen.rpy](../../game/scripts/mechanics/inventory_screen.rpy) define a ordem e as ações. [objetos_uso.rpy](../../game/logic/objetos_uso.rpy) distingue posse, conteúdo e empréstimo. Beber não aumenta energia nesse mutador; apenas esvazia a garrafa. Reabastecer depende da presença declarada no café/copa ou da água autorizada na casa de Joice, não da aparência do fundo.

Conquistas e Favores são telas de consulta: abri-las não aceita história, completa etapa ou concede item. Documentos, mensagens e artefatos podem ser gerados a partir do estado e oferecer o retorno à bancada. O notebook fica disponível desde a preparação inicial, antes de escolher a vaga; o conteúdo profissional aparece conforme a campanha.

Os favores têm outro inventário. [itens-favores.csv](itens-favores.csv) cataloga IDs, nomes, tipos e recursos; os registros de `favores_itens` em [favores.rpy](../../game/logic/favores.rpy) conservam proprietário, entrega, destino e devolução da partida. Um documento pode existir sem PNG próprio; `asset = None` não significa recompensa ausente. Uma luminária emprestada não vira presente por ir ao quarto.

## Celular e convivência

Os 47 personagens nomeados podem ter cadastro no celular, conforme a rota e os encontros vividos. As 24 pessoas da cidade e dos favores oferecem troca explícita de contato durante a conversa; recusar não impede aceitar uma missão. Personagens profissionais de outra campanha não aparecem sem apresentação. Ter o contato e poder conversar agora continuam sendo estados distintos; uma pessoa presente na mesma cena fica indisponível no telefone.

O chat usa **conversas roteirizadas como padrão**, sem servidor. Dentro da janela, o jogador escolhe o assunto, lê a resposta e escolhe uma continuação. Continuar ouve o resto e devolve a lista de assuntos; “Vou deixar você seguir. Até mais!” é um tchau, e a pessoa só puxa outro assunto quando a conversa for aberta de novo. Há apresentações próprias, assuntos semanais, conversas pessoais, retomadas de acontecimentos e despedidas. Semana não comprova participação: entrevista, favor ou acordo só podem ser comentados quando o estado registra o fato. Assuntos datados têm janela própria; o histórico permanece separado por contato e salvo na partida.

Concluir um assunto inédito pode conceder o bônus de amizade, limitado a uma vez por contato no momento da cena. Abrir, reabrir ou clicar novamente numa conversa concluída não repete o ganho. Os contatos comuns não entram na equipe usada pelo final. O cliente HTTP foi removido. Ao carregar um save antigo, `game/python/chat_backend.rpy` limpa a espera e restaura o histórico do contato.

As conversas de passagem aparecem como ações opcionais no mapa, depois de conhecer a pessoa. Usam roupas alternativas e lugares públicos, respeitam missões e compromissos e não liberam salas reservadas. A conversa breve não cobra energia nem minutos adicionais; a viagem continua com seu custo normal. Depois da conversa, a pessoa permanece em sua atividade no mesmo local durante o bloco.

Fontes: [roteiros do chat](../../game/data/chat_roteiros.rpy), [regras do chat](../../game/logic/chat_roteiro.rpy), [cadastros da cidade](../../game/data/contatos_cidade.rpy), [agenda de reencontros](../../game/data/convivencia.rpy) e [cenas de convivência](../../game/story/intermissoes/convivencia.rpy).

## Tempo e energia

O relógio é ficcional e avança pelas ações e viagens escritas; não mede o tempo real de leitura. A energia semanal vai de 0 a 10. Com 2–3 pontos, o próximo bloco livre perde 30 minutos; com 0–1, perde 60. Energia baixa pode mudar falas e tempo disponível, sem game over ou aprovação automática de escolhas. `energia_diaria` e `nivel_estresse` permanecem para compatibilidade; a regra ativa é `energia_semana`.

| Ação padrão no mapa | Minutos | Energia | Amizade nominal |
|---|---:|---:|---:|
| Conversar | 30 | 0 | +0,5 |
| Observar o uso | 90 | −1 | +0,5 |
| Estudar | 60 | −1 | — |
| Descansar | 60 | +2 | — |
| Ajudar | 90 | −2 | +1 |
| Mentoria | 90 | −1 | +1 |
| Conversa de passagem | 0, além do trajeto | 0 | — |

Os ganhos padrão têm teto por pessoa e por bloco; a base registra 1 ponto por pessoa e 2 no total. Histórias e ações específicas possuem custos próprios. As agendas e os trajetos também precisam caber no bloco. [intermissao.rpy](../../game/logic/intermissao.rpy) é a fonte dos custos e registros; [energia.rpy](../../game/logic/energia.rpy), dos descontos. A preferência de pular o tempo livre permite uma campanha mais curta sem exigir atividades opcionais.

| Ações adicionais | Minutos | Energia | Fonte |
|---|---:|---:|---|
| Aula aberta | 60 | −1 | [campus_rotina.rpy](../../game/data/campus_rotina.rpy) |
| Estudo em grupo | 45 | −1 | [campus_rotina.rpy](../../game/data/campus_rotina.rpy) |
| Visita a espaço público | 15 | 0 | [cidade_aberta.rpy](../../game/data/cidade_aberta.rpy) |
| Oficina aberta | 45 | −1 | [cidade_aberta.rpy](../../game/data/cidade_aberta.rpy) |
| Biblioteca · leitura livre | 15 | 0 | [cenarios_novos.rpy](../../game/data/cenarios_novos.rpy) |
| Biblioteca · consultar fonte e hipótese | 30 | −1 | [cenarios_novos.rpy](../../game/data/cenarios_novos.rpy) |
| Biblioteca · reler nota | 15 | 0 | [cenarios_novos.rpy](../../game/data/cenarios_novos.rpy) |
| Biblioteca · companhia silenciosa | 30 | 0 | [cenarios_novos.rpy](../../game/data/cenarios_novos.rpy) |
| Praia · pausa curta | 15 | 0 | [cenarios_novos.rpy](../../game/data/cenarios_novos.rpy) |
| Praia · descanso, uma vez por bloco | 30 | +1 | [cenarios_novos.rpy](../../game/data/cenarios_novos.rpy) |
| Laboratório · rever amostra | 15 | 0 | [cenarios_novos.rpy](../../game/data/cenarios_novos.rpy) |

Atividades específicas de biblioteca, praia e laboratório podem substituir o custo padrão; a oferta efetiva vem dos dados da sala e da semana. Nos favores, consulte o custo de cada etapa na [ficha da história](../roteiros/favores/README.md), separadamente do trajeto.

Encerrar o tempo livre com pelo menos 60 minutos restantes (indo para casa ou, nas semanas em que a cena seguinte é com a equipe, voltando ao trabalho) concede +1 de energia uma vez por bloco, exceto nas noites de terça e quinta. Encerrar um bloco principal ou legado concede +3 de recuperação de fim de semana uma única vez; as noites não repetem esse ganho. O teto continua sendo 10. Essas regras ficam em `im_encerrar_cedo()` e `im_encerrar()` de [intermissao.rpy](../../game/logic/intermissao.rpy).

## Agenda, favores e memória

A agenda separa **reserva**, **acordo com a mentoria** e **presença realizada**. Novas reservas só são aceitas quando `agenda_noite_disponivel` indica uma noite executável e ela ainda está aberta. As janelas adicionais pertencem às semanas 2–4; a Saúde mantém a semana 2 no dia da entrevista, sem inserir essas noites. As outras semanas são consulta: mostram o motivo e a próxima oportunidade, sem criar compromisso ou semana 9. Reservas e acordos antigos sem encontro correspondente ficam identificados como histórico, sem execução retroativa. Saves anteriores só recebem noites a partir da próxima passagem de semana completa.

Na virada, Emily, Tainá ou Valéria situa o próximo compromisso e pode lembrar uma escolha da semana anterior. **Começar a semana** mostra o número da semana de destino. **Rever as noites** aparece quando há uma noite para organizar, e a conversa com a mentora aparece quando há uma mudança a combinar. [Agenda no jogo](../../game/scripts/mechanics/agenda_semanal.rpy)

O calendário mantém semana, dia, janela e fechamento fora da rolagem. Reservar não cobra tempo ou energia. Participar do grupo usa 45 minutos e 1 de energia; participar do curso, disponível na quinta, usa 60 minutos e 1 de energia. Estudo na quinta exige autorização na conversa; mudar a reserva não muda sozinho o acordo. A presença só aparece quando a atividade é executada. Encerrar sem participar preserva a reserva e registra a ausência; é possível combinar outra ocasião sem impedir o fim do estágio. O grupo respeita o teto de amizade da semana; vivência universitária e vínculo não aprovam decisões técnicas. Os custos e o orçamento de favores não foram ampliados.

O **Curso aberto de Computação Aplicada** tem folhas de hierarquia e feedback, critério observável, capacidade, algoritmos de fila e avaliação de triagem por IA. É possível abrir a ementa em **Notebook → Documentos** sem gastar tempo nem energia. Na fila, o desempate afeta quem espera. Na triagem, duas sugestões com o mesmo total de acertos deixam erros diferentes para a equipe conferir. A anotação conserva a primeira ação e o resultado observado nas folhas novas. [Curso aberto](../../game/scripts/mechanics/universidade.rpy)

“Ver uma orientação” revela soluções possíveis e o motivo sem confirmar resposta, selecionar cartões, rodar ensaio ou publicar. O ID da questão liga o apoio à decisão: confirmar depois de consultar a ajuda não registra acerto independente. A primeira tentativa em `aprendizagem` continua preservada; apoio já visto permanece na partida ao voltar, reabrir e salvar/carregar a questão. Uma partida nova começa sem esses apoios. As oficinas oferecem separadamente “Aplicar exemplo e ensaiar com apoio”; a evidência continua sendo de ensaio até sua incorporação em Revisar entrega.

Na revisão da escrita, “Associar critérios e evidências” permite apontar um trecho exato do requisito ou critério. A associação é guardada no próprio exercício, em `escritas[eid]["evidencias"]`. Conferir só localiza o trecho; não interpreta seu significado, marca o checklist ou aprova automaticamente o texto. A revisão do autor e a validação da equipe continuam distintas.

Os 20 favores do mapa registrados em [favores.rpy](../../game/data/favores.rpy) usam aceite, etapa e conclusão próprios. A copa tem sistema específico de inscrições, rodadas e avisos; os outros 19 têm etapas em [favores_historias.rpy](../../game/data/favores_historias.rpy). O jardim de Joice é uma sequência adicional, não um favor nesse registro. Recusar ou adiar não comprova participação. Retornos e acessos dependem das escolhas efetivamente guardadas. O 21.º registro, `convite_joice`, não vai ao mapa: é o [encontro marcado pelo celular](../roteiros/favores/22-um-convite.md), que abre com 10 de afinidade.

## Mapa do estado para autoria

| Família | Estado principal | Quem o altera |
|---|---|---|
| Rota e pessoa jogadora | `chosen_job`, `player_name` | Abertura e escolha da vaga |
| Vínculos | `amizade_*`, `contato_*`, `disponivel_*`, `contacts` | Helpers de amizade/contato e presença de cada cena |
| Aprendizagem | `registros`, `aprendizagem`, `escritas`, `planejamentos` | Atividades e decisões explícitas |
| Tempo livre | `im_local`, `im_semana_atual`, `im_minutos`, `im_blocos`, `im_feitas`, `pistas`, `pistas_usadas` | Motor de intermissão, viagens e ações realizadas |
| Agenda | `agenda_semanas`, `agenda_semana_atual` | Reserva, conversa de acordo e execução da noite |
| Energia e relógio | `energia_semana`, `game_hour`, `game_minute` | Cenas e mutadores de custo/tempo |
| Objetos básicos | `item_*`, `garrafinha_cheia`, `caneta_emprestada_para` | Preparação e uso contextual |
| Histórias opcionais | `favores_aceitos`, `favores_dados`, `favores_itens` | Eventos de aceite, etapa, escolha, entrega e devolução |
| Projeto | `projeto_entregas`, `projeto_historico`, `projeto_primeiros_ensaios` e estado de cada oficina | Ensaio e publicação explícitos |
| Conversa | `chat_historicos`, `chat_contato_ativo` | Envio/recebimento do contato ativo e restauração |
| CG | `cg_ativa`, `cg_telas_ocultas`, `cg_vistas` | Apresentação e retirada, sem conceder resultado da história |

Essas famílias vivem no mesmo `store` e podem participar de save/load. Não são serviços separados. O quadro localiza responsabilidades; a lista completa de variáveis está nas declarações `default` de [logic/](../../game/logic/). Preferências `persistent.*`, como pular tempo livre, ficam fora do save da partida.

## Compatibilidade do chat

O modo roteirizado descrito acima vale nas três rotas, no desktop e na web. Saves anteriores conservam seus históricos; carregar restaura também o ramo roteirizado em andamento e limpa uma eventual espera antiga pelo servidor.

Quando um contato está indisponível, o jogador ainda pode reler o histórico existente. O contato só volta a receber mensagens quando estiver disponível. O [contexto](../../game/logic/chat_contexto.rpy) distingue compromissos marcados de encontros que aconteceram. A [tela do celular](../../game/scripts/mechanics/chat_screen.rpy) permite rolar as mensagens com PgUp e PgDn ou arrastá-las na tela de toque.
