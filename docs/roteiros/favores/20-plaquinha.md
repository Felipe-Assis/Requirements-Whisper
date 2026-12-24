# A plaquinha do Pingo

**História opcional implementada nas três rotas.** Identificador: `plaquinha`.

Pingo fugiu na chuva sem nada que dissesse para quem ligar. Bento não consegue decidir o que gravar em três centímetros. A história escolhe o mínimo que um desconhecido precisa ler, testa a volta e termina, para quem quiser, com o folheto refeito.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `preparar` · O que cabe na coleira | 4–7 | `pontes` | 45 min | -1 |
| `retorno` · Perdido de mentira | 5–8 | `pontes` | 30 min | +0 |
| `continuidade` · Uma ligação de verdade | 6–8, com a visita combinada | `pontes` | 15 min | +0 |

Custos são da atividade; o trajeto é separado. Janelas não dispensam ordem, presença, tempo e energia disponíveis. Em regra há espera de uma semana entre etapas. As exceções e o contrato comum estão no [guia dos favores](README.md).

## Acontecimentos, escolhas e desfecho

| Decisão | Adequada | Distratoras e o que acontece |
|---|---|---|
| O que vai gravado | Nome, um telefone e o aviso do guarda-chuva | Tudo em letra pequena: ninguém lê de longe, e expõe endereço e horário. Só um código QR: quem achou Pingo tem telefone de botão |
| O código leva a uma página que não existe mais | Um endereço fixo, que leva à página da vez | Regravar: três dias e outro metal a cada mudança. Proibir mudanças: o remédio muda em maio |

As distratoras acontecem como ensaio, sem perda, e a revisão é feita em conjunto. Todos os caminhos chegam ao mesmo desfecho. No folheto, as duas frases são boas; a escolha muda só a resposta de Bento.

Exige Joice conhecida. Conclui `volta_testada` no retorno; a visita final é opcional. As decisões ficam nas escolhas do favor e não entram em `aprendizagem` nem em `registros`.

**Conteúdo técnico.** Na frente, o que não pode falhar; no verso, o que pode mudar. Juntar dados úteis pode expor demais. O teste acontece no lugar de uso: com pouca luz, com a placa molhada e com outro telefone. O telefone gravado, (21) 1555-0142, não existe.

## Quem joga está na conversa

Não tem rosto, sprite nem mãos na arte. Os outros falam com a pessoa, pelo nome, e cada etapa diz por que ela está ali.

| Etapa | Por que está ali | Perguntas a quem joga |
|---|---|---|
| `preparar` | Você respondeu ao recado de Bento no mural: "Procuro alguém que saiba cortar texto" | Se fosse você que achasse o Pingo, o que precisava estar escrito? · Você conhece alguém que costure? · Cadê o meu cliente? (Joice) · Se eu ligasse para você, seria incômodo? · Já perdeu alguma coisa que voltou sozinha? (Joice) |
| `retorno` | Bento precisa de alguém que o Pingo não conheça tão bem | Já achou um cachorro na rua? · Como você resolveria? · Alô? Quem fala? |
| `continuidade` | O folheto que você combinou de ver | O que você poria no lugar? · Já pediu ajuda para alguém esta semana? (Joice) |

Cada resposta tem reação própria e nenhuma tem punição.

**Joice entra por você.** A história abre só com Bento e Pingo. Com a placa resolvida, falta a coleira: você chama Joice e apresenta os dois. Nas etapas seguintes ela chega com você.

## Elenco, encenação e recursos

**Pessoas:** Bento, Joice e Pingo.

**Salas:** sala de encontros e rua do Centro Pontes. O fundo efetivo depende da hora; consultar [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e [game/data/favores_joice_trio.rpy](../../../game/data/favores_joice_trio.rpy).

**CGs chamadas nesta história:** `favor_plaquinha` e `favor_plaquinha_noite`.

**Direção sonora:** tema `favor_animais`. [game/logic/audio_local.rpy](../../../game/logic/audio_local.rpy) seleciona o contexto. Aceite, conclusão e objetos têm feedback próprio.

### Objetos e documentos

| ID | Objeto | Regra de posse |
|---|---|---|
| `bento_plaquinha_teste` | Chaveiro da primeira plaquinha | presente; só entra ao receber |

Nenhum presente é concedido por abrir o notebook.

## Fontes do roteiro

- [game/story/favores/20_plaquinha.rpy](../../../game/story/favores/20_plaquinha.rpy)
- [game/data/favores_historias.rpy](../../../game/data/favores_historias.rpy) · títulos, etapas, custos e objetos.
- [game/logic/favores.rpy](../../../game/logic/favores.rpy) · escolhas, etapas, posse e conclusão.
- [game/tests/favores_joice_trio.rpy](../../../game/tests/favores_joice_trio.rpy) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/20_plaquinha.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `favor_plaquinha_procurar` · linha 139 | Pingo, um telefone e ‘tenho medo de guarda-chuva’. O resto só para quem ligar | `favor_escolher("plaquinha", "gravar", "minimo")`; `trio_tela("placa_pingo", "minimo", "direita")`; `g2_bento("positive", 1150, 1202, 0.70)` |
| `favor_plaquinha_procurar` · linha 144 | Tudo o que está na lista, em letra pequena | `favor_escolher("plaquinha", "gravar", "tudo")`; `trio_tela("placa_pingo", "tudo", "direita")`; `trio_tela("placa_pingo", "minimo", "direita")` |
| `favor_plaquinha_procurar` · linha 151 | Só um código QR, que abre uma página com tudo | `favor_escolher("plaquinha", "gravar", "qr")`; `trio_tela("placa_pingo", "qr", "direita")`; `trio_tela("placa_pingo", "minimo", "direita")` |
| `favor_plaquinha_procurar` · linha 180 | Não seria. Da próxima vez, me liga. | `favor_escolher("plaquinha", "avisar", "liga")`; `g2_bento("positive", 1150, 1202, 0.70)` |
| `favor_plaquinha_procurar` · linha 184 | Quem mais você quer avisar da próxima vez? | `favor_escolher("plaquinha", "avisar", "quem")`; `g2_bento("neutral", 1150, 1202, 0.70)` |
| `favor_plaquinha_procurar` · linha 188 | Ficar um pouco ali, sem dizer nada | `favor_escolher("plaquinha", "avisar", "ficar")`; `g2_cam25_animal(0.28, 0.56, 1.16, t=2.8)`; `g2_cam25_animal(0.58, 0.32, 1.08, t=2.4)` |
| `favor_plaquinha_procurar` · linha 197 | Um guarda-chuva. Três anos depois. | `favor_escolher("plaquinha", "voltou", "guarda_chuva")` |
| `favor_plaquinha_procurar` · linha 200 | Uma meia. Nunca tive explicação. | `favor_escolher("plaquinha", "voltou", "meia")` |
| `favor_plaquinha_procurar` · linha 203 | Nunca. Comigo só vai. | `favor_escolher("plaquinha", "voltou", "nunca")` |
| `favor_plaquinha_coleira` · linha 221 | Joice. Ela não confia em costura simples. | `favor_escolher("plaquinha", "chamou_joice", "costura")` |
| `favor_plaquinha_coleira` · linha 224 | Joice. Ela vai medir tudo duas vezes. | `favor_escolher("plaquinha", "chamou_joice", "medir")` |
| `favor_plaquinha_coleira` · linha 227 | Joice. Vou mandar uma foto do cadarço. | `favor_escolher("plaquinha", "chamou_joice", "foto")` |
| `favor_plaquinha_coleira` · linha 240 | Esse aí é o Pingo. E este é o Bento, que cuida dele. | `favor_escolher("plaquinha", "apresentou", "pingo")` |
| `favor_plaquinha_coleira` · linha 243 | Bento, esta é a Joice. A coleira fica com ela. | `favor_escolher("plaquinha", "apresentou", "joice")` |
| `favor_plaquinha_conferir` · linha 270 | Já. Ele me seguiu até em casa. | `favor_escolher("plaquinha", "achou", "sim")` |
| `favor_plaquinha_conferir` · linha 273 | Nunca. É a minha estreia. | `favor_escolher("plaquinha", "achou", "nunca")` |
| `favor_plaquinha_conferir` · linha 309 | Fixar um endereço que nunca muda, e deixar que ele leve à página da vez | `favor_escolher("plaquinha", "endereco", "fixo")`; `trio_tela("placa_pingo", "fixo", "direita")` |
| `favor_plaquinha_conferir` · linha 313 | Gravar outra plaquinha com o endereço novo | `favor_escolher("plaquinha", "endereco", "regravar")`; `trio_tela("placa_pingo", "fixo", "direita")` |
| `favor_plaquinha_conferir` · linha 319 | Combinar que ninguém mais muda a página | `favor_escolher("plaquinha", "endereco", "congelar")`; `trio_tela("placa_pingo", "fixo", "direita")` |
| `favor_plaquinha_conferir` · linha 345 | Encontrei um cão caramelo, muito tranquilo. | `favor_escolher("plaquinha", "ligacao", "encontrei")` |
| `favor_plaquinha_conferir` · linha 348 | Estou com o Pingo aqui. Ele está bem. | `favor_escolher("plaquinha", "ligacao", "bem")` |
| `favor_plaquinha_conferir` · linha 352 | É da casa do Pingo, cão simpático? | `favor_escolher("plaquinha", "ligacao", "simpatico")` |
| `favor_plaquinha_folheto` · linha 392 | ‘Escolha hoje três pessoas para avisar’ | `favor_escolher("plaquinha", "folheto", "tres")` |
| `favor_plaquinha_folheto` · linha 395 | ‘Peça a alguém para testar a plaquinha com você’ | `favor_escolher("plaquinha", "folheto", "testar")` |
| `favor_plaquinha_folheto` · linha 405 | Pedi. Doeu menos do que eu esperava. | `favor_escolher("plaquinha", "pediu", "sim")` |
| `favor_plaquinha_folheto` · linha 408 | Ainda não. Estou devendo para mim. | `favor_escolher("plaquinha", "pediu", "devendo")` |
| `favor_plaquinha_folheto` · linha 411 | Vou pedir agora: alguém me arruma um café? | `favor_escolher("plaquinha", "pediu", "cafe")` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 38 | `` | `if estado == "tudo"` |
| 46 | `` | `elif estado in ("minimo", "molhada")` |
| 88 | `favor_historia_plaquinha_cena` | `if etapa == "preparar"` |
| 90 | `favor_historia_plaquinha_cena` | `elif etapa == "retorno"` |
| 92 | `favor_historia_plaquinha_cena` | `else` |
| 120 | `favor_plaquinha_procurar` | `if not _return` |
| 247 | `favor_plaquinha_coleira` | `if "painel" in pagina_etapas()` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 158 | `$ rw_audio_direct("climax")` |
| 166 | `$ rw_audio_direct("calma")` |
| 175 | `show joice fita_neutral at g1_pe(1590, 0.62)` |
| 231 | `show joice portrait at retrato_remoto` |
| 235 | `show joice fita_neutral at g1_pe(1590, 0.62)` |
| 265 | `show joice campus_neutral at g1_pe(1400, 0.58)` |
| 282 | `show joice campus_neutral at g1_pe(1130, 0.58)` |
| 299 | `show joice campus_neutral at g1_pe(1130, 0.58)` |
| 304 | `show joice campus_thinking at g1_pe(1130, 0.58)` |
| 326 | `show joice campus_neutral at g1_pe(1130, 0.58)` |
| 359 | `show joice campus_neutral at g1_pe(1130, 0.58)` |
| 378 | `show joice campus_neutral at g1_pe(1060, 0.62)` |
| 398 | `show joice campus_positive at g1_pe(1060, 0.62)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 81 | `favor_historia_plaquinha` | `call favor_historia_plaquinha_cena(etapa) from _favor_historia_plaquinha_cena` |
| 89 | `favor_historia_plaquinha_cena` | `call favor_plaquinha_procurar from _favor_plaquinha_procurar` |
| 91 | `favor_historia_plaquinha_cena` | `call favor_plaquinha_conferir from _favor_plaquinha_conferir` |
| 93 | `favor_historia_plaquinha_cena` | `call favor_plaquinha_folheto from _favor_plaquinha_folheto` |
| 108 | `favor_plaquinha_procurar` | `call convivencia_trocar_contato("favor_bento") from _favor_plaquinha_contato` |
| 119 | `favor_plaquinha_procurar` | `call favor_historia_convite("plaquinha") from _favor_plaquinha_convite` |
| 164 | `favor_plaquinha_procurar` | `call favor_plaquinha_coleira from _favor_plaquinha_coleira` |
| 230 | `favor_plaquinha_coleira` | `call mensagem_recebida_entrada("joice") from _favor_plaquinha_mensagem` |
| 368 | `favor_plaquinha_conferir` | `call favor_historia_presente("plaquinha", "bento_plaquinha_teste", _("Bento entrega a primeira plaquinha, a que virava para dentro. Fez dela um chaveiro. No verso, o código continua levando a lugar nenhum. ‘Para lembrar de testar’, ele explica.")) from _favor_plaquinha_presente` |
| 369 | `favor_plaquinha_conferir` | `call favor_historia_acesso("plaquinha", _("Bento quer refazer o folheto do plantão com o que aprendeu e pergunta se você passaria na sala outro dia. A plaquinha do Pingo já está pronta.")) from _favor_plaquinha_acesso` |

</details>

<!-- story-docs:end -->
