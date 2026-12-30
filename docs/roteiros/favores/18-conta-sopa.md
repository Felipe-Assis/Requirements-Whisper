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

As distratoras acontecem como ensaio, sem perda, e a revisão é feita em conjunto. Todos os caminhos chegam ao mesmo desfecho. Contar aos sete do mesmo jeito ou escrever a mensagem com ele muda só a resposta de Guto.

Não exige conhecer Joice nem Lia. Conclui `conta_conferida` no retorno; a visita final é opcional. As decisões ficam nas escolhas do favor e não entram em `aprendizagem` nem em `registros`.

**Conteúdo técnico.** O total certo é 480, 60 para cada um dos oito. Sem o gás, a soma dá 400 e a tela mostra 50. Com o pão escrito como texto, dá 420 e 52,50. Um resultado conhecido, feito no papel, serve para achar o erro e para conferir de novo depois de cada mudança.

**Gesto de interação.** No retorno, quem joga tenta quebrar a planilha com os papéis que Lia escreveu: pega um papel e solta na célula do pão, com o mouse ou com Enter. A planilha responde a cada tentativa, três critérios se marcam sozinhos e uma dica aparece quando pedida. É opcional: "Deixar que Guto termine" ou Esc segue com a narração, e o resto da história é igual.

## Quem joga está na conversa

Não tem rosto, sprite nem mãos na arte. Os outros falam com a pessoa, pelo nome, e cada etapa diz por que ela está ali.

| Etapa | Por que está ali | Perguntas a quem joga |
|---|---|---|
| `preparar` | Rafa contou que você entende de sistema, e Guto mandou chamar | Uma planilha pode não gostar de uma pessoa? · Por onde a gente começa? · Como eu peço ajuda para a Lia? · É para ouvir ou para fazer? (Lia, se ainda não conhece você) · Quer chamar mais alguém de fora? · Com quem é que eu tenho que ser sincera? (Joice) · Já pagou por todo mundo e não contou? (Lia ou Joice) · E para os sete, como é que eu conto? |
| `retorno` | Guto chamou de novo: você já conhece a peça | Que cara é essa? Está indo para uma festa ou para uma prova? (Joice, na entrada) · O que você mudaria aqui? · Testa com jeito ou com raiva? (Lia ou Joice) · Qual sopa eu faço? |
| `continuidade` | Você combinou de ajudar com a regra de quem falta | O que a gente põe no ‘Leia antes’? · No seu estágio isso tem nome? · Tem alguém esperando uma ligação dessas? (Lia ou Joice) |

Cada resposta tem reação própria e nenhuma tem punição.

**Lia ajuda nas três visitas.** A história abre só com Guto. Ele quer treinar a conversa com alguém que não deve nada, e você ajuda a pedir a Lia, que divide o fogão com ele. Ela não é um dos oito da quinta. Quem ainda não a conhecia ganha o contato dela no fim da primeira visita.

**Joice só vem se você acertar o convite.** Não há exigência de afinidade: basta conhecê-la.

| Etapa | Onde aparece a chance | Joice vem | Joice não vem |
|---|---|---|---|
| `preparar` | Guto diz que cabe mais uma pessoa de fora | Escrever que ele quer ensaiar uma conversa difícil e precisa de alguém sincero | "É urgente", sem dizer o quê: ela se assusta e entra na aula. Ou ficar só os três |
| `retorno` | Vocês se cruzam na entrada da república | Dizer que Guto chamou por causa da planilha e que quem olha de fora ajuda | "Um problema enorme": ela pede para ouvir depois. Ou se despedir |
| `continuidade` | Sem convite novo | Se esteve em alguma das duas visitas | Se não esteve em nenhuma |

Nada se perde sem ela: a conta, o presente e o desfecho são os mesmos. A presença fica nas escolhas `joice_preparar`, `joice_retorno` e `joice_continuidade` e se lê com `sopa_com_joice()`. Só com Joice na cozinha a sopa conta para a afinidade, o histórico, as pendências e a lembrança do encontro ([Um convite](22-um-convite.md)).

**As falas lembram do que você fez.** São toques de uma ou duas falas, sem ponto nem registro novo.

| Onde | O que muda | Fala |
|---|---|---|
| `preparar`, Lia chega | Sua tarefa no jantar | "Pode ficar aí, hoje não tem louça para você" · "Hoje você não precisa pôr a mesa" |
| `retorno`, entrada | Como você chamou Joice da primeira vez | "você me deu o maior susto, e era a conta da sopa" · "eu saí daquela conta do Guto e fui refazer as minhas" · "Pão quentinho, sente só" |
| `retorno`, Guto | Sua resposta sobre pagar por todo mundo | "eu cobrei com a sua figurinha" · "Eu já tinha escrito ‘não foi nada’. Apaguei" · "você ainda não contou se já pagou por todo mundo" |
| `retorno`, mesa | Joice esteve na primeira visita e voltou, ou não | Lia: "Igual da outra vez, então" · "Hoje não tem Joice, então o pão é o do armário" |
| `continuidade`, Guto | A sopa que você pediu | A ervilha, a abóbora ou o queijo |

Quem joga apresenta Guto e Joice uma vez só, aqui ou em "O cartaz da sopa" (`guto_conhece_joice()`). Lia e Joice também se apresentam uma vez (`sopa_apresenta_lia`).

## Elenco, encenação e recursos

**Pessoas:** Guto e Lia; Rafa no retorno; Joice, se for convidada.

**Salas:** cozinha da república (aberta), a mesa dela, de perto, e a entrada da república, quando você cruza com Joice. O fundo efetivo depende da hora; consultar [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e [game/data/favores_joice_trio.rpy](../../../game/data/favores_joice_trio.rpy).

**CGs chamadas nesta história:** `favor_conta_sopa` e `favor_conta_sopa_noite`, com Guto e Lia; `favor_conta_sopa_joice` e `favor_conta_sopa_joice_noite`, com os três. Nas quatro, quem segura a folha é Lia.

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
| `favor_conta_sopa_procurar` · linha 335 | Não. Mas ela faz conta errada sem reclamar. | `favor_escolher("conta_sopa", "planilha", "obedece")` |
| `favor_conta_sopa_procurar` · linha 338 | Depende. O que você fez para ela? | `favor_escolher("conta_sopa", "planilha", "culpa")` |
| `favor_conta_sopa_procurar` · linha 342 | A do meu estágio com certeza não gosta de mim. | `favor_escolher("conta_sopa", "planilha", "estagio")` |
| `favor_conta_sopa_procurar` · linha 370 | Escolher um mês e fazer a conta no papel, para comparar | `favor_escolher("conta_sopa", "comeco", "papel")`; `sopa_mesa_pose("mesa_positive")` |
| `favor_conta_sopa_procurar` · linha 374 | Escrever o valor certo por cima do resultado | `favor_escolher("conta_sopa", "comeco", "por_cima")`; `trio_tela("planilha_sopa", "por_cima")`; `sopa_mesa_pose("mesa_thinking")`; `trio_tela("planilha_sopa", "erro")` |
| `favor_conta_sopa_procurar` · linha 382 | Apagar tudo e montar uma planilha nova | `favor_escolher("conta_sopa", "comeco", "nova")`; `trio_tela("planilha_sopa", "nova")`; `sopa_mesa_pose("mesa")`; `trio_tela("planilha_sopa", "erro")` |
| `favor_conta_sopa_procurar` · linha 408 | Três meses completando do seu bolso? | `favor_escolher("conta_sopa", "pergunta", "quem")` |
| `favor_conta_sopa_procurar` · linha 411 | Por que você não contou para ninguém? | `favor_escolher("conta_sopa", "pergunta", "motivo")` |
| `favor_conta_sopa_procurar` · `if sopa_joice_aqui` · linha 427 | Já. E ainda disse que não tinha sido nada. | `favor_escolher("conta_sopa", "pagou", "sim")` |
| `favor_conta_sopa_procurar` · `if sopa_joice_aqui` · linha 432 | Não. Eu cobro no mesmo dia, com figurinha. | `favor_escolher("conta_sopa", "pagou", "cobro")` |
| `favor_conta_sopa_procurar` · `if sopa_joice_aqui` · linha 435 | Prefiro responder longe da panela. | `favor_escolher("conta_sopa", "pagou", "depois")` |
| `favor_conta_sopa_procurar` · `else` · linha 441 | Já. E ainda disse que não tinha sido nada. | `favor_escolher("conta_sopa", "pagou", "sim")` |
| `favor_conta_sopa_procurar` · `else` · linha 445 | Não. Eu cobro no mesmo dia, com figurinha. | `favor_escolher("conta_sopa", "pagou", "cobro")` |
| `favor_conta_sopa_procurar` · `else` · linha 448 | Prefiro responder longe da panela. | `favor_escolher("conta_sopa", "pagou", "depois")` |
| `favor_conta_sopa_procurar` · linha 461 | Do jeito que você contou agora. Com o número e tudo. | `favor_escolher("conta_sopa", "acerto", "grupo")` |
| `favor_conta_sopa_procurar` · linha 464 | Por mensagem. Se quiser, eu escrevo com você. | `favor_escolher("conta_sopa", "acerto", "mensagem")` |
| `favor_conta_sopa_chamar` · linha 491 | Promete que ela não vai precisar cozinhar. | `favor_escolher("conta_sopa", "chamou", "sem_panela")` |
| `favor_conta_sopa_chamar` · linha 494 | Vai direto, sem enrolar. | `favor_escolher("conta_sopa", "chamou", "verdade")` |
| `favor_conta_sopa_chamar` · linha 497 | Chama. Mas quem conta é você. | `favor_escolher("conta_sopa", "chamou", "voce_conta")` |
| `favor_conta_sopa_chamar` · `else` · linha 522 | Para ouvir. O Guto precisa te contar uma coisa. | `favor_escolher("conta_sopa", "apresentou", "ouvir")` |
| `favor_conta_sopa_chamar` · `else` · linha 525 | Para fazer conta. A faca pode ficar na gaveta. | `favor_escolher("conta_sopa", "apresentou", "conta")` |
| `favor_conta_sopa_chamar_joice` · linha 543 | Escrever para Joice: ‘Corre aqui na cozinha, é urgente’ | `favor_escolher("conta_sopa", "convite_joice", "vago")`; `call mensagem_recebida_entrada("joice") from _favor_conta_sopa_mensagem_vago`; `return` |
| `favor_conta_sopa_chamar_joice` · linha 553 | Escrever para Joice que Guto quer ensaiar uma conversa difícil e precisa de alguém sincero | `favor_escolher("conta_sopa", "convite_joice", "claro")` |
| `favor_conta_sopa_chamar_joice` · linha 555 | Ficar só vocês três | `favor_escolher("conta_sopa", "convite_joice", "nenhum")`; `return` |
| `favor_conta_sopa_chamar_joice` · `else` · linha 576 | Joice, esse é o Guto. Ele faz a sopa de quinta. | Resposta: favor_guto "Prazer! Eu faço a sopa e, pelo visto, também pago." |
| `favor_conta_sopa_chamar_joice` · `else` · linha 578 | Guto, essa é a Joice. Pode contar. | Resposta: favor_guto "Prazer, Joice! Senta, que é uma história curta e cara." |
| `favor_conta_sopa_caminho` · linha 610 | Nem queira saber. É um problema enorme. | `favor_escolher("conta_sopa", "encontro_joice", "vago")` |
| `favor_conta_sopa_caminho` · linha 613 | O Guto me chamou por causa da planilha da sopa. Quer vir? Quem olha de fora ajuda. | `favor_escolher("conta_sopa", "encontro_joice", "claro")`; `sopa_chega_joice("retorno")` |
| `favor_conta_sopa_caminho` · linha 618 | Vou ali na cozinha e já volto. Boa aula! | `favor_escolher("conta_sopa", "encontro_joice", "nenhum")` |
| `favor_conta_sopa_conferir` · linha 677 | Aceitar só número na coluna e mostrar quantas contas entraram na soma | `favor_escolher("conta_sopa", "trava", "validar")`; `trio_tela("planilha_sopa", "trava")`; `sopa_mesa_pose("mesa_positive")` |
| `favor_conta_sopa_conferir` · linha 682 | Pedir no grupo que todo mundo digite com cuidado | `favor_escolher("conta_sopa", "trava", "aviso")`; `trio_tela("planilha_sopa", "celular")`; `trio_tela("planilha_sopa", "trava")` |
| `favor_conta_sopa_conferir` · linha 690 | Deixar só o Guto mexer na planilha | `favor_escolher("conta_sopa", "trava", "so_guto")`; `sopa_mesa_pose("mesa_thinking")`; `trio_tela("planilha_sopa", "trava")` |
| `favor_conta_sopa_conferir` · `if sopa_joice_aqui` · linha 707 | Com jeito. Primeiro o erro mais bobo. | `favor_escolher("conta_sopa", "testa", "jeito")` |
| `favor_conta_sopa_conferir` · `if sopa_joice_aqui` · linha 710 | Com raiva. Se é para cair, que caia agora. | `favor_escolher("conta_sopa", "testa", "raiva")` |
| `favor_conta_sopa_conferir` · `else` · linha 716 | Com jeito. Primeiro o erro mais bobo. | `favor_escolher("conta_sopa", "testa", "jeito")` |
| `favor_conta_sopa_conferir` · `else` · linha 719 | Com raiva. Se é para cair, que caia agora. | `favor_escolher("conta_sopa", "testa", "raiva")` |
| `favor_conta_sopa_conferir` · linha 745 | Ervilha. Com o botijão cheio, desta vez. | `favor_escolher("conta_sopa", "sopa", "ervilha")` |
| `favor_conta_sopa_conferir` · linha 748 | Abóbora com gengibre. | `favor_escolher("conta_sopa", "sopa", "abobora")` |
| `favor_conta_sopa_conferir` · linha 752 | A do queijo que você cortou. | `favor_escolher("conta_sopa", "sopa", "queijo")` |
| `favor_conta_sopa_regras` · linha 793 | A regra numa frase, com um exemplo de conta | `favor_escolher("conta_sopa", "regra", "exemplo")`; `trio_tela("planilha_sopa", "exemplo")`; `cam25_foco(0.52, 0.26, z=1.06, t=1.8)` |
| `favor_conta_sopa_regras` · linha 798 | A fórmula explicada, célula por célula | `favor_escolher("conta_sopa", "regra", "formula")`; `trio_tela("planilha_sopa", "formula_regra")`; `cam25_foco(0.44, 0.24, z=1.08, t=1.8)`; `cam25_foco(0.74, 0.24, z=1.08, t=1.8)`; `trio_tela("planilha_sopa", "exemplo")` |
| `favor_conta_sopa_regras` · linha 811 | ‘Em caso de dúvida, falar com o Guto’ | `favor_escolher("conta_sopa", "regra", "perguntar")`; `trio_tela("planilha_sopa", "perguntar")`; `cam25_foco(0.56, 0.26, z=1.08, t=1.8)`; `trio_tela("planilha_sopa", "exemplo")` |
| `favor_conta_sopa_regras` · linha 829 | Tem, critério de aceitação. É a regra com um exemplo que dá para conferir. | `favor_escolher("conta_sopa", "nome", "direto")` |
| `favor_conta_sopa_regras` · linha 832 | Tem, um nome comprido. Mas é isso aí: combinar antes como a gente vai saber se deu certo. | `favor_escolher("conta_sopa", "nome", "explicado")` |
| `favor_conta_sopa_regras` · `if sopa_joice_aqui` · linha 846 | Tenho. Acho que ligo hoje. | `favor_escolher("conta_sopa", "ligacao", "hoje")` |
| `favor_conta_sopa_regras` · `if sopa_joice_aqui` · linha 849 | Liguei ontem. Falamos uma hora sobre nada. | `favor_escolher("conta_sopa", "ligacao", "ontem")` |
| `favor_conta_sopa_regras` · `if sopa_joice_aqui` · linha 852 | Mandei uma figurinha. Conta? | `favor_escolher("conta_sopa", "ligacao", "figurinha")` |
| `favor_conta_sopa_regras` · `else` · linha 858 | Tenho. Acho que ligo hoje. | `favor_escolher("conta_sopa", "ligacao", "hoje")` |
| `favor_conta_sopa_regras` · `else` · linha 861 | Liguei ontem. Falamos uma hora sobre nada. | `favor_escolher("conta_sopa", "ligacao", "ontem")` |
| `favor_conta_sopa_regras` · `else` · linha 864 | Mandei uma figurinha. Conta? | `favor_escolher("conta_sopa", "ligacao", "figurinha")` |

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
| 456 | `favor_conta_sopa_procurar` | `if sopa_joice_aqui` |
| 472 | `favor_conta_sopa_procurar` | `if sopa_joice_aqui` |
| 475 | `favor_conta_sopa_procurar` | `else` |
| 510 | `favor_conta_sopa_chamar` | `if chat_pessoa_conhecida("favor_lia")` |
| 512 | `favor_conta_sopa_chamar` | `if favor_historia_valor("jantar", "tarefa") == "lavar"` |
| 514 | `favor_conta_sopa_chamar` | `elif favor_historia_valor("jantar", "tarefa") == "mesa"` |
| 516 | `favor_conta_sopa_chamar` | `else` |
| 519 | `favor_conta_sopa_chamar` | `else` |
| 528 | `favor_conta_sopa_chamar` | `if joice_conhece()` |
| 530 | `favor_conta_sopa_chamar` | `if sopa_joice_aqui` |
| 535 | `favor_conta_sopa_chamar` | `if sopa_joice_aqui` |
| 570 | `favor_conta_sopa_chamar_joice` | `if guto_conhece_joice()` |
| 573 | `favor_conta_sopa_chamar_joice` | `else` |
| 586 | `sopa_apresenta_lia` | `if not lia_joice_apresentadas` |
| 602 | `favor_conta_sopa_caminho` | `if favor_historia_valor("conta_sopa", "convite_joice") == "vago"` |
| 604 | `favor_conta_sopa_caminho` | `elif sopa_com_joice("preparar")` |
| 606 | `favor_conta_sopa_caminho` | `else` |
| 629 | `favor_conta_sopa_conferir` | `if joice_conhece()` |
| 638 | `favor_conta_sopa_conferir` | `if favor_historia_valor("conta_sopa", "pagou") == "cobro"` |
| 640 | `favor_conta_sopa_conferir` | `elif favor_historia_valor("conta_sopa", "pagou") == "sim"` |
| 642 | `favor_conta_sopa_conferir` | `elif favor_historia_valor("conta_sopa", "pagou") == "depois"` |
| 651 | `favor_conta_sopa_conferir` | `if sopa_joice_aqui` |
| 653 | `favor_conta_sopa_conferir` | `if not guto_conhece_joice()` |
| 658 | `favor_conta_sopa_conferir` | `if sopa_com_joice("preparar")` |
| 660 | `favor_conta_sopa_conferir` | `else` |
| 662 | `favor_conta_sopa_conferir` | `if sopa_com_joice("preparar")` |
| 693 | `favor_conta_sopa_conferir` | `if sopa_joice_aqui` |
| 695 | `favor_conta_sopa_conferir` | `else` |
| 704 | `favor_conta_sopa_conferir` | `if sopa_joice_aqui` |
| 713 | `favor_conta_sopa_conferir` | `else` |
| 728 | `favor_conta_sopa_conferir` | `if not _return` |
| 766 | `favor_conta_sopa_regras` | `if sopa_com_joice()` |
| 771 | `favor_conta_sopa_regras` | `if sopa_joice_aqui` |
| 775 | `favor_conta_sopa_regras` | `if sopa_joice_aqui` |
| 777 | `favor_conta_sopa_regras` | `else` |
| 780 | `favor_conta_sopa_regras` | `if favor_historia_valor("conta_sopa", "sopa") == "ervilha"` |
| 782 | `favor_conta_sopa_regras` | `elif favor_historia_valor("conta_sopa", "sopa") == "abobora"` |
| 784 | `favor_conta_sopa_regras` | `elif favor_historia_valor("conta_sopa", "sopa") == "queijo"` |
| 786 | `favor_conta_sopa_regras` | `else` |
| 801 | `favor_conta_sopa_regras` | `if sopa_joice_aqui` |
| 805 | `favor_conta_sopa_regras` | `else` |
| 824 | `favor_conta_sopa_regras` | `if sopa_joice_aqui` |
| 843 | `favor_conta_sopa_regras` | `if sopa_joice_aqui` |
| 855 | `favor_conta_sopa_regras` | `else` |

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
| 500 | `show favor_lia neutral at sopa_lugar("rafa")` |
| 546 | `show joice portrait at retrato_remoto` |
| 560 | `show joice portrait at retrato_remoto` |
| 597 | `show joice campus_neutral at planos_pessoa(1130, 1240, 0.78)` |
| 615 | `show joice campus_laugh at planos_pessoa(1130, 1240, 0.78)` |
| 631 | `show favor_guto explicando at g1_pe(620, 0.80)` |
| 632 | `show npc_roommate neutral at g1_pe(1120, 0.57)` |
| 644 | `show favor_guto reacao at g1_pe(620, 0.80)` |
| 723 | `$ rw_audio_direct("climax")` |
| 738 | `$ rw_audio_direct("calma")` |
| 769 | `show favor_guto alternativo_neutral at g1_pe(1270, 0.62)` |
| 770 | `show favor_lia alternativo_neutral at g1_pe(1640, 0.58)` |
| 772 | `show joice campus_neutral at g1_pe(870, 0.74)` |
| 789 | `show favor_guto alternativo_explicando at g1_pe(1270, 0.62)` |
| 802 | `show joice campus_thinking at g1_pe(870, 0.74)` |
| 806 | `show favor_lia alternativo_reacao at g1_pe(1640, 0.58)` |
| 814 | `show favor_guto alternativo_reacao at g1_pe(1270, 0.62)` |
| 819 | `show favor_lia alternativo_explicando at g1_pe(1640, 0.58)` |
| 822 | `show favor_guto alternativo_neutral at g1_pe(1270, 0.62)` |
| 823 | `show favor_lia alternativo_neutral at g1_pe(1640, 0.58)` |
| 825 | `show joice campus_neutral at g1_pe(870, 0.74)` |
| 836 | `show favor_guto alternativo_explicando at g1_pe(1270, 0.62)` |
| 838 | `show favor_guto alternativo_neutral at g1_pe(1270, 0.62)` |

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
| 479 | `favor_conta_sopa_procurar` | `call convivencia_trocar_contato("favor_lia") from _favor_conta_sopa_contato_lia` |
| 529 | `favor_conta_sopa_chamar` | `call favor_conta_sopa_chamar_joice from _favor_conta_sopa_chamar_joice` |
| 545 | `favor_conta_sopa_chamar_joice` | `call mensagem_recebida_entrada("joice") from _favor_conta_sopa_mensagem_vago` |
| 559 | `favor_conta_sopa_chamar_joice` | `call mensagem_recebida_entrada("joice") from _favor_conta_sopa_mensagem` |
| 581 | `favor_conta_sopa_chamar_joice` | `call sopa_apresenta_lia from _favor_conta_sopa_apresenta_lia` |
| 630 | `favor_conta_sopa_conferir` | `call favor_conta_sopa_caminho from _favor_conta_sopa_caminho` |
| 657 | `favor_conta_sopa_conferir` | `call sopa_apresenta_lia from _favor_conta_sopa_apresenta_lia_retorno` |
| 724 | `favor_conta_sopa_conferir` | `call screen sopa_quebrar(_("Quebrar a planilha"), opcoes=[(True, _("Testar os três jeitos"), "")])` |
| 757 | `favor_conta_sopa_conferir` | `call favor_historia_presente("conta_sopa", "guto_conta_lapis", _("Guto entrega uma cópia da conta feita a lápis, com o 60 sublinhado duas vezes. No canto há uma mancha de sopa. Atrás, escreveu: prova de que não era o queijo.")) from _favor_conta_sopa_presente` |
| 758 | `favor_conta_sopa_conferir` | `call favor_historia_acesso("conta_sopa", _("Ele quer escrever a regra de quem falta e pergunta se você passaria na cozinha outro dia. A conta já fecha sem isso.")) from _favor_conta_sopa_acesso` |

</details>

<!-- story-docs:end -->
