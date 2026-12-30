# Prova de consulta

**História opcional implementada nas três rotas.** Identificador: `prova`.

Uma avaliação da optativa permite consultar registros e revisar a resposta com Helena. A história distingue nota original, revisão e compreensão demonstrada, sem transformar a nota da optativa em aprovação do estágio.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `preparar` · Estudo ou descanso antes da prova | 3 | `predio_projeto` | 30 min | +0 |
| `evento` · Fazer a prova de consulta | 4–7 | `predio_projeto` | 60 min | -1 |
| `retorno` · Receber a devolutiva | 5–8 | `predio_projeto` | 15 min | +0 |
| `continuidade` · Rever um caso com Helena | 6–8 | `predio_projeto` | 30 min | +0 |

Custos são da atividade; o trajeto é separado. Janelas não dispensam ordem, presença, tempo e energia disponíveis. Em regra há espera de uma semana entre etapas. As exceções e o contrato comum estão no [guia dos favores](README.md).

## Acontecimentos, escolhas e desfecho

Preparar estudo ou descanso; responder as duas questões; interromper antes de entregar; receber devolutiva com a tentativa original preservada. A revisão orientada registra nota revisada 10 sem sobrescrever a original.

A conclusão exige entrega e devolutiva (`entrega_e_devolutiva`). A folha corrigida e o acompanhamento não são um certificado de domínio do projeto.

## Elenco, encenação e recursos

**Pessoas e animais:** Helena Duarte.

**Salas:** campus_sala. O fundo efetivo depende de hora, sala e estado do mundo; consultar as tabelas em [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e a seleção em [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy).

**CGs chamadas nesta história:** `favor_prova`. Consulte [game/data/cgs.rpy](../../../game/data/cgs.rpy) para arquivos, variantes e condições de apresentação.

**Direção sonora:** campus / estudo. As chamadas literais de música no roteiro não representam toda a mixagem: [game/logic/audio_local.rpy](../../../game/logic/audio_local.rpy) seleciona contexto de lugar, atividade e personagem usando [game/data/audio_local.json](../../../game/data/audio_local.json). Aceite, conclusão e objetos têm feedback próprio.

### Objetos e documentos

| ID | Objeto | Regra de posse |
|---|---|---|
| `folha_prova` | Folha corrigida da optativa | registro consultável; depende do acontecimento |

A tabela é o conjunto de objetos possíveis; uma partida recebe somente os compatíveis com escolhas e eventos realizados. Nenhum presente é concedido por abrir o notebook.

## Fontes do roteiro

- [game/story/favores/02_prova.rpy](../../../game/story/favores/02_prova.rpy)
- [game/data/favores_historias.rpy](../../../game/data/favores_historias.rpy) · títulos, etapas, custos e objetos.
- [game/logic/favores.rpy](../../../game/logic/favores.rpy) · escolhas, etapas, posse e conclusão.
- [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy) · agenda, bloqueios, viagens e aparência.
- [game/tests](../../../game/tests) e [tools/test_favores_integracao.py](../../../tools/test_favores_integracao.py) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/02_prova.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `favor_historia_prova_cena` · `elif etapa == "evento"; while not fh_prova_entregue` · linha 89 | Entregar estas respostas | `fh_prova_entregue = True` |
| `favor_historia_prova_cena` · `elif etapa == "evento"; while not fh_prova_entregue` · linha 91 | Rever as respostas | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `favor_historia_prova_cena` · `elif etapa == "evento"; while not fh_prova_entregue` · linha 93 | Guardar rascunho e pedir reposição | `favor_escolher("prova", "interrompida", True)`; `return False` |
| `favor_historia_prova_cena` · `elif etapa == "retorno"; else` · linha 139 | Completar a resposta com verificação e pergunta explícita | `fh_nota_antes = favor_historia_valor("prova", "nota_original", 0)`; `favor_escolher("prova", "revisao", "registro_verificacao_ambiguidade")`; `favor_escolher("prova", "nota_revisada", 10)`; `favor_prova_mostrar_folha("devolvida")` |
| `favor_historia_prova_cena` · `elif etapa == "retorno"; else` · linha 148 | Guardar a primeira versão para pensar depois | Resposta: favor_helena "Pode. Não precisa resolver tudo agora." |
| `favor_historia_prova_cena` · `elif etapa == "continuidade"` · linha 167 | Quem fecha a sala no fim do dia | Resposta: favor_helena "Boa! Essa pessoa sabe a hora de cor, nem precisa olhar a regra." |
| `favor_historia_prova_cena` · `elif etapa == "continuidade"` · linha 169 | Quem recebe as devoluções | Resposta: favor_helena "Também! E ainda sabe onde se anota." |
| `favor_historia_prova_cena` · `elif etapa == "continuidade"` · linha 171 | O cartaz da porta | Resposta: favor_helena "O cartaz mostra o que alguém decidiu um dia. Será que ainda vale?" |

</details>

<details>
<summary>Opções confirmáveis nas folhas interativas</summary>

A seleção apenas apresenta a prévia; o botão de confirmação devolve o valor ao roteiro. Fechar a folha devolve `False` e pode deixar a etapa incompleta.

| Linha | Valor | Escolha | Prévia / consequência descrita |
|---|---|---|---|
| 38 | `simulado` | Fazer perguntas um ao outro | Quem recebe o guarda-chuva quando a sala fecha? A pergunta vai para o topo da folha. |
| 38 | `fluxo` | Reconstruir o empréstimo num desenho | Pessoa retira → sala registra → devolução. O fechamento da sala fica marcado como lacuna. |
| 38 | `descanso` | Guardar a folha e descansar | Você conserva o resumo básico e confere o horário. Não há erro automático por descansar. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 13 | `favor_historia_prova_cena` | `if etapa == "preparar"` |
| 26 | `favor_historia_prova_cena` | `if not _return` |
| 39 | `favor_historia_prova_cena` | `if _return is False` |
| 44 | `favor_historia_prova_cena` | `if _return == "descanso"` |
| 46 | `favor_historia_prova_cena` | `else` |
| 49 | `favor_historia_prova_cena` | `elif etapa == "evento"` |
| 61 | `favor_historia_prova_cena` | `if favor_historia_valor("prova", "estudo") == "simulado"` |
| 63 | `favor_historia_prova_cena` | `elif favor_historia_valor("prova", "estudo") == "fluxo"` |
| 65 | `favor_historia_prova_cena` | `elif favor_historia_valor("prova", "estudo") == "descanso"` |
| 71 | `favor_historia_prova_cena` | `while not fh_prova_entregue` |
| 73 | `favor_historia_prova_cena` | `if _return is False` |
| 78 | `favor_historia_prova_cena` | `if _return == "registro_verificacao"` |
| 81 | `favor_historia_prova_cena` | `if _return is False` |
| 86 | `favor_historia_prova_cena` | `if _return == "ambiguidade"` |
| 105 | `favor_historia_prova_cena` | `elif etapa == "retorno"` |
| 112 | `favor_historia_prova_cena` | `if biblioteca_nota` |
| 119 | `favor_historia_prova_cena` | `if favor_historia_valor("prova", "resposta_1") == "registro_verificacao"` |
| 121 | `favor_historia_prova_cena` | `else` |
| 123 | `favor_historia_prova_cena` | `if favor_historia_valor("prova", "resposta_2") == "regra"` |
| 125 | `favor_historia_prova_cena` | `elif favor_historia_valor("prova", "resposta_2") == "hipotese"` |
| 127 | `favor_historia_prova_cena` | `else` |
| 134 | `favor_historia_prova_cena` | `if favor_historia_valor("prova", "nota_original", 0) >= 10` |
| 137 | `favor_historia_prova_cena` | `else` |
| 154 | `favor_historia_prova_cena` | `elif etapa == "continuidade"` |
| 160 | `favor_historia_prova_cena` | `if favor_historia_valor("prova", "resposta_2") == "regra"` |
| 162 | `favor_historia_prova_cena` | `elif favor_historia_valor("prova", "resposta_2") == "hipotese"` |
| 164 | `favor_historia_prova_cena` | `else` |
| 175 | `favor_historia_prova_cena` | `if favor_historia_valor("prova", "resposta_1") == "registro_verificacao"` |
| 177 | `favor_historia_prova_cena` | `else` |
| 206 | `favor_historia_prova_cena` | `if momento == "devolvida"` |
| 209 | `favor_historia_prova_cena` | `if not all(renpy.loadable(c) for c in caminhos)` |
| 216 | `favor_historia_prova_cena` | `if folha is None` |
| 222 | `favor_historia_prova_cena` | `for c, quad in zip(pecas, FAVOR_PROVA_MAO if texto_maior_ativo() else FAVOR_PROVA_MESA)` |
| 242 | `favor_historia_prova_cena` | `if solucao == "registro_verificacao"` |
| 244 | `favor_historia_prova_cena` | `elif solucao == "ambiguidade"` |
| 246 | `favor_historia_prova_cena` | `else` |
| 249 | `favor_historia_prova_cena` | `if mesa` |
| 251 | `favor_historia_prova_cena` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 30 | `show colega_optativa neutral at g1_pe(800, 0.72)` |
| 115 | `$ cg_mostrar("favor_prova")` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 5 | `favor_historia_prova` | `call favor_historia_prova_cena(etapa) from _favor_historia_prova_cena` |
| 23 | `favor_historia_prova_cena` | `call convivencia_trocar_contato("favor_helena")` |
| 25 | `favor_historia_prova_cena` | `call favor_historia_convite("prova")` |
| 38 | `favor_historia_prova_cena` | `call screen favor_folha(_("Trinta minutos antes da prova"), [(_("A folha disponível para todos"), _("Observar o que muda; registrar; perguntar o que falta; conferir com um exemplo.")), (_("Sobre a avaliação"), _("Questão 1: atualização, 2 pontos; verificação, 2. Questão 2: explicitar informação faltante, 3; pergunta ou hipótese coerente, 3. Descanso e amizade não entram na nota."))], [("simulado", _("Fazer perguntas um ao outro"), _("Quem recebe o guarda-chuva quando a sala fecha? A pergunta vai para o topo da folha.")), ("fluxo", _("Reconstruir o empréstimo num desenho"), _("Pessoa retira → sala registra → devolução. O fechamento da sala fica marcado como lacuna.")), ("descanso", _("Guardar a folha e descansar"), _("Você conserva o resumo básico e confere o horário. Não há erro automático por descansar."))], origem=_("Projeto e Sociedade · estudo opcional"), imagem=favor_historia_asset("aviso_prova", "artefatos"), tema="prova")` |
| 57 | `favor_historia_prova_cena` | `call convivencia_trocar_contato("favor_helena")` |
| 72 | `favor_historia_prova_cena` | `call screen prova_questao(_("Questão 1 · o que muda?"), [(_("Caso fictício"), _("Há quatro guarda-chuvas disponíveis. Uma pessoa retira um. Outra consulta o suporte. O que atualizar e como verificar?"))], [("registro_verificacao", _("Registrar, atualizar para três e comparar ficha e suporte"), _("Após a retirada, registrar três disponíveis. Outra pessoa consulta a mesma informação. Conferir a ficha contra o suporte.")), ("registro", _("Registrar a retirada e atualizar para três"), _("O número acompanha a retirada. A resposta ainda não descreve uma verificação.")), ("aparencia", _("Mudar a cor do título"), _("O título fica legível. Sem mudar o registro, ele ainda pode anunciar quatro guarda-chuvas."))], origem=_("Rascunho · pode ser revisto antes de entregar"), imagem=favor_prova_folha("branco"), solucao="registro_verificacao", mesa=True)` |
| 80 | `favor_historia_prova_cena` | `call screen prova_questao(_("Questão 2 · atraso de quem?"), [(_("Enunciado"), _("Quando uma devolução for atrasada, avisar a pessoa responsável.")), (_("Esclarecimento de Helena"), _("O horário e a pessoa responsável não foram definidos. Anote a dúvida ou declare sua hipótese."))], [("ambiguidade", _("Perguntar prazo e responsável antes de definir o aviso"), _("Depois de qual prazo? Quem recebe o aviso? Confirmar essas duas informações.")), ("hipotese", _("Propor fechamento da sala, explicitamente como hipótese"), _("Suponho devolução até o fechamento e aviso a quem cuida da sala; confirmar antes de usar.")), ("regra", _("Definir aviso a quem pegou emprestado, às 18h"), _("Enviar o aviso às 18h. Esta resposta não explica de onde vieram horário e destinatário."))], origem=_("Mesmo esclarecimento para toda a turma"), imagem=favor_prova_folha("branco"), solucao="ambiguidade")` |
| 118 | `favor_historia_prova_cena` | `call convivencia_trocar_contato("favor_helena")` |
| 133 | `favor_historia_prova_cena` | `call screen favor_folha(_("Folha devolvida"), [(_("Nota original da optativa"), str(favor_historia_valor("prova", "nota_original", 0)) + _(" / 10 · fica entre você e Helena; não altera a avaliação do estágio.")), (_("Anotação de Helena"), favor_prova_anotacao(favor_historia_valor("prova", "resposta_1"), favor_historia_valor("prova", "resposta_2")))], origem=_("Original preservado; eventual revisão fica ao lado"), imagem=favor_prova_folha("devolvida"), tema="prova")` |
| 152 | `favor_historia_prova_cena` | `call favor_historia_presente("prova", "folha_prova", _("Helena oferece a folha corrigida, com sua primeira resposta e a revisão, quando feita, ao lado."))` |
| 153 | `favor_historia_prova_cena` | `call favor_historia_acesso("prova", _("Helena tem meia hora para rever um caso, independentemente da nota. A mesa continua pública fora da reserva acompanhada."))` |
| 173 | `favor_historia_prova_cena` | `call convivencia_trocar_contato("favor_helena")` |

</details>

<!-- story-docs:end -->
