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
| `favor_historia_prova` · `elif etapa == "evento"; while not fh_prova_entregue` · linha 57 | Entregar estas respostas | `fh_prova_entregue = True` |
| `favor_historia_prova` · `elif etapa == "evento"; while not fh_prova_entregue` · linha 59 | Rever as respostas | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `favor_historia_prova` · `elif etapa == "evento"; while not fh_prova_entregue` · linha 61 | Guardar rascunho e pedir reposição | `favor_escolher("prova", "interrompida", True)`; `return False` |
| `favor_historia_prova` · `elif etapa == "retorno"; else` · linha 97 | Completar a resposta com verificação e pergunta explícita | `fh_nota_antes = favor_historia_valor("prova", "nota_original", 0)`; `favor_escolher("prova", "revisao", "registro_verificacao_ambiguidade")`; `favor_escolher("prova", "nota_revisada", 10)`; `favor_prova_mostrar_folha("devolvida")` |
| `favor_historia_prova` · `elif etapa == "retorno"; else` · linha 106 | Guardar a primeira versão para pensar depois | Resposta: favor_helena "Pode. Não precisa resolver tudo sentando aqui." |

</details>

<details>
<summary>Opções confirmáveis nas folhas interativas</summary>

A seleção apenas apresenta a prévia; o botão de confirmação devolve o valor ao roteiro. Fechar a folha devolve `False` e pode deixar a etapa incompleta.

| Linha | Valor | Escolha | Prévia / consequência descrita |
|---|---|---|---|
| 16 | `simulado` | Fazer perguntas um ao outro | Quem recebe o guarda-chuva quando a sala fecha? A pergunta vai para o topo da folha. |
| 16 | `fluxo` | Reconstruir o empréstimo num desenho | Pessoa retira → sala registra → devolução. O fechamento da sala fica marcado como lacuna. |
| 16 | `descanso` | Guardar a folha e descansar | Você conserva o resumo básico e confere o horário. Não há erro automático por descansar. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 4 | `favor_historia_prova` | `if etapa == "preparar"` |
| 10 | `favor_historia_prova` | `if not _return` |
| 17 | `favor_historia_prova` | `if _return is False` |
| 20 | `favor_historia_prova` | `if _return == "descanso"` |
| 22 | `favor_historia_prova` | `else` |
| 25 | `favor_historia_prova` | `elif etapa == "evento"` |
| 31 | `favor_historia_prova` | `if favor_historia_valor("prova", "estudo") == "simulado"` |
| 33 | `favor_historia_prova` | `elif favor_historia_valor("prova", "estudo") == "fluxo"` |
| 35 | `favor_historia_prova` | `elif favor_historia_valor("prova", "estudo") == "descanso"` |
| 40 | `favor_historia_prova` | `while not fh_prova_entregue` |
| 42 | `favor_historia_prova` | `if _return is False` |
| 47 | `favor_historia_prova` | `if _return == "registro_verificacao"` |
| 50 | `favor_historia_prova` | `if _return is False` |
| 54 | `favor_historia_prova` | `if _return == "ambiguidade"` |
| 72 | `favor_historia_prova` | `elif etapa == "retorno"` |
| 73 | `favor_historia_prova` | `if biblioteca_nota` |
| 80 | `favor_historia_prova` | `if favor_historia_valor("prova", "resposta_1") == "registro_verificacao"` |
| 82 | `favor_historia_prova` | `else` |
| 84 | `favor_historia_prova` | `if favor_historia_valor("prova", "resposta_2") == "regra"` |
| 86 | `favor_historia_prova` | `elif favor_historia_valor("prova", "resposta_2") == "hipotese"` |
| 88 | `favor_historia_prova` | `else` |
| 92 | `favor_historia_prova` | `if favor_historia_valor("prova", "nota_original", 0) >= 10` |
| 95 | `favor_historia_prova` | `else` |
| 112 | `favor_historia_prova` | `elif etapa == "continuidade"` |
| 113 | `favor_historia_prova` | `if favor_historia_valor("prova", "resposta_2") == "regra"` |
| 115 | `favor_historia_prova` | `elif favor_historia_valor("prova", "resposta_2") == "hipotese"` |
| 117 | `favor_historia_prova` | `else` |
| 121 | `favor_historia_prova` | `if favor_historia_valor("prova", "resposta_1") == "registro_verificacao"` |
| 123 | `favor_historia_prova` | `else` |
| 151 | `favor_historia_prova` | `if momento == "devolvida"` |
| 154 | `favor_historia_prova` | `if not all(renpy.loadable(c) for c in caminhos)` |
| 161 | `favor_historia_prova` | `if folha is None` |
| 181 | `favor_historia_prova` | `if solucao == "registro_verificacao"` |
| 183 | `favor_historia_prova` | `elif solucao == "ambiguidade"` |
| 185 | `favor_historia_prova` | `else` |
| 188 | `favor_historia_prova` | `if mesa` |
| 190 | `favor_historia_prova` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 76 | `$ cg_mostrar("favor_prova")` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 7 | `favor_historia_prova` | `call convivencia_trocar_contato("favor_helena")` |
| 9 | `favor_historia_prova` | `call favor_historia_convite("prova")` |
| 16 | `favor_historia_prova` | `call screen favor_folha(_("Trinta minutos antes da prova"), [(_("A folha disponível para todos"), _("Observar o que muda; registrar; perguntar o que falta; conferir com um exemplo.")), (_("Sobre a avaliação"), _("Questão 1: atualização, 2 pontos; verificação, 2. Questão 2: explicitar informação faltante, 3; pergunta ou hipótese coerente, 3. Descanso e amizade não entram na nota."))], [("simulado", _("Fazer perguntas um ao outro"), _("Quem recebe o guarda-chuva quando a sala fecha? A pergunta vai para o topo da folha.")), ("fluxo", _("Reconstruir o empréstimo num desenho"), _("Pessoa retira → sala registra → devolução. O fechamento da sala fica marcado como lacuna.")), ("descanso", _("Guardar a folha e descansar"), _("Você conserva o resumo básico e confere o horário. Não há erro automático por descansar."))], origem=_("Projeto e Sociedade · estudo opcional"), imagem=favor_historia_asset("aviso_prova", "artefatos"), tema="prova")` |
| 28 | `favor_historia_prova` | `call convivencia_trocar_contato("favor_helena")` |
| 41 | `favor_historia_prova` | `call screen prova_questao(_("Questão 1 · o que muda?"), [(_("Caso fictício"), _("Há quatro guarda-chuvas disponíveis. Uma pessoa retira um. Outra consulta o suporte. O que atualizar e como verificar?"))], [("registro_verificacao", _("Registrar, atualizar para três e comparar ficha e suporte"), _("Após a retirada, registrar três disponíveis. Outra pessoa consulta a mesma informação. Conferir a ficha contra o suporte.")), ("registro", _("Registrar a retirada e atualizar para três"), _("O número acompanha a retirada. A resposta ainda não descreve uma verificação.")), ("aparencia", _("Mudar a cor do título"), _("O título fica legível. Sem mudar o registro, ele ainda pode anunciar quatro guarda-chuvas."))], origem=_("Rascunho · pode ser revisto antes de entregar"), imagem=favor_prova_folha("branco"), solucao="registro_verificacao", mesa=True)` |
| 49 | `favor_historia_prova` | `call screen prova_questao(_("Questão 2 · atraso de quem?"), [(_("Enunciado"), _("Quando uma devolução for atrasada, avisar a pessoa responsável.")), (_("Esclarecimento de Helena"), _("O horário e a pessoa responsável não foram definidos. Anote a dúvida ou declare sua hipótese."))], [("ambiguidade", _("Perguntar prazo e responsável antes de definir o aviso"), _("Depois de qual prazo? Quem recebe o aviso? Confirmar essas duas informações.")), ("hipotese", _("Propor fechamento da sala, explicitamente como hipótese"), _("Suponho devolução até o fechamento e aviso a quem cuida da sala; confirmar antes de usar.")), ("regra", _("Definir aviso a quem pegou emprestado, às 18h"), _("Enviar o aviso às 18h. Esta resposta não explica de onde vieram horário e destinatário."))], origem=_("Mesmo esclarecimento para toda a turma"), imagem=favor_prova_folha("branco"), solucao="ambiguidade")` |
| 78 | `favor_historia_prova` | `call convivencia_trocar_contato("favor_helena")` |
| 91 | `favor_historia_prova` | `call screen favor_folha(_("Folha devolvida"), [(_("Nota original da optativa"), str(favor_historia_valor("prova", "nota_original", 0)) + _(" / 10 · fica entre você e Helena; não altera a avaliação do estágio.")), (_("Anotação de Helena"), favor_prova_anotacao(favor_historia_valor("prova", "resposta_1"), favor_historia_valor("prova", "resposta_2")))], origem=_("Original preservado; eventual revisão fica ao lado"), imagem=favor_prova_folha("devolvida"), tema="prova")` |
| 110 | `favor_historia_prova` | `call favor_historia_presente("prova", "folha_prova", _("Helena oferece a folha corrigida, com sua primeira resposta e a revisão, quando feita, ao lado."))` |
| 111 | `favor_historia_prova` | `call favor_historia_acesso("prova", _("Helena tem meia hora para rever um caso, independentemente da nota. A mesa continua pública fora da reserva acompanhada."))` |
| 119 | `favor_historia_prova` | `call convivencia_trocar_contato("favor_helena")` |

</details>

<!-- story-docs:end -->
