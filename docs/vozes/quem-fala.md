# Quem fala

As falas do jogo que têm voz. O texto vem do roteiro e a direção de cada uma está em [`lotes/`](lotes/). Depois de mudar um lote, ou o texto de uma fala escolhida, rode `py -3 -B tools/voz_cena.py`: ele refaz `game/data/voz_cena.json` e a tabela do fim desta página. `tools/test_voz_cena.py` confere tudo.

## O que cada lote cobre

| Lotes | O que traz |
|---|---|
| `entrevista-bia`, `entrevista-doutoras`, `ligacao-incidente` | As três cenas importantes, inteiras, com todas as escolhas |
| `apresentacao-*` | A chegada em cada rota e a primeira vez de cada pessoa principal |
| `presenca-*` | A fala que abre ou fecha a presença dos outros, na cidade, no trabalho e nos favores |

Um lote com `-espera` no nome traz falas que ainda estão em outra branch. Cada uma entra sozinha no jogo quando a branch for juntada e o programa rodar de novo. Se o texto mudar antes disso, o teste da cena inteira acusa.

| Espera texto de | Lote | Falas |
|---|---|---|
| `evo/3b-j05` | `entrevista-doutoras-espera` | 15, da Emily. Quatro falas dela saem da cena no lugar destas |
| `evo/3c` | `ligacao-incidente-espera` | 7, da Rosângela e do Kauã. Três falas saem da cena no lugar destas |
| `evo/3e` | O lote que a própria frente escrever | As ligações da Vó, que hoje tem uma fala só |

## O que fica sem voz

- Quem joga, a narração, as opções e as mensagens escritas.
- A fala que cita o nome de quem joga. Por isso a Tainá começa quando apresenta o Otávio: a primeira fala dela cita o nome, e as três seguintes mudam na `evo/3a`.
- No jogo do robô, o que a Yasmin e o Samuel dizem sobre a tira. O programa escolhe esses textos na hora, e eles não têm identificador de fala. O mesmo vale para o Jorge e o Kauã na tela da porta e da luz, dentro do incidente.
- Na reunião inicial da Saúde, as falas com DBDiagram, Cypress, Jest, Jenkins e GitLab CI. São nomes em inglês no meio da frase, difíceis de acertar. Heitor, César e Lucas falam em outros pontos.

A pergunta que aparece junto das opções de um menu também toca voz. É o caso do Rafa contando os pés na porta.

Na escuta, vale atenção às falas de uma palavra: "Um.", do Rafa, e "Ainda.", da Rayane.

## Quatro ideias para a voz

Nenhuma precisa de personagem ou cena nova. São propostas: a coordenação escolhe.

1. **O áudio da Vó fica no celular.** Na abertura, chega a mensagem de voz dela sobre a gaveta. Depois, dá para ouvir de novo na conversa com ela no Papo, com a transcrição, e o mesmo vale para o áudio do mamoeiro na semana 2 (H04). O balão com "Ouvir" e transcrição já existe em `chat_screen.rpy`. *Custo:* nenhuma gravação além das ligações da 3E, uma chamada de `conversa_entregar(..., audio=...)` por áudio e o contato da Vó no Papo, que a 3E precisa confirmar.
2. **"Onde eu parei" com a voz de quem orienta a rota.** Quem volta depois de três dias lê uma fala da Emily, da Tainá ou da Valéria, em `retomada_resumo.rpy`. Ela passaria a ser ouvida. *Custo:* até 33 falas curtas, já escritas em `agenda_semanal.rpy`, e uma chave própria no tocador, porque esses textos não têm identificador de fala. A mesma gravação serviria à agenda da semana.
3. **Um áudio curto por rota no Papo.** Três mensagens que já chegam escritas viram balão de áudio, com o texto como transcrição. Sugestão: Davi com as quarenta fotos da festa, Mateus com a foto do susto e Jorge com o olho aberto. *Custo:* três gravações, o texto sem abreviação de escrita, como "pq" e "kkk", e trocar o canal do botão "Ouvir" de `sound` para `voice`, para obedecer ao volume da voz.
4. **Alguém cumprimenta quando você volta a um lugar conhecido.** Na segunda chegada, ainda na fachada de `cenario_chegada`, a pessoa que você já conheceu ali diz uma frase curta. *Custo:* cerca de oito frases novas, com legenda e tradução, e um ponto de entrada em `cenarios_novos.rpy`. É a mais cara, porque pede texto novo.

Minha ordem seria 1, 2, 3 e 4. As duas primeiras usam texto que já existe e dão presença a quem o jogador já conhece.

## Por pessoa

"Todas" quer dizer que a fala pode ser ouvida em qualquer rota. A linha exata de cada fala está no roteiro, pelo identificador do lote.

<!-- Daqui para baixo quem escreve é tools/voz_cena.py. -->

| Pessoa | Prontas | Esperam texto | Rotas | Onde, e quantas em cada arquivo |
|---|---|---|---|---|
| Aline (`favor_aline`) | 15 |  | Todas | `favores/13_voluntariado.rpy` 5, `favores/23_robo.rpy` 7, `intermissoes/convivencia.rpy` 3 |
| Antônio (`favor_malu`) | 6 |  | Todas | `favores/12_academia.rpy` 4, `intermissoes/convivencia.rpy` 2 |
| Bento (`favor_bento`) | 6 |  | Todas | `favores/14_animais.rpy` 5, `intermissoes/convivencia.rpy` 1 |
| Bia (`st_estudante`) | 27 |  | Startup | `intermissoes/startup/mentoria.rpy` 1, `rota_startup/st_05_entrevista.rpy` 26 |
| Celina (`favor_celina`) | 6 |  | Todas | `favores/06_cineclube.rpy` 4, `intermissoes/convivencia.rpy` 2 |
| Colega da optativa (`favor_colega`) | 4 |  | Todas | `favores/02_prova.rpy` 4 |
| César (`developer_test`) | 3 |  | Saúde | `act1_descoberta/scene_2_escritorio.rpy` 1, `act2_levantamento/scene_8_cafe_informal.rpy` 1, `act4_arquitetura/scene_15_aniversario_surpresa.rpy` 1 |
| Daiana (`developer_quality`) | 3 |  | Saúde | `act1_descoberta/scene_2_escritorio.rpy` 1, `act1_descoberta/scene_3_reuniao_inicial.rpy` 1, `act4_arquitetura/scene_15_aniversario_surpresa.rpy` 1 |
| Danilo Moura (`copa_danilo`) | 7 |  | Todas | `favores/16_campeonato.rpy` 6, `intermissoes/convivencia.rpy` 1 |
| Davi (`st_mobile`) | 7 |  | Startup | `rota_startup/st_01_chegada.rpy` 3, `rota_startup/st_02_reuniao_ciclo.rpy` 1, `rota_startup/st_07_social.rpy` 2, `rota_startup/st_14_comemoracao.rpy` 1 |
| Dona Célia (`saude_npc_celia`) | 10 |  | Saúde, Todas | `intermissoes/convivencia.rpy` 2, `intermissoes/saude/mentoria_encontros.rpy` 6, `intermissoes/saude/retornos_pessoas.rpy` 2 |
| Dona Nair (`favor_nair`) | 7 |  | Todas | `favores/04_feira.rpy` 6, `intermissoes/convivencia.rpy` 1 |
| Dora (`favor_dora`) | 6 |  | Todas | `favores/07_varal.rpy` 4, `intermissoes/convivencia.rpy` 2 |
| Dra. Michelle (`doutora_1`) | 16 |  | Saúde | `act2_levantamento/scene_6_entrevista_stakeholders.rpy` 16 |
| Dra. Nathalia (`doutora_2`) | 22 |  | Saúde | `act2_levantamento/scene_6_entrevista_stakeholders.rpy` 18, `intermissoes/saude/mentoria_encontros.rpy` 4 |
| Edson (`co_solicitante`) | 7 |  | Corporativo, Todas | `interiores/ladeira.rpy` 1, `rota_corporativo/co_05_entrevista.rpy` 3, `rota_corporativo/co_16b_incidente.rpy` 3 |
| Emily (`developer_requirements`) | 22 | 15 | Saúde | `act1_descoberta/scene_2_escritorio.rpy` 13, `act2_levantamento/scene_6_entrevista_stakeholders.rpy` 6, `act4_arquitetura/scene_15_aniversario_surpresa.rpy` 2, `act4_arquitetura/scene_16_reuniao_gerenciamento.rpy` 1 |
| Guto (`favor_guto`) | 6 |  | Todas | `favores/05_jantar.rpy` 3, `intermissoes/convivencia.rpy` 3 |
| Heitor (`developer_project`) | 4 |  | Saúde | `act1_descoberta/scene_2_escritorio.rpy` 1, `act4_arquitetura/scene_14_discussao_arquitetura.rpy` 1, `intermissoes/saude/s02.rpy` 2 |
| Helena Duarte (`favor_helena`) | 11 |  | Todas | `favores/01_mostra.rpy` 6, `favores/02_prova.rpy` 3, `intermissoes/convivencia.rpy` 2 |
| Iara (`favor_iara`) | 6 |  | Todas | `favores/07_varal.rpy` 4, `intermissoes/convivencia.rpy` 2 |
| Ingrid (`co_qualidade`) | 6 |  | Corporativo | `rota_corporativo/co_01_chegada.rpy` 2, `rota_corporativo/co_14_comemoracao.rpy` 1, `rota_corporativo/co_16b_incidente.rpy` 3 |
| Joana (`st_npc_joana`) | 6 |  | Startup, Todas | `intermissoes/convivencia.rpy` 2, `intermissoes/startup/mentoria.rpy` 4 |
| Joice (`joice`) | 9 |  | Todas | `favores/03_concurso_joice.rpy` 6, `joice.rpy` 3 |
| Jorge (`co_legado`) | 18 |  | Corporativo | `rota_corporativo/co_01_chegada.rpy` 3, `rota_corporativo/co_02_ciclo_legado.rpy` 3, `rota_corporativo/co_14_comemoracao.rpy` 3, `rota_corporativo/co_16b_incidente.rpy` 9 |
| Joseph (`developer_coding`) | 3 |  | Saúde | `act1_descoberta/scene_2_escritorio.rpy` 1, `act2_levantamento/scene_8_cafe_informal.rpy` 1, `act4_arquitetura/scene_15_aniversario_surpresa.rpy` 1 |
| Kauã (`co_dev`) | 33 | 1 | Corporativo | `rota_corporativo/co_01_chegada.rpy` 2, `rota_corporativo/co_02_ciclo_legado.rpy` 2, `rota_corporativo/co_14_comemoracao.rpy` 2, `rota_corporativo/co_16b_incidente.rpy` 27 |
| Lia (`favor_lia`) | 7 |  | Todas | `favores/05_jantar.rpy` 5, `intermissoes/convivencia.rpy` 2 |
| Lorena (`st_qualidade`) | 11 |  | Startup | `intermissoes/startup/mentoria.rpy` 5, `rota_startup/st_01_chegada.rpy` 2, `rota_startup/st_07_social.rpy` 2, `rota_startup/st_14_comemoracao.rpy` 2 |
| Lucas (`developer_ai`) | 4 |  | Saúde | `act1_descoberta/scene_2_escritorio.rpy` 1, `act2_levantamento/scene_8_cafe_informal.rpy` 1, `act4_arquitetura/scene_15_aniversario_surpresa.rpy` 2 |
| Mateus (`developer_security`) | 3 |  | Saúde | `act1_descoberta/scene_2_escritorio.rpy` 1, `act4_arquitetura/scene_15_aniversario_surpresa.rpy` 2 |
| Nara (`favor_nara`) | 6 |  | Todas | `favores/10_portfolio.rpy` 4, `intermissoes/convivencia.rpy` 2 |
| Neusa (`neusa`) | 5 |  | Corporativo | `intermissoes/corporativo/s07.rpy` 5 |
| Nina (`favor_nina`) | 7 |  | Todas | `favores/03_concurso_joice.rpy` 4, `intermissoes/convivencia.rpy` 3 |
| Otávio (`st_techlead`) | 10 |  | Startup | `rota_startup/st_01_chegada.rpy` 3, `rota_startup/st_02_reuniao_ciclo.rpy` 3, `rota_startup/st_14_comemoracao.rpy` 4 |
| Rafa (`npc_roommate`) | 14 |  | Saúde, Todas | `act1_descoberta/scene_1_quarto.rpy` 5, `act1_descoberta/scene_4_retorno_casa.rpy` 1, `favores/05_jantar.rpy` 4, `interiores/ladeira.rpy` 2, `intermissoes/convivencia.rpy` 2 |
| Rayane (`st_npc_rayane`) | 9 |  | Startup, Todas | `interiores/ladeira.rpy` 1, `intermissoes/convivencia.rpy` 2, `intermissoes/startup/mentoria.rpy` 6 |
| Renato Nakamura (`copa_renato`) | 7 |  | Todas | `favores/16_campeonato.rpy` 5, `intermissoes/convivencia.rpy` 2 |
| Robert (`developer_management`) | 4 |  | Saúde | `act1_descoberta/scene_2_escritorio.rpy` 1, `act4_arquitetura/scene_16_reuniao_gerenciamento.rpy` 3 |
| Rosângela (`co_supervisora`) | 11 | 6 | Corporativo, Todas | `intermissoes/convivencia.rpy` 1, `intermissoes/corporativo/s07.rpy` 1, `rota_corporativo/co_05_entrevista.rpy` 3, `rota_corporativo/co_16b_incidente.rpy` 6 |
| Samuel (`samuel`) | 3 |  | Todas | `favores/23_robo.rpy` 3 |
| Seu Ademar (`favor_ademar`) | 9 |  | Todas | `favores/06_cineclube.rpy` 5, `interiores/ladeira.rpy` 2, `intermissoes/convivencia.rpy` 2 |
| Seu Ivo (`saude_npc_ivo`) | 7 |  | Saúde, Todas | `intermissoes/convivencia.rpy` 2, `intermissoes/saude/mentoria_encontros.rpy` 3, `intermissoes/saude/retornos_pessoas.rpy` 2 |
| Sérgio (`favor_sergio`) | 7 |  | Todas | `favores/11_catalogo.rpy` 6, `intermissoes/convivencia.rpy` 1 |
| Sônia (`saude_npc_recepcao`) | 10 |  | Saúde, Todas | `encontros_semana7.rpy` 2, `intermissoes/convivencia.rpy` 2, `intermissoes/saude/mentoria_encontros.rpy` 2, `intermissoes/saude/s02.rpy` 4 |
| Tainá (`st_mentora`) | 24 |  | Startup | `rota_startup/st_01_chegada.rpy` 6, `rota_startup/st_02_reuniao_ciclo.rpy` 1, `rota_startup/st_05_entrevista.rpy` 16, `rota_startup/st_14_comemoracao.rpy` 1 |
| Tomás Azevedo (`copa_tomas`) | 7 |  | Todas | `favores/16_campeonato.rpy` 5, `intermissoes/convivencia.rpy` 2 |
| Valéria (`co_mentora`) | 9 |  | Corporativo | `rota_corporativo/co_01_chegada.rpy` 5, `rota_corporativo/co_14_comemoracao.rpy` 2, `rota_corporativo/co_16b_incidente.rpy` 2 |
| Vinícius (`st_ceo`) | 18 |  | Startup | `rota_startup/st_02_reuniao_ciclo.rpy` 4, `rota_startup/st_05_entrevista.rpy` 10, `rota_startup/st_14_comemoracao.rpy` 4 |
| Vó (`vo`) | 1 |  | Todas | `act1_descoberta/scene_1_quarto.rpy` 1 |
| Yasmin (`yasmin`) | 11 |  | Todas | `favores/23_robo.rpy` 11 |
| Ítalo (`st_npc_italo`) | 5 |  | Startup, Todas | `intermissoes/convivencia.rpy` 2, `intermissoes/startup/mentoria.rpy` 1, `intermissoes/startup/retornos_pessoas.rpy` 2 |
