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

A amizade produz uma dimensão separada da despedida: o vínculo é considerado próximo com soma de pelo menos 30 pontos da equipe da Saúde ou 15 nas outras equipes. Joice não entra nessa soma. Acolhimento não aprova um caso que falhou. O resumo de aprendizagem relata primeiras escolhas, apoio e demonstrações; não certifica domínio profissional.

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

Ir para casa com pelo menos 60 minutos restantes concede +1 de energia uma vez por bloco, exceto nas noites de terça e quinta. Encerrar um bloco principal ou legado concede +3 de recuperação de fim de semana uma única vez; as noites não repetem esse ganho. O teto continua sendo 10. Essas regras ficam em `im_encerrar_cedo()` e `im_encerrar()` de [intermissao.rpy](../../game/logic/intermissao.rpy).

## Agenda, favores e memória

A agenda separa **reserva**, **acordo com a mentoria** e **presença realizada**. Terça e quinta podem receber estudo em grupo e curso aberto conforme as regras. As janelas de execução adicionais pertencem às semanas 2–4; a Saúde mantém a semana 2 no dia da entrevista, sem inserir essas noites. Reservar outras semanas não cria cenas nem uma semana 9. Saves anteriores não recebem retrospectivamente uma noite anterior ao ponto salvo.

Os 15 favores registrados em [favores.rpy](../../game/data/favores.rpy) usam aceite, etapa e conclusão próprios. A copa tem sistema específico de inscrições, rodadas e avisos; os outros 14 têm etapas em [favores_historias.rpy](../../game/data/favores_historias.rpy). O jardim de Joice é uma sequência adicional, não um 16.º favor nesse registro. Recusar ou adiar não comprova participação. Retornos e acessos dependem das escolhas efetivamente guardadas.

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

## Contatos e chat

`contato_<id>` significa que a pessoa foi conhecida; `disponivel_<id>` significa que é possível chamá-la agora. Alguém presente fisicamente pode estar indisponível no celular. A grade usa as listas de contatos da rota e os contatos comuns.

Startup, Corporativo e Joice têm respostas locais. A Saúde conserva integração HTTP no desktop; web usa modo local. A interface informa o modo e permite escolher resposta local durante a espera. O contexto compartilha apenas fatos explicitamente liberados para aquele contato e acordos de agenda confirmados, sem presumir que reservar foi comparecer. Joice recebe somente os marcos que lhe foram compartilhados.

O histórico é por contato e participa do save. Requisições em curso usam tokens e uma fila transitória; o dreno na thread principal rejeita respostas de contatos ou pedidos antigos. Carregar um save limpa a espera e restaura a conversa. Fontes: [chat_contexto.rpy](../../game/logic/chat_contexto.rpy), [chat_backend.rpy](../../game/python/chat_backend.rpy), [chat_screen.rpy](../../game/scripts/mechanics/chat_screen.rpy). Ter o cliente remoto no código não comprova disponibilidade do serviço externo.
