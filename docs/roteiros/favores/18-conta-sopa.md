# A conta que não fecha

**História opcional implementada nas três rotas.** Identificador: `conta_sopa`.

A sopa de quinta reúne oito pessoas, e todo mês falta dinheiro na conta de Guto. A planilha soma três das quatro linhas e não avisa. A história vai do erro silencioso à planilha que reclama e termina, para quem quiser, com a regra de quem falta escrita numa frase.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `preparar` · A quinta da sopa dá prejuízo | 4–7 | `republica` | 45 min | -1 |
| `retorno` · Sessenta reais por extenso | 5–8 | `republica` | 30 min | +0 |
| `continuidade` · Quem avisa até terça | 6–8, com a visita combinada | `republica` | 15 min | +0 |

Custos são da atividade; o trajeto é separado. Janelas não dispensam ordem, presença, tempo e energia disponíveis. Em regra há espera de uma semana entre etapas. As exceções e o contrato comum estão no [guia dos favores](README.md).

## Acontecimentos, escolhas e desfecho

| Decisão | Adequada | Distratoras e o que acontece |
|---|---|---|
| Por onde começar | Escolher um mês e fazer a conta no papel | Digitar o valor certo por cima: o mês seguinte volta a 50. Planilha nova: a fórmula copiada erra igual |
| O que mudar na planilha | Aceitar só número e mostrar quantas contas entraram | Pedir cuidado no grupo: o pão volta como texto. Só o Guto mexer: o erro volta a sair do bolso dele |
| O que entra na aba "Leia antes" | A regra numa frase, com exemplo | Fórmula célula por célula: ninguém sabe se paga. "Falar com o Guto": o telefone toca onze vezes |

As distratoras acontecem como ensaio, sem perda, e a revisão é feita em conjunto. Todos os caminhos chegam ao mesmo desfecho. Contar aos sete ou escrever a mensagem ao grupo muda só a resposta de Guto.

Exige Joice conhecida. Conclui `conta_conferida` no retorno; a visita final é opcional. As decisões ficam nas escolhas do favor e não entram em `aprendizagem` nem em `registros`.

**Conteúdo técnico.** O total certo é 480, 60 para cada um dos oito. Sem o gás, a soma dá 400 e a tela mostra 50. Com o pão escrito como texto, dá 420 e 52,50. Um resultado conhecido, feito no papel, serve para achar o erro e para conferir de novo depois de cada mudança.

**Gesto de interação.** No retorno, Joice tenta quebrar a planilha: a pessoa pega um papel e solta na célula do pão, com o mouse ou com Enter. A planilha responde a cada tentativa, três critérios se marcam sozinhos e uma dica aparece quando pedida. É opcional: "Deixar que Joice termine" ou Esc segue com a narração, e o resto da história é igual.

## Elenco, encenação e recursos

**Pessoas:** Guto, Joice e Rafa.

**Salas:** cozinha da república (aberta) e a mesa dela, de perto. O fundo efetivo depende da hora; consultar [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e [game/data/favores_joice_trio.rpy](../../../game/data/favores_joice_trio.rpy).

**CGs chamadas nesta história:** `favor_conta_sopa` e `favor_conta_sopa_noite`.

**Direção sonora:** tema `favor_jantar`. [game/logic/audio_local.rpy](../../../game/logic/audio_local.rpy) seleciona o contexto. Aceite, conclusão e objetos têm feedback próprio.

### Objetos e documentos

| ID | Objeto | Regra de posse |
|---|---|---|
| `guto_conta_lapis` | Conta a lápis da sopa | presente; só entra ao receber |

Nenhum presente é concedido por abrir o notebook.

## Fontes do roteiro

- [game/story/favores/18_conta_sopa.rpy](../../../game/story/favores/18_conta_sopa.rpy)
- [game/data/favores_historias.rpy](../../../game/data/favores_historias.rpy) · títulos, etapas, custos e objetos.
- [game/logic/favores.rpy](../../../game/logic/favores.rpy) · escolhas, etapas, posse e conclusão.
- [game/tests/favores_joice_trio.rpy](../../../game/tests/favores_joice_trio.rpy) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/18_conta_sopa.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `favor_conta_sopa_procurar` · linha 328 | Escolher um mês e fazer a conta no papel, para comparar | `favor_escolher("conta_sopa", "comeco", "papel")`; `sopa_mesa_pose("mesa_positive", None)` |
| `favor_conta_sopa_procurar` · linha 332 | Escrever o valor certo por cima do resultado | `favor_escolher("conta_sopa", "comeco", "por_cima")`; `trio_tela("planilha_sopa", "por_cima")`; `sopa_mesa_pose("mesa_thinking", None)`; `trio_tela("planilha_sopa", "erro")` |
| `favor_conta_sopa_procurar` · linha 340 | Apagar tudo e montar uma planilha nova | `favor_escolher("conta_sopa", "comeco", "nova")`; `trio_tela("planilha_sopa", "nova")`; `sopa_mesa_pose("mesa", None)`; `trio_tela("planilha_sopa", "erro")` |
| `favor_conta_sopa_procurar` · linha 379 | Dizer que os sete precisam saber, com o número | `favor_escolher("conta_sopa", "acerto", "grupo")` |
| `favor_conta_sopa_procurar` · linha 382 | Oferecer ajuda para escrever a mensagem ao grupo | `favor_escolher("conta_sopa", "acerto", "mensagem")` |
| `favor_conta_sopa_conferir` · linha 423 | Aceitar só número na coluna e mostrar quantas contas entraram na soma | `favor_escolher("conta_sopa", "trava", "validar")`; `trio_tela("planilha_sopa", "trava")`; `sopa_mesa_pose("mesa_positive", None)` |
| `favor_conta_sopa_conferir` · linha 428 | Pedir no grupo que todo mundo digite com cuidado | `favor_escolher("conta_sopa", "trava", "aviso")`; `trio_tela("planilha_sopa", "celular")`; `trio_tela("planilha_sopa", "trava")` |
| `favor_conta_sopa_conferir` · linha 436 | Deixar só o Guto mexer na planilha | `favor_escolher("conta_sopa", "trava", "so_guto")`; `sopa_mesa_pose(None, "mesa_thinking")`; `sopa_mesa_pose("mesa_thinking", None)`; `trio_tela("planilha_sopa", "trava")` |
| `favor_conta_sopa_regras` · linha 487 | A regra numa frase, com um exemplo de conta | `favor_escolher("conta_sopa", "regra", "exemplo")`; `trio_tela("planilha_sopa", "exemplo")`; `cam25_foco(0.52, 0.26, z=1.06, t=1.8)` |
| `favor_conta_sopa_regras` · linha 492 | A fórmula explicada, célula por célula | `favor_escolher("conta_sopa", "regra", "formula")`; `trio_tela("planilha_sopa", "formula_regra")`; `cam25_foco(0.44, 0.24, z=1.08, t=1.8)`; `trio_tela("planilha_sopa", "exemplo")` |
| `favor_conta_sopa_regras` · linha 500 | ‘Em caso de dúvida, falar com o Guto’ | `favor_escolher("conta_sopa", "regra", "perguntar")`; `trio_tela("planilha_sopa", "perguntar")`; `cam25_foco(0.56, 0.26, z=1.08, t=1.8)`; `trio_tela("planilha_sopa", "exemplo")` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 47 | `` | `if evento is not None and evento.type == pygame.KEYDOWN` |
| 59 | `` | `if escopo["na_mao"]` |
| 70 | `` | `if escopo["sobre"] and escopo["sobre"] not in escopo["testadas"]` |
| 89 | `` | `if rafa` |
| 95 | `` | `if joice` |
| 97 | `` | `if guto` |
| 109 | `` | `if dentro is not None` |
| 116 | `` | `if estado in SOPA_REGRAS` |
| 118 | `` | `else` |
| 122 | `` | `for _i, _nome in enumerate(SOPA_CONTAS)` |
| 125 | `` | `if _ate == 5` |
| 129 | `` | `if _recado` |
| 193 | `` | `if ultima` |
| 207 | `` | `for _pid, _escrito, _r, _q, _c, _k in SOPA_PECAS` |
| 230 | `` | `for _cid, _texto in SOPA_CRITERIOS` |
| 235 | `` | `if ajuda and not acabou` |
| 239 | `` | `if acabou` |
| 249 | `` | `else` |
| 262 | `` | `if na_mao and arrastando` |
| 276 | `favor_historia_conta_sopa_cena` | `if etapa == "preparar"` |
| 278 | `favor_historia_conta_sopa_cena` | `elif etapa == "retorno"` |
| 280 | `favor_historia_conta_sopa_cena` | `else` |
| 311 | `favor_conta_sopa_procurar` | `if not _return` |
| 453 | `favor_conta_sopa_conferir` | `if not _return` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 287 | `show favor_guto neutral at g1_pe(1330, 0.80)` |
| 294 | `show favor_guto explicando at g1_pe(1330, 0.80)` |
| 296 | `show favor_guto neutral at g1_pe(1330, 0.80)` |
| 299 | `show favor_guto reacao at g1_pe(1330, 0.80)` |
| 302 | `show joice campus_neutral at g1_vem(1010, 0.44, 880, 0.57)` |
| 306 | `show favor_guto neutral at g1_pe(1330, 0.80)` |
| 308 | `show joice campus_thinking at g1_pe(880, 0.57)` |
| 398 | `show favor_guto explicando at g1_pe(620, 0.80)` |
| 399 | `show npc_roommate neutral at g1_pe(1120, 0.57)` |
| 403 | `show favor_guto reacao at g1_pe(620, 0.80)` |
| 478 | `show favor_guto alternativo_neutral at g1_pe(1360, 0.62)` |
| 479 | `show joice campus_neutral at g1_pe(890, 0.74)` |
| 483 | `show favor_guto alternativo_explicando at g1_pe(1360, 0.62)` |
| 495 | `show joice campus_thinking at g1_pe(890, 0.74)` |
| 503 | `show favor_guto alternativo_reacao at g1_pe(1360, 0.62)` |
| 509 | `show favor_guto alternativo_neutral at g1_pe(1360, 0.62)` |
| 510 | `show joice campus_neutral at g1_pe(890, 0.74)` |
| 514 | `show favor_guto alternativo_explicando at g1_pe(1360, 0.62)` |
| 516 | `show favor_guto alternativo_neutral at g1_pe(1360, 0.62)` |
| 519 | `show joice campus_caring at g1_pe(890, 0.74)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 269 | `favor_historia_conta_sopa` | `call favor_historia_conta_sopa_cena(etapa) from _favor_historia_conta_sopa_cena` |
| 277 | `favor_historia_conta_sopa_cena` | `call favor_conta_sopa_procurar from _favor_conta_sopa_procurar` |
| 279 | `favor_historia_conta_sopa_cena` | `call favor_conta_sopa_conferir from _favor_conta_sopa_conferir` |
| 281 | `favor_historia_conta_sopa_cena` | `call favor_conta_sopa_regras from _favor_conta_sopa_regras` |
| 293 | `favor_conta_sopa_procurar` | `call convivencia_trocar_contato("favor_guto") from _favor_conta_sopa_contato` |
| 310 | `favor_conta_sopa_procurar` | `call favor_historia_convite("conta_sopa") from _favor_conta_sopa_convite` |
| 449 | `favor_conta_sopa_conferir` | `call screen sopa_quebrar(_("Quebrar a planilha"), opcoes=[(True, _("Testar os três jeitos"), "")])` |
| 469 | `favor_conta_sopa_conferir` | `call favor_historia_presente("conta_sopa", "guto_conta_lapis", _("Guto entrega uma cópia da conta feita a lápis, com o 60 sublinhado duas vezes. No canto há uma mancha de sopa. Atrás, escreveu: prova de que não era o queijo.")) from _favor_conta_sopa_presente` |
| 470 | `favor_conta_sopa_conferir` | `call favor_historia_acesso("conta_sopa", _("Ele quer escrever a regra de quem falta e pergunta se você passaria na cozinha outro dia. A conta já fecha sem isso.")) from _favor_conta_sopa_acesso` |

</details>

<!-- story-docs:end -->
