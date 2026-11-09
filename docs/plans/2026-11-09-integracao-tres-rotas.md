# Integração e evolução das três rotas — plano de implementação

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking. A coordenação define responsáveis por arquivos e preserva mudanças de outros agentes.

**Objetivo:** incorporar atividades de produto, documentos e retornos às três histórias completas, conservando a abertura, o mapa, o elenco, as relações e a progressão do original.

**Arquitetura:** o original `d6b9403` continua sendo o jogo. Cada atividade nova entra por `call` numa cena existente e retorna ao mesmo roteiro; estado pertence à sua rota. O checkout curto fornece algoritmos e exemplos de interação, não um novo ponto de entrada, calendário ou campanha global.

**Tecnologia:** Ren'Py 8.5.3/Python 3.12, arquivos `.rpy`, estado simples em `default`, telas e estilos existentes. Sem dependência, serviço, banco ou transporte novo.

**Especificação:** pedido de preservar o original completo e aproveitar as novidades; [recuperação das mecânicas](../recuperacao/RECUPERACAO-MECANICAS.md), [fontes recuperadas](../recuperacao/RECUPERACAO-FONTES.md), [bíblias Startup](../rotas/startup.md) e [Corporativo](../rotas/corporativo.md), [integração original](2026-11-02-integracao-rotas.md). As escolhas novas abaixo são propostas de implementação deste plano, não fatos já presentes no jogo.

## Base, fontes e limites

- Destino canônico: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`. O worktree de auditoria foi removido; seu ponto de partida foi o original `d6b9403b341b700b5cc899c1b53a4928ea640cfa`.
- Doador: `X:/dev-tmp/Requirements-Whisper/campanha-completa/worktree`. As novidades examinadas estão sem commit sobre `c934289`; não existe commit único para cherry-pick. Copiar arquivos inteiros desse checkout importaria dependências e história incompatíveis.
- Esta entrega é um plano. Nenhum runtime original foi alterado, SDK ou GUI iniciado, nem serviço de chat consultado durante sua elaboração.
- O `AGENTS.md` disponível no checkout original foi lido na recuperação; não existe no novo worktree. Algumas descrições antigas ficaram atrás do código. O plano usa as cadeias e contratos presentes em `d6b9403`.
- TodoWrite não está exposto nesta sessão. Acompanhamento desta entrega: fontes lidas; encaixes e conflitos documentados; revisão factual concluída. Checkboxes seguintes correspondem à execução futura.

### Restrições globais

- Novo jogo segue `game/script.rpy:1–46`: quarto → vaga → uma cadeia de Saúde, Startup ou Corporativo → epílogo. A partida não exige realizar três projetos.
- Saúde é **ByeByeFumo/Instituto XX**; Startup é **Trocado**; Corporativo é **SGC/Farol/Grupo Vértice**. Saúde não recebe o laboratório de microscópios.
- Conservar labels e `from` existentes, IDs de personagem, flags de contato/disponibilidade, amizade, `registros`, `aprendizagem`, `escritas`, `planejamentos`, `inventario` e regras atuais dos finais.
- Conservar mochila visual esquerda/hover, celular, contatos, chat, oito registros por rota, relógio, energia, mapa em camadas, deslocamento, mentoria e pontos de parada. Manter preferências de leitura e movimento.
- Não transportar `campaign_start`, `campaign_hub`, `campaign_reset`, `campaign_results`, `campaign_clock`, `campaign_bag`, `student_reset` ou a obrigação de visitar todos os módulos curtos.
- Uma atividade técnica não dá automaticamente acerto de primeira, amizade, conquista ou entrega de produção. O resultado representa o que foi feito no ensaio.
- Caminho principal continua completo quando o jogador pula o tempo livre. Nenhuma pista opcional é requisito para concluir, ter os oito registros ou alcançar os finais existentes.
- Novos campos de entrada ficam locais. Escapar tags/interpolação; não fazer requisições externas, coletar dados reais ou acrescentar dados do paciente ao chat remoto.
- Mudanças pequenas, sem engine genérica de minijogos, novo gerenciador de estado ou refatoração da call-chain. Estilos reaproveitam `nb_*`.
- Testes e temporários em `X:/dev-tmp/Requirements-Whisper/atlas-original/`; execução do motor só depois da janela em que o usuário estiver jogando. Não iniciar SDK/GUI enquanto ele estiver usando o jogo.

## Foco de revisão

1. Save antigo antes/depois de uma cena ganha campos novos sem perder retorno, repetir recompensa ou obrigar replay; T0/T1 e cada fatia de rota verificam isso.
2. Trocar patch, ordem ou dados invalida evidência da versão anterior; T2/T4/T6 impedem liberar com teste velho.
3. Abrir notebook, repetir atividade ou mudar rota com novo jogo não mistura pessoas, documentos ou resultado; T1/T7 cobrem o isolamento.
4. Texto livre com acentos, colchetes, chaves e quebras aparece literalmente e não vira prova automática de reparo; T1/T4/T6 cobrem entradas.
5. Primeira tentativa, amizade, energia, oito registros e finais antigos continuam coerentes com a cena final; T0/T7 preservam regras e percurso completo.

## O que já existe e deve conduzir a evolução

| Sistema original | Evidência em `d6b9403` | Decisão |
|---|---|---|
| Despacho das vagas | `game/script.rpy:1–46`; `game/data/routes.rpy:12–69` | Conservar `saude/startup/corporativo`; sem hub de projetos |
| Abertura com objetos | `game/story/act1_descoberta/scene_1_quarto.rpy:1–166` | Alarme, notebook, celular, bloco, caneta, currículo, vaga, mochila, garrafinha e saída permanecem |
| Mochila e notebook | `game/scripts/mechanics/inventory_screen.rpy:42–123`; `notebook_screen.rpy:67–145` | Estender o notebook aberto pela mochila, mantendo todos os acessos |
| Celular e relações | `contacts_screen.rpy:33–128`; `chat_screen.rpy:136–161`; `game/logic/state_flags.rpy:96–106` | O retorno da atividade é conversa de cena; não substituir contato por e-mail genérico |
| Aprendizagem | `game/logic/learning.rpy:49–141`; `learning_activities.rpy:23–163` | Preservar primeira tentativa e autoavaliação, ampliar a prática sem reavaliar retrospectivamente |
| Trabalho de especificação | Caça à ambiguidade e quadros de rastreabilidade nas três rotas | Reaproveitar seus requisitos/casos como dados das oficinas; não criar uma segunda versão contraditória |
| Vida fora do trabalho | `game/logic/intermissao.rpy`, `energia.rpy`, `game/data/intermissoes_*.rpy`, cenas em `story/intermissoes/` | Mais amplo que a agenda de duas noites do doador; não substituir |
| Final e resumo | `routes.rpy:167–176`; `estado_startup.rpy:241–279`; `estado_corporativo.rpy:245–269`; epílogo | Conservar os limiares; mostrar evidências novas como seção própria, sem somar outra rota |

## Triagem do checkout curto

Hashes SHA-256 abreviados identificam os arquivos doadores lidos. Conferir o hash completo com `Get-FileHash` antes de transportar um trecho; nova revisão exige reavaliar o diff. Os hashes não são commits nem prova de teste.

| Doador | Hash inicial, 16 caracteres | Aproveitar | Adaptação necessária |
|---|---|---|---|
| `scripts/expenses_state.rpy` | `3314A99E2DA31218` | Centavos inteiros, excluir por ID, confirmar/cancelar, cópia para desfazer, edição positiva | Prefixo `st_`; Bia/Davi/Lorena; ensaio da Trocado; sem `exp_reset` de campanha |
| `scripts/expenses_screens.rpy` | `EAE5B575CAEA4C06` | Lista/total/ações e antes/depois funcionais | Tela integrada `nb_*`, texto maior, sem `campaign_workspace/lab_ui_apply` |
| `scripts/app_builder_state.rpy` | `CFE655CD42D94737` | Permutação de três módulos por troca de posição | Uma interface Trocado, `st_interface_ordem`; sem dicionário global de projetos |
| `scripts/app_builder.rpy` | `F1A40A3C2109B29D` | Arrastar com alternativa selecionar+posição; efeito na tela seguinte | Corrigir drop que fixa `"expenses"`; nenhuma dependência de microscópio, Lia ou `lab_*` |
| `scripts/tickets_state.rpy` | `AD57BA6E7CBD1D76` | Aplicação sobre cópia, resolução atômica, isolamento de outros chamados, histórico e reabertura | Farol/48213, RN-07/72h, autor sistema, RBAC e estados originais |
| `scripts/tickets_screens.rpy` | `C588494A0CFB839F` | Visões interna/pública, oficina de patch e retorno | Ingrid/Kauã/Rosângela/Edson; sem promessa terça09h independente da história |
| `scripts/lab_development.rpy` | `61E59B2CB9D8F7AF` | Ordenar validar/conferir/gravar; rastro de mutação antes da recusa; invalidar testes após edição | Reescrever o domínio como cadastro do ByeByeFumo; não levar reserva, equipamento ou regra de preparo |
| `scripts/notebook_desktop.rpy` | `487247B2805D380B` | Documentos, mensagens derivadas de fatos e leitura por ID | Dentro de `notebook_registros`, filtrado pela rota; sem nova mochila, convites a três projetos ou hash de resultado global |
| `scripts/student_life.rpy` | `5890E9F110B34EC9` | Princípio de não sobrescrever compromisso e acordo ficar desatualizado quando fatos mudam | Não portar agenda terça/quinta, faculdade/oficina ou Sabrina; origem já tem oito intermissões/rota |
| `scripts/artifacts.rpy` | `0F8097013BDE004B` | Contraste, documento legível, hierarquia entre dado e orientação | Aproveitar escolhas visuais no sistema `nb_*`, sem importar ancestrais `lab_body/rw_heading` |

Demais módulos (`lab_story`, `campaign_state/story/screens`, `scene_clock`, arte de startup/laboratório/suporte) não são base de integração: têm personagens, lugares, cronologia e resets próprios. Reusar um ícone novo só depois de conferir se o original não possui o objeto e se o estilo combina. Não sobrescrever a arte C e poses originais por conveniência de nome.

## Encaixe por rota, cena e semana

### Startup — Trocado

Fonte de conteúdo: `docs/rotas/startup.md:146–604`; código em `game/story/rota_startup/`.

| Momento | Já existe/preservar | Atividade proposta e retorno concreto |
|---|---|---|
| Semana1 `st_01_chegada`, `st_02_reuniao_ciclo`, `st_03_casa_sem1` | Equipe, beta com 800 estudantes, retenção, MVP e duplicado no ônibus | Acrescentar somente documento de acesso ao beta no notebook e mensagem de Tainá. Não fazer o jogador corrigir a falha antes da entrevista |
| Semana2 `st_04_preparacao`, `st_05_entrevista` | Avaliações/episódio de Bia e tensão de Vinícius; contatos se desbloqueiam | Anexar relato/recibo fictício de Bia ao documento da cena, após ouvir a usuária. Sua presença em mensagem não desbloqueia contato antecipadamente |
| Semana3 `st_09_historias` | Dado100/Excluir20/Total80, cancelar preserva100 e caça à ambiguidade | **T3:** montagem opcional de três módulos, após critérios. Bia testa encontrar o gasto e o total na ordem escolhida. Não há disposição única certa nem efeito automático em retenção |
| Semana3 `st_11_inspecao`, `st_12_casa_sem3` | Inspeção e escrita livre de corrigir valor; rascunho retomável | Anexar a versão do requisito e seu rascunho existente, sem copiar texto para uma segunda variável. Edição positiva pode ser ensaiada mais tarde na mesma lista |
| Semana4 `st_13_arquitetura` | Queda de rede, reenvio, idempotência por ID, centavos, Open Finance negociado | Não usar excluir duplicata como solução da causa do duplicado. Guardar acordo existente em documento; importação bancária continua investigação/negociação, não recurso entregue |
| Semana5 `st_15_gestao` | Capacidade2, prioridade, métrica e risco | Mostrar plano existente em documento nativo; adiar um novo Kanban editável até precisar dele. Não criar outro plano que invalide `st_plano_primeira_cobertura` |
| Semana6 `st_16_codificacao` | Abordagem inicial/PR pequeno, revisão de log e `rast_atividade("st_rast_exclusao")` | **T2:** executar defeito real de cancelar, mudar comportamento, provar cancelar/confirmar/desfazer; Davi revisa a alteração e Lorena confere os casos. Incluir a oficina antes do relato de testes concluídos; retomar a cena e o quadro existentes |
| Semana7 `st_17_testes_seguranca` | Carga, token seguro, exclusão de conta, retorno da lacuna de rastreabilidade | Lorena reaplica um caso da oficina com sincronização; comentário depende do rastro salvo, sem transformar sua conclusão em acerto retroativo de carga ou LGPD |
| Semana8 `st_18_lancamento` | Lojas, rollout, pico, demo day e `st_final_grade()` | Bia comenta ordem e possibilidade de recuperar a ação somente se ensaiadas. Mensagem do retorno acompanha grau/entrega reais; não afirmar integração bancária pronta ou três projetos concluídos |

**Experiência alvo:** jogador mexe numa lista funcional, observa um cancelamento que realmente falha, decide onde corrigir e enfrenta transporte com mesmo preço que o almoço. A prova é o estado da lista, não acertar três alternativas textuais. Desfazer permite experimentar; refazer o ensaio não apaga a primeira tentativa registrada na cena.

### Corporativo — SGC/Farol

Fonte: `docs/rotas/corporativo.md:353–762`; `game/data/rastreabilidade_dados.rpy:77–116` fixa os contratos RF-01/RF-03/RN-07/RF-05/RF-06.

| Momento | Já existe/preservar | Atividade proposta e retorno concreto |
|---|---|---|
| Semana1 `co_01_chegada`, `co_02_ciclo_legado` | SGC2008, papéis, RFC/CAB/janela | Documento de acesso ao ambiente de ensaio. Não abrir painel que permita modificar produção |
| Semana2 `co_04_preparacao`, `co_05_entrevista`, `co_06_avaliacao` | Dados/código/pessoas, rotina72h, Rosângela e Edson, classificação | Primeira comparação de consulta/registro somente leitura. Evidência vem da cena; não exigir rodar oficina antecipadamente |
| Semana3 `co_09_historias`, `co_11_inspecao` | Critério com espaços vazio, conflito RN-07 e escrita de reabrir | Documentos expõem regra aprovada e rascunho. Original exige que o chamado reaberto volte a **Em atendimento**, preservando solução anterior |
| Semana4 `co_13_arquitetura`, `co_14_comemoracao` | Camada ao lado do legado, trilha só inclusão, negociação do WhatsApp e memória de Jorge | Anexar acordo/RFC; não chamar WhatsApp de enviado, nem mudar prazo do piloto por estado da oficina |
| Semana5 `co_15_gestao` | Capacidade2, risco da carga, CAB e rollback | Testes de bancada fazem parte da evidência da RFC já existente. Não oferecer reescrita do SGC como atalho |
| Semana6 `co_16_codificacao` | Caracterização, bug de fuso fora do escopo, RN-07 corrigida, PR e quadro `co_rast_farol` | **T4:** painel com três versões de patch; executar normal, descrição vazia, outro chamado e rotina72h. Jorge reconhece comportamento legado; Kauã revisa a pequena mudança. Não alterar bug de fuso deliberadamente adiado |
| Semana7 `co_17_testes_seguranca` | RBAC negativo, URL direta, escopo de regressão e segredo exposto | **T5:** executar solicitante/atendente em recurso alheio; botão oculto continua falhando no servidor. Ingrid lê a evidência; a lacuna `C6` mantém o retorno narrativo original |
| Semana8 `co_18_implantacao_avaliacao` | Janela, carga histórica, reversão parcial, consulta e reabertura com Edson | Edson reproduz reabertura com motivo; preserva solução e histórico. Rosângela avalia o efeito e pendência. Não substituir o incidente da carga por outro encerramento genérico |

**Experiência alvo:** corrigir uma coisa sem estragar outra, descobrir que a rotina herdada atravessa o bloqueio e testar pelo lado de fora da tela. Escolhas de comunicação têm públicos e responsáveis concretos; nenhum patch termina o trabalho só porque o botão ficou verde.

### Saúde — ByeByeFumo

Não há bíblia separada dessa rota no conjunto `docs/rotas/`; fonte é a cadeia original e seus requisitos. `scene_6_entrevista_stakeholders.rpy:121–123` pede aviso de CPF duplicado; `scene_10_criacao_casos_uso.rpy:30–35,80–91` descreve cadastro e alternativa sem documento; `scene_12_especificacao_requisitos.rpy:28–30` retoma identificação/duplicidade; `scene_18` implementa cadastro de pacientes.

| Momento | Já existe/preservar | Atividade proposta e retorno concreto |
|---|---|---|
| Semana1–2 `scene_3_reuniao_inicial` a `scene_9_retorno_casa_sem2` | ByeByeFumo, Emily/equipe, médicas e entrevistas | Documento de acesso e notas próprias. Não introduzir agenda de equipamento ou escala de técnica |
| Semana3 `scene_10_criacao_casos_uso`, `scene_12_especificacao_requisitos` | UC1, CPF duplicado, cadastro provisório opcional e escrita; HAD parcial pertence a outro fluxo | Fixar contrato de cadastro de ensaio em documento. Sem pista opcional de CPF: cadastro provisório fica como pergunta pendente, não requisito desbloqueado por magia |
| Semana4–5 `scene_14_discussao_arquitetura`, `scene_16_reuniao_gerenciamento` | Arquitetura, integração do app e planejamento HAD/autosave | Não roubar capacidade dessas entregas para um novo sistema de reservas. Manter decisões/negociação existentes |
| Semana6 `scene_18_codificacao_implementacao` | Escolha de abordagem, tempo/bugs, dupla Joseph/César, branch de noite/descanso | **T6:** bancada de cadastro sobre dados inteiramente fictícios, ordenar conferir obrigatórios/duplicidade/gravar e ver rastro. `call` depois da escolha e antes da afirmação de módulo entregue; retorna sem zerar tempo, bugs ou amizade |
| Manhã seguinte `scene_18_2_codificacao_final` | Revisões de função/validação/documentação, demo/PR e selo | Reabrir a mesma bancada no ramo de descanso, conservando sua revisão. Não conceder Código sem Bugs pela mera abertura ou pelo resultado opcional da bancada |
| Semana7 `scene_19_testes_seguranca` | Permissões, injeção/autenticação/logs, maturidade e lacuna de acesso | César faz retorno do caso que o jogador deixou inconsistente. Nunca usar registro de paciente como log público/mensagem para chat |
| Semana8 `scene_20_deploy_final`, `scene_21_avaliacao_final` | Deploy, rollback, selos, oito amizades e avaliação clínica | Exibir dossiê de ensaio como evidência complementar. Michelle/Nathalia confirmam somente o que a narrativa e o ensaio mostram; final continua `final_saude()` |

**Contrato provisório do ensaio, proposto aqui:** registro novo com identificador fictício; nome obrigatório; documento não vazio já cadastrado deve ser recusado sem criar ficha; documento ausente não é duplicata de outro documento ausente. Quando `'saude_p_cpf' in pistas_usadas`, aceitar provisório exige nome/data de nascimento/nome da mãe e conserva CPF pendente; sem essa evidência, o caso fica explicitamente pendente para revisão, sem impedir o cadastro comum ou o fim da rota. Usar valores fictícios rotulados como amostra; não implementar verificador de CPF nem regras clínicas adicionais.

**Experiência alvo:** o jogador encontra uma ficha gravada apesar da recusa e precisa reparar a ordem sem perder outra pessoa. Emily valida o requisito; Joseph revisa o código; César executa o caso limite; a médica dá contexto. Esse princípio vem da bancada do laboratório, mas todos os dados, ações e textos são do ByeByeFumo.

## Contratos de implementação e persistência

### Estado mínimo por atividade

Novos `default`s exclusivos, sem renomear os existentes:

| Campo proposto | Conteúdo | Onde vive |
|---|---|---|
| `st_oficina_gastos = {}` | Revisão, modo defeito/candidato, linhas em centavos, pendência, snapshot de desfazer, testes da revisão, estado concluído/pendente | `game/story/rota_startup/oficina_trocado.rpy` novo |
| `st_interface_ordem = ["total", "lancamentos", "acoes"]` | Permutação dos três módulos; só visual, sem efeito em grade | Mesmo arquivo |
| `co_oficina_farol = {}` | Revisão, patch, chamados fictícios, relatório de casos, estágio ensaio/homologação e motivo de reabertura | `game/story/rota_corporativo/oficina_farol.rpy` novo |
| `sa_oficina_cadastro = {}` | Revisão, ordem, fichas fictícias, relatórios/casos, conclusão e condição de provisório | `game/logic/oficina_saude.rpy` novo |
| `notebook_mensagens_lidas = set()` | IDs locais de mensagens efetivamente recebidas, separados por prefixo de rota | `game/logic/correspondencia.rpy` novo |

Dict vazio significa atividade nunca aberta, inclusive em save antigo. `*_oficina_iniciar()` preenche somente o próprio dict se vazio; repetir `call` retoma. Botão Repor amostra exige escolha explícita e invalida testes da rodada, preservando identificação de primeira tentativa e resultados já narrados. Não adicionar schema version/global reset sem uma mudança de formato real que o exija.

Editar ordem/patch incrementa revisão e esvazia apenas testes daquele candidato. Report salva a revisão e configuração usadas; liberar compara ambas. Objetos persistidos são strings, números, listas, dicts e sets; não guardar funções, threads, objetos GUI ou referências ao `store` dentro desses dicts. Guardar snapshots por cópia profunda quando houver histórico aninhado.

Saves antigos já depois da cena não recebem atividade concluída ou e-mail de entrega por fallback. Podem explorar ensaio pelo notebook sem voltar a cena, ganhar amizade ou mudar o final. Saves anteriores encontram o novo `call`; preservar todo `from` já existente e dar nomes novos aos novos pontos de retorno.

### Interfaces propostas, sem engine genérica

As assinaturas abaixo fixam entradas/saídas entre os responsáveis. Implementação segue os padrões locais; prefixos separam as rotas.

- `st_gastos_fixture() -> list[dict]`: quatro linhas fictícias, total10000; AL-17 e AL-18 compartilham pagamento; transporte custa2000 mas é legítimo. `st_gastos_acao(acao, linha_id=None, valor_centavos=None) -> bool` aceita abrir/cancelar/confirmar/desfazer/editar/repor, rejeita ID inválido, valor booleano/zero/negativo e ação incompatível sem mutar dados. `st_gastos_relatorio() -> dict` devolve revisão, evidências e situação. `call st_oficina_exclusao` termina com `_return` `"concluido"` ou `"pendente"`.
- `st_interface_colocar(modulo, posicao) -> bool`: troca posições, aceita posição inteira0..2 (não bool), mantém permutação. Seleção/clique e drag chamam a mesma função. `call st_oficina_interface` sempre retorna ao roteiro; ordenar não corrige exclusão.
- `co_farol_executar(registros, id_chamado, acao, perfil, texto, patch) -> (dict, str, list[str])`: retorna cópia, resultado e rastro; ações resolver/rotina72h/reabrir/consultar. `co_farol_ensaiar(caso_id) -> dict` aplica caso fixo à cópia e salva evidência da revisão. `call co_oficina_resolucao`, `call co_oficina_perfis`, `call co_oficina_reabertura` retornam `concluido/pendente`; publicações de produção continuam na semana8/co18.
- `sa_cadastro_executar(fichas, candidato, ordem, permite_provisorio) -> dict`: cópia, resultado, rastro, flag de escrita indevida e configuração. `sa_cadastro_ensaiar(caso_id) -> dict` registra caso/revisão. `call sa_oficina_cadastro` retorna `concluido/pendente` e não escreve nos contadores legados.
- `notebook_documentos(rota=None) -> list[dict]`, `notebook_mensagens(rota=None) -> list[dict]`: filtram por `current_route()` e fatos disponíveis. Documento tem `id,titulo,origem,corpo,estado`; mensagem tem `id,remetente,assunto,corpo,anexo_id`. `notebook_ler_mensagem(id) -> bool` marca somente ID presente. IDs começam `sa_`, `st_` ou `co_`; não derivar identidade de texto livre ou hora real.

### Conflitos que exigem adaptação explícita

| Conflito | Resolução deste plano |
|---|---|
| Doador chama Bia de Lia e usa Sabrina/Júlio/Rodrigo | Usar IDs/nomes `st_*`, `co_*`, `developer_*`/doutoras; nenhuma troca global textual em todo o repo |
| `ticket_reopen` usa estado Reaberto | No Farol, estado volta a Em atendimento com evento Reabertura e solução anterior no histórico, como RF-05 original |
| Patch atômico do doador bloqueia todo texto vazio, sem RN-07 | Acrescentar caminho de rotina72h que gera descrição padrão e autor sistema; não aceitar descrição vazia de atendente |
| Doador representa resultado normal por um patch fixo | Farol deve provar consulta própria/negação de outro setor, preservar trilha e rotina herdada; patch de botão só continua inseguro |
| `ticket_handoff` confirma só Sabrina terça09h | Responsável deriva de Ingrid/Valéria e encontro real da rota; documento registra compromisso, sem teletransportar o calendário |
| `ticket_submit` compara texto com solução pronta exata | Separar texto público de nota interna estruturalmente. Texto livre é rascunho e pede revisão explícita do NPC; não exigir frase literal nem inferir reparo por palavras |
| `exp_reset`, `lab_dev_reset`, relógio/campanha dos doadores | Inicialização local e retomável, sem alterar `chosen_job`, energia, fase narrativa ou outro estado |
| Erro Cancelar é demonstração interativa, mas código original já narra sucesso | Inserir antes da confirmação, com opção pendente e retorno orientado; não deixar falas afirmarem teste que não ocorreu |
| Oficina pode ficar pendente enquanto roteiro termina | Descrever resultado como ensaio complementar pendente. Finais antigos conservam significado e condições; não anunciar produção não entregue |
| `campaign_drop_module` fixa expenses e usa `preferences.transitions` | Prefixo/estado Trocado; preferências oficiais locais; keyboard e drop usam a mesma operação e verificações |
| `artifact_*` herda estilos inexistentes no original | Reaproveitar `nb_*`; acrescentar apenas estilos locais de tabela/coluna necessários, sem importar toda UI curta |
| Agenda curta paralela ao mapa/energia/mentorias existentes | Não portar `student_*`. Se surgir necessidade de compromisso, registrar na semana/ação de intermissão já existente, não criar outro calendário |
| Nova evidência vira score antigo | Usar `aprendizagem` com novos IDs só para tentativa da própria oficina; não setar `st_d*`, `co_ok*`, `bugs_detectados` ou selos como efeito colateral |

### Documentos e e-mails na mochila existente

Adicionar abas **Registros**, **Documentos** e **Mensagens** a `notebook_registros`; Registros continua primeira aba e mantém seus IDs/contagem. Mochila continua abrindo essa tela; não há segunda mochila/desktop global. Documento abre no mesmo modal e fecha de volta à aba. Mensagem recebida tem remetente real e anexo clicável; não há Enviar externo.

| Rota | Recebimento e documento | Fato que habilita | Retorno posterior |
|---|---|---|---|
| Saúde | Emily: acesso/UC1; Michelle: nota de duplicidade; Joseph/César: rastro do ensaio | Conhecer contato e chegar ao marco; resultado novo exige oficina existente | César na scene19; médicas na scene21 distinguem resultado e pendência |
| Startup | Tainá: beta/critério; Bia: recibo; Davi: revisão; Lorena: relatório | Contato desbloqueado + marco ou resultado da oficina | Lorena st17, Bia st18; acordo Open Finance vem de `st_acordo_*` real |
| Corporativo | Valéria: acesso; Rosângela: regra; Jorge: RN-07; Ingrid: evidência RFC | Cenas de levantamento/RFC e resultados próprios | Ingrid co17; Edson/Rosângela co18; negociação usa `co_negociacao_*` real |

Não encher a caixa com convites para rotas não escolhidas. Registros continuam oito; documentos novos não são registros pedagógicos descobertos. Mensagem sobre oficina ausente em save antigo não aparece como entregue. Mudança de candidato tem nova revisão no corpo do relatório; lido marca a mensagem daquele marco/revisão explícita, sem fingir que uma revisão posterior já foi lida. Rascunhos existentes são lidos de `escritas`, sem duplicá-los em anexos persistidos.

## Fatias jogáveis e execução

Ordem recomendada: T0 → T1 → T2 → T3 → T4 → T5 → T6 → T7. T3 é melhoria de interface e pode esperar se atrasar a prova de comportamento da Trocado. As três rotas continuam selecionáveis em todas as fatias; não lançar uma integração que substitua o menu pela primeira rota concluída.

### T0 — Travar a preservação antes de adaptar

**Arquivos:** ampliar `game/tests/rotas.rpy`, `notebook.rpy`, `ponta_a_ponta.rpy`; ler `docs/recuperacao/` e bíblias. Sem mudanças de história nesta tarefa.

- [ ] Adicionar asserções para abertura com objetos, três despachos, mochila e retorno do chat; registrar snapshots de fatos dos finais sem copiar todos os textos.
- [ ] Exercitar testes existentes `rotas`, `notebook`, `interface`, `atividades`, `mecanicas`, `intermissoes`, `ponta_a_ponta`; somente com SDK liberado. Registrar baseline e qualquer falha prévia separadamente.
- [ ] Cobrir save/load antes da escolha de vaga e após retorno do chat; nenhum contador muda ao abrir/fechar os menus.
- [ ] Commit `Preserva contratos das três rotas`.

**Entrega:** rede de regressão do jogo correto. Não congelar problemas comprovados como comportamento obrigatório; uma alteração deliberada exige caso e justificativa próprios.

### T1 — Documentos e mensagens no notebook original

**Arquivos:** criar `game/logic/correspondencia.rpy`; ampliar `game/scripts/mechanics/notebook_screen.rpy`; acrescentar marcos mínimos aos estados/cenas de cada rota; testes em `game/tests/notebook.rpy` e `interface.rpy`.

**Consome:** `current_route`, contatos, `registros/escritas`, campos `st_acordo_*`, `co_negociacao_*`, fatos de cenas. **Produz:** as quatro interfaces de correspondência descritas acima; documentos e mensagens em abas.

- [ ] Escrever casos que falham inicialmente: só remetentes/arquivos da rota; ler não muda aprendizagem; save antigo sem oficina não ganha entrega; texto `"{b}[x]"` aparece literal; fechar documento devolve à aba anterior.
- [ ] Rodar e confirmar falha específica por função/tela nova ausente, sem avançar sobre falha de baseline.
- [ ] Implementar abas e uma mensagem inicial por rota, anexando os registros/rascunhos já existentes. Não criar ainda todos os e-mails futuros sem seus fatos.
- [ ] Verificar mouse, teclado, texto maior, N/Esc, rolagem e retorno à cena; suíte notebook/interface. Commit `Reúne documentos e mensagens no notebook`.

**Entrega jogável:** jogador escolhe qualquer vaga, abre mochila, lê acesso ao produto certo e volta à mesma cena; suas oito anotações continuam acessíveis.

### T2 — Excluir, cancelar e recuperar na Trocado

**Arquivos:** criar `game/story/rota_startup/oficina_trocado.rpy`, `game/scripts/mechanics/oficina_trocado.rpy`, `game/tests/oficinas.rpy`; adaptar `st_16_codificacao.rpy` e retorno em `st_17_testes_seguranca.rpy`; registrar seus anexos em correspondência.

**Consome:** critérios originais da st09, abordagem inicial, documento de Bia e padrões de `expenses_state`. **Produz:** `st_gastos_*`, `st_oficina_exclusao`, resultado retomável e anexo do ensaio.

- [ ] Criar `testsuite oficina_trocado`: defeito remove ao abrir; candidato corrigido não muda ao abrir/cancelar; confirmar só ID selecionado; desfazer restaura valores/ordem sem alias; transporte com mesmo preço sobrevive; zero/bool/negativo/ID inválido preservam estado.
- [ ] Acrescentar `versao_nova_invalida_testes`, `save_durante_confirmacao_retoma_mesmo_id` e `repetir_ensaio_nao_soma_amizade`. Confirmar falhas por comportamento ausente.
- [ ] Adaptar operações em centavos e tela funcional, inserir `call st_oficina_exclusao from _st16_oficina_exclusao` antes da afirmação de revisão pronta. Oferecer continuar tentando/guardar pendente; preservar o quadro de rastreabilidade e o PR do log.
- [ ] NPCs da cena respondem ao relatório: Davi explica onde a mutação ocorreu, Lorena aponta o caso não provado. Resultado por si só não altera `st_d16_review` ou conquista antiga.
- [ ] Verificar caso inteiro sem rede, mouse/teclado e save/load; rodar oficina + percurso Startup e chat retorna à cozinha. Commit `Torna a exclusão da Trocado jogável`.

**Entrega jogável:** erro observado, correção manipulável e prova com dados, dentro da semana6 da história real.

### T3 — Interface da Trocado com efeito observável

**Arquivos:** ampliar os dois arquivos `oficina_trocado.rpy`, `st_09_historias.rpy`, `st_18_lancamento.rpy` e testes `oficinas.rpy`/`autopiloto.rpy`.

**Consome:** `st_interface_ordem`; **produz:** `st_interface_colocar` e `st_oficina_interface`, ordem aplicada à lista real da T2.

- [ ] Testar que cada clique/drop produz a mesma permutação e que slot inválido/bool mantém layout. Trocar ordem não muda saldo, testes, amizade ou grau final.
- [ ] Oferecer organização depois dos critérios na st09; alternativa manter disposição atual. Bia recebe duas tarefas concretas: achar lançamento e conferir total; feedback descreve o que ficou primeiro, sem declarar usabilidade validada por métrica fictícia.
- [ ] Aplicar a ordem à oficina T2 e retomar em fala de Bia na st18. Testar salvar antes do drag, carregar e concluir por teclado.
- [ ] Rodar oficina, inspeção com texto maior e percurso Startup. Commit `Aplica a interface escolhida ao app Trocado`.

**Entrega jogável:** escolha estética/funcional persiste e afeta o produto ensaiado, sem premiar copiar um layout certo.

### T4 — Regra de fechamento e rotina herdada no Farol

**Arquivos:** criar `game/story/rota_corporativo/oficina_farol.rpy`, `game/scripts/mechanics/oficina_farol.rpy`; ampliar `co_16_codificacao.rpy`, `game/tests/oficinas.rpy`, correspondência.

**Consome:** RF-01/RF-03/RN-07 aprovados, critérios e caracterização existentes; algoritmo de cópia de `ticket_apply_resolution`. **Produz:** `co_farol_executar`, `co_farol_ensaiar`, `co_oficina_resolucao`.

- [ ] Casos falhos: resolver com espaços mantém Em atendimento e todos os registros; resolver válido publica estado/atendente/solução juntos; outro chamado intacto; rotina72h aplica descrição padrão e autor sistema, preserva evento anterior.
- [ ] Incluir patch errado de apenas esconder botão e outro que muda todos os chamados. Trocar patch limpa evidência anterior. Nota interna nunca vira solução pública como efeito colateral.
- [ ] Adaptar o painel em co16 depois da mudança pequena e antes da conclusão dos testes; testar primeiro o comportamento antigo e depois o candidato. `Call` retorna ao PR e quadro sem pular suas decisões.
- [ ] Jorge comenta RN-07 e o bug de fuso ainda adiado; Kauã comenta o patch; Ingrid recebe anexo dos casos provados. Sem Sabrina/Júlio e sem novo relógio.
- [ ] Rodar oficina + percurso Corporativo e ler anexos pelo notebook. Commit `Executa a regra de fechamento do Farol`.

**Entrega jogável:** jogador precisa proteger a transação e a regra herdada, em vez de selecionar uma frase sobre qualidade.

### T5 — Perfis, reabertura e retorno com pessoas reais

**Arquivos:** ampliar ambos `oficina_farol.rpy`, `co_17_testes_seguranca.rpy`, `co_18_implantacao_avaliacao.rpy`, `oficinas.rpy`, correspondência.

**Consome:** estado da T4, RF-05/RF-06, `rast_lacuna_achada("co_rast_farol")`, negociação existente. **Produz:** oficinas de perfis/reabertura e documento final do ensaio.

- [ ] Testar solicitante consultando outro chamado e atendente abrindo URL de outro setor: recusa sem modificar chamado, evento negado adicionado à trilha. Testar botão oculto com acesso de servidor incorreto.
- [ ] Testar reabrir vazio só com espaços: recusa; motivo livre é armazenado literalmente, estado volta Em atendimento e solução anterior continua no histórico. Reabrir não certifica correção técnica; texto livre não aciona reparo conhecido.
- [ ] Inserir teste de perfis na co17 sem apagar a consequência da lacuna C6. A oficina não marca `co_ok_rbac` ou `rast_lacuna_achada` para trás.
- [ ] Na co18, Edson executa reabertura em amostra após a janela original; Ingrid revisa evidência, Rosângela comenta o uso. Responsável/retorno ficam na cronologia original, não terça09h do doador. Sem reabrir produção da carga que já teve rollback parcial.
- [ ] Verificar save/load com nota interna e motivo, autorização por cenário e finais original/cena iguais. Commit `Liga perfis e reabertura ao retorno do Farol`.

**Entrega jogável:** a mesma mudança é vista por suporte e solicitante; limites de acesso e continuidade da conversa têm consequência.

### T6 — Cadastro do ByeByeFumo na bancada de desenvolvimento

**Arquivos:** criar `game/logic/oficina_saude.rpy`, `game/scripts/mechanics/oficina_saude.rpy`; ampliar `scene_18_codificacao_implementacao.rpy`, `scene_18_2_codificacao_final.rpy`, retorno em `scene_19_testes_seguranca.rpy`, testes `oficinas.rpy`, correspondência.

**Consome:** UC1 e exceção sem documento quando conhecida; princípio do executor `lab_dev_execute`, sem seus dados. **Produz:** `sa_cadastro_executar`, `sa_cadastro_ensaiar`, `sa_oficina_cadastro`.

- [ ] Testar gravar antes das conferências deixa ficha indevida na cópia; ordem correta recusa nome ausente/duplicata sem alterar outras fichas; candidato válido grava uma vez.
- [ ] Testar documento ausente não colide com ausente; provisório permitido exige os três dados combinados. Sem pista usada, caso fica pendente de requisito, não ganha implementação por fallback. Nenhum dado clínico real ou verificador de CPF novo.
- [ ] Testar alteração de ordem limpa testes; candidato recusado não gera mensagem de sucesso; revisão/ficha sobrevivem a save/load. Dados de amostra não entram em chat, log completo de paciente ou `inventario`.
- [ ] Inserir `call sa_oficina_cadastro from _s18_oficina_cadastro` e retomada distinta `_s18_2_oficina_cadastro`. Conservar escolha de abordagem, tempo, bugs, cena de descanso e condições de selos.
- [ ] Emily lê a dúvida do requisito, Joseph comenta a ordem e César executa caso que faltou na scene19. Médicas continuam avaliando o produto clínico na scene21; resultado da bancada é complemento.
- [ ] Rodar oficina, caminhos rápido/boas práticas/inovação+descanso/inovação+virar noite, final/cena e privacidade da amostra. Commit `Permite ensaiar o cadastro do ByeByeFumo`.

**Entrega jogável:** desenvolvimento e revisão manipuláveis no produto da Saúde, preservando descanso e consequências originais.

### T7 — Percursos, evidências e integração local

**Arquivos:** ampliar handlers de `game/tests/autopiloto.rpy` para novas screens; `ponta_a_ponta.rpy`, `inspecao.rpy`, `notebook.rpy`; atualizar bíblias/README apenas com comportamento implementado.

- [ ] Piloto reconhece cada oficina, faz caminho mínimo válido e também pendente; não responde caso desconhecido com sucesso presumido. Manter handlers anteriores e teste de chat retornando à cena.
- [ ] Executar matriz das três rotas, com tempo livre normal e pulado, escolhas primeira/última/aleatórias e ramo Saúde noite/descanso. Exigir cenas presentes, oito registros no caminho principal, finais coerentes e zero assets ausentes.
- [ ] Save/load em cada modal, teclado, texto maior, transições/movimento desligados e texto literal. Comparar state antes/depois de repetir ou abrir por notebook; sem acúmulo de recompensa.
- [ ] Inspeção visual real das telas novas quando SDK estiver disponível; HTML de apresentação usa capturas reais identificadas, sem simulação vendida como captura do motor.
- [ ] Atualizar documentos e pacote somente após verificações. Commit `Integra as atividades às três rotas originais`.
- [ ] Integrar commits à main local do repositório original conforme instrução global; conferir ancestralidade, árvore limpa e remover worktree pelo dono. Preservar o checkout curto como fonte até concluir a incorporação/arquivamento das mudanças que só existem nele. Não fazer push sem autorização.

## Como verificar durante a execução

O plano não executou os comandos. O usuário deve estar fora da sessão de jogo antes do primeiro uso do motor. Ajustar `$sdk` ao SDK existente e manter `$projeto` no **root** com `game/`, nunca no diretório `game`.

```powershell
$sdk = 'C:/Program Files (x86)/renpy-8.5.3-sdk'
$projeto = 'X:/dev-tmp/Requirements-Whisper/atlas-original/worktree'
$saidas = 'X:/dev-tmp/Requirements-Whisper/atlas-original/verificacao'
& "$sdk/lib/py3-windows-x86_64/python.exe" "$sdk/renpy.py" $projeto lint
& "$sdk/lib/py3-windows-x86_64/python.exe" "$sdk/renpy.py" $projeto test --savedir "$saidas/saves" --report-detailed
powershell -File game/tests/autopiloto.ps1 -Rotas startup -Modos primeira -Saida "$saidas/autopiloto-startup"
```

Na matriz final, parametrizar `-Rotas saude,startup,corporativo`, modos do script e `-Mapa pular` numa execução separada. O script existente recebe `-Saida`; não deixar o default `.test-saves` dentro do repo. Seu `Start-Process` hoje não passa `-WindowStyle Hidden`; ajustar isso na tarefa de testes antes de usá-lo em automação. Não parar processo do usuário para limpar o ambiente. Conferir caminhos absolutos antes de remover temporários da própria tarefa.

Testes doadores são referência de casos, não uma suíte que passa sem adaptação: `test_expenses_state.py` prova cancelamento/ID/cópia; `test_tickets_state.py` prova atomicidade/histórico/pendências; `test_lab_development.py` prova ordem e invalidação de evidência. Transportar as garantias para os testes nativos novos e acrescentar RN-07, estados do Farol e cadastro clínico. Não portar o carregador que lê arquivos do checkout curto como dependência permanente.

## Critério de conclusão e limites da próxima entrega

- Três histórias continuam completas e separadas; Novo jogo acorda no quarto e a vaga importa.
- Pelo menos uma fatia de produto funcional em cada rota, com NPC/contexto correto, rastro de antes/depois e retorno posterior; o jogador age sobre dados e observa consequência.
- Mochila/contatos/chat/mapa/tempo/energia/conquistas existentes continuam operando; documentos e mensagens ampliam esses acessos.
- Sem entrega inventada, contagem global de três projetos, regra clínica não combinada, duplicação de calendário ou dependência de IA para jogar.
- Mesmas regras dos finais anteriores; fatos das oficinas aparecem como evidência própria. Uma mudança posterior de scoring precisa de proposta e regressão separadas, não entra disfarçada como adaptação.
- Métricas de diversão e aprendizagem ainda exigem playtest humano. Verificar se o jogador consegue explicar por que a ação falhou, inventar um caso limite e reconhecer o efeito numa fala posterior; o piloto automático só prova execução.

Ficam fora desta rodada: importação bancária real, envio de e-mail, prontuário real, backend novo de chat, agenda contínua livre, motor genérico de atividades, novo sistema de selos e substituição integral da arte. O plano não depende desses itens para entregar fatias jogáveis.
