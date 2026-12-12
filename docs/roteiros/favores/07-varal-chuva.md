# O varal depois da chuva

**História opcional implementada nas três rotas.** Identificador: `varal_chuva`.

A exposição precisa caber no abrigo sem bloquear passagem nem reduzir as decisões das autoras a uma solução do protagonista. Iara mantém a autoria das janelas e da impressão.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `preparar` · Montar a exposição coberta | 5–6 | `aterro` | 45 min | -1 |
| `retorno` · Ver o abrigo depois da montagem | 6–8 | `aterro` | 15 min | +0 |
| `continuidade` · Conversar sobre a impressão | 7–8 | `aterro` | 15 min | +0 |

Custos são da atividade; o trajeto é separado. Janelas não dispensam ordem, presença, tempo e energia disponíveis. Em regra há espera de uma semana entre etapas. As exceções e o contrato comum estão no [guia dos favores](README.md).

## Acontecimentos, escolhas e desfecho

Ajudar parcialmente ou confirmar uma composição; prever segunda etapa sem inventar data; no retorno realizar troca quando disponível, deixar pendente ou encerrar lembrete. Uma impressão pode ficar na mochila ou ganhar lugar no quarto.

A montagem confirmada conclui `montagem_confirmada`. Retorno e continuidade conservam o que foi feito; a segunda etapa não aparece concluída apenas por ter sido proposta. A mesa da Copa ocupa outro ponto do abrigo.

## Elenco, encenação e recursos

**Pessoas e animais:** Iara, Dora, Seu Ademar e participantes da montagem.

**Salas:** favor_aterro. O fundo efetivo depende de hora, sala e estado do mundo; consultar as tabelas em [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e a seleção em [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy).

**CGs chamadas nesta história:** `favor_varal_chuva_noite`, `favor_varal_chuva`. Consulte [game/data/cgs.rpy](../../../game/data/cgs.rpy) para arquivos, variantes e condições de apresentação.

**Direção sonora:** orla_parque; chuva na situação do Varal. As chamadas literais de música no roteiro não representam toda a mixagem: [game/logic/audio_local.rpy](../../../game/logic/audio_local.rpy) seleciona contexto de lugar, atividade e personagem usando [game/data/audio_local.json](../../../game/data/audio_local.json). Aceite, conclusão e objetos têm feedback próprio.

### Objetos e documentos

| ID | Objeto | Regra de posse |
|---|---|---|
| `varal_impressao` | Impressão da janela da tarde · Iara | presente ou produção própria; só entra ao receber |

A tabela é o conjunto de objetos possíveis; uma partida recebe somente os compatíveis com escolhas e eventos realizados. Nenhum presente é concedido por abrir o notebook.

## Fontes do roteiro

- [game/story/favores/07_varal.rpy](../../../game/story/favores/07_varal.rpy)
- [game/data/favores_historias.rpy](../../../game/data/favores_historias.rpy) · títulos, etapas, custos e objetos.
- [game/logic/favores.rpy](../../../game/logic/favores.rpy) · escolhas, etapas, posse e conclusão.
- [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy) · agenda, bloqueios, viagens e aparência.
- [game/tests](../../../game/tests) e [tools/test_favores_integracao.py](../../../tools/test_favores_integracao.py) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/07_varal.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `favor_historia_varal_chuva_cena` · `elif etapa == "retorno"; else` · linha 97 | Manter a lembrança da segunda etapa pendente | `favor_escolher("varal_chuva", "etapa_posterior", "pendente")` |
| `favor_historia_varal_chuva_cena` · `elif etapa == "retorno"; else` · linha 100 | Encerrar meu lembrete, sem marcar a etapa como realizada | `favor_escolher("varal_chuva", "etapa_posterior", "lembrete_encerrado")` |
| `favor_historia_varal_chuva_cena` · `elif etapa == "continuidade"; if favor_historia_valor("varal_chuva", "presente_varal_impressao")` · linha 115 | Guardar a impressão para minha parede | `favor_escolher("varal_chuva", "destino_impressao", "quarto")` |
| `favor_historia_varal_chuva_cena` · `elif etapa == "continuidade"; if favor_historia_valor("varal_chuva", "presente_varal_impressao")` · linha 118 | Continuar protegendo na mochila | `favor_escolher("varal_chuva", "destino_impressao", "mochila")` |

</details>

<details>
<summary>Opções confirmáveis nas folhas interativas</summary>

A seleção apenas apresenta a prévia; o botão de confirmação devolve o valor ao roteiro. Fechar a folha devolve `False` e pode deixar a etapa incompleta.

| Linha | Valor | Escolha | Prévia / consequência descrita |
|---|---|---|---|
| 48 | `rodizio` | Rodízio anunciado, com as três janelas juntas depois | Primeiro grupo agora. Dora assume a troca; o segundo inclui as três janelas quando a mãe de Iara chegar. |
| 48 | `historia` | Foto da tarde e história contada por Iara | Iara escolhe uma foto. Você acompanha o começo da conversa até seu horário; ela pode parar. |
| 48 | `segunda_etapa` | Guardar o conjunto para uma etapa a confirmar | Obras menores hoje. As três janelas ficam protegidas, com data explicitamente pendente. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 12 | `favor_historia_varal_chuva_cena` | `if etapa == "preparar"` |
| 23 | `favor_historia_varal_chuva_cena` | `if not _return` |
| 49 | `favor_historia_varal_chuva_cena` | `if _return is False` |
| 55 | `favor_historia_varal_chuva_cena` | `if _return == "rodizio"` |
| 58 | `favor_historia_varal_chuva_cena` | `elif _return == "historia"` |
| 62 | `favor_historia_varal_chuva_cena` | `else` |
| 67 | `favor_historia_varal_chuva_cena` | `if favor_historia_valor("varal_chuva", "composicao") == "rodizio"` |
| 69 | `favor_historia_varal_chuva_cena` | `elif favor_historia_valor("varal_chuva", "composicao") == "historia"` |
| 71 | `favor_historia_varal_chuva_cena` | `else` |
| 75 | `favor_historia_varal_chuva_cena` | `elif etapa == "retorno"` |
| 84 | `favor_historia_varal_chuva_cena` | `if favor_historia_valor("varal_chuva", "composicao") == "rodizio"` |
| 89 | `favor_historia_varal_chuva_cena` | `elif favor_historia_valor("varal_chuva", "composicao") == "historia"` |
| 93 | `favor_historia_varal_chuva_cena` | `else` |
| 109 | `favor_historia_varal_chuva_cena` | `elif etapa == "continuidade"` |
| 111 | `favor_historia_varal_chuva_cena` | `if favor_historia_valor("varal_chuva", "presente_varal_impressao")` |
| 121 | `favor_historia_varal_chuva_cena` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 10 | `show varal_exposicao behind favor_pessoa, favor_pessoa_2, favor_dora, favor_iara` |
| 14 | `show favor_dora neutral at favor_corpo_varal_esquerda` |
| 15 | `show favor_iara neutral at favor_corpo_varal_direita` |
| 20 | `show favor_dora explicando at favor_corpo_varal_esquerda` |
| 24 | `show favor_iara reacao at favor_corpo_varal_direita` |
| 30 | `$ cg_mostrar("favor_varal_chuva_noite" if time_period() == "noite" else "favor_varal_chuva")` |
| 35 | `show favor_dora reacao at favor_corpo_varal_esquerda` |
| 40 | `show favor_iara explicando at favor_corpo_varal_direita` |
| 43 | `show favor_iara reacao at favor_corpo_varal_direita` |
| 76 | `show favor_dora alternativo_neutral at favor_corpo_varal_esquerda` |
| 77 | `show favor_iara alternativo_neutral at favor_corpo_varal_direita` |
| 82 | `show favor_dora alternativo_explicando at favor_corpo_varal_esquerda` |
| 83 | `show favor_iara alternativo_explicando at favor_corpo_varal_direita` |
| 103 | `show favor_iara alternativo_reacao at favor_corpo_varal_direita` |
| 105 | `show favor_dora alternativo_reacao at favor_corpo_varal_esquerda` |
| 110 | `show favor_iara alternativo_neutral at favor_corpo_varal_direita` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 4 | `favor_historia_varal_chuva` | `call favor_historia_varal_chuva_cena(etapa) from _favor_historia_varal_chuva_cena` |
| 17 | `favor_historia_varal_chuva_cena` | `call convivencia_trocar_contato("favor_dora")` |
| 19 | `favor_historia_varal_chuva_cena` | `call convivencia_trocar_contato("favor_iara")` |
| 22 | `favor_historia_varal_chuva_cena` | `call favor_historia_convite("varal_chuva")` |
| 47 | `favor_historia_varal_chuva_cena` | `call screen favor_folha(_("O que cabe no abrigo"), [(_("Passagem central"), _("Manter livre. Uma pessoa com carrinho precisa atravessar.")), (_("Linha disponível"), _("Três impressões leves. Molduras pesadas ficam fora do varal.")), (_("Materiais e autoria"), _("Aquarelas úmidas ficam com as autoras. Etiquetas são refeitas consultando o registro e quem fez a obra.")), (_("Três janelas"), _("Manhã, tarde e noite; a comparação pertence ao conjunto de Iara."))], origem=_("Montagem coberta · chuva desta cena"), imagem=favor_historia_asset("varal_impressoes", "artefatos"))` |
| 48 | `favor_historia_varal_chuva_cena` | `call screen favor_folha(_("O que aparece hoje"), [(_("Nenhuma composição mostra tudo"), _("Guardar uma obra exige combinar o que acontece com ela depois."))], [("rodizio", _("Rodízio anunciado, com as três janelas juntas depois"), _("Primeiro grupo agora. Dora assume a troca; o segundo inclui as três janelas quando a mãe de Iara chegar.")), ("historia", _("Foto da tarde e história contada por Iara"), _("Iara escolhe uma foto. Você acompanha o começo da conversa até seu horário; ela pode parar.")), ("segunda_etapa", _("Guardar o conjunto para uma etapa a confirmar"), _("Obras menores hoje. As três janelas ficam protegidas, com data explicitamente pendente."))], origem=_("Decisão conversada com Dora e Iara"))` |
| 79 | `favor_historia_varal_chuva_cena` | `call convivencia_trocar_contato("favor_dora")` |
| 81 | `favor_historia_varal_chuva_cena` | `call convivencia_trocar_contato("favor_iara")` |
| 107 | `favor_historia_varal_chuva_cena` | `call favor_historia_presente("varal_chuva", "varal_impressao", _("Iara oferece uma impressão pequena, autorizada para uso pessoal. Você pode deixar com ela."))` |
| 113 | `favor_historia_varal_chuva_cena` | `call convivencia_trocar_contato("favor_iara")` |

</details>

<!-- story-docs:end -->
