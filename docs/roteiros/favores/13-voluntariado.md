# Sábado não tem gente infinita

**História opcional implementada nas três rotas.** Identificador: `voluntariado`.

Aline precisa combinar oficinas com o número real de pessoas disponíveis. O calendário de sábado deve distinguir atividade confirmada de tarde ainda sem equipe.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `preparar` · Combinar a manhã de oficinas | 4–7 | `pontes` | 45 min | -1 |
| `retorno` · Ouvir o que aconteceu no sábado | 5–8 | `pontes` | 30 min | +0 |
| `continuidade` · Fazer um caderno com Aline | 6–8 | `pontes` | 45 min | -1 |

Custos são da atividade; o trajeto é separado. Janelas não dispensam ordem, presença, tempo e energia disponíveis. Em regra há espera de uma semana entre etapas. As exceções e o contrato comum estão no [guia dos favores](README.md).

## Acontecimentos, escolhas e desfecho

Escolher plano e mesa comprida ou duas mesas; marcar tarde adiada ou não programada conforme plano; no retorno guardar foto de mesa ou relato. Na sessão reservada, reforçar caderno ou desenhar uma marca.

Conclui `calendario_e_devolutiva`, após ouvir o que ocorreu. A chave da sala é empréstimo devolvido ao fim da sessão; o caderno produzido é objeto próprio.

## Elenco, encenação e recursos

**Pessoas e animais:** Aline e participantes do Centro Comunitário Pontes.

**Salas:** favor_pontes_sala; favor_pontes_fazer. O fundo efetivo depende de hora, sala e estado do mundo; consultar as tabelas em [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e a seleção em [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy).

**CGs chamadas nesta história:** `favor_voluntariado`. Consulte [game/data/cgs.rpy](../../../game/data/cgs.rpy) para arquivos, variantes e condições de apresentação.

**Direção sonora:** pontes / atividade comunitária. As chamadas literais de música no roteiro não representam toda a mixagem: [game/logic/audio_local.rpy](../../../game/logic/audio_local.rpy) seleciona contexto de lugar, atividade e personagem usando [game/data/audio_local.json](../../../game/data/audio_local.json). Aceite, conclusão e objetos têm feedback próprio.

### Objetos e documentos

| ID | Objeto | Regra de posse |
|---|---|---|
| `pontes_chave` | Chave da sessão na sala de fazer | tem dono e devolução; não é presente |
| `pontes_caderno` | Caderno feito no Centro Pontes | presente ou produção própria; só entra ao receber |

A tabela é o conjunto de objetos possíveis; uma partida recebe somente os compatíveis com escolhas e eventos realizados. Nenhum presente é concedido por abrir o notebook.

## Fontes do roteiro

- [game/story/favores/13_voluntariado.rpy](../../../game/story/favores/13_voluntariado.rpy)
- [game/data/favores_historias.rpy](../../../game/data/favores_historias.rpy) · títulos, etapas, custos e objetos.
- [game/logic/favores.rpy](../../../game/logic/favores.rpy) · escolhas, etapas, posse e conclusão.
- [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy) · agenda, bloqueios, viagens e aparência.
- [game/tests](../../../game/tests) e [tools/test_favores_integracao.py](../../../tools/test_favores_integracao.py) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/13_voluntariado.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `favor_historia_voluntariado` · `if etapa == "preparar"` · linha 54 | Uma mesa comprida, ferramentas no centro | `favor_escolher("voluntariado", "mesa", "comprida")` |
| `favor_historia_voluntariado` · `if etapa == "preparar"` · linha 57 | Duas mesas menores, materiais divididos | `favor_escolher("voluntariado", "mesa", "duas")` |
| `favor_historia_voluntariado` · `if etapa == "preparar"` · linha 62 | Entregar o calendário revisado a Aline | `favor_escolher("voluntariado", "calendario_aprovado", True)`; `favor_retornar("voluntariado", "preparar")` |
| `favor_historia_voluntariado` · `if etapa == "preparar"` · linha 67 | Deixar como rascunho, sem substituir o aviso | `localidades_conteudo_limpar()`; `g3_fecha(fh_cena_antes)`; `return False` |
| `favor_historia_voluntariado` · `elif etapa == "retorno"` · linha 103 | Guardar foto consentida da mesa vazia e do caderno | `favor_escolher("voluntariado", "lembranca", "foto_mesa")` |
| `favor_historia_voluntariado` · `elif etapa == "retorno"` · linha 106 | Guardar só uma anotação do relato | `favor_escolher("voluntariado", "lembranca", "relato")` |
| `favor_historia_voluntariado` · `elif etapa == "continuidade"` · linha 133 | Reforçar a dobra antes de encerrar | `favor_escolher("voluntariado", "caderno", "reforcado")` |
| `favor_historia_voluntariado` · `elif etapa == "continuidade"` · linha 136 | Manter a marca e terminar o caderno | `favor_escolher("voluntariado", "caderno", "marca")` |

</details>

<details>
<summary>Opções confirmáveis nas folhas interativas</summary>

A seleção apenas apresenta a prévia; o botão de confirmação devolve o valor ao roteiro. Fechar a folha devolve `False` e pode deixar a etapa incompleta.

| Linha | Valor | Escolha | Prévia / consequência descrita |
|---|---|---|---|
| 41 | `turnos` | Manhã confirmada e tarde explicitamente pendente | Cadernos, 10h–12h, Aline com apoio de Rosa. Carimbos, 14h–16h, só se Davi confirmar; avisar antes do sábado. |
| 41 | `menor` | Uma oficina menor pela manhã | Cadernos, 10h–12h. Carimbos ficam para próxima data a combinar; ninguém cobre um turno imaginário. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 13 | `favor_historia_voluntariado` | `if etapa == "preparar"` |
| 25 | `favor_historia_voluntariado` | `if not _return` |
| 42 | `favor_historia_voluntariado` | `if _return is False` |
| 72 | `favor_historia_voluntariado` | `elif etapa == "retorno"` |
| 75 | `favor_historia_voluntariado` | `if favor_historia_valor("voluntariado", "plano") == "turnos"` |
| 79 | `favor_historia_voluntariado` | `else` |
| 88 | `favor_historia_voluntariado` | `if favor_historia_valor("voluntariado", "tarde") == "adiada"` |
| 90 | `favor_historia_voluntariado` | `else` |
| 93 | `favor_historia_voluntariado` | `if favor_historia_valor("voluntariado", "mesa") == "comprida"` |
| 95 | `favor_historia_voluntariado` | `else` |
| 112 | `favor_historia_voluntariado` | `elif etapa == "continuidade"` |
| 118 | `favor_historia_voluntariado` | `if not fh_chave` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 27 | `$ localidades_conteudo_limpar()` |
| 30 | `$ localidades_conteudo_mostrar("pontes", "preparar")` |
| 36 | `$ cg_mostrar("favor_voluntariado")` |
| 44 | `$ localidades_conteudo_limpar()` |
| 69 | `$ localidades_conteudo_limpar()` |
| 82 | `$ localidades_conteudo_mostrar("pontes", "retorno")` |
| 120 | `$ localidades_conteudo_limpar()` |
| 123 | `$ localidades_conteudo_mostrar("pontes", "continuidade")` |
| 142 | `$ localidades_conteudo_limpar()` |
| 148 | `$ localidades_conteudo_limpar()` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 19 | `favor_historia_voluntariado` | `call convivencia_trocar_contato("favor_aline")` |
| 24 | `favor_historia_voluntariado` | `call favor_historia_convite("voluntariado")` |
| 31 | `favor_historia_voluntariado` | `call screen favor_folha(_("Quem cabe no papel"), [(_("Aline · confirmado"), _("Manhã, oficina de cadernos e organização. Precisa sair às 12h.")), (_("Rosa · confirmado"), _("10h–12h, apoio de montagem e recolhimento. Não ofereceu dar uma oficina.")), (_("Davi · aguardando resposta"), _("Chega às 14h; ainda não confirmou se fica até 16h.")), (_("Pessoa extra"), _("Cartão vazio. Não representa alguém confirmado."))], origem=_("Disponibilidades fictícias · Janela Aberta"), imagem=favor_historia_asset("pontes_cartoes_disponibilidade", "artefatos"))` |
| 41 | `favor_historia_voluntariado` | `call screen favor_folha(_("O sábado possível"), [(_("O que Aline quer preservar"), _("Uma mesa onde dê para terminar algo e tempo para Rosa recolher o material sem esticar o dia."))], [("turnos", _("Manhã confirmada e tarde explicitamente pendente"), _("Cadernos, 10h–12h, Aline com apoio de Rosa. Carimbos, 14h–16h, só se Davi confirmar; avisar antes do sábado.")), ("menor", _("Uma oficina menor pela manhã"), _("Cadernos, 10h–12h. Carimbos ficam para próxima data a combinar; ninguém cobre um turno imaginário."))], origem=_("Calendário revisado, ainda não oficina realizada"))` |
| 77 | `favor_historia_voluntariado` | `call convivencia_trocar_contato("favor_aline")` |
| 89 | `favor_historia_voluntariado` | `call screen favor_folha(_("Mural do sábado"), [(_("Manhã · realizada"), _("Cadernos, 10h–12h, com Aline e Rosa. A mesa foi guardada às 12h.")), (_("Tarde · adiada"), _("Carimbos, 14h–16h, não aconteceram: Davi avisou antes que não ficaria. Sem data nova, e ninguém cobriu o turno.")), (_("Você"), _("Ouviu o relato de Aline. Não esteve na oficina, e o mural não diz que esteve."))], origem=_("Aviso afixado depois do sábado"))` |
| 91 | `favor_historia_voluntariado` | `call screen favor_folha(_("Mural do sábado"), [(_("Manhã · realizada"), _("Cadernos, 10h–12h, com Aline e Rosa. A mesa foi guardada às 12h.")), (_("Tarde · sem data"), _("Os carimbos ficaram na caixa. A próxima data ainda está por combinar.")), (_("Você"), _("Ouviu o relato de Aline. Não esteve na oficina, e o mural não diz que esteve."))], origem=_("Aviso afixado depois do sábado"))` |
| 111 | `favor_historia_voluntariado` | `call favor_historia_acesso("voluntariado", _("Aline oferece consultar uma reserva de quarenta e cinco minutos na sala de fazer, para montar seu próprio caderno. A chave só é retirada presencialmente na sessão e devolvida antes de sair."))` |
| 115 | `favor_historia_voluntariado` | `call convivencia_trocar_contato("favor_aline")` |

</details>

<!-- story-docs:end -->
