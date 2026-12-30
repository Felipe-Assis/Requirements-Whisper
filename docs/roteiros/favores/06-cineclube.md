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
| `favor_historia_cineclube_cena` · `elif etapa == "evento"` · linha 135 | Autorizar uma lembrança do grupo | `favor_escolher("cineclube", "foto", "grupo_autorizado")` |
| `favor_historia_cineclube_cena` · `elif etapa == "evento"` · linha 138 | Preferir a lembrança das cadeiras vazias | `favor_escolher("cineclube", "foto", "cadeiras")` |
| `favor_historia_cineclube_cena` · `elif etapa == "evento"` · linha 144 | Guardar a transcrição autorizada | `favor_escolher("cineclube", "relato_guardado", True)` |
| `favor_historia_cineclube_cena` · `elif etapa == "evento"` · linha 147 | Só ouvir e guardar a conversa na memória | `favor_escolher("cineclube", "relato_guardado", False)` |
| `favor_historia_cineclube_cena` · `elif etapa == "retorno"; visível se favor_historia_valor("cineclube", "formato") != "roda"` · linha 192 | O ônibus indo embora | Resposta: favor_celina "O Seu Ademar pergunta desse ônibus até hoje." |
| `favor_historia_cineclube_cena` · `elif etapa == "retorno"` · linha 194 | A conversa com o Ademar | Resposta: favor_celina "Pra mim também. Pena que isso não cabe no cartaz." |
| `favor_historia_cineclube_cena` · `elif etapa == "retorno"` · linha 196 | Quero ver a longa | Resposta: favor_celina "Eu também! Quando tiver data, eu escrevo no cartaz." |
| `favor_cineclube_sombras` · linha 237 | Fazer o filme de sombras com os dois. | `call jl_sombra_jogo from _jl_favor_cineclube_sombras_jogo` |
| `favor_cineclube_sombras` · linha 240 | Encerrar a sessão por aqui. | Resposta: favor_celina "Então eu desligo tudo. A mesa eu arrumo depois." |

</details>

<details>
<summary>Opções confirmáveis nas folhas interativas</summary>

A seleção apenas apresenta a prévia; o botão de confirmação devolve o valor ao roteiro. Fechar a folha devolve `False` e pode deixar a etapa incompleta.

| Linha | Valor | Escolha | Prévia / consequência descrita |
|---|---|---|---|
| 66 | `curta` | Exibir a curta com aviso antes da sessão | Cartaz: 12 minutos. O ônibus encerra o filme. Ademar vem como espectador. |
| 66 | `comentada` | Pedir autorização para um trecho separado | Solicitação ficcional a Rita e Ademar. Até resposta, o trecho não pode ser exibido nem colado ao filme. |
| 66 | `roda` | Fazer uma roda de relatos | A roda entra no programa. O longa continua sem data. A foto da rua vai com legenda de foto. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 23 | `favor_historia_cineclube_cena` | `if etapa.startswith("filme_")` |
| 27 | `favor_historia_cineclube_cena` | `if etapa in ("preparar", "retorno")` |
| 29 | `favor_historia_cineclube_cena` | `if etapa == "preparar"` |
| 37 | `favor_historia_cineclube_cena` | `if not _return` |
| 67 | `favor_historia_cineclube_cena` | `if _return is False` |
| 78 | `favor_historia_cineclube_cena` | `elif etapa == "evento"` |
| 87 | `favor_historia_cineclube_cena` | `if favor_historia_valor("cineclube", "formato") == "comentada"` |
| 105 | `favor_historia_cineclube_cena` | `elif favor_historia_valor("cineclube", "formato") == "roda"` |
| 113 | `favor_historia_cineclube_cena` | `else` |
| 158 | `favor_historia_cineclube_cena` | `if jl_feitos.get("sombra") and favor_historia_valor("cineclube", "presente_cine_cartao_programa")` |
| 160 | `favor_historia_cineclube_cena` | `elif etapa == "retorno"` |
| 164 | `favor_historia_cineclube_cena` | `if favor_historia_valor("cineclube", "formato") == "roda"` |
| 168 | `favor_historia_cineclube_cena` | `else` |
| 170 | `favor_historia_cineclube_cena` | `if favor_historia_valor("cineclube", "formato") == "comentada" and favor_historia_valor("cineclube", "trecho_autorizado")` |
| 172 | `favor_historia_cineclube_cena` | `else` |
| 179 | `favor_historia_cineclube_cena` | `if fh_foto or fh_relato is not None` |
| 182 | `favor_historia_cineclube_cena` | `if fh_foto == "grupo_autorizado"` |
| 184 | `favor_historia_cineclube_cena` | `elif fh_foto == "cadeiras"` |
| 186 | `favor_historia_cineclube_cena` | `if fh_relato is True` |
| 188 | `favor_historia_cineclube_cena` | `elif fh_relato is False` |
| 201 | `favor_historia_cineclube_cena` | `elif etapa == "continuidade"` |
| 220 | `favor_historia_cineclube_cena` | `if favor_historia_valor("cineclube", "mare_estrelas_assistido")` |
| 222 | `favor_historia_cineclube_cena` | `else` |
| 232 | `favor_cineclube_sombras` | `if favor_historia_valor("cineclube", "formato") == "roda"` |
| 234 | `favor_cineclube_sombras` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 22 | `$ localidades_conteudo_limpar()` |
| 28 | `$ localidades_conteudo_mostrar("foyer", etapa)` |
| 39 | `$ localidades_conteudo_limpar()` |
| 45 | `$ cg_mostrar("favor_cineclube")` |
| 53 | `show favor_ademar neutral at CINE_ADEMAR_PORTA` |
| 60 | `show favor_ademar explicando at CINE_ADEMAR_PORTA` |
| 62 | `show favor_ademar reacao at CINE_ADEMAR_PORTA` |
| 65 | `$ rw_audio_direct("climax")` |
| 69 | `$ localidades_conteudo_limpar()` |
| 82 | `show favor_ademar alternativo_neutral at CINE_ADEMAR_FRENTE` |
| 95 | `$ rw_audio_direct("projecao")` |
| 99 | `$ rw_audio_direct("conversa")` |
| 101 | `show favor_ademar alternativo_explicando at CINE_ADEMAR_FRENTE` |
| 107 | `show favor_ademar poltrona at CINE_ADEMAR_SENTADO` |
| 116 | `$ rw_audio_direct("projecao")` |
| 120 | `$ rw_audio_direct("conversa")` |
| 123 | `show favor_ademar poltrona at CINE_ADEMAR_SENTADO` |
| 141 | `show favor_ademar alternativo_reacao at CINE_ADEMAR_FRENTE` |
| 150 | `$ rw_audio_direct("presente")` |
| 226 | `$ localidades_conteudo_limpar()` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 14 | `favor_historia_cineclube` | `call favor_historia_cineclube_cena(etapa) from _favor_historia_cineclube_cena` |
| 24 | `favor_historia_cineclube_cena` | `call cinema_sessao(etapa[6:])` |
| 34 | `favor_historia_cineclube_cena` | `call convivencia_trocar_contato("favor_celina")` |
| 36 | `favor_historia_cineclube_cena` | `call favor_historia_convite("cineclube")` |
| 42 | `favor_historia_cineclube_cena` | `call screen favor_folha(_("Quando a rua acorda"), [(_("Quatro quadros da cópia recebida"), _("Portão levantando. Mãos estendendo uma toalha. Banca de frutas. Ônibus vazio virando a esquina.")), (_("Fim da cópia"), _("A projeção escurece depois do ônibus. Duração: 12 minutos."))], origem=_("Filme ficcional do cineclube · leitura sem espera real"), imagem=favor_historia_asset("cine_quadros_filme", "artefatos"))` |
| 55 | `favor_historia_cineclube_cena` | `call convivencia_trocar_contato("favor_ademar")` |
| 66 | `favor_historia_cineclube_cena` | `call screen favor_folha(_("Qual sessão podemos anunciar?"), [(_("Cópia disponível"), _("A curta é uma montagem completa de Rita. A longa não foi recebida.")), (_("Conversa de Ademar"), _("Ele aceita conversar se for combinado antes; não quer surpresa diante do público."))], [("curta", _("Exibir a curta com aviso antes da sessão"), _("Cartaz: 12 minutos. O ônibus encerra o filme. Ademar vem como espectador.")), ("comentada", _("Pedir autorização para um trecho separado"), _("Solicitação ficcional a Rita e Ademar. Até resposta, o trecho não pode ser exibido nem colado ao filme.")), ("roda", _("Fazer uma roda de relatos"), _("A roda entra no programa. O longa continua sem data. A foto da rua vai com legenda de foto."))], origem=_("Cartaz em preparação · nenhuma mensagem externa"), imagem=favor_historia_asset("cine_cartaz", "artefatos"))` |
| 86 | `favor_historia_cineclube_cena` | `call convivencia_trocar_contato("favor_ademar")` |
| 92 | `favor_historia_cineclube_cena` | `call convivencia_trocar_contato("favor_celina")` |
| 97 | `favor_historia_cineclube_cena` | `call cinema_curta(publico=True)` |
| 98 | `favor_historia_cineclube_cena` | `call screen favor_folha(_("Sessão comentada"), [(_("Filme · 12 minutos"), _("Portão, toalha, banca, ônibus. Créditos de Rita.")), (_("Depois dos créditos"), _("Trecho separado, autorizado: Ademar e outra pessoa esperam na antiga parada."))], origem=_("Exibição ficcional · duas partes identificadas"), imagem=favor_historia_asset("cine_foto_ademar", "artefatos"))` |
| 118 | `favor_historia_cineclube_cena` | `call cinema_curta(publico=True)` |
| 119 | `favor_historia_cineclube_cena` | `call screen favor_folha(_("Sessão de 12 minutos"), [(_("Último quadro"), _("O ônibus vazio vira a esquina. A imagem escurece, entram os créditos."))], origem=_("Quando a rua acorda · montagem de Rita"), imagem=favor_historia_asset("cine_quadros_filme", "artefatos"))` |
| 129 | `favor_historia_cineclube_cena` | `call favor_cineclube_sombras from _jl_favor_cineclube_sombras` |
| 157 | `favor_historia_cineclube_cena` | `call favor_historia_presente("cineclube", "cine_cartao_programa", fh_cartao)` |
| 159 | `favor_historia_cineclube_cena` | `call screen favor_folha(_("Verso do programa"), [(_("Depois dos créditos"), _("Sombras de quem ficou: um ônibus, uma banca e Ademar na parada."))], origem=_("Recorte de Celina, feito das sombras de hoje"), imagem=JL_PASTA + "objetos/cine_programa_verso.webp")` |
| 166 | `favor_historia_cineclube_cena` | `call convivencia_trocar_contato("favor_celina")` |
| 199 | `favor_historia_cineclube_cena` | `call favor_historia_acesso("cineclube", _("Celina oferece uma visita de vinte minutos à cabine, acompanhada e só com materiais autorizados por Rita."))` |
| 207 | `favor_historia_cineclube_cena` | `call convivencia_trocar_contato("favor_celina")` |
| 210 | `favor_historia_cineclube_cena` | `call cinema_abertura` |
| 238 | `favor_cineclube_sombras` | `call jl_sombra_jogo from _jl_favor_cineclube_sombras_jogo` |

</details>

<!-- story-docs:end -->
