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
| `favor_historia_concurso_joice_cena` · `if etapa == "preparar"; if _return == "esconder"` · linha 63 | Pedir uma repetição confortável e encerrar | `favor_escolher("concurso_joice", "observacao", "repetir")` |
| `favor_historia_concurso_joice_cena` · `if etapa == "preparar"; if _return == "esconder"` · linha 67 | Parar e guardar o relato | `favor_escolher("concurso_joice", "observacao", "relato")` |
| `favor_historia_concurso_joice_cena` · `elif etapa == "evento"` · linha 107 | Mostra a peça | Resposta: joice "Boa! Aí eles me perguntam e eu só respondo." |
| `favor_historia_concurso_joice_cena` · `elif etapa == "evento"` · linha 109 | Fala do que mudou | Resposta: joice "Então fica com o desenho antigo na mão. Se eu travar, você levanta ele." |
| `favor_historia_concurso_joice_cena` · `elif etapa == "evento"` · linha 111 | Respira primeiro | Resposta: joice "Nossa, isso eu tinha esquecido." |
| `favor_historia_concurso_joice_cena` · `elif etapa == "relato"` · linha 169 | O que falaram da peça | Resposta: joice "Vou contar sem enfeitar." |
| `favor_historia_concurso_joice_cena` · `elif etapa == "relato"` · linha 171 | Como você ficou | Resposta: joice "Tremi no começo. Depois me perguntaram da costura, e aí eu esqueci de tremer." |
| `favor_historia_concurso_joice_cena` · `elif etapa == "retorno"; if favor_historia_valor("concurso_joice", "presenca_evento")` · linha 193 | Que a barra não saiu do lugar | Resposta: joice "Não saiu mesmo! Eu fiquei olhando pra ela o tempo todo." |
| `favor_historia_concurso_joice_cena` · `elif etapa == "retorno"; if favor_historia_valor("concurso_joice", "presenca_evento")` · linha 195 | Que você falou depressa, mas bem | Resposta: joice "Depressa eu sei que foi. Mas esse ‘bem’ eu vou guardar." |
| `favor_historia_concurso_joice_cena` · `elif etapa == "retorno"; if favor_historia_valor("concurso_joice", "presenca_evento")` · linha 197 | Que ainda falta acabamento | Resposta: joice "Falta mesmo. Pelo menos agora eu sei onde." |
| `favor_historia_concurso_joice_cena` · `elif etapa == "retorno"; else` · linha 202 | Demoro para gostar | Resposta: joice "Ai, que alívio! Achei que era defeito meu." |
| `favor_historia_concurso_joice_cena` · `elif etapa == "retorno"; else` · linha 204 | Gosto logo e me arrependo depois | Resposta: joice "Comigo é ao contrário! Tirando a média, dá uma pessoa tranquila." |
| `favor_historia_concurso_joice_cena` · `elif etapa == "continuidade"` · linha 235 | A de cima | Resposta: favor_nina "Também acho! É essa que eu ia querer vestir." |
| `favor_historia_concurso_joice_cena` · `elif etapa == "continuidade"` · linha 237 | A de baixo | Resposta: favor_nina "Com o pano parado, sim. Agora levanta um pouco a ponta. Viu?" |

</details>

<details>
<summary>Opções confirmáveis nas folhas interativas</summary>

A seleção apenas apresenta a prévia; o botão de confirmação devolve o valor ao roteiro. Fechar a folha devolve `False` e pode deixar a etapa incompleta.

| Linha | Valor | Escolha | Prévia / consequência descrita |
|---|---|---|---|
| 54 | `repetir` | Pedir uma repetição, se estiver confortável | Nina aceita repetir uma vez, devagar, e depois tirar a peça. Anotar esse movimento apenas. |
| 54 | `relato` | Parar e comparar com a peça fora do corpo | Guardar o relato e apontar o desenho. Nenhuma nova prova é atribuída a Nina. |
| 54 | `esconder` | Sugerir esconder essa área na foto | Uma mudança de ângulo não altera a tensão da costura. Conversar com Joice antes de decidir. |
| 86 | `acabada` | Sugerir uma versão menor e acabada | Competir com menos acessórios; mostrar caminhar e sentar. Menos variedade, mais acabamento. |
| 86 | `prototipo` | Sugerir o protótipo com limites declarados | Estudo em desenvolvimento. O processo fica visível; o acabamento ainda pesa na avaliação. |
| 86 | `aberta` | Sugerir a mostra sem julgamento | Retirar a modalidade competitiva dentro do prazo. Sem júri; mais tempo de conversa. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 17 | `favor_historia_concurso_joice_cena` | `if etapa == "preparar"` |
| 27 | `favor_historia_concurso_joice_cena` | `if not _return` |
| 55 | `favor_historia_concurso_joice_cena` | `if _return is False` |
| 60 | `favor_historia_concurso_joice_cena` | `if _return == "esconder"` |
| 71 | `favor_historia_concurso_joice_cena` | `else` |
| 80 | `favor_historia_concurso_joice_cena` | `elif etapa == "confirmar"` |
| 87 | `favor_historia_concurso_joice_cena` | `if _return is False` |
| 99 | `favor_historia_concurso_joice_cena` | `elif etapa == "evento"` |
| 120 | `favor_historia_concurso_joice_cena` | `if favor_historia_valor("concurso_joice", "modalidade") == "acabada"` |
| 122 | `favor_historia_concurso_joice_cena` | `if favor_historia_valor("concurso_joice", "observacao") == "repetir"` |
| 124 | `favor_historia_concurso_joice_cena` | `elif favor_historia_valor("concurso_joice", "observacao") == "relato"` |
| 126 | `favor_historia_concurso_joice_cena` | `else` |
| 133 | `favor_historia_concurso_joice_cena` | `elif favor_historia_valor("concurso_joice", "modalidade") == "prototipo"` |
| 141 | `favor_historia_concurso_joice_cena` | `else` |
| 148 | `favor_historia_concurso_joice_cena` | `if favor_historia_valor("concurso_joice", "observacao") == "repetir"` |
| 150 | `favor_historia_concurso_joice_cena` | `elif favor_historia_valor("concurso_joice", "observacao") == "relato"` |
| 159 | `favor_historia_concurso_joice_cena` | `elif etapa == "relato"` |
| 174 | `favor_historia_concurso_joice_cena` | `if favor_historia_valor("concurso_joice", "modalidade") == "acabada"` |
| 176 | `favor_historia_concurso_joice_cena` | `elif favor_historia_valor("concurso_joice", "modalidade") == "prototipo"` |
| 178 | `favor_historia_concurso_joice_cena` | `elif favor_historia_valor("concurso_joice", "modalidade") == "aberta"` |
| 185 | `favor_historia_concurso_joice_cena` | `elif etapa == "retorno"` |
| 190 | `favor_historia_concurso_joice_cena` | `if favor_historia_valor("concurso_joice", "presenca_evento")` |
| 199 | `favor_historia_concurso_joice_cena` | `else` |
| 206 | `favor_historia_concurso_joice_cena` | `if favor_historia_valor("concurso_joice", "modalidade") == "aberta"` |
| 208 | `favor_historia_concurso_joice_cena` | `else` |
| 218 | `favor_historia_concurso_joice_cena` | `elif etapa == "continuidade"` |
| 243 | `favor_historia_concurso_joice_cena` | `if favor_historia_valor("concurso_joice", "observacao") == "repetir"` |
| 245 | `favor_historia_concurso_joice_cena` | `elif favor_historia_valor("concurso_joice", "observacao") == "relato"` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 11 | `$ localidades_conteudo_limpar()` |
| 21 | `show expression favor_joice_imagem("thinking") as joice at g1_pe(1260, 0.74)` |
| 30 | `$ localidades_conteudo_limpar()` |
| 36 | `show favor_nina neutral at g1_pe(560, 0.72)` |
| 37 | `show expression favor_joice_imagem("neutral") as joice at g1_pe(1440, 0.62)` |
| 46 | `show favor_nina cadeira_neutral at planos_pessoa(720, 1180, 0.66)` |
| 47 | `show expression favor_joice_imagem("thinking") as joice at g1_pe(1440, 0.62)` |
| 50 | `show favor_nina explicando at g1_pe(700, 0.74)` |
| 53 | `show favor_nina neutral at g1_pe(700, 0.74)` |
| 58 | `$ localidades_conteudo_limpar()` |
| 65 | `show favor_nina reacao at g1_pe(700, 0.74)` |
| 69 | `show favor_nina reacao at g1_pe(700, 0.74)` |
| 73 | `show favor_nina reacao at g1_pe(700, 0.74)` |
| 82 | `show expression campus_joice_mesa("thinking") as joice at campus_enquadramento()` |
| 85 | `$ localidades_conteudo_mostrar("atelie", "confirmar")` |
| 90 | `$ localidades_conteudo_limpar()` |
| 93 | `show expression campus_joice_mesa("positive") as joice` |
| 102 | `show expression favor_joice_imagem("neutral") as joice at g1_pe(1010, 0.74)` |
| 114 | `$ cg_mostrar("j3")` |
| 135 | `show concurso_visitante at concurso_visita` |
| 142 | `show concurso_visitante at concurso_visita` |
| 162 | `show expression favor_joice_imagem("neutral") as joice at g1_pe(1000, 0.68)` |
| 187 | `show expression campus_joice_mesa("thinking") as joice at campus_enquadramento()` |
| 221 | `show favor_nina alternativo_neutral at g1_pe(300, 0.74)` |
| 222 | `show expression favor_joice_imagem("neutral") as joice at g1_pe(1230, 0.74)` |
| 230 | `show favor_nina alternativo_explicando at g1_pe(300, 0.74)` |
| 239 | `$ localidades_conteudo_mostrar("atelie", "continuidade")` |
| 240 | `show favor_nina alternativo_reacao at g1_pe(300, 0.74)` |
| 251 | `$ localidades_conteudo_limpar()` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 7 | `favor_historia_concurso_joice` | `call favor_historia_concurso_joice_cena(etapa) from _favor_historia_concurso_joice_cena` |
| 26 | `favor_historia_concurso_joice_cena` | `call favor_historia_convite("concurso_joice")` |
| 41 | `favor_historia_concurso_joice_cena` | `call convivencia_trocar_contato("favor_nina")` |
| 54 | `favor_historia_concurso_joice_cena` | `call screen favor_folha(_("A cadeira entra no desenho"), [(_("Desenho antigo"), _("O recorte que Joice quer preservar atravessa a área apontada por Nina.")), (_("Costura marcada"), _("Nina relatou tensão ao levantar o braço. A careta sozinha não explica o que sentiu.")), (_("Cadeira"), _("O caimento muda ao sentar. A pessoa pode parar a observação a qualquer momento."))], [("repetir", _("Pedir uma repetição, se estiver confortável"), _("Nina aceita repetir uma vez, devagar, e depois tirar a peça. Anotar esse movimento apenas.")), ("relato", _("Parar e comparar com a peça fora do corpo"), _("Guardar o relato e apontar o desenho. Nenhuma nova prova é atribuída a Nina.")), ("esconder", _("Sugerir esconder essa área na foto"), _("Uma mudança de ângulo não altera a tensão da costura. Conversar com Joice antes de decidir."))], origem=_("Observação da mesma peça da semana 3"), imagem=favor_historia_asset("peca_cadeira"))` |
| 86 | `favor_historia_concurso_joice_cena` | `call screen favor_folha(_("Ficha do Mercado das Oficinas"), [(_("Peça autoral em estudo"), _("Protótipos aceitos com limites declarados. A inscrição não exige uma coleção pronta.")), (_("Depois da revisão"), _("O recorte removido não volta para nenhuma modalidade. Evento na semana 7; escolha confirmada com Joice."))], [("acabada", _("Sugerir uma versão menor e acabada"), _("Competir com menos acessórios; mostrar caminhar e sentar. Menos variedade, mais acabamento.")), ("prototipo", _("Sugerir o protótipo com limites declarados"), _("Estudo em desenvolvimento. O processo fica visível; o acabamento ainda pesa na avaliação.")), ("aberta", _("Sugerir a mostra sem julgamento"), _("Retirar a modalidade competitiva dentro do prazo. Sem júri; mais tempo de conversa."))], origem=_("Autoria e decisão final de Joice"), imagem=favor_historia_asset("ficha_regulamento", "artefatos"))` |
| 216 | `favor_historia_concurso_joice_cena` | `call favor_historia_presente("concurso_joice", "amostra_tecido", _("Joice oferece uma amostra do tecido realmente usado, presa à cópia do recorte simplificado. A peça inteira continua com ela."))` |
| 217 | `favor_historia_concurso_joice_cena` | `call favor_historia_acesso("concurso_joice", _("Joice quer ver se tem mesa no ateliê para testar um retalho. A visita só acontece com horário livre e autorização até o fim da semana 8."))` |
| 226 | `favor_historia_concurso_joice_cena` | `call convivencia_trocar_contato("favor_nina")` |

</details>

<!-- story-docs:end -->
