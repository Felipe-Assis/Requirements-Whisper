# Presença do elenco — 13/11/2026

> Supersessão em 13/11: a integração foi consolidada na main em `2d30817`. Pendências de integração/retratos e bloqueios de regeneração abaixo descrevem as respectivas janelas históricas. Os sete retratos estão integrados e testados no alcance do [QA de avatares](../arte/avatares-integracao-2026-11-13/qa.md); não são sprites fullbody. A única coordenação atual está no plano mainquests, para o commit documental.

## Acompanhamento

- [concluído em 2d30817] Coordenação histórica: fechar desenho, integrar conversas e retratos entregues, verificar e entregar lista seletiva ao coordenador.
- [concluído] Leitura das nove voltas para casa das semanas 1–3, nomes, contatos, amizade e registros de intermissão.
- [concluído] Implementar seleção por cópia de estado e quatro pontos de conversa; dez testes CPU passaram, motor ainda pendente.
- [concluído em 2d30817] Sete retratos integrados; falas existentes e moldura verificadas.
- [concluído] Janela SDK: 42 casos / 187 asserções, dez testes CPU, lint 04:35 limpo; SDK liberado.
- [concluído em 2d30817] Relatório, lista seletiva e commit da integração.
- [concluído] Retrato remoto dentro da moldura: fala longa, fonte normal/ampliada, janela menor, save/load e isolamento de CG conferidos; SideImage e arte preservados.

## Evidência e alcance

O fechamento anterior permanece separado em `docs/arte/mainquests-progresso-2026-11-13/lista-seletiva-final.json`: SHA256 `850edd96e99425f73384c0007847c9ee0de77858db330574bd2a15ab12fbf791`. Não regenerar seus catálogos nesta etapa antes da consolidação do coordenador.

As cenas lidas são `scene_4_retorno_casa`, `scene_9_retorno_casa_sem2`, `scene_13_retorno_casa_sem3`, `st_03_casa_sem1`, `st_08_casa_sem2`, `st_12_casa_sem3`, `co_03_casa_sem1`, `co_08_casa_sem2` e `co_12_casa_sem3`. São encerramentos da semana em casa, não um sistema independente de telefonemas de sábado. Não alterar a abertura nem acrescentar um fim de semana ao calendário.

| Rota | Situação existente | Preservação |
|---|---|---|
| Saúde | Emily acolhe e prepara entrevistas na semana 1; semana 2 abre contatos; semana 3 Emily felicita o grupo | Manter orientação e felicitação próprias de Emily |
| Startup | Tainá prepara a entrevista; Bia mostra caderno e Otávio pede horário do erro; Lorena envia checklist | Manter a investigação e os retornos já escritos |
| Corporativo | Valéria envia material; Kauã manda moldura e Jorge conta sua história; Jorge envia foto de 2008 | Manter humor, memória e escolhas existentes |

`im_feitas[rota][semana].acoes` registra `[poi, acao, alvo]`; só ações pessoais efetivamente realizadas justificam uma retomada de encontro. `contato_*`/`contacts` e `disponivel_*` delimitam contato e acesso. Afinidade vem de `amizade_*`, sem novas recompensas automáticas.

## Desenho proposto

Usar quatro pontos breves: Saúde semanas 2 e 3, Startup semana 3 e Corporativo semana 3, antes da tela livre de contatos. Os pontos não substituem falas próprias de Emily, Joice, Bia, Lorena ou Jorge. Oferecer conversar ou deixar para depois, sem penalidade social.

Alternativas consideradas: trocar a mentora fixa apagaria informação importante; sortear contatos impediria reproduzir uma partida; selecionar pelo maior número de amizade repetiria a mesma pessoa. A proposta usa participação efetiva, recência e faixas de afinidade, com desempate estável por semana e ordem explícita.

Elegibilidade: rota atual, contato adquirido, disponível naquele momento, fala autorizada para a semana e nenhum fato futuro. Uma conversa só cita encontro opcional se o registro correspondente existir. Priorizar quem participou de ação pessoal naquela semana; entre candidatos igualmente pertinentes, evitar repetir o último contato, usar faixas de afinidade e desempate determinístico. Persistir somente a escolha aceita e a recência em `default`, por cópia de dicionário, para save/load e rollback. Consultar o seletor não altera estado. Sem candidato: seguir a cena normalmente, sem inventar interlocutor.

Vozes previstas: César e Joseph discutem critério observável e entendimento do documento; Lucas pode retomar uma conversa real em vez de presumir hackathon; Davi ou Otávio retomam confirmação/registro de erro; Kauã ou Jorge conversam sobre explicar mudanças a quem mantém o sistema. Mulheres elegíveis permanecem no conjunto; gênero não entra na pontuação. Conjunto e falas finais serão delimitados por seus consumidores e semanas, sem prometer todos os nomes como novos arcos.

Custos: preservar deslocamento, orçamento de intermissão, energia e fechamento do relógio. As conversas curtas compõem o período de revisão já narrado, sem custo novo nem amizade automática; testes devem confirmar isso. Não antecipar conquistas, relacionamento ou avanço pedagógico.

## Retratos e responsabilidades

Artista `ctx_a7aac713c048`: Dora, Iara, Lia, Guto, Nair e levantamento de Nina/Ademar. Este worker integra somente após receber caminhos e manifesto; não altera imagens nem módulos de produção. IDs existentes: `favor_dora`, `favor_iara`, `favor_lia`, `favor_guto`, `favor_nair`, `favor_nina`, `favor_ademar`. Todos já possuem Character e falas nomeadas nos favores; reutilizar essas falas. `favor_guto` não é `npc_roommate`.

Proposta de hook: retrato associado ao identificador existente na fala, sem novo corpo inteiro, sem duplicar personagem no cenário. Confirmar convenção de apresentação com o artista antes de registrar paths. Preservar `NOME_FAVOR_MALU = _("Antônio")`, incluindo Unicode e identificador histórico.

Ownership prevista: novos `game/logic/presenca_elenco.rpy`, `game/story/intermissoes/presenca_elenco.rpy`, `game/tests/presenca_elenco.rpy`, `tools/test_presenca_elenco.py`; quatro inserções nas cenas citadas e hook mínimo de retratos a definir pelo contrato. Não editar áudio, arte, módulos do artista ou proposta de futebol. Lista final terá apenas deltas próprios e evidência proporcional, sem claim de audição ou campanha inteira.

## Estado do desenho

Desenho aprovado pelo coordenador na resposta `msg_b6048421eb92`; execução autônoma autorizada, sem reabrir decisões rotineiras. Ademar é participante/pessoa filmada, não funcionário do cinema. Guto mantém seu ID próprio.

## Execução e verificações

Skills writing-plans e executing-plans aplicadas nesta mesma sessão, sem delegação. Os testes de `tools/test_presenca_elenco.py` falharam inicialmente nos dez casos pela ausência do seletor; os mesmos dez passaram após implementação. Cobrem falta de contato, acesso, rota, semana futura, participação comprovada, consulta pura, empate, recência, memória por cópia, ausência de bônus/custos e save antigo sem memória.

`presenca_elenco_escolher(semana)` consulta estado e retorna um ID ou `None`; `presenca_elenco_registrar(semana, cid)` grava somente aceites elegíveis, uma vez por rota/semana. `presenca_elenco_participou(cid, semana)` aceita apenas conversar/ajudar/mentoria realmente registrados na semana. Não usa observação ambiental como prova de conversa. As quatro cenas chamam `presenca_elenco_conversa` antes da tela livre de contatos; a abertura e as mensagens preexistentes permanecem.

Próximo gate: SDK exclusivo para fluxo, recusa, normal/ampliada, save/load, rollback e lint. Nenhum check de motor antecipado. Os retratos têm contrato confirmado: `game/images/characters/favor_{dora,iara,lia,guto,nair}/portrait.png`, RGBA quadrado, busto com margem para círculo; Nina/Ademar aguardam artista. A implementação do hook depende da entrega real.

Janela SDK autorizada por `msg_e170b397871a`. As 28 execuções/102 asserções passaram, incluindo os quatro consumidores reais; dez testes CPU passaram e lint de 04:30 limpo. Isso precede o ajuste visual seguinte e permanece histórico.

Feedback `msg_5da679c184af`: retrato remoto deve integrar a caixa de fala. Ownership adicional autorizada: `game/screens.rpy` e `game/ui/styles/sprite_transforms.rpy`, com baselines salvos antes da edição. `show ... at retrato_remoto` mantém o estado reversível da imagem mas o render passa ao interior de `say`; coluna esquerda de 220 px, texto começa em 340 e tem 1320 px. Sem retrato, posições anteriores 180/1480 preservadas. SideImage não participa desse fluxo e fica intacto; CG ativa não recebe retrato. Testes com Jorge longo, fonte normal/ampliada e 1920/1280 adicionados. Skills frontend-design e premium aplicadas preservando moldura/paleta/tipografia existentes, sem editar DESIGN.md de outra sessão.
