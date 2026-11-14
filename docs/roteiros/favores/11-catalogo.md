# O catálogo que ficou grande demais

**História opcional implementada nas três rotas.** Identificador: `catalogo`.

Sérgio precisa de uma apresentação menor que consiga manter depois. O catálogo não pode esconder riscos nem continuar exibindo produto desatualizado como disponível.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `preparar` · Revisar o catálogo com Sérgio | 3–7 | `galeria` | 45 min | -1 |
| `retorno` · Conferir a atualização de Sérgio | 4–8 | `galeria` | 15 min | +0 |
| `continuidade` · Usar a bancada acompanhada | 5–8 | `galeria` | 30 min | -1 |

Custos são da atividade; o trajeto é separado. Janelas não dispensam ordem, presença, tempo e energia disponíveis. Em regra há espera de uma semana entre etapas. As exceções e o contrato comum estão no [guia dos favores](README.md).

## Acontecimentos, escolhas e desfecho

Escolher formato e manutenção por lista ou cartão; confirmar revisão e tratar risco visível ou detalhe pendente; no retorno, conferir a atualização feita por Sérgio. A bancada permite comparar peças ou anotar.

Conclui só após revisão e primeira atualização (`revisao_e_primeira_atualizacao`). A folha anotada é documento; o acesso à bancada requer visita acompanhada.

## Elenco, encenação e recursos

**Pessoas e animais:** Sérgio.

**Salas:** favor_galeria_balcao; favor_galeria_bancada. O fundo efetivo depende de hora, sala e estado do mundo; consultar as tabelas em [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e a seleção em [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy).

**CGs chamadas nesta história:** `favor_catalogo`. Consulte [game/data/cgs.rpy](../../../game/data/cgs.rpy) para arquivos, variantes e condições de apresentação.

**Direção sonora:** galeria / trabalho manual. As chamadas literais de música no roteiro não representam toda a mixagem: [game/logic/audio_local.rpy](../../../game/logic/audio_local.rpy) seleciona contexto de lugar, atividade e personagem usando [game/data/audio_local.json](../../../game/data/audio_local.json). Aceite, conclusão e objetos têm feedback próprio.

### Objetos e documentos

| ID | Objeto | Regra de posse |
|---|---|---|
| `sergio_folha_catalogo` | Catálogo anotado de Sérgio | registro consultável; depende do acontecimento |

A tabela é o conjunto de objetos possíveis; uma partida recebe somente os compatíveis com escolhas e eventos realizados. Nenhum presente é concedido por abrir o notebook.

## Fontes do roteiro

- [game/story/favores/11_catalogo.rpy](../../../game/story/favores/11_catalogo.rpy)
- [game/data/favores_historias.rpy](../../../game/data/favores_historias.rpy) · títulos, etapas, custos e objetos.
- [game/logic/favores.rpy](../../../game/logic/favores.rpy) · escolhas, etapas, posse e conclusão.
- [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy) · agenda, bloqueios, viagens e aparência.
- [game/tests](../../../game/tests) e [tools/test_favores_integracao.py](../../../tools/test_favores_integracao.py) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/11_catalogo.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `favor_historia_catalogo` · `if etapa == "preparar"` · linha 31 | Conferir uma lista curta no começo do expediente | `favor_escolher("catalogo", "manutencao", "lista")` |
| `favor_historia_catalogo` · `if etapa == "preparar"` · linha 33 | Atualizar o cartão quando a peça mudar de estado | `favor_escolher("catalogo", "manutencao", "cartao")` |
| `favor_historia_catalogo` · `if etapa == "preparar"` · linha 37 | Conferir estados e entregar a revisão a Sérgio | `favor_escolher("catalogo", "aprovado", True)`; `favor_retornar("catalogo", "preparar")` |
| `favor_historia_catalogo` · `if etapa == "preparar"` · linha 41 | Guardar apenas o rascunho | `return False` |
| `favor_historia_catalogo` · `elif etapa == "retorno"` · linha 65 | Usar Risco visível na tampa; ver foto | `favor_escolher("catalogo", "risco", "visivel")` |
| `favor_historia_catalogo` · `elif etapa == "retorno"` · linha 67 | Pedir foto mais próxima antes de mudar | `favor_escolher("catalogo", "risco", "detalhe_pendente")` |
| `favor_historia_catalogo` · `elif etapa == "continuidade"` · linha 80 | Comparar a abertura antes e depois | `favor_escolher("catalogo", "bancada", "comparacao")` |
| `favor_historia_catalogo` · `elif etapa == "continuidade"` · linha 82 | Anotar o que precisou ser alinhado | `favor_escolher("catalogo", "bancada", "anotacao")` |

</details>

<details>
<summary>Opções confirmáveis nas folhas interativas</summary>

A seleção apenas apresenta a prévia; o botão de confirmação devolve o valor ao roteiro. Fechar a folha devolve `False` e pode deixar a etapa incompleta.

| Linha | Valor | Escolha | Prévia / consequência descrita |
|---|---|---|---|
| 22 | `catalogo` | Abrir pelo que pode ser consultado agora | Caixa primeiro. Luminária em Reservados. Vaso no arquivo de reparos, sem convite de compra. |
| 22 | `vitrine` | Manter peças e histórias com estados ao lado | Peças únicas; consultar Sérgio. Disponível para consulta, reservada até sexta, exemplo já entregue. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 5 | `favor_historia_catalogo` | `if etapa == "preparar"` |
| 17 | `favor_historia_catalogo` | `if not _return` |
| 23 | `favor_historia_catalogo` | `if _return is False` |
| 26 | `favor_historia_catalogo` | `if _return == "catalogo"` |
| 28 | `favor_historia_catalogo` | `else` |
| 44 | `favor_historia_catalogo` | `elif etapa == "retorno"` |
| 50 | `favor_historia_catalogo` | `if favor_historia_valor("catalogo", "formato") == "catalogo"` |
| 52 | `favor_historia_catalogo` | `else` |
| 54 | `favor_historia_catalogo` | `if favor_historia_valor("catalogo", "manutencao") == "lista"` |
| 56 | `favor_historia_catalogo` | `else` |
| 75 | `favor_historia_catalogo` | `elif etapa == "continuidade"` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 58 | `$ cg_mostrar("favor_catalogo")` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 9 | `favor_historia_catalogo` | `call convivencia_trocar_contato("favor_sergio")` |
| 16 | `favor_historia_catalogo` | `call favor_historia_convite("catalogo")` |
| 20 | `favor_historia_catalogo` | `call screen favor_folha(_("Três objetos, três condições"), [(_("Luminária verde"), _("Reservada até sexta. Fio trocado por Rosa; cúpula original com marca visível.")), (_("Caixa de costura"), _("Disponível para consulta. Fecho reparado e risco visível na tampa.")), (_("Vaso azul"), _("Exemplo já entregue. A foto mostra um reparo feito; não uma peça em estoque."))], origem=_("Informações confirmadas por Sérgio"), imagem=favor_historia_asset("sergio_cartoes", "artefatos"))` |
| 22 | `favor_historia_catalogo` | `call screen favor_folha(_("Duas maneiras de abrir a loja"), [(_("Ações reais"), _("Caixa: perguntar sobre a peça. Luminária: perguntar sobre a reserva, sem guardar lugar. Vaso: conhecer o reparo."))], [("catalogo", _("Abrir pelo que pode ser consultado agora"), _("Caixa primeiro. Luminária em Reservados. Vaso no arquivo de reparos, sem convite de compra.")), ("vitrine", _("Manter peças e histórias com estados ao lado"), _("Peças únicas; consultar Sérgio. Disponível para consulta, reservada até sexta, exemplo já entregue."))], origem=_("Página local · sem checkout nem publicação"))` |
| 48 | `favor_historia_catalogo` | `call convivencia_trocar_contato("favor_sergio")` |
| 73 | `favor_historia_catalogo` | `call favor_historia_presente("catalogo", "sergio_folha_catalogo", _("Sérgio oferece uma folha dobrada com esta versão e notas de reparo. O papel conserva a data da revisão; não se atualiza sozinho."))` |
| 74 | `favor_historia_catalogo` | `call favor_historia_acesso("catalogo", _("Ele oferece trinta minutos na bancada de pequenos reparos, com ferramentas do local e acompanhamento dele."))` |
| 77 | `favor_historia_catalogo` | `call convivencia_trocar_contato("favor_sergio")` |

</details>

<!-- story-docs:end -->
