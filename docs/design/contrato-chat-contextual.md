# Contexto factual do celular

Data: 9 de novembro de 2026. Escopo implementado: contexto e respostas locais. Serviço remoto: **não validado**.

`chat_contexto_publico(contato)` retorna uma cópia de dados simples:

```json
{
  "versao": 1,
  "rota": "startup",
  "marco": "st_reg_elicitacao",
  "fatos": [{
    "id": "st_reg_elicitacao",
    "titulo": "Da queixa ao requisito",
    "texto": "A entrevista sobre o uso do app já aconteceu. Podemos retomar os episódios de gastos e as necessidades trazidas naquela conversa."
  }],
  "compromissos": [{"semana": 2, "noites": {"terca": "grupo"}}]
}
```

O contato precisa pertencer à rota atual e ter `contato_<id>` verdadeiro. Isso comprova apresentação, sem confundir conhecimento com a disponibilidade momentânea para enviar mensagem. O fato precisa constar em `CHAT_FATOS[rota]`, estar em `registros` e incluir o contato entre seus participantes. O marco é o último fato permitido na ordem narrativa da tabela; sem fato permitido, vale `sem_fatos_compartilhados`. Pode haver acordo confirmado sem nenhum desses registros.

Os registros usados aqui são concedidos por chamadas explícitas de `registrar()` ou `co_registrar()` nas cenas abaixo. Não se acrescenta estado narrativo nem se muda o significado desses registros. Um save antigo com o registro preserva a evidência da cena; semana alta, histórico do mapa, contato desbloqueado ou anotação de outro assunto não substituem essa evidência. `chat_semana_contexto()` continua disponível por compatibilidade, mas não seleciona fatos nem respostas.

## Fontes e participantes permitidos

Os nomes de contato da tabela são IDs canônicos. Cada texto factual resume a conversa já ocorrida. Ele não copia os exemplos resolvidos nem os critérios corretos do notebook.

| Rota / marco | Cena que concede o registro | Quem conhece o resumo |
| --- | --- | --- |
| saude_reg_ciclo | scene_3_reuniao_inicial | developer_requirements |
| saude_reg_entrevista | scene_6_entrevista_stakeholders | developer_requirements, doutora_1, doutora_2 |
| saude_reg_classificacao | scene_7_avaliacao_requisitos | developer_requirements, developer_quality |
| saude_reg_casos_uso | scene_10_criacao_casos_uso | developer_requirements |
| saude_reg_inspecao | scene_12_especificacao_requisitos | developer_requirements |
| saude_reg_arquitetura | scene_14_discussao_arquitetura | developer_project |
| saude_reg_testes | scene_19_testes_seguranca | developer_quality, developer_security |
| saude_reg_implantacao | scene_20_deploy_final | developer_management, developer_quality |
| st_reg_mvp | st_02_reuniao_ciclo | st_mentora, st_techlead, st_mobile, st_qualidade |
| st_reg_elicitacao | st_05_entrevista | st_mentora, st_estudante, st_ceo |
| st_reg_tipos | st_06_classificacao | st_mentora, st_qualidade |
| st_reg_criterio | st_09_historias | st_mentora, st_mobile |
| st_reg_inspecao | st_11_inspecao | st_mentora, st_qualidade |
| st_reg_mudanca | st_13_arquitetura | st_mentora, st_ceo |
| st_reg_metricas | st_15_gestao | st_mentora, st_qualidade |
| st_reg_lgpd | st_17_testes_seguranca | st_techlead, st_qualidade, st_estudante |
| co_reg_manutencao | co_02_ciclo_legado | co_mentora, co_legado, co_dev, co_qualidade |
| co_reg_legado | co_04_preparacao | co_mentora, co_legado |
| co_reg_elicitacao | co_05_entrevista | co_mentora, co_supervisora, co_solicitante |
| co_reg_classificacao | co_06_avaliacao | co_mentora, co_qualidade |
| co_reg_criterio | co_09_historias | co_mentora, co_dev |
| co_reg_inspecao | co_11_inspecao | co_mentora, co_qualidade |
| co_reg_transicao | co_13_arquitetura | co_mentora, co_legado, co_dev |
| co_reg_verificacao | co_17_testes_seguranca | co_qualidade, co_dev |

A lista é conservadora: ter participado de uma cena não significa conhecer todos os detalhes ou todos os ramos dela. Por exemplo, `developer_test` participa de trechos condicionais da cena 19; o registro geral sozinho não comprova essa participação. O mapa não libera aquele fato para esse contato. Outros participantes omitidos recebem uma resposta genérica até haver um mapeamento mais específico. Fatos novos exigem revisão da cena e da lista, sem inferir circulação de informação entre colegas.

## Agenda e respostas locais

Somente o mentor da rota (`developer_requirements`, `st_mentora`, `co_mentora`) recebe `compromissos`. A fonte é `agenda_semanas[rota][semana]["acordo"]`, uma cópia confirmada na conversa existente. Só saem semana, noite permitida e atividade permitida (`grupo` ou `aula`). Reservas novas, pedidos de renegociação, realizações e estados de outra rota ficam fora. Se a reserva mudar, a resposta continua identificando o último acordo confirmado; ela não diz que a alteração foi aceita nem presume presença.

`chat_resposta_local()` e o resumo no cabeçalho usam o mesmo seletor. Sem fato compartilhado, a fala pede um exemplo sem inventar uma etapa concluída. O modo local usa palavras da pergunta para escolher entre retomada do projeto, orientação geral de estudo/descanso e acordo conhecido. Não interpreta livremente qualquer assunto, não descobre fatos pelo texto da pergunta e não divulga energia ou escrita livre do jogador como se o NPC as conhecesse.

O fallback online continua sendo a resposta local capturada no envio. Avançar o roteiro durante a espera não acrescenta conhecimento futuro a essa resposta. A fila transitória, tokens, destinatário capturado, cancelamento, histórico e reset após load permanecem no cliente existente. Texto remoto não é executado e não aprova produto, registra presença, altera agenda, decisões ou progresso.

## Transporte e investigação do servidor

O cliente mantém `POST /chat/message/send`, timeout de 60 segundos e exatamente `user_id`, `assistant_id`, `message`. `message` continua sendo apenas o texto escrito pelo jogador. O contexto acima não é enviado nem embutido na mensagem. Não saem `store`, histórico, roteiro, soluções, perfil ou fatos futuros por um campo novo.

Foi feita uma busca somente de leitura pelo caminho do endpoint nos fontes locais, sem abrir configurações, variáveis de ambiente ou credenciais. Há um serviço candidato em `C:/Users/Felipe/Documents/GitHub/orienta.ai-message-service`, revisão `aee00493585df4e139cae281608d914643f26135`:

- `app/app/Models/MessageModels.py`: `ChatRequest` declara `user_id`, `assistant_id`, `thread_id` opcionais e `message` obrigatório. `ChatResponse.response` admite string ou lista de strings.
- `app/app/Controllers/MessageController.py`: `/message/send`, sob o router de chat, resolve o contexto do serviço e consome `ChatEngine.run_chat_turn`; devolve `response` e `thread_id`.
- Não há campo de contexto factual do jogo nem negociação de `versao` nesse modelo. O contexto interno do serviço não comprova aceitação deste contrato local.

Não foi comprovado que esse checkout corresponde ao servidor configurado no jogo. Nenhum arquivo do serviço foi alterado e nenhum POST de conversa foi enviado. Sem extensão aceita e versão do deployment identificada, fica bloqueada a integração factual remota. O comportamento antigo sem contexto adicional permanece: o serviço recebe a mensagem e identifica a conversa pelo contrato já existente. O cliente não garante quais fatos o assistant remoto já conhece.

Em 09/11/2026 às 21h27 UTC, uma consulta somente de leitura a `/openapi.json` no endereço configurado terminou por timeout após 8,02 segundos, sem resposta HTTP. Não foram enviados identificadores de jogador, mensagens ou contexto. Essa tentativa não comprova indisponibilidade permanente nem o comportamento do endpoint de conversa; o deployment e seu contrato continuam sem confirmação externa.

Antes de ativar a extensão, o servidor precisa declarar o campo aceito, validar versão/rota/contato e tratar ausência de contexto. Depois é necessário testar uma conversa sintética no deployment confirmado e registrar data, disponibilidade, latência, aderência aos fatos, tom e spoilers. Os testes com mock não cumprem essa etapa.

## Verificação desta etapa

`python -B -m unittest tools.test_chat_contextual tools.test_world_routine tools.test_agenda_semanal`: **49 testes aprovados**, sendo 21 de chat. Incluem marcos antes/depois sem depender da semana; contato não apresentado ou ausente da cena; troca de rota; ausência de fatos futuros; cópia do acordo sem reservas novas; dados privados e tags; respostas remotas sem efeito narrativo; timeout, HTTP inválido, JSON inválido e resposta vazia; fallback capturado antes de marco posterior; contato trocado, reabertura, fechamento e load durante espera. Todos usam transporte falso.

Foram acrescentados dois casos à suíte Ren'Py `chat_contextual` para marcos/participantes e acordo desatualizado. A execução gráfica dessa suíte fica com a validação integrada do coordenador; esta etapa não a declara executada. `git diff --check` dos arquivos alterados passou. Nenhuma dependência, container ou temporário de teste foi criado.
