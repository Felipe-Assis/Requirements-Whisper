# Convivência, chat, ajuda e elenco — 14/11/2026

Implementação do [desenho aprovado](../superpowers/specs/2026-11-14-convivencia-chat-ajuda-elenco-design.md), com o ajuste de cabelo de Nina enviado pelo usuário. A entrega foi desenvolvida em frentes paralelas e recebeu revisões independentes de lógica, narrativa e arte.

## Resultado no jogo

- **47 cadastros de contato**, conforme a rota e as apresentações vividas. As 24 pessoas antes ausentes oferecem troca explícita durante encontros reais. Recusar a troca não recusa uma missão. A equipe usada pelos finais permanece própria de cada rota.
- **452 conversas roteirizadas** no celular, com assuntos e continuações selecionáveis na própria janela. Há conversa pessoal e conteúdo semanal ligado aos fatos da campanha. O padrão funciona sem rede no desktop e na web. O cliente remoto foi preservado para integração futura, com ativação explícita.
- **28 reencontros públicos opcionais**, com interesses próprios e roupas alternativas. Nina, Aline e personagens masculinos ganharam presença. Missões, retornos e mentorias têm prioridade; uma pessoa não aparece em dois locais nem fica disponível no celular enquanto participa da cena presencial.
- **Resolver comigo** nos desafios com solução definida e **Ver uma sugestão** nas atividades abertas. A ajuda usa as regras e os ensaios reais, conserva a primeira tentativa e não concede publicação implícita. Há 139 opções pedagógicas marcadas nos menus; escolhas pessoais sem gabarito mantêm suas alternativas.
- **84 imagens ativas substituídas**: 66 sprites, oito retratos, nove CGs e a fotografia narrativa de Ademar. Onze identidades revisadas, inclusive Nina com pele retinta, brincos e cabelo crespo preto grande e volumoso. [Produção, procedência e provas visuais](../arte/convivencia-2026-11-14/relatorio-final.md).

As contagens somam conteúdo e alternativas de todas as rotas; não representam o que aparece numa partida. O teste de cadastro de contatos comuns ao final de cada campanha exercitou 32 contatos na Saúde, 28 na Startup e 25 no Corporativo.

## Verificação

Lint final com Ren’Py **8.5.3.26051504 / Python 3.12.7**, em 14/11/2026 às 11:50: **sem erros, avisos ou notices**. Estatísticas: 6.508 blocos de diálogo, 105.541 palavras, 414 menus, 565 imagens e 138 telas.

[Relatório de lint preservado](convivencia-chat-ajuda-2026-11-14/lint-final.log).

O conjunto Python pertinente passou com **278 casos**, incluindo chat, convivência, ajuda, entregas, cidade, favores, presença, arte, localização e piloto automático. Os 32 testes de arte estão incluídos nesse total, executados com `RW_CGS_FINAL=1`; nenhuma verificação de CG foi pulada.

Na documentação, passaram mais **39 casos**: três do guia, quatro de índices narrativos e 32 do catálogo, totalizando **317 testes Python** nesta verificação. O parser compartilhado foi corrigido para reconhecer argumentos nas opções de menu, conservando condição, feedback e gabarito; as opções com `ajuda=True` continuam no inventário. A fixture do catálogo passou a incluir a declaração real de Rafa e verifica seu sprite próprio, mantendo o contrato dos personagens dos favores.

Os geradores de guia e roteiros passaram em `--check`. O verificador de links conferiu **53 documentos e 3.023 links locais, sem erros**.

```text
PYTHONDONTWRITEBYTECODE=1 RW_CGS_FINAL=1
python -m unittest tools.test_chat_contextual tools.test_chat_roteiro tools.test_convivencia tools.test_ajuda_desafios tools.test_entrega_projeto tools.test_universidade tools.test_campeonato tools.test_favores tools.test_favores_integracao tools.test_favores_portas tools.test_retornos_pessoas tools.test_presenca_elenco tools.test_world_routine tools.test_cidade_aberta tools.test_desfecho_saude tools.test_mainquest_documentos tools.test_identidades_ui tools.test_cgs tools.test_corpos_favores tools.test_avatares_favores tools.test_figurinos tools.test_figurinos_expressoes tools.test_revisao_rayane_italo tools.test_harmonizacao tools.test_artefatos_vivos tools.test_joice tools.test_localizacao tools.test_autopiloto_prioridades
```

No motor, **12 suítes selecionadas passaram: 114 casos e 552 asserções**. O [resumo estruturado](convivencia-chat-ajuda-2026-11-14/resultados-motor.json) aponta os logs preservados de cada suíte. Os casos globais exibidos como `skipped` pelo SDK não fazem parte desses 114 executados.

| Suíte | Casos | Asserções |
|---|---:|---:|
| Chat roteirizado | 10 | 75 |
| Contexto do chat | 7 | 43 |
| Ajuda dos desafios | 16 | 57 |
| Convivência | 7 | 33 |
| Contatos completos | 9 | 54 |
| Atividades | 5 | 26 |
| Oficina Saúde | 8 | 32 |
| Oficina GranaGo | 9 | 49 |
| Oficina Farol | 10 | 53 |
| Avaliação do projeto | 11 | 30 |
| Documentos da campanha | 14 | 42 |
| Campanha ponta a ponta | 8 | 58 |

As campanhas completas chegaram ao epílogo nas três rotas. Também passaram os percursos que pulam o tempo livre, o ramo de virar a noite na Saúde e a retomada da cena após fechar o chat. Os testes específicos cobrem save/load com nó de conversa pendente, rollback real, bloqueio de Ivo durante um retorno após carregar, ajuda pelo notebook modal, teclado e preferência de texto ampliado.

## Revisões e correções

As revisões por frente levaram a correções de evidência parcial na GranaGo, suspensão/restauração do notebook durante confirmação clínica, despedidas sem fatos opcionais inventados e presença coerente dos secundários. A integração corrigiu o retorno booleano de ações que fechava o chat e adaptou o piloto automático às novas ações do mapa e ao diálogo roteirizado.

A [revisão final e sua re-revisão](convivencia-chat-ajuda-2026-11-14/review-final.md) aprovam as correções de presença nos retornos/mentorias e de Celina entre praça e foyer, sem achados bloqueantes restantes no escopo. O [registro das correções](convivencia-chat-ajuda-2026-11-14/fix-final-report.md) conserva as reproduções e os testes RED/GREEN.

A [revisão visual independente](convivencia-chat-ajuda-2026-11-14/review-visual-final.md) aprovou as onze famílias, retratos, roupas alternativas e CGs. A única errata documental identificava Kauã como Rosângela em `c2`: o inventário foi corrigido e o prompt histórico foi preservado com ressalva. A imagem correta não precisou de nova geração.

Capturas do motor preservadas em texto ampliado:

- [Nina no reencontro](convivencia-chat-ajuda-2026-11-14/capturas/convivencia_nina_maior.png).
- [Conversa roteirizada](convivencia-chat-ajuda-2026-11-14/capturas/chat_roteiro_startup_maior.png).
- [Contatos comuns cadastrados](convivencia-chat-ajuda-2026-11-14/capturas/contatos_cidade_fim_saude_maior.png).
- [Ajuda após edição parcial](convivencia-chat-ajuda-2026-11-14/capturas/ajuda_granago_ensaio_sem_alvo_maior.png).

O SDK executa cenas e interações reais, mas esta rodada não percorre todas as combinações de favores e escolhas. A inspeção visual e as verificações de estado não substituem um playtest humano de ritmo, tom e descoberta dos reencontros.

## Integração e resíduos

A entrega utiliza o checkout existente e a `main` local: `89fe81c` contém a arte e `32933da`, a implementação e os testes. A documentação é registrada em commit próprio. As alterações anteriores de instruções, documentos históricos, áudio e capturas soltas foram preservadas. Nenhum worktree, branch ou recurso Docker foi criado ou removido; não houve push.

A política da ferramenta bloqueou a exclusão de 86 pastas próprias de geração em C: e do staging de arte em X:, totalizando **379.018.712 bytes**. A ferramenta informou apenas `rejected: blocked by policy`. Os alvos não foram repetidos e não houve tentativa de contorno. Caminhos e hashes estão nos [registros de limpeza da produção](../arte/convivencia-2026-11-14/relatorio-final.md#limpeza-e-retenções). A fotografia original do usuário e sua cópia durável foram preservadas.

A tentativa separada de limpar os descartáveis da coordenação também foi rejeitada antes de iniciar: **83.994.178 bytes** em capturas/logs SDK e 18 arquivos de trabalho. Pareceres finais, logs aprovados, resumo, lint e quatro capturas úteis já estavam preservados no repositório. O [inventário de retenção](convivencia-chat-ajuda-2026-11-14/limpeza.json) registra caminhos, tamanhos e hashes. **Total retido por bloqueio: 463.012.890 bytes.** Não houve repetição nem contorno. Responsável: coordenação desta entrega; revisão em 14/11/2026. Essa limpeza permanece pendente por restrição do ambiente.

Os diretórios isolados de saves sintéticos foram removidos pelo `finally` do runner após os testes; não ficou processo de teste desta tarefa em execução. A consulta final ao Docker não conseguiu conectar ao engine local, que estava indisponível; não foi iniciado. A conferência de worktrees mostrou apenas o checkout canônico. Espaço livre após as tentativas de limpeza: **C: 99,49 GiB; X: 325,52 GiB**. Arquivos reais, saves anteriores, fotografia do usuário e recursos de outras sessões foram preservados.
