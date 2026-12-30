# Mostra dos três minutos

**História opcional implementada nas três rotas.** Identificador: `mostra`.

Helena organiza uma mostra de tentativas. O jogador prepara três cartões sobre um empréstimo ficcional de guarda-chuvas e escolhe como explicar somente as retiradas observadas. A devolução em outra sala permanece pergunta aberta.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `preparar` · Preparar os três cartões | 3 | `predio_projeto` | 30 min | +0 |
| `evento` · Participar da mostra | 4 | `aceleradora` | 60 min | -1 |
| `retorno` · A pergunta que sobrou | 5–8 | `predio_projeto` | 15 min | +0 |
| `continuidade` · Visita de montagem com Helena | 6–8 | `aceleradora` | 20 min | +0 |

Custos são da atividade; o trajeto é separado. Janelas não dispensam ordem, presença, tempo e energia disponíveis. Em regra há espera de uma semana entre etapas. As exceções e o contrato comum estão no [guia dos favores](README.md).

## Acontecimentos, escolhas e desfecho

Escolher apresentação ou montagem; ordem dos cartões; crédito coletivo com contribuição do jogador ou nomes ainda pendentes; apresentação em mesa, seta ampliada ou dupla com Helena. O formato muda a recordação do mural.

A contribuição é confirmada no evento (`contribuicao_confirmada`). O retorno discute ou guarda a pergunta; os presentes são recusáveis. A visita de montagem é reservada separadamente e não decorre do passe sozinho.

## Elenco, encenação e recursos

**Pessoas e animais:** Helena Duarte; grupo da optativa e visitantes.

**Salas:** campus_sala; cidade_oficina (Maré). O fundo efetivo depende de hora, sala e estado do mundo; consultar as tabelas em [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e a seleção em [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy).

**CGs chamadas nesta história:** `favor_mostra`. Consulte [game/data/cgs.rpy](../../../game/data/cgs.rpy) para arquivos, variantes e condições de apresentação.

**Direção sonora:** campus / estudo; cidade / apresentação, conforme contexto. As chamadas literais de música no roteiro não representam toda a mixagem: [game/logic/audio_local.rpy](../../../game/logic/audio_local.rpy) seleciona contexto de lugar, atividade e personagem usando [game/data/audio_local.json](../../../game/data/audio_local.json). Aceite, conclusão e objetos têm feedback próprio.

### Objetos e documentos

| ID | Objeto | Regra de posse |
|---|---|---|
| `cartoes_mostra` | Três cartões da mostra | presente ou produção própria; só entra ao receber |
| `passe_colaborador` | Passe da edição da mostra | presente ou produção própria; só entra ao receber |

A tabela é o conjunto de objetos possíveis; uma partida recebe somente os compatíveis com escolhas e eventos realizados. Nenhum presente é concedido por abrir o notebook.

## Fontes do roteiro

- [game/story/favores/01_mostra.rpy](../../../game/story/favores/01_mostra.rpy)
- [game/data/favores_historias.rpy](../../../game/data/favores_historias.rpy) · títulos, etapas, custos e objetos.
- [game/logic/favores.rpy](../../../game/logic/favores.rpy) · escolhas, etapas, posse e conclusão.
- [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy) · agenda, bloqueios, viagens e aparência.
- [game/tests](../../../game/tests) e [tools/test_favores_integracao.py](../../../tools/test_favores_integracao.py) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/01_mostra.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `favor_historia_mostra_cena` · `if etapa == "preparar"` · linha 31 | Apresentar uma tentativa com o exemplo da optativa | `favor_escolher("mostra", "papel", "apresentar")` |
| `favor_historia_mostra_cena` · `if etapa == "preparar"` · linha 34 | Ajudar a montar a mesa do grupo | `favor_escolher("mostra", "papel", "montagem")` |
| `favor_historia_mostra_cena` · `if etapa == "preparar"` · linha 55 | Usar crédito coletivo e identificar minha montagem | `favor_escolher("mostra", "credito", "grupo_optativa_montagem")` |
| `favor_historia_mostra_cena` · `if etapa == "preparar"` · linha 57 | Pedir confirmação dos nomes. Manter coletivo enquanto isso | `favor_escolher("mostra", "credito", "coletivo_nomes_pendentes")` |
| `favor_historia_mostra_cena` · `elif etapa == "evento"` · linha 109 | Aí alguém precisa anotar em qual | Resposta: "Visitante" "Então falta um lugar pra escrever a sala." |
| `favor_historia_mostra_cena` · `elif etapa == "evento"` · linha 111 | Por enquanto, só nesta | Resposta: "Visitante" "Isso podia tá no cartaz. Eu ia errar." |
| `favor_historia_mostra_cena` · `elif etapa == "retorno"` · linha 147 | Perguntar onde seria registrada a devolução em outra sala | `favor_escolher("mostra", "retorno_pergunta", "conversada")` |
| `favor_historia_mostra_cena` · `elif etapa == "retorno"` · linha 150 | Guardar como pergunta em aberto | `favor_escolher("mostra", "retorno_pergunta", "guardada")` |
| `favor_historia_mostra_cena` · `elif etapa == "continuidade"` · linha 186 | Ajudar a posicionar os cartões | `g1_tira_gente()`; `cam25_sai(0)`; `favor_pose("helena", "retorno_thinking", 610, 0.74)`; `mostra_cartoes_mostrar()` |
| `favor_historia_mostra_cena` · `elif etapa == "continuidade"` · linha 194 | Observar a leitura da entrada | Resposta: "{i}Você fica na porta e conta o que consegue ler. Helena ajusta a base.{/i}" |

</details>

<details>
<summary>Opções confirmáveis nas folhas interativas</summary>

A seleção apenas apresenta a prévia; o botão de confirmação devolve o valor ao roteiro. Fechar a folha devolve `False` e pode deixar a etapa incompleta.

| Linha | Valor | Escolha | Prévia / consequência descrita |
|---|---|---|---|
| 85 | `mesa` | Chamar para a mesa | As pessoas próximas examinam os cartões. Quem ficar ao fundo recebe uma versão ampliada depois. |
| 85 | `seta` | Desenhar um percurso grande | Uma seta mostra a retirada. O segundo exemplo permanece na mesa, fora da fala. |
| 85 | `dupla` | Dividir a demonstração com Helena | Helena mostra a retirada. Você explica o que falta e mantém o crédito do grupo. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 15 | `favor_historia_mostra_cena` | `if etapa == "preparar"` |
| 27 | `favor_historia_mostra_cena` | `if not _return` |
| 38 | `favor_historia_mostra_cena` | `if _return is False` |
| 42 | `favor_historia_mostra_cena` | `if _return == "problema"` |
| 44 | `favor_historia_mostra_cena` | `elif _return == "tentativa"` |
| 46 | `favor_historia_mostra_cena` | `else` |
| 61 | `favor_historia_mostra_cena` | `elif etapa == "evento"` |
| 86 | `favor_historia_mostra_cena` | `if _return is False` |
| 91 | `favor_historia_mostra_cena` | `if _return == "mesa"` |
| 94 | `favor_historia_mostra_cena` | `elif _return == "seta"` |
| 98 | `favor_historia_mostra_cena` | `else` |
| 106 | `favor_historia_mostra_cena` | `if favor_historia_valor("mostra", "formato") != "mesa"` |
| 119 | `favor_historia_mostra_cena` | `if favor_historia_valor("mostra", "formato") == "mesa"` |
| 121 | `favor_historia_mostra_cena` | `elif favor_historia_valor("mostra", "formato") == "seta"` |
| 123 | `favor_historia_mostra_cena` | `else` |
| 125 | `favor_historia_mostra_cena` | `if favor_historia_valor("mostra", "papel") == "apresentar"` |
| 127 | `favor_historia_mostra_cena` | `else` |
| 134 | `favor_historia_mostra_cena` | `elif etapa == "retorno"` |
| 154 | `favor_historia_mostra_cena` | `if favor_historia_valor("mostra", "formato") == "seta"` |
| 156 | `favor_historia_mostra_cena` | `elif favor_historia_valor("mostra", "formato") == "mesa"` |
| 158 | `favor_historia_mostra_cena` | `elif favor_historia_valor("mostra", "formato") == "dupla"` |
| 160 | `favor_historia_mostra_cena` | `else` |
| 163 | `favor_historia_mostra_cena` | `if favor_historia_valor("mostra", "credito") == "coletivo_nomes_pendentes"` |
| 165 | `favor_historia_mostra_cena` | `elif favor_historia_valor("mostra", "credito") == "grupo_optativa_montagem"` |
| 171 | `favor_historia_mostra_cena` | `elif etapa == "continuidade"` |
| 179 | `favor_historia_mostra_cena` | `if favor_historia_valor("mostra", "presente_cartoes_mostra") is False` |
| 181 | `favor_historia_mostra_cena` | `else` |
| 197 | `favor_historia_mostra_cena` | `if favor_historia_valor("mostra", "ordem") == "tentativa"` |
| 199 | `favor_historia_mostra_cena` | `elif favor_historia_valor("mostra", "ordem") == "resultado"` |
| 201 | `favor_historia_mostra_cena` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 64 | `scene bg mostra_auditorio` |
| 74 | `scene bg mostra_palco` |
| 100 | `$ cg_mostrar("favor_mostra")` |
| 174 | `scene bg mostra_auditorio` |
| 189 | `scene bg mostra_palco` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 5 | `favor_historia_mostra` | `call favor_historia_mostra_cena(etapa) from _favor_historia_mostra_cena` |
| 24 | `favor_historia_mostra_cena` | `call convivencia_trocar_contato("favor_helena")` |
| 26 | `favor_historia_mostra_cena` | `call favor_historia_convite("mostra")` |
| 37 | `favor_historia_mostra_cena` | `call screen mostra_mesa_cartoes(_("Os três cartões"), [(_("Problema"), _("As pessoas não sabem quais guarda-chuvas estão livres na sala de estudo.")), (_("Tentativa"), _("Etiquetas no suporte indicam o que pode ser retirado.")), (_("Resultado observado"), _("Duas pessoas encontraram um guarda-chuva. A devolução ainda não foi observada."))], [("problema", _("Começar pelo problema"), _("Problema → etiquetas → duas retiradas; devolução em aberto.")), ("tentativa", _("Começar pelas etiquetas"), _("Etiquetas → explicar o empréstimo → duas retiradas; devolução em aberto.")), ("resultado", _("Começar pelo resultado"), _("Duas retiradas → explicar o problema → mostrar a tentativa. Duas de quantas? Pergunta ainda aberta."))], origem=_("Exemplo ficcional da optativa · montagem local"), imagem=favor_historia_asset("cartoes_mostra"))` |
| 80 | `favor_historia_mostra_cena` | `call convivencia_trocar_contato("favor_helena")` |
| 85 | `favor_historia_mostra_cena` | `call screen favor_folha(_("O que podemos afirmar"), [(_("Promessa corrigida"), _("Observamos duas retiradas. A devolução ainda é uma pergunta.")), (_("Crédito"), _("Exemplo do grupo da optativa. Os nomes ainda estão por confirmar; vale o crédito coletivo.") if favor_historia_valor("mostra", "credito") == "coletivo_nomes_pendentes" else _("Exemplo do grupo da optativa; apresentação e montagem identificadas separadamente."))], [("mesa", _("Chamar para a mesa"), _("As pessoas próximas examinam os cartões. Quem ficar ao fundo recebe uma versão ampliada depois.")), ("seta", _("Desenhar um percurso grande"), _("Uma seta mostra a retirada. O segundo exemplo permanece na mesa, fora da fala.")), ("dupla", _("Dividir a demonstração com Helena"), _("Helena mostra a retirada. Você explica o que falta e mantém o crédito do grupo."))], origem=_("Mostra dos três minutos · formato da participação"))` |
| 132 | `favor_historia_mostra_cena` | `call favor_historia_presente("mostra", "cartoes_mostra", _("Helena devolve os três cartões que vocês realmente usaram. Você quer guardar?"))` |
| 133 | `favor_historia_mostra_cena` | `call favor_historia_presente("mostra", "passe_colaborador", _("Ela oferece um passe de colaborador desta edição. Uma visita aos bastidores ainda precisa de horário e vaga."))` |
| 144 | `favor_historia_mostra_cena` | `call convivencia_trocar_contato("favor_helena")` |
| 169 | `favor_historia_mostra_cena` | `call favor_historia_acesso("mostra", _("Helena oferece uma visita acompanhada de vinte minutos à próxima montagem. A reserva depende da agenda; o passe sozinho não abre a área."))` |
| 183 | `favor_historia_mostra_cena` | `call convivencia_trocar_contato("favor_helena")` |

</details>

<!-- story-docs:end -->
