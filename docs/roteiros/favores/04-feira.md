# Feira das coisas que ainda servem

**História opcional implementada nas três rotas.** Identificador: `feira`.

Na feira da praça, objetos usados têm donos, história e condições de circulação. O jogador escolhe uma possibilidade em vez de levar toda a mesa.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `preparar` · Passear entre as mesas da feira | 7 | `praca_campus` | 60 min | +0 |
| `retorno` · Voltar à mesa de retirada | 8 | `praca_campus` | 15 min | +0 |

Custos são da atividade; o trajeto é separado. Janelas não dispensam ordem, presença, tempo e energia disponíveis. Em regra há espera de uma semana entre etapas. As exceções e o contrato comum estão no [guia dos favores](README.md).

## Acontecimentos, escolhas e desfecho

Pedir a luminária emprestada; trocar objeto próprio elegível; guardar um desenho ou uma receita. A troca retira de fato o objeto oferecido. O retorno permite devolver a luminária ou conservar a pendência explícita.

A visita e escolha final concluem o favor; a devolução do empréstimo é uma obrigação separada. A luminária pertence a Nair e tem prazo até a semana 8.

## Elenco, encenação e recursos

**Pessoas e animais:** Dona Nair, Nina e visitantes da feira.

**Salas:** favor_praca. O fundo efetivo depende de hora, sala e estado do mundo; consultar as tabelas em [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e a seleção em [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy).

**CGs chamadas nesta história:** `favor_feira_noite`, `favor_feira`. Consulte [game/data/cgs.rpy](../../../game/data/cgs.rpy) para arquivos, variantes e condições de apresentação.

**Direção sonora:** feira / praça. As chamadas literais de música no roteiro não representam toda a mixagem: [game/logic/audio_local.rpy](../../../game/logic/audio_local.rpy) seleciona contexto de lugar, atividade e personagem usando [game/data/audio_local.json](../../../game/data/audio_local.json). Aceite, conclusão e objetos têm feedback próprio.

### Objetos e documentos

| ID | Objeto | Regra de posse |
|---|---|---|
| `feira_luminaria` | Luminária de Nair | tem dono e devolução; não é presente |
| `feira_caixa_costura` | Caixa de costura trocada na feira | presente ou produção própria; só entra ao receber |
| `feira_porta_retrato` | Porta-retrato restaurado | presente ou produção própria; só entra ao receber |
| `feira_desenho` | Desenho da curva da luminária | registro consultável; depende do acontecimento |
| `feira_receita` | Receita de Nair, com lacuna anotada | registro consultável; depende do acontecimento |

A tabela é o conjunto de objetos possíveis; uma partida recebe somente os compatíveis com escolhas e eventos realizados. Nenhum presente é concedido por abrir o notebook.

## Fontes do roteiro

- [game/story/favores/04_feira.rpy](../../../game/story/favores/04_feira.rpy)
- [game/data/favores_historias.rpy](../../../game/data/favores_historias.rpy) · títulos, etapas, custos e objetos.
- [game/logic/favores.rpy](../../../game/logic/favores.rpy) · escolhas, etapas, posse e conclusão.
- [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy) · agenda, bloqueios, viagens e aparência.
- [game/tests](../../../game/tests) e [tools/test_favores_integracao.py](../../../tools/test_favores_integracao.py) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/04_feira.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `favor_historia_feira_cena` · `if etapa == "preparar"; while not fh_feira_feita` · linha 45 | Testar a luminária e combinar devolução | `cam25_foco(0.62, 0.50, 1.18, t=2.0)`; `fh_feira_feita = favor_emprestar("feira", "feira_luminaria", NOME_FAVOR_NAIR, 8)`; `favor_escolher("feira", "escolha", "luminaria")` |
| `favor_historia_feira_cena` · `if etapa == "preparar"; while not fh_feira_feita` · linha 54 | Propor uma troca por caixa ou porta-retrato | `fh_trocas = favor_trocas_disponiveis()`; `call screen favor_folha(_("Sua parte da troca"), [(_("Só objetos próprios"), _("Material de estágio, empréstimos e objetos com destino reservado ficam de fora."))], [(i, n, _("Oferecer este objeto a Nair. Nada sai da mochila antes da confirmação final.")) for i, n in fh_trocas], origem=_("Troca local · pode cancelar"))`; `fh_oferecido = _return`; `fh_recebido = "feira_caixa_costura"`; `cam25_foco(0.95, 0.58, 1.16, t=2.0)`; `fh_recebido = "feira_porta_retrato"`; `cam25_foco(0.74, 0.50, 1.20, t=2.0)`; `fh_feira_feita = favor_trocar("feira", fh_oferecido, fh_recebido)`; `favor_escolher("feira", "escolha", fh_recebido)`; `favor_escolher("feira", "oferecido", fh_oferecido)`; `fh_nome_oferecido = __(FAVORES_HISTORIAS_ITENS[fh_oferecido]["nome"])`; `fh_nome_recebido = __(FAVORES_HISTORIAS_ITENS[fh_recebido]["nome"])` |
| `favor_historia_feira_cena` · `if etapa == "preparar"; while not fh_feira_feita; else; if fh_oferecido is not False` · linha 63 | Comparar com a caixa de costura | `fh_recebido = "feira_caixa_costura"`; `cam25_foco(0.95, 0.58, 1.16, t=2.0)` |
| `favor_historia_feira_cena` · `if etapa == "preparar"; while not fh_feira_feita; else; if fh_oferecido is not False` · linha 67 | Comparar com o porta-retrato restaurado | `fh_recebido = "feira_porta_retrato"`; `cam25_foco(0.74, 0.50, 1.20, t=2.0)` |
| `favor_historia_feira_cena` · `if etapa == "preparar"; while not fh_feira_feita; else; if fh_oferecido is not False` · linha 72 | Confirmar a troca combinada | `fh_feira_feita = favor_trocar("feira", fh_oferecido, fh_recebido)`; `favor_escolher("feira", "escolha", fh_recebido)`; `favor_escolher("feira", "oferecido", fh_oferecido)`; `fh_nome_oferecido = __(FAVORES_HISTORIAS_ITENS[fh_oferecido]["nome"])`; `fh_nome_recebido = __(FAVORES_HISTORIAS_ITENS[fh_recebido]["nome"])` |
| `favor_historia_feira_cena` · `if etapa == "preparar"; while not fh_feira_feita; else; if fh_oferecido is not False` · linha 81 | Ficar com meu objeto e escolher outra lembrança | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `favor_historia_feira_cena` · `if etapa == "preparar"; while not fh_feira_feita` · linha 83 | Desenhar a curva da luminária | `favor_escolher("feira", "escolha", "desenho")`; `favor_entregar("feira", "feira_desenho")`; `fh_feira_feita = True`; `cam25_foco(0.62, 0.48, 1.22, t=2.6)` |
| `favor_historia_feira_cena` · `if etapa == "preparar"; while not fh_feira_feita` · linha 89 | Copiar a receita, anotando a lacuna | `favor_escolher("feira", "escolha", "receita")`; `favor_entregar("feira", "feira_receita")`; `fh_feira_feita = True`; `cam25_foco(0.62, 0.64, 1.22, t=1.8)` |
| `favor_historia_feira_cena` · `elif etapa == "retorno"; if favor_historia_valor("feira", "escolha") == "luminaria"` · linha 116 | Entregar a luminária a Nair | `favor_devolver("feira", "feira_luminaria")`; `favor_escolher("feira", "luminaria_devolvida", True)`; `cam25_foco(0.60, 0.42, 1.12, t=2.0)` |
| `favor_historia_feira_cena` · `elif etapa == "retorno"; if favor_historia_valor("feira", "escolha") == "luminaria"` · linha 122 | Explicar que ainda preciso combinar a entrega | `favor_escolher("feira", "luminaria_devolvida", False)` |
| `favor_historia_feira_cena` · `elif etapa == "retorno"; elif favor_historia_valor("feira", "escolha") == "feira_porta_retrato"` · linha 129 | Ficou. Já tem foto | Resposta: favor_nair "Ah, então ele já tá trabalhando!" |
| `favor_historia_feira_cena` · `elif etapa == "retorno"; elif favor_historia_valor("feira", "escolha") == "feira_porta_retrato"` · linha 131 | Ficou, mas ainda está vazio | Resposta: favor_nair "Sem pressa. Vazio ele também para em pé." |
| `favor_historia_feira_cena` · `elif etapa == "retorno"; elif favor_historia_valor("feira", "escolha") == "feira_caixa_costura"` · linha 140 | Fizeram, cada um no seu canto | Resposta: favor_nair "Que bom! Aqui eles viviam brigando." |
| `favor_historia_feira_cena` · `elif etapa == "retorno"; elif favor_historia_valor("feira", "escolha") == "feira_caixa_costura"` · linha 142 | Os botões ainda escapam | Resposta: favor_nair "Põe um paninho no fundo, era o que eu fazia." |
| `favor_historia_feira_cena` · `elif etapa == "retorno"; if favor_historia_valor("feira", "escolha") not in ("luminaria", "feira_porta_retrato", "feira_caixa_costura")` · linha 153 | Quero ver o que chegou de novo | Resposta: favor_nair "Chegou um bule sem tampa e uma tampa sem bule. E um não serve no outro, que eu já testei!" |
| `favor_historia_feira_cena` · `elif etapa == "retorno"; if favor_historia_valor("feira", "escolha") not in ("luminaria", "feira_porta_retrato", "feira_caixa_costura")` · linha 155 | Hoje só vim ver a senhora | Resposta: favor_nair "Senta, que essa cadeira continua sem ninguém querer carregar!" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 13 | `favor_historia_feira_cena` | `if etapa == "preparar"` |
| 30 | `favor_historia_feira_cena` | `if not _return` |
| 43 | `favor_historia_feira_cena` | `while not fh_feira_feita` |
| 49 | `favor_historia_feira_cena` | `if fh_feira_feita` |
| 52 | `favor_historia_feira_cena` | `else` |
| 56 | `favor_historia_feira_cena` | `if not fh_trocas` |
| 58 | `favor_historia_feira_cena` | `else` |
| 61 | `favor_historia_feira_cena` | `if fh_oferecido is not False` |
| 74 | `favor_historia_feira_cena` | `if fh_feira_feita` |
| 100 | `favor_historia_feira_cena` | `elif etapa == "retorno"` |
| 110 | `favor_historia_feira_cena` | `if favor_historia_valor("feira", "escolha") == "luminaria"` |
| 126 | `favor_historia_feira_cena` | `elif favor_historia_valor("feira", "escolha") == "feira_porta_retrato"` |
| 133 | `favor_historia_feira_cena` | `elif favor_historia_valor("feira", "escolha") == "feira_caixa_costura"` |
| 134 | `favor_historia_feira_cena` | `if favor_historia_valor("feira", "oferecido") in FAVORES_HISTORIAS_ITENS` |
| 136 | `favor_historia_feira_cena` | `else` |
| 144 | `favor_historia_feira_cena` | `elif favor_historia_valor("feira", "escolha") == "desenho"` |
| 146 | `favor_historia_feira_cena` | `elif favor_historia_valor("feira", "escolha") == "receita"` |
| 148 | `favor_historia_feira_cena` | `else` |
| 150 | `favor_historia_feira_cena` | `if favor_historia_valor("feira", "escolha") not in ("luminaria", "feira_porta_retrato", "feira_caixa_costura")` |
| 157 | `favor_historia_feira_cena` | `if (favor_historia_valor("feira", "escolha") in ("feira_porta_retrato", "feira_caixa_costura")` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 15 | `show favor_nair neutral at planos_pessoa(1240, 731, 0.29)` |
| 21 | `show favor_nair neutral at favor_corpo_feira` |
| 26 | `show favor_nair explicando at favor_corpo_feira` |
| 31 | `show favor_nair reacao at favor_corpo_feira` |
| 38 | `show favor_nair reacao at favor_corpo_feira` |
| 104 | `show favor_nair alternativo_neutral at planos_pessoa(1650, 1392, 0.84) zorder 42` |
| 109 | `show favor_nair alternativo_explicando at planos_pessoa(1650, 1392, 0.84) zorder 42` |
| 161 | `show favor_nair alternativo_reacao at planos_pessoa(1650, 1392, 0.84) zorder 42` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 4 | `favor_historia_feira` | `call favor_historia_feira_cena(etapa) from _favor_historia_feira_cena` |
| 25 | `favor_historia_feira_cena` | `call convivencia_trocar_contato("favor_nair")` |
| 29 | `favor_historia_feira_cena` | `call favor_historia_convite("feira")` |
| 34 | `favor_historia_feira_cena` | `call screen favor_folha(_("Mesa de trocas"), [(_("Caixa de costura"), _("Tampa riscada, divisória solta. Troca somente por item próprio aceito por Nair.")), (_("Luminária"), _("Empréstimo até a mesa de retirada da semana 8. Volta mesmo se couber no quarto.")), (_("Caderno de receitas"), _("Não sai da mesa. Pode copiar a receita, com a lacuna no tempo do forno marcada.")), (_("Rádio, bolsa e câmera"), _("Rádio remendado, sem garantia; bolsa para troca combinada; câmera com obturador emperrado, somente exposição."))], origem=_("Olhar não troca nem empresta objetos"), imagem=favor_historia_asset("feira_caixa_costura"))` |
| 59 | `favor_historia_feira_cena` | `call screen favor_folha(_("Sua parte da troca"), [(_("Só objetos próprios"), _("Material de estágio, empréstimos e objetos com destino reservado ficam de fora."))], [(i, n, _("Oferecer este objeto a Nair. Nada sai da mochila antes da confirmação final.")) for i, n in fh_trocas], origem=_("Troca local · pode cancelar"))` |
| 108 | `favor_historia_feira_cena` | `call convivencia_trocar_contato("favor_nair")` |

</details>

<!-- story-docs:end -->
