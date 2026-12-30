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
| `favor_historia_jantar_cena` · `if etapa == "preparar"; while fh_tarefa is None` · linha 133 | Pôr a mesa mantendo a passagem livre | `fh_tarefa = "mesa"` |
| `favor_historia_jantar_cena` · `if etapa == "preparar"; while fh_tarefa is None` · linha 135 | Lavar os utensílios usados no preparo | `fh_tarefa = "lavar"` |
| `favor_historia_jantar_cena` · `if etapa == "preparar"; while fh_tarefa is None; visível se not fh_mesa_vista` · linha 137 | Olhar a mesa e passar com a panela antes de decidir | `fh_mesa_vista = True`; `call screen jantar_mesa_passagem(_("A mesa e o caminho da panela"), [], [("mesa", _("Pôr a mesa assim"), _("Mesa recolhida e passagem livre até a pia."))], origem=_("Ensaio na cozinha · nada muda até você escolher"))`; `fh_tarefa = "mesa"` |
| `favor_historia_jantar_cena` · `if etapa == "preparar"` · linha 171 | Deixar a panela lavada na cozinha | `favor_escolher("jantar", "panela", "ficou")` |
| `favor_historia_jantar_cena` · `if etapa == "preparar"` · linha 174 | Assumir a devolução da panela, se houver prazo possível | `fh_panela = favor_emprestar("jantar", "jantar_panela_funda", NOME_NPC_ROOMMATE, min(im_semana_atual + 1, 8))`; `favor_escolher("jantar", "panela", "emprestada" if fh_panela else "ficou")`; `fh_prazo_panela = favores_itens["jantar_panela_funda"]["prazo"]` |
| `favor_historia_jantar_cena` · `elif etapa == "retorno"; if favor_historia_valor("jantar", "panela") == "emprestada"` · linha 209 | Devolver a panela limpa | `favor_devolver("jantar", "jantar_panela_funda")`; `favor_escolher("jantar", "panela", "devolvida")` |
| `favor_historia_jantar_cena` · `elif etapa == "retorno"; if favor_historia_valor("jantar", "panela") == "emprestada"` · linha 215 | Manter a devolução pendente | Resposta: npc_roommate "Bora resolver isso antes da próxima refeição, que eu tô com saudade da minha panela!" |
| `favor_historia_jantar_cena` · `elif etapa == "retorno"` · linha 245 | Arroz | Resposta: favor_lia "Arroz é o primeiro que some. Compra dois." |
| `favor_historia_jantar_cena` · `elif etapa == "retorno"` · linha 247 | Café | Resposta: favor_lia "Ih, aí o Guto não sai mais daqui." |
| `favor_historia_jantar_cena` · `elif etapa == "retorno"` · linha 249 | Etiqueta e caneta | Resposta: favor_lia "Etiqueta! Finalmente alguém falou em etiqueta." |
| `favor_historia_jantar_cena` · `elif etapa == "continuidade"` · linha 264 | A funda | Resposta: favor_lia "A funda, é. E ainda vai respingar no fogão todo." |
| `favor_historia_jantar_cena` · `elif etapa == "continuidade"` · linha 266 | Duas pequenas | Resposta: favor_lia "Duas bocas do fogão? Gostei, sai na metade do tempo." |
| `favor_historia_jantar_cena` · `elif etapa == "continuidade"; elif favor_historia_valor("jantar", "panela") == "emprestada"` · linha 282 | Devolver a panela limpa agora | `favor_devolver("jantar", "jantar_panela_funda")`; `favor_escolher("jantar", "panela", "devolvida")` |
| `favor_historia_jantar_cena` · `elif etapa == "continuidade"; elif favor_historia_valor("jantar", "panela") == "emprestada"` · linha 286 | Combinar a devolução depois | Resposta: npc_roommate "Tá, mas antes da próxima refeição eu quero ela aqui." |

</details>

<details>
<summary>Opções confirmáveis nas folhas interativas</summary>

A seleção apenas apresenta a prévia; o botão de confirmação devolve o valor ao roteiro. Fechar a folha devolve `False` e pode deixar a etapa incompleta.

| Linha | Valor | Escolha | Prévia / consequência descrita |
|---|---|---|---|
| 112 | `prato` | Arroz com legumes e a salada | Um prato só. Molho guardado com autorização; mesa recolhida, cadeiras fora da passagem. |
| 112 | `turnos` | Dois momentos, depois de consultar os convidados | Lia e você comem no primeiro. Colega e Guto precisam assumir serviço e limpeza do segundo. |
| 112 | `partes` | Reunir somente contribuições confirmadas | Pão e fruta confirmados, salada já presente. ‘Vejo o que consigo’ não entra na conta. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 41 | `` | `if cardapio == "turnos"` |
| 44 | `` | `else` |
| 47 | `` | `if cardapio == "prato"` |
| 49 | `` | `elif cardapio == "partes"` |
| 63 | `favor_historia_jantar_cena` | `if etapa == "preparar"` |
| 82 | `favor_historia_jantar_cena` | `if not _return` |
| 86 | `favor_historia_jantar_cena` | `if game_hour < 15` |
| 88 | `favor_historia_jantar_cena` | `else` |
| 113 | `favor_historia_jantar_cena` | `if _return is False` |
| 118 | `favor_historia_jantar_cena` | `if _return == "turnos"` |
| 122 | `favor_historia_jantar_cena` | `elif _return == "partes"` |
| 125 | `favor_historia_jantar_cena` | `else` |
| 131 | `favor_historia_jantar_cena` | `while fh_tarefa is None` |
| 140 | `favor_historia_jantar_cena` | `if _return == "mesa"` |
| 143 | `favor_historia_jantar_cena` | `if fh_tarefa == "mesa"` |
| 145 | `favor_historia_jantar_cena` | `else` |
| 163 | `favor_historia_jantar_cena` | `if favor_historia_valor("jantar", "cardapio") == "partes"` |
| 165 | `favor_historia_jantar_cena` | `elif favor_historia_valor("jantar", "cardapio") == "turnos"` |
| 167 | `favor_historia_jantar_cena` | `else` |
| 178 | `favor_historia_jantar_cena` | `if not fh_panela` |
| 180 | `favor_historia_jantar_cena` | `else` |
| 185 | `favor_historia_jantar_cena` | `elif etapa == "retorno"` |
| 187 | `favor_historia_jantar_cena` | `if favor_historia_valor("jantar", "panela") == "emprestada"` |
| 197 | `favor_historia_jantar_cena` | `if favor_historia_valor("jantar", "panela") == "emprestada"` |
| 217 | `favor_historia_jantar_cena` | `else` |
| 219 | `favor_historia_jantar_cena` | `if favor_historia_valor("jantar", "cardapio") == "prato"` |
| 221 | `favor_historia_jantar_cena` | `elif favor_historia_valor("jantar", "cardapio") == "turnos"` |
| 225 | `favor_historia_jantar_cena` | `else` |
| 228 | `favor_historia_jantar_cena` | `if favor_historia_valor("jantar", "tarefa") == "mesa"` |
| 230 | `favor_historia_jantar_cena` | `elif favor_historia_valor("jantar", "tarefa") == "lavar"` |
| 234 | `favor_historia_jantar_cena` | `if favor_historia_valor("jantar", "cardapio") == "turnos"` |
| 236 | `favor_historia_jantar_cena` | `elif favor_historia_valor("jantar", "cardapio") == "partes"` |
| 238 | `favor_historia_jantar_cena` | `else` |
| 259 | `favor_historia_jantar_cena` | `elif etapa == "continuidade"` |
| 269 | `favor_historia_jantar_cena` | `if favor_historia_valor("jantar", "panela") == "devolvida"` |
| 275 | `favor_historia_jantar_cena` | `elif favor_historia_valor("jantar", "panela") == "emprestada"` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 64 | `show npc_roommate neutral at favor_colega_cozinha` |
| 68 | `show favor_guto neutral at jantar_guto(30)` |
| 69 | `show favor_lia neutral at jantar_lia_fogao` |
| 90 | `show favor_lia explicando at jantar_lia_fogao` |
| 93 | `show favor_guto explicando at jantar_guto(0)` |
| 95 | `show favor_lia reacao at jantar_lia_fogao` |
| 104 | `$ rw_audio_direct("climax")` |
| 105 | `$ cg_mostrar("favor_jantar")` |
| 108 | `show favor_lia neutral at jantar_lia_fogao` |
| 109 | `show favor_guto reacao at jantar_guto(18)` |
| 110 | `show npc_roommate neutral at favor_colega_cozinha` |
| 189 | `show favor_guto alternativo_neutral at jantar_guto_pia(29)` |
| 190 | `show favor_lia alternativo_neutral at jantar_lia_perto` |
| 198 | `show npc_roommate neutral at favor_colega_cozinha` |
| 222 | `show npc_roommate neutral at favor_colega_cozinha` |
| 232 | `show favor_guto alternativo_explicando at jantar_guto_pia(19)` |
| 241 | `show favor_lia alternativo_explicando at jantar_lia_perto` |
| 251 | `show favor_guto alternativo_reacao at jantar_guto_pia(14)` |
| 253 | `show favor_lia alternativo_reacao at jantar_lia_perto` |
| 260 | `show favor_lia alternativo_neutral at jantar_lia_fogao` |
| 270 | `show npc_roommate neutral at favor_colega_cozinha` |
| 276 | `show npc_roommate neutral at favor_colega_cozinha` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 55 | `favor_historia_jantar` | `call favor_historia_jantar_cena(etapa) from _favor_historia_jantar_cena` |
| 67 | `favor_historia_jantar_cena` | `call convivencia_trocar_contato("npc_roommate")` |
| 73 | `favor_historia_jantar_cena` | `call convivencia_trocar_contato("favor_guto")` |
| 76 | `favor_historia_jantar_cena` | `call convivencia_trocar_contato("favor_lia")` |
| 81 | `favor_historia_jantar_cena` | `call favor_historia_convite("jantar")` |
| 99 | `favor_historia_jantar_cena` | `call screen favor_folha(_("O que já chegou à cozinha"), [(_("Prateleira compartilhada"), _("Arroz para a refeição e legumes. O pote marcado tem dono e almoço de amanhã: fica fechado.")), (_("Salada — Mari"), _("A tigela já está sob o bilhete, escondida pelos pratos. A salada chegou antes da notícia.")), (_("Mesa extensível"), _("Aberta, bloqueia a passagem até a pia. A extensão fica recolhida.")), (_("Panela do colega"), _("Pode ser usada com consentimento. Ele precisa dela limpa; levar para devolver é outro combinado."))], origem=_("Cozinha coletiva · contribuições confirmadas"), imagem=favor_historia_asset("jantar_bilhete_tigela"))` |
| 112 | `favor_historia_jantar_cena` | `call screen favor_folha(_("Uma refeição possível"), [(_("Tempo combinado"), _("Uma hora. Passagem livre. Quem cozinha também senta."))], [("prato", _("Arroz com legumes e a salada"), _("Um prato só. Molho guardado com autorização; mesa recolhida, cadeiras fora da passagem.")), ("turnos", _("Dois momentos, depois de consultar os convidados"), _("Lia e você comem no primeiro. Colega e Guto precisam assumir serviço e limpeza do segundo.")), ("partes", _("Reunir somente contribuições confirmadas"), _("Pão e fruta confirmados, salada já presente. ‘Vejo o que consigo’ não entra na conta."))], origem=_("Escolha do grupo · sem usar comida privada"))` |
| 139 | `favor_historia_jantar_cena` | `call screen jantar_mesa_passagem(_("A mesa e o caminho da panela"), [], [("mesa", _("Pôr a mesa assim"), _("Mesa recolhida e passagem livre até a pia."))], origem=_("Ensaio na cozinha · nada muda até você escolher"))` |
| 169 | `favor_historia_jantar_cena` | `call favor_historia_presente("jantar", "jantar_receita", fh_receita_texto)` |
| 193 | `favor_historia_jantar_cena` | `call convivencia_trocar_contato("favor_lia")` |
| 196 | `favor_historia_jantar_cena` | `call convivencia_trocar_contato("favor_guto")` |
| 202 | `favor_historia_jantar_cena` | `call convivencia_trocar_contato("npc_roommate")` |
| 257 | `favor_historia_jantar_cena` | `call favor_historia_acesso("jantar", _("Participar do planejamento da prateleira é opcional. Não exige comida como taxa para conviver."))` |
| 268 | `favor_historia_jantar_cena` | `call convivencia_trocar_contato("favor_lia")` |
| 274 | `favor_historia_jantar_cena` | `call convivencia_trocar_contato("npc_roommate")` |
| 289 | `favor_historia_jantar_cena` | `call screen favor_folha(_("Prateleira comunitária"), [(_("Compartilhado"), _("Só alimentos identificados e autorizados. A próxima contribuição ainda será combinada.")), (_("Particular"), _("Nome e destino continuam valendo. Participar não libera todos os potes."))], origem=_("Planejamento; nenhuma refeição ou ingrediente criado"), imagem=favor_historia_asset("jantar_prateleira_comunitaria"))` |

</details>

<!-- story-docs:end -->
