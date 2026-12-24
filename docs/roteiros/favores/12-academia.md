# Tem lugar para mim nessa aula?

**História opcional implementada nas três rotas.** Identificador: `academia`.

Antônio revê as informações da Passo Livre para que uma pessoa possa escolher a aula e chegar ao espaço sem depender de adivinhação.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `preparar` · Revisar a chegada com Antônio | 3–7 | `academia` | 45 min | -1 |
| `retorno` · Conferir o quadro na recepção | 4–8 | `academia` | 15 min | +0 |
| `continuidade` · Conhecer o grupo no estúdio | 5–8 | `academia` | 30 min | -1 |

Custos são da atividade; o trajeto é separado. Janelas não dispensam ordem, presença, tempo e energia disponíveis. Em regra há espera de uma semana entre etapas. As exceções e o contrato comum estão no [guia dos favores](README.md).

## Acontecimentos, escolhas e desfecho

Escolher formato das informações; orientar pelo caminho ou pelas perguntas; conferir página e quadro; depois observar o grupo ou conversar na visita. Cartão e carimbo dependem da escolha de recebê-los.

Conclui `pagina_e_quadro_conferidos`. Uma visita ao estúdio requer acompanhamento e agenda; possuir cartão não libera qualquer horário. O nome visível é Antônio, embora arquivos e IDs usem malu.

## Elenco, encenação e recursos

**Pessoas e animais:** Antônio, instrutor da Academia Passo Livre (`favor_malu`, ID preservado).

**Salas:** favor_academia_recepcao; favor_academia_estudio. O fundo efetivo depende de hora, sala e estado do mundo; consultar as tabelas em [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e a seleção em [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy).

**CGs chamadas nesta história:** `favor_academia`. Consulte [game/data/cgs.rpy](../../../game/data/cgs.rpy) para arquivos, variantes e condições de apresentação.

**Direção sonora:** academia / acolhimento. As chamadas literais de música no roteiro não representam toda a mixagem: [game/logic/audio_local.rpy](../../../game/logic/audio_local.rpy) seleciona contexto de lugar, atividade e personagem usando [game/data/audio_local.json](../../../game/data/audio_local.json). Aceite, conclusão e objetos têm feedback próprio.

### Objetos e documentos

| ID | Objeto | Regra de posse |
|---|---|---|
| `academia_cartao` | Cartão do grupo Passo Livre | presente ou produção própria; só entra ao receber |

A tabela é o conjunto de objetos possíveis; uma partida recebe somente os compatíveis com escolhas e eventos realizados. Nenhum presente é concedido por abrir o notebook.

## Fontes do roteiro

- [game/story/favores/12_academia.rpy](../../../game/story/favores/12_academia.rpy)
- [game/data/favores_historias.rpy](../../../game/data/favores_historias.rpy) · títulos, etapas, custos e objetos.
- [game/logic/favores.rpy](../../../game/logic/favores.rpy) · escolhas, etapas, posse e conclusão.
- [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy) · agenda, bloqueios, viagens e aparência.
- [game/tests](../../../game/tests) e [tools/test_favores_integracao.py](../../../tools/test_favores_integracao.py) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/12_academia.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `favor_historia_academia` · `if etapa == "preparar"` · linha 56 | Destacar o caminho até a recepção | `favor_escolher("academia", "orientacao", "caminho")` |
| `favor_historia_academia` · `if etapa == "preparar"` · linha 59 | Destacar o que perguntar antes de vir | `favor_escolher("academia", "orientacao", "perguntas")` |
| `favor_historia_academia` · `elif etapa == "retorno"` · linha 95 | Teria | Resposta: favor_malu "Então a página serviu para alguém como você." |
| `favor_historia_academia` · `elif etapa == "retorno"` · linha 97 | Eu ia aparecer sem avisar | Resposta: favor_malu "Eu também ia. Por isso, embaixo do horário, eu pus que é pra combinar antes." |
| `favor_historia_academia` · `elif etapa == "continuidade"` · linha 116 | Observar como organizam o espaço | `cam25_foco(0.4, 0.45, 1.14, t=2.4, prof=700, desfoque=0)`; `favor_escolher("academia", "visita", "observar")` |
| `favor_historia_academia` · `elif etapa == "continuidade"` · linha 120 | Participar da conversa de apresentação | `cam25_foco(0.5, 0.55, 1.1, t=2.4, prof=700, desfoque=0)`; `favor_escolher("academia", "visita", "conversa")` |

</details>

<details>
<summary>Opções confirmáveis nas folhas interativas</summary>

A seleção apenas apresenta a prévia; o botão de confirmação devolve o valor ao roteiro. Fechar a folha devolve `False` e pode deixar a etapa incompleta.

| Linha | Valor | Escolha | Prévia / consequência descrita |
|---|---|---|---|
| 45 | `horarios` | Mostrar horários e contato | Conversar sobre a primeira visita. Antônio responde antes de a pessoa sair de casa; sem contador de vagas. |
| 45 | `pedido` | Permitir pedido com confirmação posterior | Pedir uma vaga → Pedido registrado, aguardando resposta de Antônio. A pessoa pode voltar aos horários. |
| 62 | `conferido` | Conferir a página com o quadro | Os dois mostram a mesma condição. Antônio aprova a revisão. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 16 | `favor_historia_academia` | `if etapa == "preparar"` |
| 33 | `favor_historia_academia` | `if not _return` |
| 46 | `favor_historia_academia` | `if _return is False` |
| 51 | `favor_historia_academia` | `if _return == "pedido"` |
| 53 | `favor_historia_academia` | `else` |
| 63 | `favor_historia_academia` | `if _return is False` |
| 74 | `favor_historia_academia` | `elif etapa == "retorno"` |
| 83 | `favor_historia_academia` | `if favor_historia_valor("academia", "formato") == "pedido"` |
| 85 | `favor_historia_academia` | `else` |
| 89 | `favor_historia_academia` | `if favor_historia_valor("academia", "orientacao") == "caminho"` |
| 91 | `favor_historia_academia` | `else` |
| 106 | `favor_historia_academia` | `elif etapa == "continuidade"` |
| 126 | `favor_historia_academia` | `if favor_historia_valor("academia", "carimbo")` |
| 128 | `favor_historia_academia` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 40 | `$ cg_mostrar("favor_academia")` |
| 108 | `show g3_grupo academia` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 26 | `favor_historia_academia` | `call convivencia_trocar_contato("favor_malu")` |
| 32 | `favor_historia_academia` | `call favor_historia_convite("academia")` |
| 37 | `favor_historia_academia` | `call screen favor_folha(_("Entrar sem adivinhar"), [(_("Quadro"), _("Horário regular separado da alteração desta semana. Novas pessoas precisam combinar antes.")), (_("Caminho observado"), _("Entrada → recepção → banco de apoio. Condições não verificadas continuam como pergunta.")), (_("Cartão de resposta"), _("Recebido significa lido. Confirmado significa que Antônio combinou a visita. Uma palavra não substitui a outra."))], origem=_("Passo Livre · recepção"), imagem=favor_historia_asset("academia_folha_mural", "artefatos"))` |
| 45 | `favor_historia_academia` | `call screen favor_folha(_("Como pedir a primeira visita"), [(_("Horários demonstrativos"), _("Terça, 10h; quarta, 16h; sexta, 15h. Informação fictícia para comparar a página; não confirma vaga."))], [("horarios", _("Mostrar horários e contato"), _("Conversar sobre a primeira visita. Antônio responde antes de a pessoa sair de casa; sem contador de vagas.")), ("pedido", _("Permitir pedido com confirmação posterior"), _("Pedir uma vaga → Pedido registrado, aguardando resposta de Antônio. A pessoa pode voltar aos horários."))], origem=_("Simulação local · sem envio ou dados de saúde"))` |
| 62 | `favor_historia_academia` | `call screen favor_folha(_("Conferência de chegada"), [(_("Quadro e página"), _("Recebe novas pessoas mediante confirmação.")), (_("Leitura ampliada"), _("Horário primeiro, condição da visita em seguida, ação depois da explicação inteira. Use a rolagem para conferir o fim.")), (_("Estado da demonstração"), _("Pedido registrado não vira vaga. Nenhum participante real foi inscrito."))], [("conferido", _("Conferir a página com o quadro"), _("Os dois mostram a mesma condição. Antônio aprova a revisão."))], origem=_("Demonstração sem inscrição real"))` |
| 73 | `favor_historia_academia` | `call favor_historia_presente("academia", "academia_cartao", _("Antônio oferece o cartão do grupo, ainda sem carimbo. Possuir o papel não confirma vaga nem presença."))` |
| 81 | `favor_historia_academia` | `call convivencia_trocar_contato("favor_malu")` |
| 104 | `favor_historia_academia` | `call favor_historia_acesso("academia", _("Antônio oferece uma apresentação do grupo no estúdio: trinta minutos, com horário confirmado. Pode observar a montagem ou participar da conversa; não há prescrição de exercício."))` |
| 114 | `favor_historia_academia` | `call convivencia_trocar_contato("favor_malu")` |

</details>

<!-- story-docs:end -->
