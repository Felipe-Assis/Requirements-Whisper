# Histórias opcionais da cidade

Os 20 favores do mapa são histórias implementadas, disponíveis nas três rotas. São opcionais: participar muda encontros, objetos, registros e aparência do mundo; não aprova automaticamente a entrega do estágio. O jardim de Joice é um arco paralelo, documentado junto ao retrato.

| História | ID | Arco |
|---|---|---|
| [Mostra dos três minutos](01-mostra.md) | `mostra` | 4 etapas principais |
| [Prova de consulta](02-prova.md) | `prova` | 4 etapas principais |
| [Bonita quando se move](03-concurso-joice.md) | `concurso_joice` | 5 etapas principais |
| [Feira das coisas que ainda servem](04-feira.md) | `feira` | 2 etapas principais |
| [Jantar para sete, panelas para três](05-jantar.md) | `jantar` | 3 etapas principais |
| [O filme que termina antes da hora](06-cineclube.md) | `cineclube` | 4 etapas principais |
| [O varal depois da chuva](07-varal-chuva.md) | `varal_chuva` | 3 etapas principais |
| [Campus pelo avesso](08-campus-avesso.md) | `campus_avesso` | 5 etapas principais |
| [Uma foto só minha](09-foto-joice.md) | `foto_joice` | 3 etapas principais |
| [Uma vitrine, duas histórias](10-portfolio.md) | `portfolio` | 3 etapas principais |
| [O catálogo que ficou grande demais](11-catalogo.md) | `catalogo` | 3 etapas principais |
| [Tem lugar para mim nessa aula?](12-academia.md) | `academia` | 3 etapas principais |
| [Sábado não tem gente infinita](13-voluntariado.md) | `voluntariado` | 3 etapas principais |
| [Conhecer antes de levar](14-animais.md) | `animais` | 3 etapas principais |
| [A tabela também joga](15-campeonato-proposta.md) | `copa_aterro` | 4 etapas principais |
| [Final, agora vai](17-versoes-joice.md) | `versoes_joice` | 3 etapas principais |
| [A conta que não fecha](18-conta-sopa.md) | `conta_sopa` | 3 etapas principais |
| [Dois camisas 10](19-camisas.md) | `camisas` | 3 etapas principais |
| [A plaquinha do Pingo](20-plaquinha.md) | `plaquinha` | 3 etapas principais |
| [Uma página para os desenhos](21-pagina-joice.md) | `pagina_joice` | 7 etapas principais |
| [Um convite](22-um-convite.md) | `convite_joice` | encontro pelo celular, fora do mapa; até 2 |

## Como entrar e acompanhar

O mapa oferece apenas as etapas compatíveis com a semana, o bloco, as etapas anteriores e as pessoas presentes. Viajar e realizar a atividade têm custos separados, informados antes de confirmar. Dentro do mesmo prédio, portas e “Outras salas” permitem trocar entre salas abertas sem uma nova viagem. As salas reservadas só aparecem quando a visita combinada pode acontecer.

O convite pode ser aceito, adiado ou recusado. O aceite entra em Mochila → Notebook → Favores. Ele não equivale a conclusão. Uma recusa registrada bloqueia as etapas seguintes daquele favor; um adiamento mantém o convite enquanto sua janela existir. A atividade iniciada é cobrada uma única vez, mesmo que uma folha seja fechada e retomada; uma nova viagem continua custando o trajeto real.

## Ordem e limites do calendário

A tabela de cada ficha mostra a janela nominal, não uma promessa de disponibilidade. `favor_etapa_bloqueio()` confere bloco (`principal` ou `legado`), janela, repetição, recusa, ordem, espera e pré-requisitos. O mapa de favores é apresentado a partir da semana 3; as visitas do jardim dependem das oportunidades próprias de Joice. A campanha termina na semana 8.

Em geral a etapa seguinte exige que a anterior tenha ocorrido em uma semana passada. Exceções declaradas: seleção de Campus pelo avesso pode seguir o segundo passeio na mesma semana; os bilhetes de Uma página para os desenhos podem seguir o ateliê na mesma semana; retorno do concurso pode seguir o relato na semana 8. A continuidade exige conclusão e visita solicitada (`acesso=True`) em semana anterior, admitindo a última semana da janela. Varal e retrato são continuidade de conversa: exigem retorno, sem reserva fictícia. As sessões alternativas do cineclube exigem a visita à cabine concluída.

Concurso, Campus pelo avesso e retrato exigem conhecer Joice. O retrato exige dois encontros; confirmar o concurso exige ter realizado o encontro dela na semana 6. No concurso, relato da semana 8 substitui a presença no evento da 7, preservando a ausência como ausência. No jardim, convite de casa e presença são obrigatórios; tigela e retorno acontecem depois da visita inicial, em outra semana.

## Estados e consequências

`favores_aceitos` guarda aceite, rota e ocasião. `favores_dados` conserva escolhas, etapas realizadas, resultado, conclusão, cobranças e pedido de acesso. `favores_itens` guarda a posse única e os estados de objetos próprios, documentos, empréstimos e transferências. As alterações usam cópias para o rollback restaurar escolha, objeto e conclusão em conjunto.

Uma folha oferece prévia e confirmação; selecionar não publica. Presente pode ser recusado sem apagar o encontro. Empréstimos conservam dono, prazo e devolução. Trocas retiram o objeto oferecido. Fotografias privadas ou descartadas não aparecem em murais públicos por leitura do notebook. Lembranças no quarto dependem de posse e destino escolhidos. O epílogo reconhece apenas histórias realizadas.

## Leitura para expansão e balanceamento

Cada ficha traz resumo, calendário, escolhas, critério de conclusão, pessoas, salas, CGs, áudio, objetos e um índice técnico dos menus e condições. Use o mesmo conjunto ao acrescentar uma história: a cena precisa de janela alcançável, escolhas persistentes, conclusão verificável e retorno que caiba até a semana 8. Custos não incluem viagem; compare roteiros levando em conta os trajetos de cada rota.

A densidade pode ser comparada por número de etapas, minutos, escolhas, estados, itens, CGs e retornos. Mais etapas não significam necessariamente maior duração de leitura ou melhor conteúdo. Sem cronometrar partidas humanas, os minutos do relógio são orçamento ficcional e não duração real.

## Convite, presente e acesso: escolhas compartilhadas

As histórias reutilizam os menus abaixo. Aceitar o favor, aceitar um objeto e solicitar uma visita são decisões distintas. Fonte: [00_comum.rpy](../../../game/story/favores/00_comum.rpy).

<!-- story-docs:begin game/story/favores/00_comum.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `favor_historia_convite` · linha 206 | Aceitar este favor: [fh_convite!t] | `favor_iniciar(favor_id)`; `favor_escolher(favor_id, "convite", "aceito")`; `return True` |
| `favor_historia_convite` · linha 211 | Conferir a agenda e decidir depois | `favor_escolher(favor_id, "convite", "adiado")`; `return False` |
| `favor_historia_convite` · linha 215 | Recusar este favor | `favor_escolher(favor_id, "convite", "recusado")`; `return False` |
| `favor_historia_presente` · linha 223 | Aceitar a lembrança | `favor_entregar(favor_id, item_id)`; `favor_escolher(favor_id, "presente_" + item_id, True)` |
| `favor_historia_presente` · linha 226 | Agradecer e deixar com quem ofereceu | `favor_escolher(favor_id, "presente_" + item_id, False)` |
| `favor_historia_acesso` · linha 234 | Quero ver se dá pra marcar a visita | `favor_escolher(favor_id, "acesso", True)` |
| `favor_historia_acesso` · linha 237 | Prefiro ficar com o encontro de hoje | `favor_escolher(favor_id, "acesso", False)` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 36 | `` | `if not prova` |
| 59 | `` | `if orientada` |
| 62 | `` | `if not prova` |
| 66 | `` | `if prova` |
| 68 | `` | `else` |
| 72 | `` | `if selecionada is not None` |
| 76 | `` | `if not prova` |
| 81 | `` | `for valor, titulo_opcao, previa in opcoes` |
| 82 | `` | `if valor == selecionada` |
| 84 | `` | `if isinstance(imagem, (tuple, list))` |
| 87 | `` | `for caminho in imagem` |
| 88 | `` | `if renpy.loadable(caminho)` |
| 90 | `` | `elif imagem and renpy.loadable(imagem)` |
| 92 | `` | `if interface and _joice_previa_valida(interface)` |
| 93 | `` | `if interface["rota"] == "saude"` |
| 95 | `` | `elif interface["rota"] == "corporativo"` |
| 97 | `` | `else` |
| 99 | `` | `for cabecalho, corpo in cartoes` |
| 103 | `` | `if not prova` |
| 124 | `` | `if solucao` |
| 133 | `` | `for indice, (valor, titulo_opcao, previa) in enumerate(opcoes)` |
| 149 | `` | `if opcoes` |
| 151 | `` | `else` |
| 153 | `` | `if prova` |
| 162 | `` | `if opcoes` |
| 178 | `` | `else` |
| 181 | `` | `if opcoes` |
| 201 | `favor_historia_convite` | `if favor_id in favores_aceitos` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 202 | `$ rw_audio_direct("atividade")` |
| 209 | `$ rw_audio_direct("atividade")` |

</details>

<!-- story-docs:end -->

## Referências

- [Campanhas e arco de Joice](../README.md)
- [Atlas visual e de recursos](../../catalogo/integral.html)
- [Catálogo dos favores](../../catalogo/sidequests.html)
- [Etapas e custos](../../../game/data/favores_historias.rpy)
- [Salas, objetos e circulação](../../../game/data/favores_mundo.rpy)
- [Regras de agenda](../../../game/logic/favores_mundo.rpy)
- [Estado e posse](../../../game/logic/favores.rpy)
