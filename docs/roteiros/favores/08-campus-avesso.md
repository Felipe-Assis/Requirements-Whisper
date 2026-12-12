# Campus pelo avesso

**História opcional implementada nas três rotas.** Identificador: `campus_avesso`.

Dois passeios geram uma série de três imagens. O que se olha, a ordem e o destino compõem a história, respeitando pessoas que atravessam o enquadramento.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `preparar` · Primeiro passeio de fotografias | 4–5 | `predio_projeto` | 30 min | +0 |
| `evento` · Segundo passeio de fotografias | 6 | `predio_projeto` | 30 min | +0 |
| `selecionar` · Montar e destinar a série | 6 | `predio_projeto` | 15 min | +0 |
| `retorno` · Três lugares ocupados | 7–8 | `predio_projeto` | 15 min | +0 |
| `continuidade` · Oficina de enquadramento | 8 | `predio_projeto` | 30 min | -1 |

Custos são da atividade; o trajeto é separado. Janelas não dispensam ordem, presença, tempo e energia disponíveis. Em regra há espera de uma semana entre etapas. As exceções e o contrato comum estão no [guia dos favores](README.md).

## Acontecimentos, escolhas e desfecho

Escolher direção; esperar um terceiro sair ou mudar ângulo; formar quadros de banco/corrimão/sala, silêncio/cadeiras/cartaz ou janelas/sombra/reflexo; ordenar; enviar ao concurso, expor no mural, guardar privado ou descartar.

Exige conhecer Joice. O segundo passeio e a seleção ocorrem na semana 6, podendo selecionar sem esperar nova semana. Conclui em `dois_passeios_e_destino`; descarte zera quadros e ordem. A câmera da oficina é empréstimo devolvido na mesma ocasião.

## Elenco, encenação e recursos

**Pessoas e animais:** Joice e participantes do campus.

**Salas:** campus_sala; passeios no campus. O fundo efetivo depende de hora, sala e estado do mundo; consultar as tabelas em [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e a seleção em [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy).

**CGs chamadas nesta história:** `favor_campus_avesso`. Consulte [game/data/cgs.rpy](../../../game/data/cgs.rpy) para arquivos, variantes e condições de apresentação.

**Direção sonora:** campus / estudo. As chamadas literais de música no roteiro não representam toda a mixagem: [game/logic/audio_local.rpy](../../../game/logic/audio_local.rpy) seleciona contexto de lugar, atividade e personagem usando [game/data/audio_local.json](../../../game/data/audio_local.json). Aceite, conclusão e objetos têm feedback próprio.

### Objetos e documentos

| ID | Objeto | Regra de posse |
|---|---|---|
| `campus_suporte_fotos` | Suporte de papel para três imagens | presente ou produção própria; só entra ao receber |
| `campus_camera` | Câmera da oficina do campus | tem dono e devolução; não é presente |

A tabela é o conjunto de objetos possíveis; uma partida recebe somente os compatíveis com escolhas e eventos realizados. Nenhum presente é concedido por abrir o notebook.

## Fontes do roteiro

- [game/story/favores/08_campus_avesso.rpy](../../../game/story/favores/08_campus_avesso.rpy)
- [game/data/favores_historias.rpy](../../../game/data/favores_historias.rpy) · títulos, etapas, custos e objetos.
- [game/logic/favores.rpy](../../../game/logic/favores.rpy) · escolhas, etapas, posse e conclusão.
- [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy) · agenda, bloqueios, viagens e aparência.
- [game/tests](../../../game/tests) e [tools/test_favores_integracao.py](../../../tools/test_favores_integracao.py) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/08_campus_avesso.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `favor_historia_campus_avesso_cena` · `if etapa == "preparar"` · linha 35 | Esperar a pessoa passar | `favor_escolher("campus_avesso", "terceiro", "esperar")` |
| `favor_historia_campus_avesso_cena` · `if etapa == "preparar"` · linha 38 | Mudar o ângulo antes de fotografar | `favor_escolher("campus_avesso", "terceiro", "angulo")` |
| `favor_historia_campus_avesso_cena` · `elif etapa == "selecionar"` · linha 92 | Concurso e exposição dentro do campus | `favor_escolher("campus_avesso", "destino", "concurso")` |
| `favor_historia_campus_avesso_cena` · `elif etapa == "selecionar"` · linha 96 | Mural do campus, sem concurso | `favor_escolher("campus_avesso", "destino", "mural")` |
| `favor_historia_campus_avesso_cena` · `elif etapa == "selecionar"` · linha 100 | Álbum privado, sem exposição | `favor_escolher("campus_avesso", "destino", "privado")` |
| `favor_historia_campus_avesso_cena` · `elif etapa == "selecionar"` · linha 104 | Descartar as imagens e guardar só a lembrança | `favor_escolher("campus_avesso", "destino", "descartado")`; `favor_escolher("campus_avesso", "quadros", ())`; `favor_escolher("campus_avesso", "ordem", ())` |
| `favor_historia_campus_avesso_cena` · `elif etapa == "retorno"; if favor_historia_valor("campus_avesso", "destino") in ("concurso", "mural")` · linha 127 | Manter a série exposta até o fim da mostra | `favor_escolher("campus_avesso", "exposta", True)` |
| `favor_historia_campus_avesso_cena` · `elif etapa == "retorno"; if favor_historia_valor("campus_avesso", "destino") in ("concurso", "mural")` · linha 130 | Retirar e conservar só o álbum privado autorizado | `favor_escolher("campus_avesso", "exposta", False)`; `favor_escolher("campus_avesso", "destino", "privado")` |

</details>

<details>
<summary>Opções confirmáveis nas folhas interativas</summary>

A seleção apenas apresenta a prévia; o botão de confirmação devolve o valor ao roteiro. Fechar a folha devolve `False` e pode deixar a etapa incompleta.

| Linha | Valor | Escolha | Prévia / consequência descrita |
|---|---|---|---|
| 27 | `lugar` | O banco visto entre as plantas | Um remendo aparece no assento. Alguém cuidou dele antes de você reparar. |
| 27 | `engracado` | A placa de silêncio e o carrinho | Placa enorme, carrinho refletido, nenhuma pessoa identificável. Parece uma fotografia que faz barulho. |
| 27 | `linhas` | As janelas e a persiana pela metade | Uma persiana interrompe a repetição. Mantê-la conta outra coisa sobre o lugar. |
| 165 | `respiro` | Comparar pelo espaço vazio | Você aponta quanto lugar sobra ao redor da cadeira. |
| 165 | `borda` | Comparar pelo corte | Você aponta o que passa a ficar fora da imagem. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 15 | `favor_historia_campus_avesso_cena` | `if etapa == "evento"` |
| 18 | `favor_historia_campus_avesso_cena` | `if etapa == "preparar"` |
| 23 | `favor_historia_campus_avesso_cena` | `if not _return` |
| 28 | `favor_historia_campus_avesso_cena` | `if _return is False` |
| 44 | `favor_historia_campus_avesso_cena` | `elif etapa == "evento"` |
| 49 | `favor_historia_campus_avesso_cena` | `if favor_historia_valor("campus_avesso", "direcao") == "lugar"` |
| 52 | `favor_historia_campus_avesso_cena` | `elif favor_historia_valor("campus_avesso", "direcao") == "engracado"` |
| 55 | `favor_historia_campus_avesso_cena` | `else` |
| 61 | `favor_historia_campus_avesso_cena` | `elif etapa == "selecionar"` |
| 64 | `favor_historia_campus_avesso_cena` | `if len(fh_quadros) != 3` |
| 78 | `favor_historia_campus_avesso_cena` | `if _return is False` |
| 112 | `favor_historia_campus_avesso_cena` | `elif etapa == "retorno"` |
| 113 | `favor_historia_campus_avesso_cena` | `if favor_historia_valor("campus_avesso", "destino") == "concurso"` |
| 115 | `favor_historia_campus_avesso_cena` | `elif favor_historia_valor("campus_avesso", "destino") == "mural" and len(favor_historia_valor("campus_avesso", "ordem", ())) == 3` |
| 119 | `favor_historia_campus_avesso_cena` | `elif favor_historia_valor("campus_avesso", "destino") == "mural"` |
| 121 | `favor_historia_campus_avesso_cena` | `elif favor_historia_valor("campus_avesso", "destino") == "privado"` |
| 123 | `favor_historia_campus_avesso_cena` | `else` |
| 125 | `favor_historia_campus_avesso_cena` | `if favor_historia_valor("campus_avesso", "destino") in ("concurso", "mural")` |
| 138 | `favor_historia_campus_avesso_cena` | `if fh_dest == "privado"` |
| 140 | `favor_historia_campus_avesso_cena` | `elif fh_dest in ("concurso", "mural") and fh_titulos` |
| 142 | `favor_historia_campus_avesso_cena` | `elif fh_dest in ("concurso", "mural")` |
| 144 | `favor_historia_campus_avesso_cena` | `else` |
| 149 | `favor_historia_campus_avesso_cena` | `elif etapa == "continuidade"` |
| 152 | `favor_historia_campus_avesso_cena` | `if not fh_camera` |
| 158 | `favor_historia_campus_avesso_cena` | `if fh_dest == "privado"` |
| 160 | `favor_historia_campus_avesso_cena` | `elif fh_dest in ("concurso", "mural")` |
| 162 | `favor_historia_campus_avesso_cena` | `else` |
| 166 | `favor_historia_campus_avesso_cena` | `if _return is not False` |
| 168 | `favor_historia_campus_avesso_cena` | `if _return == "respiro"` |
| 170 | `favor_historia_campus_avesso_cena` | `else` |
| 224 | `favor_historia_campus_avesso_cena` | `if not fotos` |
| 231 | `favor_historia_campus_avesso_cena` | `if foto and renpy.loadable(foto)` |
| 232 | `favor_historia_campus_avesso_cena` | `if tamanho` |
| 239 | `favor_historia_campus_avesso_cena` | `if tamanho` |
| 244 | `favor_historia_campus_avesso_cena` | `for peca in CAMPUS_DESENHO.get(quadro, ())` |
| 248 | `favor_historia_campus_avesso_cena` | `if giro` |
| 250 | `favor_historia_campus_avesso_cena` | `else` |
| 270 | `favor_historia_campus_avesso_cena` | `if 0 <= j < len(o)` |
| 301 | `favor_historia_campus_avesso_cena` | `for indice, quadro in enumerate(quadros[:3])` |
| 342 | `favor_historia_campus_avesso_cena` | `if mao is not None` |
| 344 | `favor_historia_campus_avesso_cena` | `for tecla, passo in (("K_LEFT", -1), ("K_KP4", -1), ("K_RIGHT", 1), ("K_KP6", 1))` |
| 346 | `favor_historia_campus_avesso_cena` | `else` |
| 350 | `favor_historia_campus_avesso_cena` | `for vaga, rotulo in enumerate((_("1 · abre a série"), _("2"), _("3 · fecha a série")))` |
| 358 | `favor_historia_campus_avesso_cena` | `for quadro in quadros` |
| 391 | `favor_historia_campus_avesso_cena` | `if na_mao` |
| 436 | `favor_historia_campus_avesso_cena` | `if mao is not None` |
| 438 | `favor_historia_campus_avesso_cena` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 16 | `show expression ("bg " + favor_bg_externo("favor_praca")) as bg` |
| 17 | `show expression favor_joice_imagem("neutral") as joice at campus_enquadramento()` |
| 68 | `$ cg_mostrar("favor_campus_avesso")` |
| 85 | `show expression favor_joice_imagem("positive") as joice at campus_enquadramento()` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 7 | `favor_historia_campus_avesso` | `call favor_historia_campus_avesso_cena(etapa) from _favor_historia_campus_avesso_cena` |
| 22 | `favor_historia_campus_avesso_cena` | `call favor_historia_convite("campus_avesso")` |
| 27 | `favor_historia_campus_avesso_cena` | `call screen favor_folha(_("A primeira borda"), [(_("Prévia, ainda sem foto"), _("Banco reparado, placa de silêncio e janelas do corredor. Escolha o que fez você parar."))] + [FAVOR_CAMPUS_QUADROS[q] for q in CAMPUS_PRIMEIRA_BORDA], [("lugar", _("O banco visto entre as plantas"), _("Um remendo aparece no assento. Alguém cuidou dele antes de você reparar.")), ("engracado", _("A placa de silêncio e o carrinho"), _("Placa enorme, carrinho refletido, nenhuma pessoa identificável. Parece uma fotografia que faz barulho.")), ("linhas", _("As janelas e a persiana pela metade"), _("Uma persiana interrompe a repetição. Mantê-la conta outra coisa sobre o lugar."))], origem=_("Primeiro passeio · não fotografar antes de confirmar"))` |
| 77 | `favor_historia_campus_avesso_cena` | `call screen campus_mesa_montagem(fh_quadros)` |
| 146 | `favor_historia_campus_avesso_cena` | `call favor_historia_presente("campus_avesso", "campus_suporte_fotos", fh_suporte)` |
| 147 | `favor_historia_campus_avesso_cena` | `call favor_historia_acesso("campus_avesso", _("Há uma oficina de enquadramento na semana 8: trinta minutos, uma câmera emprestada durante o encontro e devolvida antes de sair."))` |
| 165 | `favor_historia_campus_avesso_cena` | `call screen favor_folha(_("Uma cadeira, dois enquadramentos"), [(_("Com respiro"), _("A cadeira cabe inteira, cercada por espaço.")), (_("Na borda"), _("O encosto chega perto do limite. O lugar parece continuar fora da imagem."))], [("respiro", _("Comparar pelo espaço vazio"), _("Você aponta quanto lugar sobra ao redor da cadeira.")), ("borda", _("Comparar pelo corte"), _("Você aponta o que passa a ficar fora da imagem."))], origem=_("Câmera do campus · uso durante a oficina"))` |

</details>

<!-- story-docs:end -->
