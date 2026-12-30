# Conhecer antes de levar

**História opcional implementada nas três rotas.** Identificador: `animais`.

Bento revê a apresentação de Jujuba para convidar ao conhecimento responsável. Pingo é o cão caramelo já acolhido por Bento, não um prêmio de adoção.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `preparar` · Revisar a apresentação de Jujuba | 4–7 | `pontes` | 45 min | -1 |
| `retorno` · Ouvir a pergunta que chegou | 5–8 | `pontes` | 15 min | +0 |
| `continuidade` · Passeio acompanhado com Pingo | 6–8 | `pontes` | 20 min | -1 |

Custos são da atividade; o trajeto é separado. Janelas não dispensam ordem, presença, tempo e energia disponíveis. Em regra há espera de uma semana entre etapas. As exceções e o contrato comum estão no [guia dos favores](README.md).

## Acontecimentos, escolhas e desfecho

Escolher formato e legenda sobre bola ou rotina; observar descanso, oferecer água ou pedir foto autorizada de Pingo. Na continuidade, caminhar, fazer trajeto curto ou sentar no banco.

Conclui após apresentação e devolutiva (`apresentacao_e_devolutiva`). O passeio é acompanhado, respeita o ritmo de Pingo e pode terminar em anotação no caderno.

## Elenco, encenação e recursos

**Pessoas e animais:** Bento; Jujuba no conteúdo da apresentação; Pingo em cena.

**Salas:** favor_pontes_sala; favor_pontes_entrada. O fundo efetivo depende de hora, sala e estado do mundo; consultar as tabelas em [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e a seleção em [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy).

**CGs chamadas nesta história:** `favor_animais`. Consulte [game/data/cgs.rpy](../../../game/data/cgs.rpy) para arquivos, variantes e condições de apresentação.

**Direção sonora:** patio_animal / pontes; passeio. As chamadas literais de música no roteiro não representam toda a mixagem: [game/logic/audio_local.rpy](../../../game/logic/audio_local.rpy) seleciona contexto de lugar, atividade e personagem usando [game/data/audio_local.json](../../../game/data/audio_local.json). Aceite, conclusão e objetos têm feedback próprio.

### Objetos e documentos

| ID | Objeto | Regra de posse |
|---|---|---|
| `bento_caderno_campo` | Caderno de campo do Pátio Animal | presente ou produção própria; só entra ao receber |

A tabela é o conjunto de objetos possíveis; uma partida recebe somente os compatíveis com escolhas e eventos realizados. Nenhum presente é concedido por abrir o notebook.

## Fontes do roteiro

- [game/story/favores/14_animais.rpy](../../../game/story/favores/14_animais.rpy)
- [game/data/favores_historias.rpy](../../../game/data/favores_historias.rpy) · títulos, etapas, custos e objetos.
- [game/logic/favores.rpy](../../../game/logic/favores.rpy) · escolhas, etapas, posse e conclusão.
- [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy) · agenda, bloqueios, viagens e aparência.
- [game/tests](../../../game/tests) e [tools/test_favores_integracao.py](../../../tools/test_favores_integracao.py) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/14_animais.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `favor_historia_animais_cena` · `if etapa == "preparar"` · linha 69 | Jujuba espera a bola com uma pessoa conhecida | `favor_escolher("animais", "legenda", "bola")` |
| `favor_historia_animais_cena` · `if etapa == "preparar"` · linha 72 | Um momento no acolhimento. Conheça também sua rotina | `favor_escolher("animais", "legenda", "rotina")` |
| `favor_historia_animais_cena` · `if etapa == "preparar"` · linha 87 | Deixar Pingo descansar | `favor_escolher("animais", "pingo", "descanso")` |
| `favor_historia_animais_cena` · `if etapa == "preparar"` · linha 90 | Perguntar se a tigela deve ficar mais perto | `favor_escolher("animais", "pingo", "agua")` |
| `favor_historia_animais_cena` · `if etapa == "preparar"` · linha 93 | Pedir uma foto, sem chamar ou mover Pingo | `favor_escolher("animais", "pingo", "foto_autorizada")`; `favor_escolher("animais", "pingo", "descanso")` |
| `favor_historia_animais_cena` · `if etapa == "preparar"` · linha 96 | Guardar a foto consentida enquanto ele continua deitado | `favor_escolher("animais", "pingo", "foto_autorizada")` |
| `favor_historia_animais_cena` · `if etapa == "preparar"` · linha 98 | Desistir da foto e só observar | `favor_escolher("animais", "pingo", "descanso")` |
| `favor_historia_animais_cena` · `elif etapa == "retorno"` · linha 113 | Do que ela tem medo | Resposta: favor_bento "De barulho de portão. Pô, ninguém nunca tinha me perguntado isso!" |
| `favor_historia_animais_cena` · `elif etapa == "retorno"` · linha 115 | Como ela brinca | Resposta: favor_bento "Ela traz a bola e não devolve nem na moral. A brincadeira é essa!" |
| `favor_historia_animais_cena` · `elif etapa == "retorno"` · linha 117 | Se ela gosta de gente nova | Resposta: favor_bento "Se amarra! Mas só depois de uns dez minutos. Eu espero junto com ela." |
| `favor_historia_animais_cena` · `elif etapa == "continuidade"` · linha 145 | Caminhar junto, deixando Bento segurar a guia | `call g2_passeio_na_rua from _g2_passeio_na_rua`; `favor_escolher("animais", "passeio", "caminhar")` |
| `favor_historia_animais_cena` · `elif etapa == "continuidade"` · linha 149 | Observar um pequeno trecho e voltar mais cedo | `call g2_passeio_na_rua from _g2_passeio_na_rua_1`; `favor_escolher("animais", "passeio", "curto")` |
| `favor_historia_animais_cena` · `elif etapa == "continuidade"` · linha 153 | Preferir conversar no banco | `favor_escolher("animais", "passeio", "banco")` |
| `favor_historia_animais_cena` · `elif etapa == "continuidade"; else; if favor_historia_valor("animais", "presente_bento_caderno_campo")` · linha 171 | Anotar o pequeno percurso no caderno recebido | `favor_escolher("animais", "anotacao_passeio", True)` |
| `favor_historia_animais_cena` · `elif etapa == "continuidade"; else; if favor_historia_valor("animais", "presente_bento_caderno_campo")` · linha 173 | Guardar só a conversa | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |

</details>

<details>
<summary>Opções confirmáveis nas folhas interativas</summary>

A seleção apenas apresenta a prévia; o botão de confirmação devolve o valor ao roteiro. Fechar a folha devolve `False` e pode deixar a etapa incompleta.

| Linha | Valor | Escolha | Prévia / consequência descrita |
|---|---|---|---|
| 58 | `rotina` | Começar por um pouco do dia de Jujuba | Foto junto da bola → observações → pergunta aberta → combinar conversa com a equipe. O retrato de focinho fica depois. |
| 58 | `encontro` | Começar pelo convite a um encontro acompanhado | Venha conversar sobre conhecer Jujuba → rotina → aproximação gradual → pergunta sobre outros animais. |
| 75 | `aprovado` | Conferir os cartões com Bento | Bento reconhece a cadela e a conversa que poderá ter. A versão é recebida por ele. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 15 | `favor_historia_animais_cena` | `if etapa in ("preparar", "retorno")` |
| 20 | `favor_historia_animais_cena` | `if etapa == "preparar"` |
| 22 | `favor_historia_animais_cena` | `else` |
| 26 | `favor_historia_animais_cena` | `if etapa == "retorno"` |
| 28 | `favor_historia_animais_cena` | `elif etapa == "continuidade"` |
| 33 | `favor_historia_animais_cena` | `if etapa == "preparar"` |
| 47 | `favor_historia_animais_cena` | `if not _return` |
| 59 | `favor_historia_animais_cena` | `if _return is False` |
| 63 | `favor_historia_animais_cena` | `if _return == "rotina"` |
| 65 | `favor_historia_animais_cena` | `else` |
| 76 | `favor_historia_animais_cena` | `if _return is False` |
| 101 | `favor_historia_animais_cena` | `elif etapa == "retorno"` |
| 102 | `favor_historia_animais_cena` | `if favor_historia_valor("animais", "formato") == "rotina"` |
| 105 | `favor_historia_animais_cena` | `else` |
| 120 | `favor_historia_animais_cena` | `if favor_historia_valor("animais", "pingo") == "foto_autorizada"` |
| 123 | `favor_historia_animais_cena` | `else` |
| 139 | `favor_historia_animais_cena` | `elif etapa == "continuidade"` |
| 157 | `favor_historia_animais_cena` | `if favor_historia_valor("animais", "passeio") == "banco"` |
| 160 | `favor_historia_animais_cena` | `else` |
| 169 | `favor_historia_animais_cena` | `if favor_historia_valor("animais", "presente_bento_caderno_campo")` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 67 | `$ rw_audio_direct("climax")` |
| 79 | `$ rw_audio_direct("calma")` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 7 | `favor_historia_animais` | `call favor_historia_animais_cena(etapa) from _favor_historia_animais_cena` |
| 39 | `favor_historia_animais_cena` | `call convivencia_trocar_contato("favor_bento")` |
| 46 | `favor_historia_animais_cena` | `call favor_historia_convite("animais")` |
| 50 | `favor_historia_animais_cena` | `call screen favor_folha(_("Jujuba fora da pose"), [(_("Uma observação"), _("Gosta de buscar a bola em alguns momentos com pessoas conhecidas.")), (_("Aproximação"), _("Demora a se aproximar de pessoas novas. A foto foi feita por alguém que ela já conhece.")), (_("Pergunta aberta"), _("Convivência com outros animais ainda precisa ser conversada e avaliada pela equipe.")), (_("Como conhecer"), _("Conversar com Bento no plantão e combinar um encontro acompanhado. Endereço de acolhimento e dados de interessados não aparecem."))], origem=_("Notas revisadas pela equipe · não são garantia para qualquer casa"), imagem=favor_historia_asset("jujuba_fotos", "artefatos"))` |
| 58 | `favor_historia_animais_cena` | `call screen favor_folha(_("Apresentar sem apertar o passo"), [(_("Informações que permanecem visíveis"), _("Aproximação gradual; convivência ainda a conversar; primeiro encontro acompanhado."))], [("rotina", _("Começar por um pouco do dia de Jujuba"), _("Foto junto da bola → observações → pergunta aberta → combinar conversa com a equipe. O retrato de focinho fica depois.")), ("encontro", _("Começar pelo convite a um encontro acompanhado"), _("Venha conversar sobre conhecer Jujuba → rotina → aproximação gradual → pergunta sobre outros animais."))], origem=_("Página local · sem envio, cobrança ou adoção"), imagem=favor_historia_asset("bento_folhetos", "artefatos"))` |
| 75 | `favor_historia_animais_cena` | `call screen favor_folha(_("Revisão com Bento"), [(_("Aproximação"), _("Demora com pessoas novas. Esta informação fica junto da foto, não escondida no fim.")), (_("Ainda precisamos conversar"), _("Convivência com outros animais permanece em aberto.")), (_("Onde Jujuba está"), _("Em lar temporário, com alguém da equipe, até aparecer um lar que combine. Esta apresentação não muda isso.")), (_("Próxima ação"), _("Combinar uma conversa com a equipe. Isso não confirma visita, adoção nem retirada."))], [("aprovado", _("Conferir os cartões com Bento"), _("Bento reconhece a cadela e a conversa que poderá ter. A versão é recebida por ele."))], origem=_("Aprovação da apresentação, não decisão sobre o animal"))` |
| 104 | `favor_historia_animais_cena` | `call convivencia_trocar_contato("favor_bento")` |
| 137 | `favor_historia_animais_cena` | `call favor_historia_presente("animais", "bento_caderno_campo", _("Bento oferece um caderno de campo com orientações de primeiro contato e folhas em branco. Não contém dados privados nem fotos recusadas."))` |
| 138 | `favor_historia_animais_cena` | `call favor_historia_acesso("animais", _("Ele pode combinar um passeio de vinte minutos com Pingo. Bento segura a guia; o cão precisa querer sair. É independente de conhecer Jujuba."))` |
| 141 | `favor_historia_animais_cena` | `call convivencia_trocar_contato("favor_bento")` |
| 146 | `favor_historia_animais_cena` | `call g2_passeio_na_rua from _g2_passeio_na_rua` |
| 150 | `favor_historia_animais_cena` | `call g2_passeio_na_rua from _g2_passeio_na_rua_1` |

</details>

<!-- story-docs:end -->
