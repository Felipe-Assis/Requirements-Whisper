# Cidade, campus e cenas de apoio

A cidade oferece pausas e atividades que atravessam as três rotas. Visitar a entrada pública de outra empresa não concede acesso à equipe ou aos materiais privados daquela campanha. A oficina aberta da Maré é uma atividade própria; participar dela não equivale ao demo day da Startup nem à apresentação da Mostra dos três minutos.

Biblioteca, praia e laboratório têm horários de acesso e atividades específicas. A nota da biblioteca distingue primeira consulta, revisita e companhia combinada. Explorar objetos pode gerar uma observação ou um retorno; ver um móvel na arte não torna toda a ilustração clicável. As tabelas de salas e de exploração determinam os pontos interativos.

As conversas de presença do elenco são apoios curtos à campanha: diferenciam interlocutores e retomam o que a partida conhece. Não são aceite ou conclusão de favores e não substituem o resultado técnico do projeto.

## Entradas públicas e oficina da cidade

Fonte: [cidade_aberta.rpy](../../game/story/interiores/cidade_aberta.rpy).

<!-- story-docs:begin game/story/interiores/cidade_aberta.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `cidade_oficina` · linha 50 | Ouvir uma dúvida de quem visita a mostra | `cidade_oficina_escolher("escuta")` |
| `cidade_oficina` · linha 55 | Experimentar duas versões do cartaz | `cidade_oficina_escolher("prototipo")` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 39 | `cidade_oficina` | `if cidade_ultima_escolha == "escuta"` |
| 41 | `cidade_oficina` | `elif cidade_ultima_escolha == "prototipo"` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 36 | `show developer_quality positive at g2_oficina_corredor` |
| 46 | `show developer_quality positive at g2_oficina_perto` |
| 52 | `show developer_quality thinking` |
| 57 | `show developer_quality thinking` |
| 60 | `show developer_quality positive` |

</details>

<!-- story-docs:end -->

## Chegadas, biblioteca, praia e laboratório

Fonte: [cenarios_novos.rpy](../../game/story/interiores/cenarios_novos.rpy). A lógica de horário e continuidade fica em [logic/cenarios_novos.rpy](../../game/logic/cenarios_novos.rpy).

<!-- story-docs:begin game/story/interiores/cenarios_novos.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `cenario_biblioteca_consultar` · `visível se not biblioteca_nota` · linha 73 | Guardar a nota no notebook | `biblioteca_nota = _("Fonte: três pessoas pediram ajuda para encontrar a sala.\nInterpretação: talvez a sinalização esteja confusa.\nPergunta: em qual ponto elas pararam?\nA hipótese ainda precisa ser conferida.")` |
| `cenario_biblioteca_consultar` · `visível se biblioteca_nota` · linha 75 | Comparar e conservar minha primeira nota | Resposta: "{i}Você relê a primeira versão. Ela continua separando o que foi observado do que precisa ser perguntado.{/i}" |
| `cenario_biblioteca_consultar` · linha 77 | Só ler, sem guardar | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `cenario_biblioteca_revisitar` · linha 86 | Acrescentar uma pergunta para a próxima leitura | `biblioteca_nota = _("Fonte: três pessoas pediram ajuda para encontrar a sala.\nInterpretação: talvez a sinalização esteja confusa.\nPergunta: em qual ponto elas pararam?\nReleitura: perguntar também o que elas esperavam encontrar naquele ponto.\nA hipótese ainda precisa ser conferida.")` |
| `cenario_biblioteca_revisitar` · linha 88 | Conservar a primeira versão | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `cenario_laboratorio_amostra` · linha 136 | Comparar a lista antes e depois | Resposta: "{i}Você aponta o terceiro item: o cancelamento não preservou o estado inicial. A mensagem sozinha não basta.{/i}" |
| `cenario_laboratorio_amostra` · linha 138 | Ouvir outra explicação | Resposta: "{i}Cancelar deveria deixar a lista como estava. Aqui o texto promete isso, mas a operação perdeu um item.{/i}" |
| `cenario_laboratorio_amostra` · linha 140 | Encerrar a observação | `return` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 5 | `cenario_chegada` | `if (cn_fachada or lugar == "pontes") and (forcar or cn_chave not in cenarios_fachadas_vistas)` |
| 6 | `cenario_chegada` | `if cn_fachada and not renpy.loadable(cn_fachada)` |
| 9 | `cenario_chegada` | `if lugar == "pontes"` |
| 11 | `cenario_chegada` | `else` |
| 17 | `cenario_chegada` | `if cn_chave not in cenarios_fachadas_vistas` |
| 31 | `cenario_chegada` | `if lugar == "predio_projeto"` |
| 33 | `cenario_chegada` | `elif lugar == "instituto"` |
| 35 | `cenario_chegada` | `elif lugar == "torre_vertice"` |
| 37 | `cenario_chegada` | `elif lugar == "casarao"` |
| 39 | `cenario_chegada` | `elif lugar == "republica"` |
| 41 | `cenario_chegada` | `elif lugar == "aceleradora"` |
| 43 | `cenario_chegada` | `elif lugar == "bandejao"` |
| 45 | `cenario_chegada` | `elif lugar == "cafe_esquina"` |
| 47 | `cenario_chegada` | `elif lugar == "mercado"` |
| 49 | `cenario_chegada` | `elif lugar == "cineclube"` |
| 51 | `cenario_chegada` | `elif lugar == "galeria"` |
| 53 | `cenario_chegada` | `elif lugar == "academia"` |
| 55 | `cenario_chegada` | `elif lugar == "pontes"` |
| 62 | `cenario_biblioteca_ler` | `if im_semana_atual == 3 and not livro_inexistente_visto` |
| 100 | `cenario_biblioteca_companhia` | `if campus_colega() == "developer_test"` |
| 102 | `cenario_biblioteca_companhia` | `elif campus_colega() == "st_estudante"` |
| 104 | `cenario_biblioteca_companhia` | `elif campus_colega() == "co_dev"` |

</details>



<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 15 | `cenario_chegada` | `call screen cenario_endereco(lugar, cn_nome)` |
| 63 | `cenario_biblioteca_ler` | `call biblioteca_livro_que_nao_existe from _biblioteca_livro_que_nao_existe` |
| 128 | `cenario_laboratorio_rever` | `call cenario_laboratorio_amostra from _cenario_lab_rever` |

</details>

<!-- story-docs:end -->

## Retornos da exploração

Fonte: [retornos_exploracao.rpy](../../game/story/interiores/retornos_exploracao.rpy).

<!-- story-docs:begin game/story/interiores/retornos_exploracao.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 3 | `interior_retornos_oferecer` | `if op.get("acao") not in ("conversar", "ajudar", "mentoria")` |
| 8 | `interior_retornos_oferecer` | `while interior_retornos` |
| 21 | `interior_retomo_campus` | `while interior_retornos` |

</details>

<!-- story-docs:end -->

## Presença e conversa com colegas

Fonte: [presenca_elenco.rpy](../../game/story/intermissoes/presenca_elenco.rpy). Seleção de pessoa e condições em [logic/presenca_elenco.rpy](../../game/logic/presenca_elenco.rpy).

<!-- story-docs:begin game/story/intermissoes/presenca_elenco.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `presenca_elenco_conversa` · linha 9 | Conversar um pouco com [pe_nome] | `presenca_elenco_registrar(semana, pe_cid)` |
| `presenca_elenco_conversa` · linha 11 | Deixar para outra hora | `return` |
| `presenca_elenco_conversa` · `if pe_cid == "developer_coding"; if semana == 2` · linha 24 | O que a pessoa estava tentando fazer. | Resposta: developer_coding "Isso. Eu já ia pedir o log antes de entender a tarefa. Depois a gente junta as duas coisas." |
| `presenca_elenco_conversa` · `if pe_cid == "developer_coding"; if semana == 2` · linha 26 | O que apareceu na tela. | Resposta: developer_coding "Ajuda bastante. E eu ia perguntar também o que ela queria terminar. Às vezes eu conserto a mensagem e o problema continua lá." |
| `presenca_elenco_conversa` · `if pe_cid == "developer_coding"; else` · linha 34 | Levo. Mostra os dois jeitos lado a lado | Resposta: developer_coding "Boa. Senão cada um responde o que imaginou." |
| `presenca_elenco_conversa` · `if pe_cid == "developer_coding"; else` · linha 36 | Levo, mas começa você | Resposta: developer_coding "Eu começo. Se eu enrolar, você me corta." |
| `presenca_elenco_conversa` · `elif pe_cid == "developer_test"` · linha 41 | Também fico com medo de perguntar uma coisa óbvia. | Resposta: developer_test "Eu ainda fico. Mas, quando eu pergunto, quase sempre tem mais alguém querendo saber." |
| `presenca_elenco_conversa` · `elif pe_cid == "developer_test"` · linha 43 | Quero levar um exemplo concreto na próxima conversa. | Resposta: developer_test "Leva. Uma situação pequena, com começo e resultado, rende mais do que um monte de adjetivo." |
| `presenca_elenco_conversa` · `elif pe_cid == "developer_ai"` · linha 51 | Ajuda quem atende a achar a informação | Resposta: developer_ai "Pronto, sem nenhuma sigla." |
| `presenca_elenco_conversa` · `elif pe_cid == "developer_ai"` · linha 53 | Eu levaria ele para ver a recepção | Resposta: developer_ai "Isso explica melhor do que eu." |
| `presenca_elenco_conversa` · `elif pe_cid == "developer_requirements"` · linha 60 | Ficou | Resposta: developer_requirements "Traz assim mesmo na segunda." |
| `presenca_elenco_conversa` · `elif pe_cid == "developer_requirements"` · linha 62 | Hoje não | Resposta: developer_requirements "Então descansa." |
| `presenca_elenco_conversa` · `elif pe_cid == "st_mobile"` · linha 68 | Eu perguntaria à Bia o que ela espera ver. | Resposta: st_mobile "Boa. Vou guardar a pergunta e não vou responder por ela." |
| `presenca_elenco_conversa` · `elif pe_cid == "st_mobile"` · linha 70 | Eu escreveria um exemplo antes de mexer na tela. | Resposta: st_mobile "Com o valor antes e depois. Se a gente discordar no papel, ainda dá pra apagar fácil." |
| `presenca_elenco_conversa` · `elif pe_cid == "st_techlead"` · linha 77 | O que eu toquei antes de quebrar | Resposta: st_techlead "Isso. É a parte que eu nunca consigo adivinhar." |
| `presenca_elenco_conversa` · `elif pe_cid == "st_techlead"` · linha 79 | Tiro uma foto da tela | Resposta: st_techlead "Ajuda. Só escreve embaixo o que você tava querendo fazer." |
| `presenca_elenco_conversa` · `elif pe_cid == "st_qualidade"` · linha 86 | Cresceu | Resposta: st_qualidade "Deixa ela quieta aí. Segunda a gente lê junto." |
| `presenca_elenco_conversa` · `elif pe_cid == "st_qualidade"` · linha 88 | Hoje eu nem abri | Resposta: st_qualidade "Melhor ainda. Me ensina." |
| `presenca_elenco_conversa` · `elif pe_cid == "co_dev"` · linha 93 | Começa por quem vai usar. | Resposta: co_dev "O que a pessoa vai conseguir fazer depois da mudança... Tá. O desenho entra quando ajudar a explicar isso." |
| `presenca_elenco_conversa` · `elif pe_cid == "co_dev"` · linha 95 | Começa pelo que não pode parar. | Resposta: co_dev "Boa. Se eu esqueço que a central tem que continuar funcionando, a proposta já nasce pela metade. Vou anotar." |
| `presenca_elenco_conversa` · `elif pe_cid == "co_legado"` · linha 103 | Por que vocês fizeram assim | Resposta: co_legado "Metade ia responder ‘porque era sexta’. A outra metade ia lembrar do motivo de verdade." |
| `presenca_elenco_conversa` · `elif pe_cid == "co_legado"` · linha 105 | O que vocês mudariam | Resposta: co_legado "Eu mudaria o nome de umas quarenta tabelas. Uma tem o apelido do meu cachorro." |
| `presenca_elenco_conversa` · `elif pe_cid == "co_mentora"` · linha 112 | Teve, e eu não quis perguntar na hora | Resposta: co_mentora "Pergunta. Na pior das hipóteses ninguém sabe, e aí a gente já descobriu uma coisa." |
| `presenca_elenco_conversa` · `elif pe_cid == "co_mentora"` · linha 114 | Ainda não | Resposta: co_mentora "Vai aparecer. Quando for assim, anota onde você viu." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 4 | `presenca_elenco_conversa` | `if pe_cid is None` |
| 17 | `presenca_elenco_conversa` | `if presenca_elenco_participou(pe_cid, semana)` |
| 20 | `presenca_elenco_conversa` | `if pe_cid == "developer_coding"` |
| 21 | `presenca_elenco_conversa` | `if semana == 2` |
| 29 | `presenca_elenco_conversa` | `else` |
| 38 | `presenca_elenco_conversa` | `elif pe_cid == "developer_test"` |
| 46 | `presenca_elenco_conversa` | `elif pe_cid == "developer_ai"` |
| 56 | `presenca_elenco_conversa` | `elif pe_cid == "developer_requirements"` |
| 65 | `presenca_elenco_conversa` | `elif pe_cid == "st_mobile"` |
| 73 | `presenca_elenco_conversa` | `elif pe_cid == "st_techlead"` |
| 82 | `presenca_elenco_conversa` | `elif pe_cid == "st_qualidade"` |
| 90 | `presenca_elenco_conversa` | `elif pe_cid == "co_dev"` |
| 98 | `presenca_elenco_conversa` | `elif pe_cid == "co_legado"` |
| 108 | `presenca_elenco_conversa` | `elif pe_cid == "co_mentora"` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 15 | `show expression Transform(pe_cid + " portrait", xysize=(420, 420), fit="contain") as presenca_remota at retrato_remoto` |

</details>

<!-- story-docs:end -->

## Encadeamento das campanhas

Estes índices mostram a ordem de chamadas e os pontos de agenda que conectam as fichas das campanhas. São fluxos de continuação, não destinos escolhidos livremente no mapa.

### Entrada e Saúde

Fonte: [script.rpy](../../game/script.rpy).

<!-- story-docs:begin game/script.rpy -->

<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 2 | `start` | `if user_id is None` |
| 8 | `start` | `if chosen_job == "startup"` |
| 10 | `start` | `elif chosen_job == "corporativo"` |
| 12 | `start` | `else` |

</details>



<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 7 | `start` | `call scene_1_quarto from _scene_1_quarto` |
| 9 | `start` | `call rota_startup from _rota_startup` |
| 11 | `start` | `call rota_corporativo from _rota_corporativo` |
| 14 | `start` | `call scene_3_reuniao_inicial from _scene_3_reuniao_inicial` |
| 15 | `start` | `call scene_4_retorno_casa from _scene_4_retorno_casa` |
| 16 | `start` | `call im_ponto_parada(1) from _pp_saude_s1` |
| 18 | `start` | `call scene_5_preparacao_entrevista from _scene_5_preparacao_entrevista` |
| 19 | `start` | `call scene_6_entrevista_stakeholders from _scene_6_entrevista_stakeholders` |
| 20 | `start` | `call scene_7_avaliacao_requisitos from _scene_7_avaliacao_requisitos` |
| 21 | `start` | `call scene_8_cafe_informal from _scene_8_cafe_informal` |
| 22 | `start` | `call scene_9_retorno_casa_sem2 from _scene_9_retorno_casa_sem2` |
| 23 | `start` | `call im_ponto_parada(2) from _pp_saude_s2` |
| 25 | `start` | `call agenda_noite(3, "terca") from _agenda_saude_s3_terca` |
| 26 | `start` | `call scene_10_criacao_casos_uso from _scene_10_criacao_casos_uso` |
| 27 | `start` | `call scene_11_almoco_equipe from _scene_11_almoco_equipe` |
| 28 | `start` | `call scene_12_especificacao_requisitos from _scene_12_especificacao_requisitos` |
| 29 | `start` | `call agenda_noite(3, "quinta", mesmo_dia=True) from _agenda_saude_s3_quinta` |
| 30 | `start` | `call scene_13_retorno_casa_sem3 from _scene_13_retorno_casa_sem3` |
| 31 | `start` | `call im_ponto_parada(3) from _pp_saude_s3` |
| 33 | `start` | `call scene_14_discussao_arquitetura from _scene_14_discussao_arquitetura` |
| 34 | `start` | `call agenda_noite(4, "terca", mesmo_dia=False) from _agenda_saude_s4_terca` |
| 35 | `start` | `call agenda_noite(4, "quinta", mesmo_dia=False) from _agenda_saude_s4_quinta` |
| 36 | `start` | `call scene_15_aniversario_surpresa from _scene_15_aniversario_surpresa` |
| 37 | `start` | `call im_ponto_parada(4) from _pp_saude_s4` |
| 39 | `start` | `call scene_16_reuniao_gerenciamento from _scene_16_reuniao_gerenciamento` |
| 40 | `start` | `call scene_17_tarde_estudos_tecnicos from _scene_17_tarde_estudos_tecnicos` |
| 41 | `start` | `call im_ponto_parada(5) from _pp_saude_s5` |
| 43 | `start` | `call scene_17b_resumos_ia from _scene_17b_resumos_ia` |
| 44 | `start` | `call scene_18_codificacao_implementacao from _scene_18_codificacao_implementacao` |
| 45 | `start` | `call im_ponto_parada(6) from _pp_saude_s6` |
| 47 | `start` | `call scene_19_testes_seguranca from _scene_19_testes_seguranca` |
| 48 | `start` | `call im_ponto_parada(7) from _pp_saude_s7` |
| 50 | `start` | `call scene_20_deploy_final from _scene_20_deploy_final` |
| 51 | `start` | `call scene_21_avaliacao_final from _scene_21_avaliacao_final` |
| 52 | `start` | `call scene_epilogo_conquistas_final from _scene_epilogo_conquistas_final` |

</details>

<!-- story-docs:end -->

### Startup

Fonte: [rota_startup.rpy](../../game/story/rota_startup/rota_startup.rpy).

<!-- story-docs:begin game/story/rota_startup/rota_startup.rpy -->

<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 9 | `rota_startup` | `call st_01_chegada from _st_01_chegada` |
| 10 | `rota_startup` | `call st_02_reuniao_ciclo from _st_02_reuniao_ciclo` |
| 11 | `rota_startup` | `call im_intermissao(1) from _im_startup_s1` |
| 12 | `rota_startup` | `call st_03_casa_sem1 from _st_03_casa_sem1` |
| 13 | `rota_startup` | `call im_ponto_parada(1) from _pp_startup_s1` |
| 15 | `rota_startup` | `call st_04_preparacao from _st_04_preparacao` |
| 16 | `rota_startup` | `call st_05_entrevista from _st_05_entrevista` |
| 17 | `rota_startup` | `call st_06_classificacao from _st_06_classificacao` |
| 18 | `rota_startup` | `call agenda_noite(2, "terca", mesmo_dia=True) from _agenda_startup_s2_terca` |
| 19 | `rota_startup` | `call st_07_social from _st_07_social` |
| 20 | `rota_startup` | `call agenda_noite(2, "quinta", mesmo_dia=True) from _agenda_startup_s2_quinta` |
| 21 | `rota_startup` | `call im_intermissao(2) from _im_startup_s2` |
| 22 | `rota_startup` | `call st_08_casa_sem2 from _st_08_casa_sem2` |
| 23 | `rota_startup` | `call im_ponto_parada(2) from _pp_startup_s2` |
| 25 | `rota_startup` | `call st_09_historias from _st_09_historias` |
| 26 | `rota_startup` | `call st_10_almoco from _st_10_almoco` |
| 27 | `rota_startup` | `call agenda_noite(3, "terca", mesmo_dia=True) from _agenda_startup_s3_terca` |
| 28 | `rota_startup` | `call st_11_inspecao from _st_11_inspecao` |
| 29 | `rota_startup` | `call agenda_noite(3, "quinta", mesmo_dia=False) from _agenda_startup_s3_quinta` |
| 30 | `rota_startup` | `call im_intermissao(3) from _im_startup_s3` |
| 31 | `rota_startup` | `call st_12_casa_sem3 from _st_12_casa_sem3` |
| 32 | `rota_startup` | `call im_ponto_parada(3) from _pp_startup_s3` |
| 34 | `rota_startup` | `call st_13_arquitetura from _st_13_arquitetura` |
| 35 | `rota_startup` | `call agenda_noite(4, "terca", mesmo_dia=False) from _agenda_startup_s4_terca` |
| 36 | `rota_startup` | `call agenda_noite(4, "quinta", mesmo_dia=False) from _agenda_startup_s4_quinta` |
| 37 | `rota_startup` | `call im_intermissao(4) from _im_startup_s4` |
| 38 | `rota_startup` | `call st_14_comemoracao from _st_14_comemoracao` |
| 39 | `rota_startup` | `call im_ponto_parada(4) from _pp_startup_s4` |
| 41 | `rota_startup` | `call st_15_gestao from _st_15_gestao` |
| 42 | `rota_startup` | `call im_ponto_parada(5) from _pp_startup_s5` |
| 44 | `rota_startup` | `call st_16_codificacao from _st_16_codificacao` |
| 45 | `rota_startup` | `call im_ponto_parada(6) from _pp_startup_s6` |
| 47 | `rota_startup` | `call st_17_testes_seguranca from _st_17_testes_seguranca` |
| 48 | `rota_startup` | `call im_ponto_parada(7) from _pp_startup_s7` |
| 50 | `rota_startup` | `call st_18_lancamento from _st_18_lancamento` |

</details>

<!-- story-docs:end -->

### Corporativo

Fonte: [rota_corporativo.rpy](../../game/story/rota_corporativo/rota_corporativo.rpy).

<!-- story-docs:begin game/story/rota_corporativo/rota_corporativo.rpy -->

<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 10 | `rota_corporativo` | `call co_01_chegada from _co_01_chegada` |
| 11 | `rota_corporativo` | `call co_02_ciclo_legado from _co_02_ciclo_legado` |
| 12 | `rota_corporativo` | `call im_intermissao(1) from _im_corporativo_s1` |
| 13 | `rota_corporativo` | `call co_03_casa_sem1 from _co_03_casa_sem1` |
| 14 | `rota_corporativo` | `call im_ponto_parada(1) from _pp_corporativo_s1` |
| 16 | `rota_corporativo` | `call co_04_preparacao from _co_04_preparacao` |
| 17 | `rota_corporativo` | `call agenda_noite(2, "terca", mesmo_dia=False) from _agenda_corporativo_s2_terca` |
| 18 | `rota_corporativo` | `call co_05_entrevista from _co_05_entrevista` |
| 19 | `rota_corporativo` | `call co_06_avaliacao from _co_06_avaliacao` |
| 20 | `rota_corporativo` | `call agenda_noite(2, "quinta", mesmo_dia=True) from _agenda_corporativo_s2_quinta` |
| 21 | `rota_corporativo` | `call co_07_cafe from _co_07_cafe` |
| 22 | `rota_corporativo` | `call im_intermissao(2) from _im_corporativo_s2` |
| 23 | `rota_corporativo` | `call co_08_casa_sem2 from _co_08_casa_sem2` |
| 24 | `rota_corporativo` | `call im_ponto_parada(2) from _pp_corporativo_s2` |
| 26 | `rota_corporativo` | `call co_09_historias from _co_09_historias` |
| 27 | `rota_corporativo` | `call co_10_almoco from _co_10_almoco` |
| 28 | `rota_corporativo` | `call agenda_noite(3, "terca", mesmo_dia=True) from _agenda_corporativo_s3_terca` |
| 29 | `rota_corporativo` | `call co_11_inspecao from _co_11_inspecao` |
| 30 | `rota_corporativo` | `call agenda_noite(3, "quinta", mesmo_dia=True) from _agenda_corporativo_s3_quinta` |
| 31 | `rota_corporativo` | `call im_intermissao(3) from _im_corporativo_s3` |
| 32 | `rota_corporativo` | `call co_12_casa_sem3 from _co_12_casa_sem3` |
| 33 | `rota_corporativo` | `call im_ponto_parada(3) from _pp_corporativo_s3` |
| 35 | `rota_corporativo` | `call co_13_arquitetura from _co_13_arquitetura` |
| 36 | `rota_corporativo` | `call agenda_noite(4, "terca", mesmo_dia=True) from _agenda_corporativo_s4_terca` |
| 37 | `rota_corporativo` | `call agenda_noite(4, "quinta", mesmo_dia=False) from _agenda_corporativo_s4_quinta` |
| 38 | `rota_corporativo` | `call im_intermissao(4) from _im_corporativo_s4` |
| 39 | `rota_corporativo` | `call co_14_comemoracao from _co_14_comemoracao` |
| 40 | `rota_corporativo` | `call im_ponto_parada(4) from _pp_corporativo_s4` |
| 42 | `rota_corporativo` | `call co_15_gestao from _co_15_gestao` |
| 43 | `rota_corporativo` | `call im_ponto_parada(5) from _pp_corporativo_s5` |
| 45 | `rota_corporativo` | `call co_16_codificacao from _co_16_codificacao` |
| 46 | `rota_corporativo` | `call im_ponto_parada(6) from _pp_corporativo_s6` |
| 48 | `rota_corporativo` | `call co_17_testes_seguranca from _co_17_testes_seguranca` |
| 49 | `rota_corporativo` | `call im_ponto_parada(7) from _pp_corporativo_s7` |
| 51 | `rota_corporativo` | `call im_intermissao(8) from _im_corporativo_s8` |
| 52 | `rota_corporativo` | `call co_18_implantacao_avaliacao from _co_18_implantacao_avaliacao` |

</details>

<!-- story-docs:end -->

[Campanhas e histórias](README.md) · [Favores](favores/README.md) · [Joice](joice.md)
