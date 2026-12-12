# O filme que termina antes da hora

**História opcional implementada nas três rotas.** Identificador: `cineclube`.

A cópia recebida não sustenta a sessão longa prometida. Celina e o jogador escolhem uma programação que possa realmente ser exibida, com duração e créditos corretos.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `preparar` · Conferir a cópia que chegou | 5–6 | `cineclube` | 45 min | +0 |
| `evento` · Participar da sessão combinada | 6–7 | `cineclube` | 60 min | +0 |
| `retorno` · Rever o programa no foyer | 7–8 | `cineclube` | 15 min | +0 |
| `continuidade` · Conhecer a cabine com Celina | 7–8 | `cineclube` | 20 min | +0 |
| `filme_mare_estrelas`, `filme_ponte_nuvens`, `filme_cidade_orbital` · sessões independentes | 7–8 | `cineclube` | 20 min cada | +0 |

Custos são da atividade; o trajeto é separado. Janelas não dispensam ordem, presença, tempo e energia disponíveis. Em regra há espera de uma semana entre etapas. As exceções e o contrato comum estão no [guia dos favores](README.md).

## Acontecimentos, escolhas e desfecho

Escolher formato da sessão com trecho autorizado ou roda; registrar foto de grupo autorizado ou cadeiras; guardar relato. Conhecer a cabine é visita separada. Depois dela, três sessões alternativas são atividades próprias.

Conclui quando o formato combinado acontece (`formato_realizado`). A cópia longa de Quando a rua acorda permanece pendente. Maré de Estrelas, A Ponte das Nuvens e Cidade Orbital só contam como assistidos ao terminar suas sessões.

## Elenco, encenação e recursos

**Pessoas e animais:** Celina e público do Cineclube do Centro.

**Salas:** favor_cine_foyer; favor_cine_sala; favor_cine_cabine. O fundo efetivo depende de hora, sala e estado do mundo; consultar as tabelas em [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e a seleção em [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy).

**CGs chamadas nesta história:** `favor_cineclube`. Consulte [game/data/cgs.rpy](../../../game/data/cgs.rpy) para arquivos, variantes e condições de apresentação.

**Direção sonora:** cineclube; cabine; filmes em contexto próprio. As chamadas literais de música no roteiro não representam toda a mixagem: [game/logic/audio_local.rpy](../../../game/logic/audio_local.rpy) seleciona contexto de lugar, atividade e personagem usando [game/data/audio_local.json](../../../game/data/audio_local.json). Aceite, conclusão e objetos têm feedback próprio.

### Objetos e documentos

| ID | Objeto | Regra de posse |
|---|---|---|
| `cine_cartao_programa` | Cartão e programa da sessão | presente ou produção própria; só entra ao receber |

A tabela é o conjunto de objetos possíveis; uma partida recebe somente os compatíveis com escolhas e eventos realizados. Nenhum presente é concedido por abrir o notebook.

## Fontes do roteiro

- [game/story/favores/06_cineclube.rpy](../../../game/story/favores/06_cineclube.rpy)
- [game/data/favores_historias.rpy](../../../game/data/favores_historias.rpy) · títulos, etapas, custos e objetos.
- [game/logic/favores.rpy](../../../game/logic/favores.rpy) · escolhas, etapas, posse e conclusão.
- [game/logic/favores_mundo.rpy](../../../game/logic/favores_mundo.rpy) · agenda, bloqueios, viagens e aparência.
- [game/tests](../../../game/tests) e [tools/test_favores_integracao.py](../../../tools/test_favores_integracao.py) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/06_cineclube.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `favor_historia_cineclube_cena` · `elif etapa == "evento"` · linha 93 | Autorizar uma lembrança do grupo | `favor_escolher("cineclube", "foto", "grupo_autorizado")` |
| `favor_historia_cineclube_cena` · `elif etapa == "evento"` · linha 95 | Preferir a lembrança das cadeiras vazias | `favor_escolher("cineclube", "foto", "cadeiras")` |
| `favor_historia_cineclube_cena` · `elif etapa == "evento"` · linha 100 | Guardar a transcrição autorizada | `favor_escolher("cineclube", "relato_guardado", True)` |
| `favor_historia_cineclube_cena` · `elif etapa == "evento"` · linha 102 | Só ouvir e guardar a conversa na memória | `favor_escolher("cineclube", "relato_guardado", False)` |

</details>

<details>
<summary>Opções confirmáveis nas folhas interativas</summary>

A seleção apenas apresenta a prévia; o botão de confirmação devolve o valor ao roteiro. Fechar a folha devolve `False` e pode deixar a etapa incompleta.

| Linha | Valor | Escolha | Prévia / consequência descrita |
|---|---|---|---|
| 44 | `curta` | Exibir a curta com aviso antes da sessão | Cartaz: 12 minutos. O ônibus encerra o filme. Ademar vem como espectador. |
| 44 | `comentada` | Pedir autorização para um trecho separado | Solicitação ficcional a Rita e Ademar. Até resposta, o trecho não pode ser exibido nem colado ao filme. |
| 44 | `roda` | Fazer uma roda de relatos | Roda realizada; exibição longa ainda sem data. Fotografia da rua não é final de filme. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 12 | `favor_historia_cineclube_cena` | `if etapa.startswith("filme_")` |
| 16 | `favor_historia_cineclube_cena` | `if etapa in ("preparar", "retorno")` |
| 18 | `favor_historia_cineclube_cena` | `if etapa == "preparar"` |
| 23 | `favor_historia_cineclube_cena` | `if not _return` |
| 45 | `favor_historia_cineclube_cena` | `if _return is False` |
| 53 | `favor_historia_cineclube_cena` | `elif etapa == "evento"` |
| 59 | `favor_historia_cineclube_cena` | `if favor_historia_valor("cineclube", "formato") == "comentada"` |
| 72 | `favor_historia_cineclube_cena` | `elif favor_historia_valor("cineclube", "formato") == "roda"` |
| 78 | `favor_historia_cineclube_cena` | `else` |
| 112 | `favor_historia_cineclube_cena` | `elif etapa == "retorno"` |
| 114 | `favor_historia_cineclube_cena` | `if favor_historia_valor("cineclube", "formato") == "roda"` |
| 118 | `favor_historia_cineclube_cena` | `else` |
| 120 | `favor_historia_cineclube_cena` | `if favor_historia_valor("cineclube", "formato") == "comentada" and favor_historia_valor("cineclube", "trecho_autorizado")` |
| 122 | `favor_historia_cineclube_cena` | `else` |
| 128 | `favor_historia_cineclube_cena` | `if fh_foto == "grupo_autorizado"` |
| 130 | `favor_historia_cineclube_cena` | `elif fh_foto == "cadeiras"` |
| 132 | `favor_historia_cineclube_cena` | `if fh_relato is True` |
| 134 | `favor_historia_cineclube_cena` | `elif fh_relato is False` |
| 138 | `favor_historia_cineclube_cena` | `elif etapa == "continuidade"` |
| 149 | `favor_historia_cineclube_cena` | `if favor_historia_valor("cineclube", "mare_estrelas_assistido")` |
| 151 | `favor_historia_cineclube_cena` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 11 | `$ localidades_conteudo_limpar()` |
| 17 | `$ localidades_conteudo_mostrar("foyer", etapa)` |
| 25 | `$ localidades_conteudo_limpar()` |
| 30 | `$ cg_mostrar("favor_cineclube")` |
| 38 | `show favor_ademar neutral at favor_corpo_cinema` |
| 40 | `show favor_ademar explicando at favor_corpo_cinema` |
| 42 | `show favor_ademar reacao at favor_corpo_cinema` |
| 46 | `$ localidades_conteudo_limpar()` |
| 54 | `show bg favor_cine_sala_acesa_publico` |
| 56 | `show favor_ademar alternativo_neutral at favor_corpo_cinema` |
| 65 | `$ rw_audio_direct("projecao")` |
| 69 | `$ rw_audio_direct("conversa")` |
| 70 | `show favor_ademar alternativo_explicando at favor_corpo_cinema` |
| 74 | `show favor_ademar alternativo_explicando at favor_corpo_cinema` |
| 81 | `$ rw_audio_direct("projecao")` |
| 85 | `$ rw_audio_direct("conversa")` |
| 86 | `show favor_ademar alternativo_explicando at favor_corpo_cinema` |
| 97 | `show favor_ademar alternativo_reacao at favor_corpo_cinema` |
| 104 | `$ rw_audio_direct("presente")` |
| 154 | `$ localidades_conteudo_limpar()` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 4 | `favor_historia_cineclube` | `call favor_historia_cineclube_cena(etapa) from _favor_historia_cineclube_cena` |
| 13 | `favor_historia_cineclube_cena` | `call cinema_sessao(etapa[6:])` |
| 21 | `favor_historia_cineclube_cena` | `call convivencia_trocar_contato("favor_celina")` |
| 22 | `favor_historia_cineclube_cena` | `call favor_historia_convite("cineclube")` |
| 28 | `favor_historia_cineclube_cena` | `call screen favor_folha(_("Quando a rua acorda"), [(_("Quatro quadros da cópia recebida"), _("Portão levantando. Mãos estendendo uma toalha. Banca de frutas. Ônibus vazio virando a esquina.")), (_("Fim da cópia"), _("A projeção escurece depois do ônibus. Duração: 12 minutos."))], origem=_("Filme ficcional do cineclube · leitura sem espera real"), imagem=favor_historia_asset("cine_quadros_filme", "artefatos"))` |
| 34 | `favor_historia_cineclube_cena` | `call convivencia_trocar_contato("favor_ademar")` |
| 44 | `favor_historia_cineclube_cena` | `call screen favor_folha(_("Qual sessão podemos anunciar?"), [(_("Cópia disponível"), _("A curta é uma montagem completa de Rita. A longa não foi recebida.")), (_("Conversa de Ademar"), _("Ele aceita conversar se for combinado antes; não quer surpresa diante do público."))], [("curta", _("Exibir a curta com aviso antes da sessão"), _("Cartaz: 12 minutos. O ônibus encerra o filme. Ademar vem como espectador.")), ("comentada", _("Pedir autorização para um trecho separado"), _("Solicitação ficcional a Rita e Ademar. Até resposta, o trecho não pode ser exibido nem colado ao filme.")), ("roda", _("Fazer uma roda de relatos"), _("Roda realizada; exibição longa ainda sem data. Fotografia da rua não é final de filme."))], origem=_("Cartaz em preparação · nenhuma mensagem externa"), imagem=favor_historia_asset("cine_cartaz", "artefatos"))` |
| 58 | `favor_historia_cineclube_cena` | `call convivencia_trocar_contato("favor_ademar")` |
| 63 | `favor_historia_cineclube_cena` | `call convivencia_trocar_contato("favor_celina")` |
| 67 | `favor_historia_cineclube_cena` | `call cinema_curta(publico=True)` |
| 68 | `favor_historia_cineclube_cena` | `call screen favor_folha(_("Sessão comentada"), [(_("Filme · 12 minutos"), _("Portão, toalha, banca, ônibus. Créditos de Rita.")), (_("Depois dos créditos"), _("Trecho separado, autorizado: Ademar e outra pessoa esperam na antiga parada."))], origem=_("Exibição ficcional · duas partes identificadas"), imagem=favor_historia_asset("cine_foto_ademar", "artefatos"))` |
| 83 | `favor_historia_cineclube_cena` | `call cinema_curta(publico=True)` |
| 84 | `favor_historia_cineclube_cena` | `call screen favor_folha(_("Sessão de 12 minutos"), [(_("Último quadro"), _("O ônibus vazio vira a esquina. A imagem escurece, entram os créditos."))], origem=_("Quando a rua acorda · montagem de Rita"), imagem=favor_historia_asset("cine_quadros_filme", "artefatos"))` |
| 111 | `favor_historia_cineclube_cena` | `call favor_historia_presente("cineclube", "cine_cartao_programa", fh_cartao)` |
| 116 | `favor_historia_cineclube_cena` | `call convivencia_trocar_contato("favor_celina")` |
| 136 | `favor_historia_cineclube_cena` | `call favor_historia_acesso("cineclube", _("Celina oferece uma visita de vinte minutos à cabine, acompanhada e só com materiais autorizados por Rita."))` |
| 141 | `favor_historia_cineclube_cena` | `call convivencia_trocar_contato("favor_celina")` |
| 143 | `favor_historia_cineclube_cena` | `call cinema_abertura` |

</details>

<!-- story-docs:end -->
