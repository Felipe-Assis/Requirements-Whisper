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

Não exige conhecer Joice nem Lia. Conclui `conta_conferida` no retorno; a visita final é opcional. As decisões ficam nas escolhas do favor e não entram em `aprendizagem` nem em `registros`.

**Conteúdo técnico.** O total certo é 480, 60 para cada um dos oito. Sem o gás, a soma dá 400 e a tela mostra 50. Com o pão escrito como texto, dá 420 e 52,50. Um resultado conhecido, feito no papel, serve para achar o erro e para conferir de novo depois de cada mudança.

**Gesto de interação.** No retorno, quem joga tenta quebrar a planilha com os papéis que Lia escreveu, ou Joice, se ela estiver na mesa: pega um papel e solta na célula do pão, com o mouse ou com Enter. A planilha responde a cada tentativa, três critérios se marcam sozinhos e uma dica aparece quando pedida. É opcional: "Deixar que Guto termine" ou Esc segue com a narração, e o resto da história é igual.

## Quem joga está na conversa

Não tem rosto, sprite nem mãos na arte. Os outros falam com a pessoa, pelo nome, e cada etapa diz por que ela está ali.

| Etapa | Por que está ali | Perguntas a quem joga |
|---|---|---|
| `preparar` | Rafa contou que você entende de sistema, e Guto mandou chamar | Uma planilha pode não gostar de uma pessoa? · Por onde a gente começa? · Como eu peço ajuda para a Lia? · É coisa de ouvir ou de fazer? (Lia, se ainda não conhece você) · Cabe mais uma pessoa de fora? · Quem é que eu tenho que não poupar? (Joice) · Já pagou por todo mundo e não contou? (Lia ou Joice) · Se fosse você, contava para eles? |
| `retorno` | Guto chamou de novo: você já conhece o histórico | Vai para uma festa ou para uma prova? (Joice, na entrada) · O que você mudaria aqui? · Testa com jeito ou com raiva? (Lia ou Joice) · Qual sopa eu faço? |
| `continuidade` | Você combinou de ajudar com a regra de quem falta | O que você poria no ‘Leia antes’? · No seu estágio isso tem nome? · Tem alguém esperando uma ligação dessas? (Lia ou Joice) |

Cada resposta tem reação própria e nenhuma tem punição.

**Lia ajuda nas três visitas.** A história abre só com Guto. Ele quer treinar a conversa com alguém que não deve nada, e você ajuda a pedir a Lia, que divide o fogão com ele. Ela não é um dos oito da quinta. Quem ainda não a conhecia ganha o contato dela no fim da primeira visita.

**Joice só vem se você acertar o convite.** Não há exigência de afinidade: basta conhecê-la.

| Etapa | Onde aparece a chance | Joice vem | Joice não vem |
|---|---|---|---|
| `preparar` | Guto diz que cabe mais uma pessoa de fora | Escrever que ele quer ensaiar uma conversa difícil e precisa de alguém sincero | "É urgente", sem dizer o quê: ela se assusta e entra na aula. Ou ficar só os três |
| `retorno` | Vocês se cruzam na entrada da república | Dizer que falta alguém que não fez a planilha para tentar quebrá-la | "Um problema enorme": ela pede para ouvir depois. Ou se despedir |
| `continuidade` | Sem convite novo | Se esteve em alguma das duas visitas | Se não esteve em nenhuma |

Nada se perde sem ela: a conta, o presente e o desfecho são os mesmos. A presença fica nas escolhas `joice_preparar`, `joice_retorno` e `joice_continuidade` e se lê com `sopa_com_joice()`. Só com Joice na cozinha a sopa conta para a afinidade, o histórico, as pendências e a lembrança do encontro ([Um convite](22-um-convite.md)).

Quem joga apresenta Guto e Joice uma vez só, aqui ou em "O cartaz da sopa" (`guto_conhece_joice()`). Lia e Joice também se apresentam uma vez (`sopa_apresenta_lia`).

## Elenco, encenação e recursos

**Pessoas:** Guto e Lia; Rafa no retorno; Joice, se for convidada.

**Salas:** cozinha da república (aberta), a mesa dela, de perto, e a entrada da república, quando você cruza com Joice. O fundo efetivo depende da hora; consultar [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e [game/data/favores_joice_trio.rpy](../../../game/data/favores_joice_trio.rpy).

**CGs chamadas nesta história:** `favor_conta_sopa` e `favor_conta_sopa_noite`, com Guto e Lia; `favor_conta_sopa_joice` e `favor_conta_sopa_joice_noite`, com os três.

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
| `favor_conta_sopa_procurar` · linha 335 | Não. Mas ela pode obedecer a uma conta errada sem reclamar. | `favor_escolher("conta_sopa", "planilha", "obedece")` |
| `favor_conta_sopa_procurar` · linha 338 | Depende. O que você fez para ela? | `favor_escolher("conta_sopa", "planilha", "culpa")` |
| `favor_conta_sopa_procurar` · linha 342 | A do meu estágio com certeza não gosta de mim. | `favor_escolher("conta_sopa", "planilha", "estagio")` |
| `favor_conta_sopa_procurar` · linha 370 | Escolher um mês e fazer a conta no papel, para comparar | `favor_escolher("conta_sopa", "comeco", "papel")`; `sopa_mesa_pose("mesa_positive")` |
| `favor_conta_sopa_procurar` · linha 374 | Escrever o valor certo por cima do resultado | `favor_escolher("conta_sopa", "comeco", "por_cima")`; `trio_tela("planilha_sopa", "por_cima")`; `sopa_mesa_pose("mesa_thinking")`; `trio_tela("planilha_sopa", "erro")` |
| `favor_conta_sopa_procurar` · linha 382 | Apagar tudo e montar uma planilha nova | `favor_escolher("conta_sopa", "comeco", "nova")`; `trio_tela("planilha_sopa", "nova")`; `sopa_mesa_pose("mesa")`; `trio_tela("planilha_sopa", "erro")` |
| `favor_conta_sopa_procurar` · linha 408 | Então quem completava a diferença? | `favor_escolher("conta_sopa", "pergunta", "quem")` |
| `favor_conta_sopa_procurar` · linha 411 | Por que você não contou para ninguém? | `favor_escolher("conta_sopa", "pergunta", "motivo")` |
| `favor_conta_sopa_procurar` · `if sopa_joice_aqui` · linha 427 | Já. E ainda disse que não tinha sido nada. | `favor_escolher("conta_sopa", "pagou", "sim")` |
| `favor_conta_sopa_procurar` · `if sopa_joice_aqui` · linha 432 | Não. Eu cobro no mesmo dia, com figurinha. | `favor_escolher("conta_sopa", "pagou", "cobro")` |
| `favor_conta_sopa_procurar` · `if sopa_joice_aqui` · linha 435 | Prefiro responder longe da panela. | `favor_escolher("conta_sopa", "pagou", "depois")` |
| `favor_conta_sopa_procurar` · `else` · linha 441 | Já. E ainda disse que não tinha sido nada. | `favor_escolher("conta_sopa", "pagou", "sim")` |
| `favor_conta_sopa_procurar` · `else` · linha 445 | Não. Eu cobro no mesmo dia, com figurinha. | `favor_escolher("conta_sopa", "pagou", "cobro")` |
| `favor_conta_sopa_procurar` · `else` · linha 448 | Prefiro responder longe da panela. | `favor_escolher("conta_sopa", "pagou", "depois")` |
| `favor_conta_sopa_procurar` · linha 459 | Contava. Os sete precisam saber, com o número. | `favor_escolher("conta_sopa", "acerto", "grupo")` |
| `favor_conta_sopa_procurar` · linha 462 | Contava. Se quiser, eu escrevo a mensagem com você. | `favor_escolher("conta_sopa", "acerto", "mensagem")` |
| `favor_conta_sopa_chamar` · linha 489 | Promete que ela não vai precisar cozinhar. | `favor_escolher("conta_sopa", "chamou", "sem_panela")` |
| `favor_conta_sopa_chamar` · linha 492 | Pede a verdade, sem enrolar. | `favor_escolher("conta_sopa", "chamou", "verdade")` |
| `favor_conta_sopa_chamar` · linha 495 | Chama. Mas quem conta é você. | `favor_escolher("conta_sopa", "chamou", "voce_conta")` |
| `favor_conta_sopa_chamar` · `else` · linha 514 | De ouvir. O Guto tem uma conta para contar. | `favor_escolher("conta_sopa", "apresentou", "ouvir")` |
| `favor_conta_sopa_chamar` · `else` · linha 517 | De fazer conta. A faca fica na gaveta. | `favor_escolher("conta_sopa", "apresentou", "conta")` |
| `favor_conta_sopa_chamar_joice` · linha 533 | Escrever para Joice: ‘Corre aqui na cozinha, é urgente’ | `favor_escolher("conta_sopa", "convite_joice", "vago")`; `call mensagem_recebida_entrada("joice") from _favor_conta_sopa_mensagem_vago`; `return` |
| `favor_conta_sopa_chamar_joice` · linha 543 | Escrever para Joice que Guto quer ensaiar uma conversa difícil e precisa de alguém sincero | `favor_escolher("conta_sopa", "convite_joice", "claro")` |
| `favor_conta_sopa_chamar_joice` · linha 545 | Ficar só vocês três | `favor_escolher("conta_sopa", "convite_joice", "nenhum")`; `return` |
| `favor_conta_sopa_chamar_joice` · `else` · linha 566 | Joice, este é o Guto. Ele faz a sopa de quinta. | Resposta: favor_guto "Prazer. Eu faço a sopa e, pelo visto, também pago." |
| `favor_conta_sopa_chamar_joice` · `else` · linha 568 | Guto, esta é a Joice. Pode contar. | Resposta: favor_guto "Prazer, Joice. Senta. É uma história curta e cara." |
| `favor_conta_sopa_caminho` · linha 593 | Nem queira saber. É um problema enorme. | `favor_escolher("conta_sopa", "encontro_joice", "vago")` |
| `favor_conta_sopa_caminho` · linha 596 | O Guto refez a planilha da sopa. Falta alguém que não fez tentar quebrar. Quer vir? | `favor_escolher("conta_sopa", "encontro_joice", "claro")`; `sopa_chega_joice("retorno")` |
| `favor_conta_sopa_caminho` · linha 601 | Vou ali na cozinha e já volto. Boa aula! | `favor_escolher("conta_sopa", "encontro_joice", "nenhum")` |
| `favor_conta_sopa_conferir` · linha 649 | Aceitar só número na coluna e mostrar quantas contas entraram na soma | `favor_escolher("conta_sopa", "trava", "validar")`; `trio_tela("planilha_sopa", "trava")`; `sopa_mesa_pose("mesa_positive")` |
| `favor_conta_sopa_conferir` · linha 654 | Pedir no grupo que todo mundo digite com cuidado | `favor_escolher("conta_sopa", "trava", "aviso")`; `trio_tela("planilha_sopa", "celular")`; `trio_tela("planilha_sopa", "trava")` |
| `favor_conta_sopa_conferir` · linha 662 | Deixar só o Guto mexer na planilha | `favor_escolher("conta_sopa", "trava", "so_guto")`; `sopa_mesa_pose("mesa_thinking")`; `trio_tela("planilha_sopa", "trava")` |
| `favor_conta_sopa_conferir` · `if sopa_joice_aqui` · linha 679 | Com jeito. Primeiro o erro mais bobo. | `favor_escolher("conta_sopa", "testa", "jeito")` |
| `favor_conta_sopa_conferir` · `if sopa_joice_aqui` · linha 682 | Com raiva. Se é para cair, que caia agora. | `favor_escolher("conta_sopa", "testa", "raiva")` |
| `favor_conta_sopa_conferir` · `else` · linha 689 | Com jeito. Primeiro o erro mais bobo. | `favor_escolher("conta_sopa", "testa", "jeito")` |
| `favor_conta_sopa_conferir` · `else` · linha 692 | Com raiva. Se é para cair, que caia agora. | `favor_escolher("conta_sopa", "testa", "raiva")` |
| `favor_conta_sopa_conferir` · linha 718 | Ervilha. Com o botijão cheio, desta vez. | `favor_escolher("conta_sopa", "sopa", "ervilha")` |
| `favor_conta_sopa_conferir` · linha 721 | Abóbora com gengibre. | `favor_escolher("conta_sopa", "sopa", "abobora")` |
| `favor_conta_sopa_conferir` · linha 725 | A do queijo que você cortou. | `favor_escolher("conta_sopa", "sopa", "queijo")` |
| `favor_conta_sopa_regras` · linha 758 | A regra numa frase, com um exemplo de conta | `favor_escolher("conta_sopa", "regra", "exemplo")`; `trio_tela("planilha_sopa", "exemplo")`; `cam25_foco(0.52, 0.26, z=1.06, t=1.8)` |
| `favor_conta_sopa_regras` · linha 763 | A fórmula explicada, célula por célula | `favor_escolher("conta_sopa", "regra", "formula")`; `trio_tela("planilha_sopa", "formula_regra")`; `cam25_foco(0.44, 0.24, z=1.08, t=1.8)`; `cam25_foco(0.74, 0.24, z=1.08, t=1.8)`; `trio_tela("planilha_sopa", "exemplo")` |
| `favor_conta_sopa_regras` · linha 776 | ‘Em caso de dúvida, falar com o Guto’ | `favor_escolher("conta_sopa", "regra", "perguntar")`; `trio_tela("planilha_sopa", "perguntar")`; `cam25_foco(0.56, 0.26, z=1.08, t=1.8)`; `trio_tela("planilha_sopa", "exemplo")` |
| `favor_conta_sopa_regras` · linha 794 | Tem. Critério de aceitação: a regra, com um exemplo que dá para conferir. | `favor_escolher("conta_sopa", "nome", "direto")` |
| `favor_conta_sopa_regras` · linha 797 | Tem um nome comprido. Mas é isso mesmo: combinar antes como saber se está certo. | `favor_escolher("conta_sopa", "nome", "explicado")` |
| `favor_conta_sopa_regras` · `if sopa_joice_aqui` · linha 811 | Tenho. Acho que ligo hoje. | `favor_escolher("conta_sopa", "ligacao", "hoje")` |
| `favor_conta_sopa_regras` · `if sopa_joice_aqui` · linha 814 | Liguei ontem. Falamos uma hora sobre nada. | `favor_escolher("conta_sopa", "ligacao", "ontem")` |
| `favor_conta_sopa_regras` · `if sopa_joice_aqui` · linha 817 | Mandei uma figurinha. Conta? | `favor_escolher("conta_sopa", "ligacao", "figurinha")` |
| `favor_conta_sopa_regras` · `else` · linha 823 | Tenho. Acho que ligo hoje. | `favor_escolher("conta_sopa", "ligacao", "hoje")` |
| `favor_conta_sopa_regras` · `else` · linha 826 | Liguei ontem. Falamos uma hora sobre nada. | `favor_escolher("conta_sopa", "ligacao", "ontem")` |
| `favor_conta_sopa_regras` · `else` · linha 829 | Mandei uma figurinha. Conta? | `favor_escolher("conta_sopa", "ligacao", "figurinha")` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 54 | `` | `if peca[3] == "guto"` |
| 71 | `` | `if evento is not None and evento.type == pygame.KEYDOWN` |
| 83 | `` | `if escopo["na_mao"]` |
| 94 | `` | `if escopo["sobre"] and escopo["sobre"] not in escopo["testadas"]` |
| 120 | `` | `if rafa` |
| 126 | `` | `if lia` |
| 128 | `` | `if joice and store.sopa_joice_aqui` |
| 130 | `` | `if guto` |
| 147 | `` | `if dentro is not None` |
| 154 | `` | `if estado in SOPA_REGRAS` |
| 156 | `` | `else` |
| 160 | `` | `for _i, _nome in enumerate(SOPA_CONTAS)` |
| 163 | `` | `if _ate == 5` |
| 167 | `` | `if _recado` |
| 231 | `` | `if ultima` |
| 246 | `` | `for _pid, _escrito, _r, _q, _c, _k in SOPA_PECAS` |
| 269 | `` | `for _cid, _texto in SOPA_CRITERIOS` |
| 274 | `` | `if ajuda and not acabou` |
| 278 | `` | `if acabou` |
| 288 | `` | `else` |
| 301 | `` | `if na_mao and arrastando` |
| 316 | `favor_historia_conta_sopa_cena` | `if etapa == "preparar"` |
| 318 | `favor_historia_conta_sopa_cena` | `elif etapa == "retorno"` |
| 320 | `favor_historia_conta_sopa_cena` | `else` |
| 356 | `favor_conta_sopa_procurar` | `if not _return` |
| 418 | `favor_conta_sopa_procurar` | `if sopa_joice_aqui` |
| 420 | `favor_conta_sopa_procurar` | `else` |
| 424 | `favor_conta_sopa_procurar` | `if sopa_joice_aqui` |
| 438 | `favor_conta_sopa_procurar` | `else` |
| 470 | `favor_conta_sopa_procurar` | `if sopa_joice_aqui` |
| 473 | `favor_conta_sopa_procurar` | `else` |
| 508 | `favor_conta_sopa_chamar` | `if chat_pessoa_conhecida("favor_lia")` |
| 511 | `favor_conta_sopa_chamar` | `else` |
| 520 | `favor_conta_sopa_chamar` | `if joice_conhece()` |
| 522 | `favor_conta_sopa_chamar` | `if sopa_joice_aqui` |
| 560 | `favor_conta_sopa_chamar_joice` | `if guto_conhece_joice()` |
| 563 | `favor_conta_sopa_chamar_joice` | `else` |
| 576 | `sopa_apresenta_lia` | `if not lia_joice_apresentadas` |
| 612 | `favor_conta_sopa_conferir` | `if joice_conhece()` |
| 627 | `favor_conta_sopa_conferir` | `if sopa_joice_aqui` |
| 629 | `favor_conta_sopa_conferir` | `if not guto_conhece_joice()` |
| 634 | `favor_conta_sopa_conferir` | `else` |
| 665 | `favor_conta_sopa_conferir` | `if sopa_joice_aqui` |
| 667 | `favor_conta_sopa_conferir` | `else` |
| 675 | `favor_conta_sopa_conferir` | `if sopa_joice_aqui` |
| 685 | `favor_conta_sopa_conferir` | `else` |
| 701 | `favor_conta_sopa_conferir` | `if not _return` |
| 739 | `favor_conta_sopa_regras` | `if sopa_com_joice()` |
| 744 | `favor_conta_sopa_regras` | `if sopa_joice_aqui` |
| 748 | `favor_conta_sopa_regras` | `if sopa_joice_aqui` |
| 750 | `favor_conta_sopa_regras` | `else` |
| 766 | `favor_conta_sopa_regras` | `if sopa_joice_aqui` |
| 770 | `favor_conta_sopa_regras` | `else` |
| 789 | `favor_conta_sopa_regras` | `if sopa_joice_aqui` |
| 808 | `favor_conta_sopa_regras` | `if sopa_joice_aqui` |
| 820 | `favor_conta_sopa_regras` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 327 | `show favor_guto neutral at g1_pe(1330, 0.80)` |
| 340 | `show favor_guto reacao at g1_pe(1330, 0.80)` |
| 346 | `show favor_guto explicando at g1_pe(1330, 0.80)` |
| 348 | `show favor_guto neutral at g1_pe(1330, 0.80)` |
| 351 | `show favor_guto reacao at g1_pe(1330, 0.80)` |
| 353 | `show favor_guto neutral at g1_pe(1330, 0.80)` |
| 498 | `show favor_lia neutral at sopa_lugar("rafa")` |
| 536 | `show joice portrait at retrato_remoto` |
| 550 | `show joice portrait at retrato_remoto` |
| 587 | `show joice campus_neutral at planos_pessoa(1130, 1240, 0.78)` |
| 598 | `show joice campus_laugh at planos_pessoa(1130, 1240, 0.78)` |
| 614 | `show favor_guto explicando at g1_pe(620, 0.80)` |
| 615 | `show npc_roommate neutral at g1_pe(1120, 0.57)` |
| 620 | `show favor_guto reacao at g1_pe(620, 0.80)` |
| 696 | `$ rw_audio_direct("climax")` |
| 711 | `$ rw_audio_direct("calma")` |
| 742 | `show favor_guto alternativo_neutral at g1_pe(1270, 0.62)` |
| 743 | `show favor_lia alternativo_neutral at g1_pe(1640, 0.58)` |
| 745 | `show joice campus_neutral at g1_pe(870, 0.74)` |
| 754 | `show favor_guto alternativo_explicando at g1_pe(1270, 0.62)` |
| 767 | `show joice campus_thinking at g1_pe(870, 0.74)` |
| 771 | `show favor_lia alternativo_reacao at g1_pe(1640, 0.58)` |
| 779 | `show favor_guto alternativo_reacao at g1_pe(1270, 0.62)` |
| 784 | `show favor_lia alternativo_explicando at g1_pe(1640, 0.58)` |
| 787 | `show favor_guto alternativo_neutral at g1_pe(1270, 0.62)` |
| 788 | `show favor_lia alternativo_neutral at g1_pe(1640, 0.58)` |
| 790 | `show joice campus_neutral at g1_pe(870, 0.74)` |
| 801 | `show favor_guto alternativo_explicando at g1_pe(1270, 0.62)` |
| 803 | `show favor_guto alternativo_neutral at g1_pe(1270, 0.62)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 308 | `favor_historia_conta_sopa` | `call favor_historia_conta_sopa_cena(etapa) from _favor_historia_conta_sopa_cena` |
| 317 | `favor_historia_conta_sopa_cena` | `call favor_conta_sopa_procurar from _favor_conta_sopa_procurar` |
| 319 | `favor_historia_conta_sopa_cena` | `call favor_conta_sopa_conferir from _favor_conta_sopa_conferir` |
| 321 | `favor_historia_conta_sopa_cena` | `call favor_conta_sopa_regras from _favor_conta_sopa_regras` |
| 345 | `favor_conta_sopa_procurar` | `call convivencia_trocar_contato("favor_guto") from _favor_conta_sopa_contato` |
| 355 | `favor_conta_sopa_procurar` | `call favor_historia_convite("conta_sopa") from _favor_conta_sopa_convite` |
| 414 | `favor_conta_sopa_procurar` | `call favor_conta_sopa_chamar from _favor_conta_sopa_chamar` |
| 477 | `favor_conta_sopa_procurar` | `call convivencia_trocar_contato("favor_lia") from _favor_conta_sopa_contato_lia` |
| 521 | `favor_conta_sopa_chamar` | `call favor_conta_sopa_chamar_joice from _favor_conta_sopa_chamar_joice` |
| 535 | `favor_conta_sopa_chamar_joice` | `call mensagem_recebida_entrada("joice") from _favor_conta_sopa_mensagem_vago` |
| 549 | `favor_conta_sopa_chamar_joice` | `call mensagem_recebida_entrada("joice") from _favor_conta_sopa_mensagem` |
| 571 | `favor_conta_sopa_chamar_joice` | `call sopa_apresenta_lia from _favor_conta_sopa_apresenta_lia` |
| 613 | `favor_conta_sopa_conferir` | `call favor_conta_sopa_caminho from _favor_conta_sopa_caminho` |
| 633 | `favor_conta_sopa_conferir` | `call sopa_apresenta_lia from _favor_conta_sopa_apresenta_lia_retorno` |
| 697 | `favor_conta_sopa_conferir` | `call screen sopa_quebrar(_("Quebrar a planilha"), opcoes=[(True, _("Testar os três jeitos"), "")])` |
| 730 | `favor_conta_sopa_conferir` | `call favor_historia_presente("conta_sopa", "guto_conta_lapis", _("Guto entrega uma cópia da conta feita a lápis, com o 60 sublinhado duas vezes. No canto há uma mancha de sopa. Atrás, escreveu: prova de que não era o queijo.")) from _favor_conta_sopa_presente` |
| 731 | `favor_conta_sopa_conferir` | `call favor_historia_acesso("conta_sopa", _("Ele quer escrever a regra de quem falta e pergunta se você passaria na cozinha outro dia. A conta já fecha sem isso.")) from _favor_conta_sopa_acesso` |

</details>

<!-- story-docs:end -->
