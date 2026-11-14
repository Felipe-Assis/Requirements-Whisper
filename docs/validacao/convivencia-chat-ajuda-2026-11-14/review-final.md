# Revisão final independente — integração

Data: 2026-11-14. Base: 597abdb50f3e8cad8f9e8460113688692c06b4ac.

Li o pacote de integração, desenho aprovado, plano e os três pareceres anteriores. Revisei o código atual das fronteiras entre chat, contatos, agenda, visitas, roteiros e ajuda. Não repito os achados já corrigidos das revisões por frente. Não executei motor/lint, por divisão expressa com a coordenação; os resultados verdes de motor informados no pacote foram considerados.

## Achados

### P2 — Retornos presenciais continuam acessíveis pelo celular durante a própria conversa

Local principal: `game/logic/chat_roteiro.rpy:37–44`. Integração: `game/scripts/mechanics/intermissao_fluxo.rpy:131`; exemplo de cena: `game/story/intermissoes/saude/retornos_pessoas.rpy:2–29`.

`chat_contato_disponivel` e a atualização ao chegar consultam somente `favor_presentes`. Essa coleção reúne missões e passeios, mas não os retornos de `npc_retornos_no_local` nem os participantes das mentorias. A prioridade da convivência já reconhece esses compromissos e remove o passeio; o celular não recebe a mesma informação. O retorno de Ivo só chama a troca de contato (que marca indisponibilidade) ao fim da cena, depois de todas as falas e opções.

Reprodução com os helpers reais carregados no mesmo namespace: rota Saúde, semana 4, local `ambulatorio`, Ivo conhecido na semana 2 e telefone já trocado. `npc_retornos_no_local('ambulatorio', 4)` retorna `['saude_npc_ivo']`; `convivencia_agenda` corretamente não oferece `ivo_praca`; `favor_presentes('ambulatorio', 4)` retorna `[]`. Após a mesma atualização de disponibilidade usada no deslocamento, `chat_contato_disponivel('saude_npc_ivo')` retorna `True` e `chat_roteiro_escolher(..., 'apresentacao')` também retorna `True`. Durante o retorno, ele já aparece no sprite e conversa com o jogador.

Impacto: a mochila/celular permite iniciar uma conversa remota com a pessoa que está diante do jogador. O mesmo tipo de lacuna alcança participantes já conhecidos das mentorias. Integrar a presença dos retornos e do passo real de mentoria na consulta do celular, usando agenda/local e os dados existentes. Cobrir também o início da cena e carregamento no meio dela; marcar indisponível somente na troca final é tarde.

### P2 — Celina continua sendo desenhada no foyer enquanto a nova agenda a mantém na praça

Local novo: `game/data/convivencia.rpy:31` (entrada `celina_praca`) e `game/logic/convivencia.rpy:46–52` (presença mantida após a conversa). Ponto de integração: `game/logic/intermissao.rpy:938–941`.

A visita ao foyer desenha Celina incondicionalmente com `celina_mostrar('preparo', 'conferir')`. O novo passeio permite que ela esteja na praça quando não há compromisso do cineclube, mas essa renderização fixa não consulta a agenda. A fala do passeio ainda afirma que ela ficará mais um pouco na praça.

Reprodução: conhecer Celina na semana 3 e recusar o favor, mantendo `chat_conhecidos_semana['favor_celina']=3` e nenhum favor aceito. Na semana 7, os helpers reais oferecem `celina_praca`; após `convivencia_registrar('celina_praca')`, a agenda continua em `favor_praca`. Executar a função real `im_mostrar_local` para `favor_cine_foyer`, com apenas renderização simulada, registra a chamada `celina_mostrar('preparo', 'conferir')`. Assim, a mesma pessoa permanece na praça no mapa e é mostrada dentro do cineclube.

Impacto: viola a presença única e a continuidade da própria conversa nova. Condicionar a renderização do foyer ao destino atual de Celina, preservando o conteúdo/objetos do local e os compromissos reais do favor. Não é necessário criar outro sistema de agenda.

## Demais pontos verificados

- As actions novas de chat e das oficinas que retornam bool usam `ui_manter_tela`; os helpers de adoção de sugestão não retornam valor. Não encontrei outro encerramento involuntário de `call screen` nas ações novas inspecionadas.
- Os menus objetivos reaproveitam a ação da opção marcada. A troca de contato é um menu narrativo próprio, sem marca de gabarito; não altera os valores de resultado das atividades.
- Ajuda Saúde passa pelo diálogo clínico real e restaura o notebook; GranaGo exige demonstração válida do defeito; Farol aplica a operação e os ensaios reais. A explicação de incorporar a revisão continua explícita. Não encontrei regressão adicional de entrega na integração.
- Históricos/conclusões do chat permanecem por contato; os novos cadastros não entram na equipe nem no denominador do final. Os gates factuais e a proteção contra clique repetido permanecem nos helpers.
- As correções anteriores de API corporativa, despedidas, legado de Rafa, prioridade das mentorias/retornos e troca antes da saída continuam presentes.
- A implementação aproveita os registros e funções existentes, sem dependências novas nem abstrações desnecessárias.

## Verificação

`PYTHONDONTWRITEBYTECODE=1`, `PYTHONPATH=tools`, `python -B -m unittest tools.test_chat_contextual tools.test_chat_roteiro tools.test_convivencia tools.test_favores_integracao tools.test_world_routine tools.test_ajuda_desafios tools.test_entrega_projeto tools.test_retornos_pessoas`: **144 testes passaram**.

As duas reproduções adicionais acima demonstram lacunas não cobertas por esses testes. Não há achado P1; os dois P2 precisam de correção antes da conclusão desta revisão.

Não editei arquivos do projeto, não fiz stage/commit e não criei recursos Docker, worktrees ou bytecode. O único arquivo produzido é este parecer no caminho fornecido pela coordenação. Não tentei excluir temporários, respeitando o bloqueio informado. TodoWrite não está disponível no catálogo desta sessão.
## Re-revisão focada — correções finais aprovadas

Os dois P2 desta revisão estão corrigidos. **Não resta achado bloqueante no escopo revisado.** Conferi também a errata documental de c2 e as duas adaptações do autopiloto solicitadas pela coordenação, sem ampliar a auditoria.

- **Celular e presença:** `convivencia_compromissos_no_local` reúne retornos realmente disponíveis e participantes do próximo passo de mentoria no POI da agenda do mentor. Tanto a atualização das flags quanto a consulta dinâmica do chat usam esse resultado. O passo da mentoria só avança depois do conteúdo, portanto permanece correto durante a conversa. Os testes carregam dados reais de Saúde/Startup e os helpers de mentoria/retorno, cobrem outro local e pessoa ausente, e simulam os callbacks reais de carregamento. O novo testcase de motor salva durante o retorno real de Ivo, com menu e sprite presentes, para a rodada serial da coordenação.
- **Celina:** a renderização do foyer consulta a mesma agenda de convivência e não a desenha quando está na praça, inclusive depois de terminar o passeio. Os objetos/conteúdo do foyer continuam presentes; o caso normal e a prioridade de compromisso mantêm Celina onde deve aparecer. A regressão executa a função real de renderização com operações gráficas simuladas.
- **Errata c2:** o inventário agora identifica Kauã (`co_dev`) ao centro-esquerda e Ingrid (`co_qualidade`) à direita. A dependência da tarefa é somente Ingrid; a errata explica a atribuição anterior incorreta e conserva o prompt histórico com Rosângela. Os dois JSONs são válidos. O PNG mantém SHA256 `935e1e7a5ae50b810644ad2e00d361b1c449af34d53df57e2279605482d18f6f`, presente na procedência. Não houve necessidade de regeneração.
- **Autopiloto:** os dois modos ordenados usam fallback depois das ações conhecidas, evitando `ValueError` para `biblioteca_ler`/`convivencia` e preservando a prioridade já adotada. O chat do piloto inicia um assunto elegível, conclui uma opção real e fecha; também consegue continuar um nó pendente. Não ativa rede nem altera regras de produção. A flag de envio é reinicializada quando o piloto abre outro contato. Os dois testes novos exercitam as funções reais extraídas do harness.

Reexecução focada: `python -B -m unittest tools.test_chat_roteiro tools.test_convivencia tools.test_autopiloto_prioridades`, com `PYTHONDONTWRITEBYTECODE=1` e `PYTHONPATH=tools`: **44 testes passaram**. A validação adicional dos JSONs e do SHA256 passou. Uma asserção inicial do prompt falhou por codificação do literal acentuado ao passar pelo stdin do PowerShell; repetida com escape Unicode, passou sem mudança nos arquivos.

Não executei SDK/lint nem alterei código, arte ou documentação do projeto. Apenas acrescentei este adendo ao parecer, conforme solicitado. O resultado do novo teste de motor pertence à execução serial da coordenação.