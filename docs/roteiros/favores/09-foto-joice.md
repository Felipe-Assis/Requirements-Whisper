# Uma foto só minha

**História opcional implementada nas três rotas.** Identificador: `foto_joice`.

Joice quer um retrato pessoal, sem precisar mostrar um trabalho nas mãos. O passeio e a escolha da foto pertencem à conversa; autorização de cópia e impressão são decisões separadas. O jardim oferece um arco paralelo com um gato.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `preparar` · Passeio e escolha do retrato | 4–7 | `orla` | 45 min | +0 |
| `retorno` · Perto do copo de lápis | 5–8 | `predio_projeto` | 15 min | +0 |
| `continuidade` · Um canto para a lembrança | 6–8 | `predio_projeto` | 15 min | +0 |
| `jardim_conhecer`, `jardim_tigela`, `jardim_retorno` · arco paralelo | 1–8, sujeito a convite e presença | `casa_joice` | 15 min por visita | +0 |

Custos são da atividade; o trajeto é separado. Janelas não dispensam ordem, presença, tempo e energia disponíveis. Em regra há espera de uma semana entre etapas. As exceções e o contrato comum estão no [guia dos favores](README.md).

## Acontecimentos, escolhas e desfecho

Orla longa (45 min), saída curta (30 min) ou café (45 min); conversa, silêncio ou prévia; retrato rindo, tranquilo ou descarte; cópia autorizada ou não. O presente pode ser moldura, bilhete ou nenhum, sem criar fotografia apagada.

Exige Joice conhecida e pelo menos dois encontros. Conclui `passeio_e_destino_confirmado`. Jardim não depende de tirar retrato: conhecer, levar tigela e voltar são visitas próprias, com convite de casa, presença e semanas distintas; nome do gato é persistente e revisável.

## Elenco, encenação e recursos

**Pessoas e animais:** Joice; gato do jardim.

**Salas:** favor_orla; favor_cafe_esquina; campus_sala; joice_casa / jardim. O fundo efetivo depende de hora, sala e estado do mundo; consultar as tabelas em [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e a seleção em [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy).

**CGs chamadas nesta história:** `j2_cafe_noite`, `j2_cafe`, `j2_orla`, `j1_chuva`, `j1_seco`. Consulte [game/data/cgs.rpy](../../../game/data/cgs.rpy) para arquivos, variantes e condições de apresentação.

**Direção sonora:** Joice; orla_parque; café; jardim. As chamadas literais de música no roteiro não representam toda a mixagem: [game/logic/audio_local.rpy](../../../game/logic/audio_local.rpy) seleciona contexto de lugar, atividade e personagem usando [game/data/audio_local.json](../../../game/data/audio_local.json). Aceite, conclusão e objetos têm feedback próprio.

### Objetos e documentos

| ID | Objeto | Regra de posse |
|---|---|---|
| `foto_joice_moldura` | Moldura com retrato privado autorizado | presente ou produção própria; só entra ao receber |
| `foto_joice_bilhete` | Bilhete de Joice sobre o passeio | presente ou produção própria; só entra ao receber |
| `jardim_tigela` | Tigela para entregar no jardim | destinado à entrega; não é posse permanente |

A tabela é o conjunto de objetos possíveis; uma partida recebe somente os compatíveis com escolhas e eventos realizados. Nenhum presente é concedido por abrir o notebook.

## Fontes do roteiro

- [game/story/favores/09_foto_joice.rpy](../../../game/story/favores/09_foto_joice.rpy)
- [game/data/favores_historias.rpy](../../../game/data/favores_historias.rpy) · títulos, etapas, custos e objetos.
- [game/logic/favores.rpy](../../../game/logic/favores.rpy) · escolhas, etapas, posse e conclusão.
- [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy) · agenda, bloqueios, viagens e aparência.
- [game/tests](../../../game/tests) e [tools/test_favores_integracao.py](../../../tools/test_favores_integracao.py) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/09_foto_joice.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `favor_historia_foto_joice_cena` · `if etapa == "preparar"` · linha 68 | Pedir que conte uma coisa pequena do dia | `favor_escolher("foto_joice", "momento", "pao")` |
| `favor_historia_foto_joice_cena` · `if etapa == "preparar"` · linha 71 | Oferecer um instante sem falar | `favor_escolher("foto_joice", "momento", "silencio")` |
| `favor_historia_foto_joice_cena` · `if etapa == "preparar"` · linha 74 | Mostrar a prévia antes de continuar | `foto_joice_lugar("thinking")`; `cam25_sai(0.8)`; `g1_celular(CGS[("j2_cafe_noite" if time_period() == "noite" else "j2_cafe") if favor_historia_valor("foto_joice", "local") == "cafe" else "j2_orla"]["arquivo"], 0.72 if favor_historia_valor("foto_joice", "local") == "cafe" else 0.26)`; `g1_celular()`; `foto_joice_lugar("neutral")`; `favor_escolher("foto_joice", "momento", "previa")` |
| `favor_historia_foto_joice_cena` · `if etapa == "preparar"; if _return == "descartar"` · linha 95 | Confirmar o descarte das duas | `favor_escolher("foto_joice", "versao", "descartada")`; `favor_escolher("foto_joice", "copia", False)` |
| `favor_historia_foto_joice_cena` · `if etapa == "preparar"; if _return == "descartar"` · linha 99 | Deixar a decisão para outro momento | `return False` |
| `favor_historia_foto_joice_cena` · `if etapa == "preparar"; else` · linha 114 | Entregar e guardar a cópia privada autorizada | `favor_escolher("foto_joice", "copia", True)` |
| `favor_historia_foto_joice_cena` · `if etapa == "preparar"; else` · linha 116 | Entregar sem guardar cópia | `favor_escolher("foto_joice", "copia", False)` |
| `favor_historia_foto_joice_cena` · `elif etapa == "retorno"; if favor_historia_valor("foto_joice", "copia")` · linha 137 | Aceitar a moldura com impressão privada autorizada | `favor_escolher("foto_joice", "impressao_autorizada", True)`; `favor_entregar("foto_joice", "foto_joice_moldura")`; `favor_escolher("foto_joice", "presente", "moldura")` |
| `favor_historia_foto_joice_cena` · `elif etapa == "retorno"; if favor_historia_valor("foto_joice", "copia")` · linha 142 | Preferir o bilhete | `favor_entregar("foto_joice", "foto_joice_bilhete")`; `favor_escolher("foto_joice", "presente", "bilhete")` |
| `favor_historia_foto_joice_cena` · `elif etapa == "retorno"; if favor_historia_valor("foto_joice", "copia")` · linha 146 | Agradecer e recusar o presente | `favor_escolher("foto_joice", "presente", None)` |
| `favor_historia_foto_joice_cena` · `elif etapa == "continuidade"; if favor_historia_valor("foto_joice", "presente")` · linha 164 | Quero deixar na mesa do quarto | `favor_escolher("foto_joice", "destino_presente", "mochila")` |
| `favor_historia_foto_joice_cena` · `elif etapa == "continuidade"; if favor_historia_valor("foto_joice", "presente")` · linha 168 | Vou conservar na mochila por enquanto | `favor_escolher("foto_joice", "destino_presente", "mochila")` |
| `favor_jardim_joice_cena` · `if etapa == "conhecer"` · linha 215 | Observar do banco | Resposta: "{i}Vocês sentam a uma distância confortável. O gato continua com seu próprio horário.{/i}" |
| `favor_jardim_joice_cena` · `if etapa == "conhecer"` · linha 217 | Perguntar se ele costuma se aproximar | Resposta: joice "Às vezes ele vem. Vamos deixar ele decidir." |
| `favor_jardim_joice_cena` · `if etapa == "conhecer"` · linha 219 | Seguir o caminho sem se aproximar | `favor_escolher("foto_joice", "jardim_encontro", True)`; `return True` |
| `favor_jardim_joice_cena` · `elif etapa == "tigela"` · linha 234 | Levar a tigela até a pessoa responsável | `fh_tigela = favor_emprestar("foto_joice", "jardim_tigela", _("Responsável pelo jardim"), im_semana_atual)`; `favor_devolver("foto_joice", "jardim_tigela")`; `favor_escolher("foto_joice", "jardim_tigela_entregue", True)` |
| `favor_jardim_joice_cena` · `elif etapa == "tigela"` · linha 242 | Preferir só acompanhar Joice | Resposta: joice "Pode. A tigela eu entrego." |
| `favor_jardim_joice_cena` · `else` · linha 254 | Pensar num nome ou rever o apelido | `call favor_jardim_escolher_nome` |
| `favor_jardim_joice_cena` · `else` · linha 256 | Só ficar um pouco aqui | Resposta: "{i}O banco, a sombra e a companhia bastam por enquanto.{/i}" |
| `favor_jardim_escolher_nome` · linha 265 | Nori | `fh_nome = "Nori"` |
| `favor_jardim_escolher_nome` · linha 267 | Café | `fh_nome = "Café"` |
| `favor_jardim_escolher_nome` · linha 269 | Eclipse | `fh_nome = "Eclipse"` |
| `favor_jardim_escolher_nome` · linha 271 | Propor outro apelido | `fh_nome = favor_nome_gato_validar(renpy.input(_("Um apelido para combinar com Joice (até 24 caracteres):"), default=fh_anterior, length=24))` |
| `favor_jardim_escolher_nome` · linha 273 | Deixar como está por enquanto | `return` |
| `favor_jardim_escolher_nome` · linha 280 | Confirmar este apelido | `favor_escolher("foto_joice", "gato_nome_anterior", fh_anterior)`; `favor_escolher("foto_joice", "gato_nome", fh_nome)` |
| `favor_jardim_escolher_nome` · linha 284 | Cancelar e manter o nome anterior | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |

</details>

<details>
<summary>Opções confirmáveis nas folhas interativas</summary>

A seleção apenas apresenta a prévia; o botão de confirmação devolve o valor ao roteiro. Fechar a folha devolve `False` e pode deixar a etapa incompleta.

| Linha | Valor | Escolha | Prévia / consequência descrita |
|---|---|---|---|
| 87 | `tranquila` | Ouvir qual Joice quer guardar | Ela escolhe a tranquila: um momento em que estava bem sem precisar mostrar. |
| 87 | `rever` | Pedir uma última revisão em conjunto | Joice revê as duas. A escolha continua sendo dela. |
| 87 | `descartar` | Perguntar se prefere ficar só com o passeio | Joice pode recusar as duas. Confirmar descarte apaga as cópias e deixa apenas a lembrança textual. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 16 | `favor_historia_foto_joice_cena` | `if etapa == "preparar" and favor_historia_valor("foto_joice", "local") == "cafe"` |
| 20 | `favor_historia_foto_joice_cena` | `if etapa == "preparar" and favor_historia_valor("foto_joice", "local") == "cafe"` |
| 24 | `favor_historia_foto_joice_cena` | `elif etapa == "preparar"` |
| 28 | `favor_historia_foto_joice_cena` | `elif etapa == "retorno"` |
| 33 | `favor_historia_foto_joice_cena` | `else` |
| 38 | `favor_historia_foto_joice_cena` | `if etapa == "preparar"` |
| 43 | `favor_historia_foto_joice_cena` | `if not _return` |
| 47 | `favor_historia_foto_joice_cena` | `if favor_historia_valor("foto_joice", "local") == "cafe"` |
| 52 | `favor_historia_foto_joice_cena` | `else` |
| 59 | `favor_historia_foto_joice_cena` | `if favor_historia_valor("foto_joice", "duracao", 45) == 30` |
| 88 | `favor_historia_foto_joice_cena` | `if _return is False` |
| 92 | `favor_historia_foto_joice_cena` | `if _return == "descartar"` |
| 102 | `favor_historia_foto_joice_cena` | `else` |
| 103 | `favor_historia_foto_joice_cena` | `if _return == "rever"` |
| 104 | `favor_historia_foto_joice_cena` | `if favor_historia_valor("foto_joice", "momento") == "pao"` |
| 106 | `favor_historia_foto_joice_cena` | `else` |
| 109 | `favor_historia_foto_joice_cena` | `else` |
| 122 | `favor_historia_foto_joice_cena` | `elif etapa == "retorno"` |
| 123 | `favor_historia_foto_joice_cena` | `if favor_historia_valor("foto_joice", "versao") == "descartada"` |
| 125 | `favor_historia_foto_joice_cena` | `else` |
| 128 | `favor_historia_foto_joice_cena` | `if favor_historia_valor("foto_joice", "versao") == "riso" and favor_historia_valor("foto_joice", "momento") == "pao"` |
| 130 | `favor_historia_foto_joice_cena` | `elif favor_historia_valor("foto_joice", "versao") == "riso"` |
| 132 | `favor_historia_foto_joice_cena` | `else` |
| 134 | `favor_historia_foto_joice_cena` | `if favor_historia_valor("foto_joice", "copia")` |
| 149 | `favor_historia_foto_joice_cena` | `else` |
| 153 | `favor_historia_foto_joice_cena` | `elif etapa == "continuidade"` |
| 155 | `favor_historia_foto_joice_cena` | `if favor_historia_valor("foto_joice", "versao") == "descartada"` |
| 158 | `favor_historia_foto_joice_cena` | `if favor_historia_valor("foto_joice", "presente")` |
| 159 | `favor_historia_foto_joice_cena` | `if favor_historia_valor("foto_joice", "presente") == "moldura"` |
| 161 | `favor_historia_foto_joice_cena` | `else` |
| 165 | `favor_historia_foto_joice_cena` | `if not favor_escolher("foto_joice", "destino_presente", "quarto")` |
| 170 | `favor_historia_foto_joice_cena` | `elif favor_historia_valor("foto_joice", "versao") != "descartada"` |
| 200 | `favor_jardim_joice_cena` | `if etapa != "tigela"` |
| 203 | `favor_jardim_joice_cena` | `if etapa == "conhecer"` |
| 212 | `favor_jardim_joice_cena` | `if favor_historia_valor("foto_joice", "versao") == "descartada"` |
| 230 | `favor_jardim_joice_cena` | `elif etapa == "tigela"` |
| 236 | `favor_jardim_joice_cena` | `if fh_tigela` |
| 240 | `favor_jardim_joice_cena` | `else` |
| 244 | `favor_jardim_joice_cena` | `else` |
| 247 | `favor_jardim_joice_cena` | `if fh_nome` |
| 249 | `favor_jardim_joice_cena` | `else` |
| 251 | `favor_jardim_joice_cena` | `if favor_historia_valor("foto_joice", "jardim_tigela_entregue")` |
| 275 | `favor_jardim_escolher_nome` | `if not fh_nome` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 21 | `show expression "joice passeio_neutral" as joice at g1_pe(800, 0.72)` |
| 26 | `show expression "joice passeio_neutral" as joice at g1_vem(1230, 0.36, 930, 0.74)` |
| 30 | `show expression favor_joice_imagem("neutral") as joice at campus_enquadramento()` |
| 35 | `show expression favor_joice_imagem("neutral") as joice at g1_pe(980, 0.70)` |
| 50 | `$ cg_mostrar("j2_cafe_noite" if time_period() == "noite" else "j2_cafe")` |
| 53 | `show expression "joice passeio_thinking" as joice` |
| 56 | `$ cg_mostrar("j2_orla")` |
| 198 | `show expression favor_joice_imagem("neutral") as joice at g1_pe(1330, 0.70)` |
| 201 | `show favor_animal gato at favor_chao(840, 692, 0.13)` |
| 207 | `$ cg_mostrar("j1_chuva" if favor_bg_jardim() == "favor_jardim_joice_chuva" else "j1_seco")` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 7 | `favor_historia_foto_joice` | `call favor_historia_foto_joice_cena(etapa) from _favor_historia_foto_joice_cena` |
| 42 | `favor_historia_foto_joice_cena` | `call favor_historia_convite("foto_joice")` |
| 87 | `favor_historia_foto_joice_cena` | `call screen favor_folha(_("Duas fotografias, ainda sem destino"), [(_("Riso"), _("Ombros soltos, rosto voltado para a conversa.")), (_("Tranquila"), _("O olhar sai do quadro. Uma mecha de cabelo fica sobre a testa."))], [("tranquila", _("Ouvir qual Joice quer guardar"), _("Ela escolhe a tranquila: um momento em que estava bem sem precisar mostrar.")), ("rever", _("Pedir uma última revisão em conjunto"), _("Joice revê as duas. A escolha continua sendo dela.")), ("descartar", _("Perguntar se prefere ficar só com o passeio"), _("Joice pode recusar as duas. Confirmar descarte apaga as cópias e deixa apenas a lembrança textual."))], origem=_("Prévia privada · nada enviado ou publicado"), imagem=favor_historia_asset("foto_joice_versoes", "artefatos"))` |
| 150 | `favor_historia_foto_joice_cena` | `call favor_historia_presente("foto_joice", "foto_joice_bilhete", _("Joice oferece um bilhete: ‘Obrigada pela tarde. Gostei de não precisar mostrar trabalho.’ Não há retrato anexado."))` |
| 185 | `favor_jardim_joice` | `call favor_jardim_joice_cena(etapa) from _favor_jardim_joice_cena` |
| 226 | `favor_jardim_joice_cena` | `call favor_jardim_escolher_nome` |
| 255 | `favor_jardim_joice_cena` | `call favor_jardim_escolher_nome` |

</details>

<!-- story-docs:end -->
