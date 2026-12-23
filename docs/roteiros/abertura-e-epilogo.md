# Abertura, escolha da vaga e epílogo

O protagonista começa no quarto. Nome, tratamento, mochila, notebook e celular entram na apresentação da partida antes da escolha do estágio. Joice já é amiga do campus nas novas partidas; ouvir sua mensagem é opcional. A vaga fixa qual campanha será percorrida: Saúde, Startup ou Corporativo.

`scene_1_quarto` salta para `scene_2_escritorio`. Na Saúde essa cena encena a recepção e as apresentações; nas outras vagas retorna, para que a primeira cena da cadeia própria faça a chegada. O retorno mantém o mesmo ponto de chamada de `start`; não há mistura automática das três equipes.

No encerramento, **Oito semanas depois** situa a avaliação técnica da rota. No quarto à noite, o notebook abre a devolutiva da entrega e dá acesso ao painel, ao resumo e às lembranças dos favores concluídos. O celular recebe os recados dos laços máximos ou do contato conhecido mais próximo. O mural permite escolher uma cena vista, ou a manhã da abertura, e abrir a imagem numa moldura para captura pelo próprio aparelho. Salvar uma foto para exibição no quarto inicial preserva apenas sua identidade e rota. Quem recebeu o tocador pode ouvir uma música da coleção.

O jogador pode apagar a luz sem consultar os objetos. Depois vem uma sugestão de outra vaga e a opção de recomeçar pelo currículo, ver créditos ou encerrar. A [cena do quarto final](../../game/scripts/mechanics/epilogo_vivo.rpy) define os objetos, a moldura e o convite.

## Escolhas, condições e recursos

Os blocos abaixo também incluem menus de objetos e recordações do epílogo. Uma escolha social ou distintivo não substitui os casos da entrega técnica.

### scene_1_quarto

Fonte: [game/story/act1_descoberta/scene_1_quarto.rpy](../../game/story/act1_descoberta/scene_1_quarto.rpy)
<!-- story-docs:begin game/story/act1_descoberta/scene_1_quarto.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `scene_1_quarto_curriculo_legado` · linha 171 | Feminino | `player_gender = "Feminino"` |
| `scene_1_quarto_curriculo_legado` · linha 173 | Masculino | `player_gender = "Masculino"` |
| `scene_1_quarto_curriculo_legado` · linha 175 | Outro | `player_gender = "Outro"` |
| `scene_1_quarto_vaga_legado` · linha 185 | 1. Participar do desenvolvimento de um sistema web para a área da saúde, em parceria com uma universidade | `chosen_job = "saude"` |
| `scene_1_quarto_vaga_legado` · linha 191 | 2. Desenvolvimento mobile em uma startup de tecnologia voltada para educação financeira | `chosen_job = "startup"` |
| `scene_1_quarto_vaga_legado` · linha 196 | 3. Estágio em manutenção de sistemas legados em uma grande corporação nacional | `chosen_job = "corporativo"` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 85 | `scene_1_quarto` | `if not epi_lembranca()` |
| 106 | `scene_1_quarto` | `if _return == "saude"` |
| 111 | `scene_1_quarto` | `elif _return == "startup"` |
| 115 | `scene_1_quarto` | `elif _return == "corporativo"` |
| 119 | `scene_1_quarto` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 6 | `scene bg quarto_manha` |
| 10 | `play sound "audio/local/sfx/alarm_clock.ogg" volume .55` |
| 11 | `play music music_home_dreamy fadein 1.5` |
| 12 | `$ cg_mostrar("t1")` |
| 27 | `show item notebook_aberto as notebook at objeto_detalhe` |
| 37 | `show item celular as celular at objeto_detalhe` |
| 46 | `show item bloco_de_notas as bloco at objeto_detalhe` |
| 52 | `show item caneta as caneta at objeto_detalhe` |
| 67 | `show item notebook_aberto as notebook at notebook_na_mesa` |
| 82 | `play sound "audio/effects/computer_typing.ogg"` |
| 124 | `play sound "audio/effects/computer_typing.ogg"` |
| 131 | `show item mochila as mochila at objeto_detalhe` |
| 140 | `show item garrafinha as garrafinha at objeto_detalhe` |
| 154 | `scene black with fade` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 26 | `scene_1_quarto` | `call quarto_pegar("notebook") from _quarto_pegar_notebook` |
| 36 | `scene_1_quarto` | `call quarto_pegar("celular") from _quarto_pegar_celular` |
| 72 | `scene_1_quarto` | `call curriculo_preencher from _scene_1_curriculo` |
| 99 | `scene_1_quarto` | `call joice_apresentacao from _joice_antes_vagas` |
| 105 | `scene_1_quarto` | `call portal_vagas_candidatura from _scene_1_portal_vagas` |
| 120 | `scene_1_quarto` | `call scene_1_quarto_vaga_legado from _scene_1_vaga_legado` |
| 128 | `scene_1_quarto` | `call convite_candidatura from _scene_1_convite` |
| 135 | `scene_1_quarto` | `call tutorial_guiado from _scene_1_guia` |

</details>

<!-- story-docs:end -->
### scene_epilogo_conquistas_final

Fonte: [game/story/epilogue/scene_epilogo_conquistas_final.rpy](../../game/story/epilogue/scene_epilogo_conquistas_final.rpy)
<!-- story-docs:begin game/story/epilogue/scene_epilogo_conquistas_final.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `epilogo_menu_final` · linha 98 | Responder a esta vaga (nova partida) | `renpy.full_restart()` |
| `epilogo_menu_final` · linha 101 | Ver os créditos | `call creditos_finais from _epilogo_creditos`; `jump epilogo_menu_final` |
| `epilogo_menu_final` · linha 107 | Encerrar por hoje | `return` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 80 | `scene_epilogo_conquistas_final` | `if "numero" in momentos_vistos` |
| 130 | `creditos_finais` | `if consulta` |
| 172 | `creditos_finais` | `if obtidas` |
| 173 | `creditos_finais` | `for a in obtidas` |
| 175 | `creditos_finais` | `else` |
| 183 | `creditos_finais` | `if adequadas or com_apoio` |
| 188 | `creditos_finais` | `if com_apoio` |
| 190 | `creditos_finais` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 2 | `scene bg tela_conquistas` |
| 103 | `scene bg quarto_noite` |
| 104 | `show epi_escuro` |
| 111 | `scene bg creditos` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 15 | `scene_epilogo_conquistas_final` | `call favores_epilogo_oferecer from _epilogo_favores_oferecer` |
| 84 | `scene_epilogo_conquistas_final` | `call epilogo_quarto from _epilogo_quarto` |
| 102 | `epilogo_menu_final` | `call creditos_finais from _epilogo_creditos` |

</details>

<!-- story-docs:end -->
### 15_epilogo

Fonte: [game/story/favores/15_epilogo.rpy](../../game/story/favores/15_epilogo.rpy)
<!-- story-docs:begin game/story/favores/15_epilogo.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 8 | `` | `if poi in FAVORES_BG` |
| 9 | `` | `if store.fh_cena_antes is None` |
| 22 | `favores_historias_epilogo` | `if any(favor_estado(f).get("concluido") and favor_historia_recordacao(f) for f in favores_aceitos)` |
| 24 | `favores_historias_epilogo` | `while fh_indice < len(fh_ids)` |
| 26 | `favores_historias_epilogo` | `if favor_estado(fh_id).get("concluido")` |
| 28 | `favores_historias_epilogo` | `if fh_texto` |
| 29 | `favores_historias_epilogo` | `if favores_epilogo_lugar(fh_id)` |
| 37 | `favores_historias_epilogo` | `if favor_historia_valor("foto_joice", "jardim_encontro")` |
| 39 | `favores_historias_epilogo` | `if fh_nome` |
| 41 | `favores_historias_epilogo` | `else` |
| 43 | `favores_historias_epilogo` | `if favor_historia_valor("foto_joice", "jardim_tigela_entregue")` |

</details>

<!-- story-docs:end -->
## Campanhas

- [Saúde](saude.md)
- [Startup](startup.md)
- [Corporativo](corporativo.md)
- [Joice](joice.md)
- [Favores](favores/README.md)
