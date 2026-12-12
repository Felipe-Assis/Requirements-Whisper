# Jantar para sete, panelas para três

**História opcional implementada nas três rotas.** Identificador: `jantar`.

A refeição coletiva precisa caber nas panelas e no trabalho de quem cozinha. Dividir tarefa permite que Lia também sente à mesa.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `preparar` · Preparar e dividir a refeição | 3–4 | `republica` | 60 min | -1 |
| `retorno` · Voltar à cozinha | 4–8 | `republica` | 15 min | +0 |
| `continuidade` · Planejar a prateleira compartilhada | 5–8 | `republica` | 15 min | +0 |

Custos são da atividade; o trajeto é separado. Janelas não dispensam ordem, presença, tempo e energia disponíveis. Em regra há espera de uma semana entre etapas. As exceções e o contrato comum estão no [guia dos favores](README.md).

## Acontecimentos, escolhas e desfecho

Escolher cardápio e dividir mesa ou louça; terminar a tarefa; aceitar receita e decidir se a panela fica ou é emprestada. O retorno pode devolver a panela.

Conclui com refeição e tarefa encerrada (`refeicao_e_tarefa`). A panela emprestada vence na semana seguinte, limitada à 8; continuidade trata da prateleira compartilhada.

## Elenco, encenação e recursos

**Pessoas e animais:** Lia, Guto e colegas da República.

**Salas:** favor_republica_cozinha. O fundo efetivo depende de hora, sala e estado do mundo; consultar as tabelas em [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e a seleção em [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy).

**CGs chamadas nesta história:** `favor_jantar`. Consulte [game/data/cgs.rpy](../../../game/data/cgs.rpy) para arquivos, variantes e condições de apresentação.

**Direção sonora:** república / convivência. As chamadas literais de música no roteiro não representam toda a mixagem: [game/logic/audio_local.rpy](../../../game/logic/audio_local.rpy) seleciona contexto de lugar, atividade e personagem usando [game/data/audio_local.json](../../../game/data/audio_local.json). Aceite, conclusão e objetos têm feedback próprio.

### Objetos e documentos

| ID | Objeto | Regra de posse |
|---|---|---|
| `jantar_receita` | Receita da refeição compartilhada | registro consultável; depende do acontecimento |
| `jantar_panela_funda` | Panela do colega | tem dono e devolução; não é presente |

A tabela é o conjunto de objetos possíveis; uma partida recebe somente os compatíveis com escolhas e eventos realizados. Nenhum presente é concedido por abrir o notebook.

## Fontes do roteiro

- [game/story/favores/05_jantar.rpy](../../../game/story/favores/05_jantar.rpy)
- [game/data/favores_historias.rpy](../../../game/data/favores_historias.rpy) · títulos, etapas, custos e objetos.
- [game/logic/favores.rpy](../../../game/logic/favores.rpy) · escolhas, etapas, posse e conclusão.
- [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy) · agenda, bloqueios, viagens e aparência.
- [game/tests](../../../game/tests) e [tools/test_favores_integracao.py](../../../tools/test_favores_integracao.py) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/05_jantar.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `favor_historia_jantar_cena` · `if etapa == "preparar"; while fh_tarefa is None` · linha 79 | Pôr a mesa mantendo a passagem livre | `fh_tarefa = "mesa"` |
| `favor_historia_jantar_cena` · `if etapa == "preparar"; while fh_tarefa is None` · linha 81 | Lavar os utensílios usados no preparo | `fh_tarefa = "lavar"` |
| `favor_historia_jantar_cena` · `if etapa == "preparar"; while fh_tarefa is None; visível se not fh_mesa_vista` · linha 83 | Olhar a mesa e passar com a panela antes de decidir | `fh_mesa_vista = True`; `call screen jantar_mesa_passagem(_("A mesa e o caminho da panela"), [], [("mesa", _("Pôr a mesa assim"), _("Mesa recolhida e passagem livre até a pia."))], origem=_("Ensaio na cozinha · nada muda até você escolher"))`; `fh_tarefa = "mesa"` |
| `favor_historia_jantar_cena` · `if etapa == "preparar"` · linha 114 | Deixar a panela lavada na cozinha | `favor_escolher("jantar", "panela", "ficou")` |
| `favor_historia_jantar_cena` · `if etapa == "preparar"` · linha 117 | Assumir a devolução da panela, se houver prazo possível | `fh_panela = favor_emprestar("jantar", "jantar_panela_funda", NOME_NPC_ROOMMATE, min(im_semana_atual + 1, 8))`; `favor_escolher("jantar", "panela", "emprestada" if fh_panela else "ficou")`; `fh_prazo_panela = favores_itens["jantar_panela_funda"]["prazo"]` |
| `favor_historia_jantar_cena` · `elif etapa == "retorno"; if favor_historia_valor("jantar", "panela") == "emprestada"` · linha 142 | Devolver a panela limpa | `favor_devolver("jantar", "jantar_panela_funda")`; `favor_escolher("jantar", "panela", "devolvida")` |
| `favor_historia_jantar_cena` · `elif etapa == "retorno"; if favor_historia_valor("jantar", "panela") == "emprestada"` · linha 145 | Manter a devolução pendente | Resposta: npc_roommate "Então vamos acertar isso antes da próxima refeição." |
| `favor_historia_jantar_cena` · `elif etapa == "continuidade"; elif favor_historia_valor("jantar", "panela") == "emprestada"` · linha 187 | Devolver a panela limpa agora | `favor_devolver("jantar", "jantar_panela_funda")`; `favor_escolher("jantar", "panela", "devolvida")` |
| `favor_historia_jantar_cena` · `elif etapa == "continuidade"; elif favor_historia_valor("jantar", "panela") == "emprestada"` · linha 191 | Combinar a devolução depois | Resposta: npc_roommate "Então fica para antes da próxima refeição." |

</details>

<details>
<summary>Opções confirmáveis nas folhas interativas</summary>

A seleção apenas apresenta a prévia; o botão de confirmação devolve o valor ao roteiro. Fechar a folha devolve `False` e pode deixar a etapa incompleta.

| Linha | Valor | Escolha | Prévia / consequência descrita |
|---|---|---|---|
| 58 | `prato` | Arroz com legumes e a salada | Um prato só. Molho guardado com autorização; mesa recolhida, cadeiras fora da passagem. |
| 58 | `turnos` | Dois momentos, depois de consultar os convidados | Lia e você comem no primeiro. Colega e Guto precisam assumir serviço e limpeza do segundo. |
| 58 | `partes` | Reunir somente contribuições confirmadas | Pão e fruta confirmados, salada já presente. ‘Vejo o que consigo’ não entra na conta. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 20 | `favor_historia_jantar_cena` | `if etapa == "preparar"` |
| 33 | `favor_historia_jantar_cena` | `if not _return` |
| 37 | `favor_historia_jantar_cena` | `if game_hour < 15` |
| 39 | `favor_historia_jantar_cena` | `else` |
| 59 | `favor_historia_jantar_cena` | `if _return is False` |
| 64 | `favor_historia_jantar_cena` | `if _return == "turnos"` |
| 68 | `favor_historia_jantar_cena` | `elif _return == "partes"` |
| 71 | `favor_historia_jantar_cena` | `else` |
| 77 | `favor_historia_jantar_cena` | `while fh_tarefa is None` |
| 86 | `favor_historia_jantar_cena` | `if _return == "mesa"` |
| 89 | `favor_historia_jantar_cena` | `if fh_tarefa == "mesa"` |
| 91 | `favor_historia_jantar_cena` | `else` |
| 106 | `favor_historia_jantar_cena` | `if favor_historia_valor("jantar", "cardapio") == "partes"` |
| 108 | `favor_historia_jantar_cena` | `elif favor_historia_valor("jantar", "cardapio") == "turnos"` |
| 110 | `favor_historia_jantar_cena` | `else` |
| 121 | `favor_historia_jantar_cena` | `if not fh_panela` |
| 123 | `favor_historia_jantar_cena` | `else` |
| 128 | `favor_historia_jantar_cena` | `elif etapa == "retorno"` |
| 135 | `favor_historia_jantar_cena` | `if favor_historia_valor("jantar", "panela") == "emprestada"` |
| 147 | `favor_historia_jantar_cena` | `if favor_historia_valor("jantar", "cardapio") == "prato"` |
| 149 | `favor_historia_jantar_cena` | `elif favor_historia_valor("jantar", "cardapio") == "turnos"` |
| 152 | `favor_historia_jantar_cena` | `else` |
| 155 | `favor_historia_jantar_cena` | `if favor_historia_valor("jantar", "tarefa") == "mesa"` |
| 157 | `favor_historia_jantar_cena` | `elif favor_historia_valor("jantar", "tarefa") == "lavar"` |
| 160 | `favor_historia_jantar_cena` | `if favor_historia_valor("jantar", "cardapio") == "turnos"` |
| 162 | `favor_historia_jantar_cena` | `elif favor_historia_valor("jantar", "cardapio") == "partes"` |
| 164 | `favor_historia_jantar_cena` | `else` |
| 174 | `favor_historia_jantar_cena` | `elif etapa == "continuidade"` |
| 178 | `favor_historia_jantar_cena` | `if favor_historia_valor("jantar", "panela") == "devolvida"` |
| 182 | `favor_historia_jantar_cena` | `elif favor_historia_valor("jantar", "panela") == "emprestada"` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 21 | `show npc_roommate neutral at favor_colega_cozinha` |
| 24 | `show favor_guto neutral at favor_corpo_cozinha_direita(30)` |
| 25 | `show favor_lia neutral at favor_corpo_cozinha_esquerda` |
| 41 | `show favor_lia explicando at favor_corpo_cozinha_esquerda` |
| 43 | `show favor_guto explicando at favor_corpo_cozinha_direita(0)` |
| 45 | `show favor_lia reacao at favor_corpo_cozinha_esquerda` |
| 52 | `$ cg_mostrar("favor_jantar")` |
| 55 | `show favor_lia neutral at favor_corpo_cozinha_esquerda` |
| 56 | `show favor_guto reacao at favor_corpo_cozinha_direita(18)` |
| 57 | `show npc_roommate neutral at favor_colega_cozinha` |
| 129 | `show favor_lia alternativo_neutral at favor_corpo_cozinha_esquerda` |
| 130 | `show favor_guto alternativo_neutral at favor_corpo_cozinha_direita(29)` |
| 136 | `show npc_roommate neutral at favor_colega_cozinha` |
| 150 | `show npc_roommate neutral at favor_colega_cozinha` |
| 159 | `show favor_guto alternativo_explicando at favor_corpo_cozinha_direita(19)` |
| 166 | `show favor_lia alternativo_explicando at favor_corpo_cozinha_esquerda` |
| 168 | `show favor_guto alternativo_reacao at favor_corpo_cozinha_direita(14)` |
| 170 | `show favor_lia alternativo_reacao at favor_corpo_cozinha_esquerda` |
| 175 | `show favor_lia alternativo_neutral at favor_corpo_cozinha_esquerda` |
| 179 | `show npc_roommate neutral at favor_colega_cozinha` |
| 183 | `show npc_roommate neutral at favor_colega_cozinha` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 13 | `favor_historia_jantar` | `call favor_historia_jantar_cena(etapa) from _favor_historia_jantar_cena` |
| 23 | `favor_historia_jantar_cena` | `call convivencia_trocar_contato("npc_roommate")` |
| 27 | `favor_historia_jantar_cena` | `call convivencia_trocar_contato("favor_guto")` |
| 29 | `favor_historia_jantar_cena` | `call convivencia_trocar_contato("favor_lia")` |
| 32 | `favor_historia_jantar_cena` | `call favor_historia_convite("jantar")` |
| 48 | `favor_historia_jantar_cena` | `call screen favor_folha(_("O que já chegou à cozinha"), [(_("Prateleira compartilhada"), _("Arroz para a refeição e legumes. O pote marcado tem dono e almoço de amanhã: fica fechado.")), (_("Salada — Mari"), _("A tigela já está sob o bilhete, escondida pelos pratos. A salada chegou antes da notícia.")), (_("Mesa extensível"), _("Aberta, bloqueia a passagem até a pia. A extensão fica recolhida.")), (_("Panela do colega"), _("Pode ser usada com consentimento. Ele precisa dela limpa; levar para devolver é outro combinado."))], origem=_("Cozinha coletiva · contribuições confirmadas"), imagem=favor_historia_asset("jantar_bilhete_tigela"))` |
| 58 | `favor_historia_jantar_cena` | `call screen favor_folha(_("Uma refeição possível"), [(_("Tempo combinado"), _("Uma hora. Passagem livre. Quem cozinha também senta."))], [("prato", _("Arroz com legumes e a salada"), _("Um prato só. Molho guardado com autorização; mesa recolhida, cadeiras fora da passagem.")), ("turnos", _("Dois momentos, depois de consultar os convidados"), _("Lia e você comem no primeiro. Colega e Guto precisam assumir serviço e limpeza do segundo.")), ("partes", _("Reunir somente contribuições confirmadas"), _("Pão e fruta confirmados, salada já presente. ‘Vejo o que consigo’ não entra na conta."))], origem=_("Escolha do grupo · sem usar comida privada"))` |
| 85 | `favor_historia_jantar_cena` | `call screen jantar_mesa_passagem(_("A mesa e o caminho da panela"), [], [("mesa", _("Pôr a mesa assim"), _("Mesa recolhida e passagem livre até a pia."))], origem=_("Ensaio na cozinha · nada muda até você escolher"))` |
| 112 | `favor_historia_jantar_cena` | `call favor_historia_presente("jantar", "jantar_receita", fh_receita_texto)` |
| 132 | `favor_historia_jantar_cena` | `call convivencia_trocar_contato("favor_lia")` |
| 134 | `favor_historia_jantar_cena` | `call convivencia_trocar_contato("favor_guto")` |
| 138 | `favor_historia_jantar_cena` | `call convivencia_trocar_contato("npc_roommate")` |
| 172 | `favor_historia_jantar_cena` | `call favor_historia_acesso("jantar", _("Participar do planejamento da prateleira é opcional. Não exige comida como taxa para conviver."))` |
| 177 | `favor_historia_jantar_cena` | `call convivencia_trocar_contato("favor_lia")` |
| 181 | `favor_historia_jantar_cena` | `call convivencia_trocar_contato("npc_roommate")` |
| 193 | `favor_historia_jantar_cena` | `call screen favor_folha(_("Prateleira comunitária"), [(_("Compartilhado"), _("Só alimentos identificados e autorizados. A próxima contribuição ainda será combinada.")), (_("Particular"), _("Nome e destino continuam valendo. Participar não libera todos os potes."))], origem=_("Planejamento; nenhuma refeição ou ingrediente criado"), imagem=favor_historia_asset("jantar_prateleira_comunitaria"))` |

</details>

<!-- story-docs:end -->
