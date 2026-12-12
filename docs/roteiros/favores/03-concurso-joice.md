# Bonita quando se move

**História opcional implementada nas três rotas.** Identificador: `concurso_joice`.

Joice quer uma peça que funcione ao sentar, andar e alcançar. O protagonista ajuda a observar, mas autoria, simplificação e destino da apresentação continuam com ela.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `preparar` · Observar a peça em movimento | 4–5 | `mercado` | 45 min | -1 |
| `confirmar` · Combinar a apresentação após a revisão | 6 | `predio_projeto` | 15 min | +0 |
| `evento` · Acompanhar a apresentação de Joice | 7 | `mercado` | 60 min | -1 |
| `retorno` · O que fica na pasta | 8 | `predio_projeto` | 15 min | +0 |
| `continuidade` · Experimentar um retalho com Joice | 8 | `mercado` | 30 min | -1 |
| `relato` · alternativa a comparecer ao evento | 8 | `predio_projeto` | 15 min | +0 |

Custos são da atividade; o trajeto é separado. Janelas não dispensam ordem, presença, tempo e energia disponíveis. Em regra há espera de uma semana entre etapas. As exceções e o contrato comum estão no [guia dos favores](README.md).

## Acontecimentos, escolhas e desfecho

Repetir movimento ou ouvir o relato; escolher o registro da observação; modalidade de apresentação; comparecer ao evento ou receber relato posterior. Não há prêmio automático e a mostra aberta não tem classificação de júri.

O aceite da semana 3 é só o começo. Preparar na 4–5, conversar com Joice na 6 e confirmar o plano. O retorno da semana 8 aceita presença no evento da 7 ou relato recebido na 8; só então conclui `observacao_e_retorno_apresentacao`.

## Elenco, encenação e recursos

**Pessoas e animais:** Joice.

**Salas:** favor_mercado_atelie; campus_sala; favor_mercado_salao. O fundo efetivo depende de hora, sala e estado do mundo; consultar as tabelas em [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e a seleção em [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy).

**CGs chamadas nesta história:** `j3`. Consulte [game/data/cgs.rpy](../../../game/data/cgs.rpy) para arquivos, variantes e condições de apresentação.

**Direção sonora:** Joice; oficina / criação; apresentação. As chamadas literais de música no roteiro não representam toda a mixagem: [game/logic/audio_local.rpy](../../../game/logic/audio_local.rpy) seleciona contexto de lugar, atividade e personagem usando [game/data/audio_local.json](../../../game/data/audio_local.json). Aceite, conclusão e objetos têm feedback próprio.

### Objetos e documentos

| ID | Objeto | Regra de posse |
|---|---|---|
| `amostra_tecido` | Amostra da peça de Joice | presente ou produção própria; só entra ao receber |

A tabela é o conjunto de objetos possíveis; uma partida recebe somente os compatíveis com escolhas e eventos realizados. Nenhum presente é concedido por abrir o notebook.

## Fontes do roteiro

- [game/story/favores/03_concurso_joice.rpy](../../../game/story/favores/03_concurso_joice.rpy)
- [game/data/favores_historias.rpy](../../../game/data/favores_historias.rpy) · títulos, etapas, custos e objetos.
- [game/logic/favores.rpy](../../../game/logic/favores.rpy) · escolhas, etapas, posse e conclusão.
- [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy) · agenda, bloqueios, viagens e aparência.
- [game/tests](../../../game/tests) e [tools/test_favores_integracao.py](../../../tools/test_favores_integracao.py) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/03_concurso_joice.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `favor_historia_concurso_joice_cena` · `if etapa == "preparar"; if _return == "esconder"` · linha 47 | Pedir uma repetição confortável e encerrar | `favor_escolher("concurso_joice", "observacao", "repetir")` |
| `favor_historia_concurso_joice_cena` · `if etapa == "preparar"; if _return == "esconder"` · linha 51 | Parar e guardar o relato | `favor_escolher("concurso_joice", "observacao", "relato")` |

</details>

<details>
<summary>Opções confirmáveis nas folhas interativas</summary>

A seleção apenas apresenta a prévia; o botão de confirmação devolve o valor ao roteiro. Fechar a folha devolve `False` e pode deixar a etapa incompleta.

| Linha | Valor | Escolha | Prévia / consequência descrita |
|---|---|---|---|
| 39 | `repetir` | Pedir uma repetição, se estiver confortável | Nina aceita repetir uma vez, devagar, e depois tirar a peça. Anotar esse movimento apenas. |
| 39 | `relato` | Parar e comparar com a peça fora do corpo | Guardar o relato e apontar o desenho. Nenhuma nova prova é atribuída a Nina. |
| 39 | `esconder` | Sugerir esconder essa área na foto | Uma mudança de ângulo não altera a tensão da costura. Conversar com Joice antes de decidir. |
| 66 | `acabada` | Sugerir uma versão menor e acabada | Competir com menos acessórios; mostrar caminhar e sentar. Menos variedade, mais acabamento. |
| 66 | `prototipo` | Sugerir o protótipo com limites declarados | Estudo em desenvolvimento. O processo fica visível; o acabamento ainda pesa na avaliação. |
| 66 | `aberta` | Sugerir a mostra sem julgamento | Retirar a modalidade competitiva dentro do prazo. Sem júri; mais tempo de conversa. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 16 | `favor_historia_concurso_joice_cena` | `if etapa == "evento"` |
| 18 | `favor_historia_concurso_joice_cena` | `else` |
| 20 | `favor_historia_concurso_joice_cena` | `if etapa == "preparar"` |
| 24 | `favor_historia_concurso_joice_cena` | `if not _return` |
| 40 | `favor_historia_concurso_joice_cena` | `if _return is False` |
| 44 | `favor_historia_concurso_joice_cena` | `if _return == "esconder"` |
| 55 | `favor_historia_concurso_joice_cena` | `else` |
| 63 | `favor_historia_concurso_joice_cena` | `elif etapa == "confirmar"` |
| 67 | `favor_historia_concurso_joice_cena` | `if _return is False` |
| 76 | `favor_historia_concurso_joice_cena` | `elif etapa == "evento"` |
| 81 | `favor_historia_concurso_joice_cena` | `if favor_historia_valor("concurso_joice", "modalidade") == "acabada"` |
| 83 | `favor_historia_concurso_joice_cena` | `if favor_historia_valor("concurso_joice", "observacao") == "repetir"` |
| 85 | `favor_historia_concurso_joice_cena` | `elif favor_historia_valor("concurso_joice", "observacao") == "relato"` |
| 87 | `favor_historia_concurso_joice_cena` | `else` |
| 92 | `favor_historia_concurso_joice_cena` | `elif favor_historia_valor("concurso_joice", "modalidade") == "prototipo"` |
| 98 | `favor_historia_concurso_joice_cena` | `else` |
| 103 | `favor_historia_concurso_joice_cena` | `if favor_historia_valor("concurso_joice", "observacao") == "repetir"` |
| 105 | `favor_historia_concurso_joice_cena` | `elif favor_historia_valor("concurso_joice", "observacao") == "relato"` |
| 110 | `favor_historia_concurso_joice_cena` | `elif etapa == "relato"` |
| 113 | `favor_historia_concurso_joice_cena` | `if favor_historia_valor("concurso_joice", "modalidade") == "acabada"` |
| 115 | `favor_historia_concurso_joice_cena` | `elif favor_historia_valor("concurso_joice", "modalidade") == "prototipo"` |
| 117 | `favor_historia_concurso_joice_cena` | `elif favor_historia_valor("concurso_joice", "modalidade") == "aberta"` |
| 123 | `favor_historia_concurso_joice_cena` | `elif etapa == "retorno"` |
| 125 | `favor_historia_concurso_joice_cena` | `if favor_historia_valor("concurso_joice", "modalidade") == "aberta"` |
| 127 | `favor_historia_concurso_joice_cena` | `else` |
| 135 | `favor_historia_concurso_joice_cena` | `elif etapa == "continuidade"` |
| 147 | `favor_historia_concurso_joice_cena` | `if favor_historia_valor("concurso_joice", "observacao") == "repetir"` |
| 149 | `favor_historia_concurso_joice_cena` | `elif favor_historia_valor("concurso_joice", "observacao") == "relato"` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `$ localidades_conteudo_limpar()` |
| 17 | `show expression favor_joice_imagem("neutral") as joice at right_zoom` |
| 19 | `show expression favor_joice_imagem("thinking") as joice at right_zoom` |
| 27 | `$ localidades_conteudo_limpar()` |
| 30 | `show favor_nina neutral at favor_corpo_atelie` |
| 36 | `show favor_nina explicando at favor_corpo_atelie` |
| 38 | `show favor_nina neutral at favor_corpo_atelie` |
| 42 | `$ localidades_conteudo_limpar()` |
| 49 | `show favor_nina reacao at favor_corpo_atelie` |
| 53 | `show favor_nina reacao at favor_corpo_atelie` |
| 57 | `show favor_nina reacao at favor_corpo_atelie` |
| 65 | `$ localidades_conteudo_mostrar("atelie", "confirmar")` |
| 69 | `$ localidades_conteudo_limpar()` |
| 77 | `$ cg_mostrar("j3")` |
| 136 | `show favor_nina alternativo_neutral at favor_corpo_atelie` |
| 141 | `show favor_nina alternativo_explicando at favor_corpo_atelie` |
| 143 | `$ localidades_conteudo_mostrar("atelie", "continuidade")` |
| 144 | `show favor_nina alternativo_reacao at favor_corpo_atelie` |
| 154 | `$ localidades_conteudo_limpar()` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 7 | `favor_historia_concurso_joice` | `call favor_historia_concurso_joice_cena(etapa) from _favor_historia_concurso_joice_cena` |
| 23 | `favor_historia_concurso_joice_cena` | `call favor_historia_convite("concurso_joice")` |
| 32 | `favor_historia_concurso_joice_cena` | `call convivencia_trocar_contato("favor_nina")` |
| 39 | `favor_historia_concurso_joice_cena` | `call screen favor_folha(_("A cadeira entra no desenho"), [(_("Desenho antigo"), _("O recorte que Joice quer preservar atravessa a área apontada por Nina.")), (_("Costura marcada"), _("Nina relatou tensão ao levantar o braço. A careta sozinha não explica o que sentiu.")), (_("Cadeira"), _("O caimento muda ao sentar. A pessoa pode parar a observação a qualquer momento."))], [("repetir", _("Pedir uma repetição, se estiver confortável"), _("Nina aceita repetir uma vez, devagar, e depois tirar a peça. Anotar esse movimento apenas.")), ("relato", _("Parar e comparar com a peça fora do corpo"), _("Guardar o relato e apontar o desenho. Nenhuma nova prova é atribuída a Nina.")), ("esconder", _("Sugerir esconder essa área na foto"), _("Uma mudança de ângulo não altera a tensão da costura. Conversar com Joice antes de decidir."))], origem=_("Observação da mesma peça da semana 3"), imagem=favor_historia_asset("peca_cadeira"))` |
| 66 | `favor_historia_concurso_joice_cena` | `call screen favor_folha(_("Ficha do Mercado das Oficinas"), [(_("Peça autoral em estudo"), _("Protótipos aceitos com limites declarados. A inscrição não exige uma coleção pronta.")), (_("Depois da revisão"), _("O recorte removido não volta para nenhuma modalidade. Evento na semana 7; escolha confirmada com Joice."))], [("acabada", _("Sugerir uma versão menor e acabada"), _("Competir com menos acessórios; mostrar caminhar e sentar. Menos variedade, mais acabamento.")), ("prototipo", _("Sugerir o protótipo com limites declarados"), _("Estudo em desenvolvimento. O processo fica visível; o acabamento ainda pesa na avaliação.")), ("aberta", _("Sugerir a mostra sem julgamento"), _("Retirar a modalidade competitiva dentro do prazo. Sem júri; mais tempo de conversa."))], origem=_("Autoria e decisão final de Joice"), imagem=favor_historia_asset("ficha_regulamento", "artefatos"))` |
| 133 | `favor_historia_concurso_joice_cena` | `call favor_historia_presente("concurso_joice", "amostra_tecido", _("Joice oferece uma amostra do tecido realmente usado, presa à cópia do recorte simplificado. A peça inteira continua com ela."))` |
| 134 | `favor_historia_concurso_joice_cena` | `call favor_historia_acesso("concurso_joice", _("Joice pode consultar uma mesa no ateliê para experimentar um retalho. Só haverá visita se houver janela e autorização até o fim da semana 8."))` |
| 138 | `favor_historia_concurso_joice_cena` | `call convivencia_trocar_contato("favor_nina")` |

</details>

<!-- story-docs:end -->
