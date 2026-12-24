# Abertura, escolha da vaga e epílogo

O protagonista começa no quarto. Nome, tratamento, mochila, notebook e celular entram na apresentação da partida antes da escolha do estágio. Joice já é amiga do campus nas novas partidas; ouvir sua mensagem é opcional. A vaga fixa qual campanha será percorrida: Saúde, Startup ou Corporativo.

`scene_1_quarto` salta para `scene_2_escritorio`. Na Saúde essa cena encena a recepção e as apresentações; nas outras vagas retorna, para que a primeira cena da cadeia própria faça a chegada. O retorno mantém o mesmo ponto de chamada de `start`; não há mistura automática das três equipes.

No encerramento, **Oito semanas depois** situa a avaliação técnica da rota. No quarto à noite, o notebook abre a devolutiva da entrega e dá acesso ao painel, ao resumo e às lembranças dos favores concluídos. O celular recebe os recados dos laços máximos ou do contato conhecido mais próximo. O mural permite escolher uma cena vista, ou a manhã da abertura, e abrir a imagem numa moldura para captura pelo próprio aparelho. Salvar uma foto para exibição no quarto inicial preserva apenas sua identidade e rota. Quem recebeu o tocador pode ouvir uma música da coleção.

Antes do quarto, o [desfecho](../../game/story/epilogue/desfecho.rpy) mostra o final de carreira e o de vida, e a retrospectiva apresenta em seis quadros o que foi vivido, até a letra do ranking. As regras estão em [Ranking e finais](../guia/ranking-e-finais.md).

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
| `scene_1_quarto_curriculo_legado` · linha 180 | Feminino | `player_gender = "Feminino"` |
| `scene_1_quarto_curriculo_legado` · linha 182 | Masculino | `player_gender = "Masculino"` |
| `scene_1_quarto_curriculo_legado` · linha 184 | Outro | `player_gender = "Outro"` |
| `scene_1_quarto_vaga_legado` · linha 194 | 1. Participar do desenvolvimento de um sistema web para a área da saúde, em parceria com uma universidade | `chosen_job = "saude"` |
| `scene_1_quarto_vaga_legado` · linha 200 | 2. Desenvolvimento mobile em uma startup de tecnologia voltada para educação financeira | `chosen_job = "startup"` |
| `scene_1_quarto_vaga_legado` · linha 205 | 3. Estágio em manutenção de sistemas legados em uma grande corporação nacional | `chosen_job = "corporativo"` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 94 | `scene_1_quarto` | `if not epi_lembranca()` |
| 115 | `scene_1_quarto` | `if _return == "saude"` |
| 120 | `scene_1_quarto` | `elif _return == "startup"` |
| 124 | `scene_1_quarto` | `elif _return == "corporativo"` |
| 128 | `scene_1_quarto` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 6 | `scene bg quarto_manha` |
| 10 | `play sound "audio/local/sfx/alarm_clock.ogg" volume .20` |
| 11 | `play music music_home_dreamy fadein 1.5` |
| 12 | `$ cg_mostrar("t1")` |
| 23 | `scene bg quarto_manha_cabeceira` |
| 26 | `scene bg quarto_manha` |
| 36 | `show item notebook_aberto as notebook at objeto_detalhe` |
| 46 | `show item celular as celular at objeto_detalhe` |
| 55 | `show item bloco_de_notas as bloco at objeto_detalhe` |
| 61 | `show item caneta as caneta at objeto_detalhe` |
| 76 | `show item notebook_aberto as notebook at notebook_na_mesa` |
| 91 | `play sound "audio/effects/computer_typing.ogg"` |
| 133 | `play sound "audio/effects/computer_typing.ogg"` |
| 140 | `show item mochila as mochila at objeto_detalhe` |
| 149 | `show item garrafinha as garrafinha at objeto_detalhe` |
| 163 | `scene black with fade` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 35 | `scene_1_quarto` | `call quarto_pegar("notebook") from _quarto_pegar_notebook` |
| 45 | `scene_1_quarto` | `call quarto_pegar("celular") from _quarto_pegar_celular` |
| 81 | `scene_1_quarto` | `call curriculo_preencher from _scene_1_curriculo` |
| 108 | `scene_1_quarto` | `call joice_apresentacao from _joice_antes_vagas` |
| 114 | `scene_1_quarto` | `call portal_vagas_candidatura from _scene_1_portal_vagas` |
| 129 | `scene_1_quarto` | `call scene_1_quarto_vaga_legado from _scene_1_vaga_legado` |
| 137 | `scene_1_quarto` | `call convite_candidatura from _scene_1_convite` |
| 144 | `scene_1_quarto` | `call tutorial_guiado from _scene_1_guia` |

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
| `epilogo_menu_final` · linha 101 | Responder a esta vaga (nova partida) | `renpy.full_restart()` |
| `epilogo_menu_final` · linha 104 | Ver os créditos | `call creditos_finais from _epilogo_creditos`; `jump epilogo_menu_final` |
| `epilogo_menu_final` · linha 110 | Encerrar por hoje | `return` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 83 | `scene_epilogo_conquistas_final` | `if "numero" in momentos_vistos` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 2 | `scene bg tela_conquistas` |
| 106 | `scene bg quarto_noite` |
| 107 | `show epi_escuro` |
| 114 | `scene bg creditos` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 14 | `scene_epilogo_conquistas_final` | `call favores_epilogo_oferecer from _epilogo_favores_oferecer` |
| 18 | `scene_epilogo_conquistas_final` | `call finais_desfecho from _epilogo_finais_desfecho` |
| 87 | `scene_epilogo_conquistas_final` | `call epilogo_quarto from _epilogo_quarto` |
| 105 | `epilogo_menu_final` | `call creditos_finais from _epilogo_creditos` |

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

### Desfecho

Fonte: [game/story/epilogue/desfecho.rpy](../../game/story/epilogue/desfecho.rpy)
<!-- story-docs:begin game/story/epilogue/desfecho.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `finais_desfecho` · `if fd_carreira == "correcao"` · linha 37 | Agradecer e guardar o plano | `fd_a = finais_txt(FINAIS_RESPOSTAS["guardar"][fd_rota])` |
| `finais_desfecho` · `if fd_carreira == "correcao"` · linha 39 | Perguntar por onde começar | `fd_a = finais_txt(FINAIS_RESPOSTAS["comecar"][fd_rota])` |
| `finais_desfecho` · `else` · linha 43 | Aceitar na hora | `fd_a = finais_txt(FINAIS_RESPOSTAS["sim"][fd_rota])` |
| `finais_desfecho` · `else` · linha 45 | Pedir uns dias para pensar | `fd_a = finais_txt(FINAIS_RESPOSTAS["pensar"][fd_rota])` |
| `finais_fim_de_tarde` · `if vida == "turma"` · linha 122 | Contar a melhor história das oito semanas | Resposta: npc_roommate "Essa eu já ouvi pela metade. Conta de novo, que agora tem público." |
| `finais_fim_de_tarde` · `if vida == "turma"` · linha 124 | Perguntar da semana de cada um | Resposta: npc_roommate "Viu? É por isso que todo mundo veio. E é por isso que vai faltar arroz." |
| `finais_fim_de_tarde` · `if vida == "joice_namoro"` · linha 140 | Contar tudo, sem resumir | Resposta: joice "Eu desenhei enquanto você falava. Ficou com cara de quem descansou. Demorou oito semanas." |
| `finais_fim_de_tarde` · `if vida == "joice_namoro"` · linha 142 | Dizer que antes você quer só ficar ali | Resposta: joice "Pode. A gente começa pelo silêncio. O resto do mundo espera cinco minutos." |
| `finais_fim_de_tarde` · `else` · linha 154 | Desenhar o crachá que você devolveu | Resposta: joice "Parece um pão de forma com foto. Adorei. Assina embaixo." |
| `finais_fim_de_tarde` · `else` · linha 156 | Desenhar o banco da praça | Resposta: joice "Você esqueceu uma perna. Deixa. Agora ele tem personalidade." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 19 | `finais_desfecho` | `if fd_rota == "saude"` |
| 22 | `finais_desfecho` | `elif fd_rota == "startup"` |
| 25 | `finais_desfecho` | `else` |
| 31 | `finais_desfecho` | `if fd_carreira in ("convite", "renovado")` |
| 35 | `finais_desfecho` | `if fd_carreira == "correcao"` |
| 41 | `finais_desfecho` | `else` |
| 51 | `finais_desfecho` | `if fd_cg` |
| 58 | `finais_desfecho` | `else` |
| 60 | `finais_desfecho` | `if FINAIS_CARREIRA[fd_carreira]["cg"] == "equipe"` |
| 61 | `finais_desfecho` | `if fd_rota == "startup"` |
| 63 | `finais_desfecho` | `else` |
| 65 | `finais_desfecho` | `else` |
| 67 | `finais_desfecho` | `while fd_frases` |
| 84 | `finais_fala` | `if rota == "saude"` |
| 86 | `finais_fala` | `elif rota == "startup"` |
| 88 | `finais_fala` | `else` |
| 93 | `finais_pose_feliz` | `if rota == "saude"` |
| 95 | `finais_pose_feliz` | `elif rota == "startup"` |
| 97 | `finais_pose_feliz` | `else` |
| 104 | `finais_fim_de_tarde` | `if vida == "trabalho"` |
| 110 | `finais_fim_de_tarde` | `if vida == "turma"` |
| 114 | `finais_fim_de_tarde` | `if ft_cg` |
| 116 | `finais_fim_de_tarde` | `else` |
| 131 | `finais_fim_de_tarde` | `if vida == "joice_namoro"` |
| 133 | `finais_fim_de_tarde` | `if ft_cg` |
| 135 | `finais_fim_de_tarde` | `else` |
| 145 | `finais_fim_de_tarde` | `else` |
| 147 | `finais_fim_de_tarde` | `if ft_cg` |
| 149 | `finais_fim_de_tarde` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 20 | `scene bg escritorio_interior_tarde_ocupado` |
| 21 | `show developer_requirements neutral at sa_lugar(right_zoom)` |
| 23 | `scene bg startup_coworking_tarde` |
| 24 | `show st_mentora neutral at st_lugar("perto")` |
| 26 | `scene bg compasso_escritorio_tarde_ocupado` |
| 27 | `show co_mentora neutral at corp_pos(1180, 0.62)` |
| 57 | `$ cg_mostrar(fd_cg)` |
| 94 | `show developer_requirements positive` |
| 96 | `show st_mentora positive` |
| 98 | `show co_mentora positive` |
| 105 | `scene bg onibus_tarde` |
| 111 | `scene bg favor_republica_cozinha_noite` |
| 115 | `$ cg_mostrar(ft_cg)` |
| 117 | `show npc_roommate base_positive at center_zoom` |
| 129 | `scene bg favor_praca_tarde` |
| 134 | `$ cg_mostrar(ft_cg)` |
| 136 | `show joice passeio_positive at g1_pe(980, 0.62)` |
| 148 | `$ cg_mostrar(ft_cg)` |
| 150 | `show joice passeio_positive at g1_pe(980, 0.62)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 10 | `finais_desfecho` | `call encontro_antes_do_fim from _finais_encontro` |
| 30 | `finais_desfecho` | `call finais_fala(fd_rota, fd_a) from _finais_fala_a` |
| 32 | `finais_desfecho` | `call finais_pose_feliz(fd_rota) from _finais_pose_a` |
| 34 | `finais_desfecho` | `call finais_fala(fd_rota, fd_b) from _finais_fala_b` |
| 47 | `finais_desfecho` | `call finais_fala(fd_rota, fd_a) from _finais_fala_c` |
| 74 | `finais_desfecho` | `call finais_fim_de_tarde(fd_vida) from _finais_fim_de_tarde` |
| 78 | `finais_desfecho` | `call screen resumo_rota` |

</details>

<!-- story-docs:end -->
