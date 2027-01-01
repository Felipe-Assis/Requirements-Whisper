# Quem fala

As falas do jogo que têm voz. O texto vem do roteiro e a direção de cada uma está em [`lotes/`](lotes/). Depois de mudar um lote, ou o texto de uma fala escolhida, rode `py -3 -B tools/voz_cena.py`: ele refaz `game/data/voz_cena.json` e a tabela do fim desta página. O programa recusa palavra diferente da tela e trecho `neutral` em fala sem `"leitura": true`. `tools/test_voz_cena.py` confere tudo. O que mudou na direção de 31/12 está em [direcao-das-falas.md](direcao-das-falas.md).

## O que cada lote cobre

| Lotes | O que traz |
|---|---|
| `entrevista-bia`, `entrevista-doutoras`, `ligacao-incidente` | As três cenas importantes, inteiras, com todas as escolhas |
| `apresentacao-*` | A chegada em cada rota e a primeira vez de cada pessoa principal |
| `retomada` e `papo` | "Onde eu parei" e os áudios do celular, explicados abaixo |
| `ligacoes` | As ligações da história (H12), inteiras, com todas as escolhas. Quem está do outro lado da linha leva `"telefone": true`; quem está ao lado do aparelho, não. Em cada partida chegam até cinco |
| `presenca-*` | A fala que abre ou fecha a presença dos outros, na cidade, no trabalho e nos favores. O `presenca-celular` tem os nove áudios da Joice: cinco na semana 3 da Saúde e quatro na semana 4 do Corporativo |

Um lote com `-espera` no nome fica fora do jogo e da gravação, mesmo quando as falas dele já existem no roteiro. Quando o texto ou a aprovação fechar, refaça o lote com a versão final, passe as falas para o lote sem `-espera` e rode o programa. O teste acusa se uma cena importante ficar com fala fora de lote.

Em 31/12, com o texto e as vozes aprovados, nenhum lote ficou em espera: as 15 falas que faltavam voltaram para `entrevista-doutoras`, e Yasmin, Samuel, Aline e Bento entraram com `presenca-robo`, `presenca-tiras` e `presenca-voltas`.

As falas de `presenca-tiras` são dado, em `game/data/robo_tiras.rpy`. A chave delas é `robo_tira_` mais o começo do MD5 do texto, e quem toca é `robo_voz()`. Se o texto mudar, a chave muda e a fala precisa de gravação nova.

Nenhum lote tem fala do telefone da `scene_2`, nem das cenas 12 e 20. Da cena 3 há só a Daiana oferecendo café, que a divisão não muda. Dos casos do Corporativo que mudam de pessoa, nenhum está em lote.

## A voz que não vem do Higgs

A Claire (`st_claire`) é estrangeira, e as quatro mensagens de voz dela, em `st_15_gestao.rpy`, são feitas fora do Higgs. Por isso ela não tem lote, nem direção de emoção, nem gravação de referência em `elenco.json`, e o `gera.py` nunca a vê.

O jogo a trata como as outras. O `tools/voz_cena.py` pega do roteiro toda fala de quem está em `FORA_DO_HIGGS` e a põe no grupo `fora-do-higgs` do `voz_cena.json`. O áudio fica em `game/audio/voz/st_claire/<identificador>.ogg`. O "(mensagem de voz)" do começo aparece na tela e não se fala.

A voz é do Maya1, que fala português com sotaque de quem aprendeu depois. Foram 12 tomadas das duas primeiras, 18 da terceira e 6 da última. A escolha olhou o que o reconhecedor entendeu, as pausas e a curva da voz. A receita está em [claire.py](claire.py). Volume igual ao das outras vozes, com pausa longa encurtada para meio segundo. Falta a escuta do dono.

| Identificador | Como começa | Tomada |
|---|---|---|
| `st_15_audio_claire_72158326` | Oi, Bia! Aqui é a Claire, do quarto de cima. | 1a-2 |
| `st_15_audio_claire_b46b1992` | Mas tem um botão que eu não entendi. | 2-0 |
| `st_15_audio_claire_aa50d6cc` | Eu não quero jogar o meu dinheiro longe, Bia. | 3a-5 |
| `st_15_audio_claire_dd0e3d41` | Ah! Hoje tem bolo aqui em casa. Traz café? | 4-1 |

## O que fica sem voz

- Quem joga, a narração, as opções e as mensagens escritas.
- A fala que cita o nome de quem joga. Por isso a Tainá começa quando apresenta o Otávio: a primeira fala dela cita o nome, e as três seguintes mudam na `evo/3a`.
- O que o Jorge e o Kauã dizem na tela da porta e da luz, dentro do incidente.
- Na reunião inicial da Saúde, as falas com DBDiagram, Cypress, Jest, Jenkins e GitLab CI. São nomes em inglês no meio da frase, difíceis de acertar. Heitor, César e Lucas falam em outros pontos.

A pergunta que aparece junto das opções de um menu também toca voz. É o caso do Rafa contando os pés na porta.

Na escuta, vale atenção às falas de uma palavra: "Um.", do Rafa, e "Ainda.", da Rayane.

## Voz fora das cenas

A coordenação escolheu três ideias em 31/12. Nenhuma pede personagem ou cena nova.

1. **O áudio da Vó fica no celular.** A mensagem da abertura fica guardada na conversa com ela no Papo. Depois chegam dois dos 13 áudios do lote `papo`: o do mamoeiro, na semana 2, e o da semana 8, que muda com a rota e com a ligação (H04).
2. **"Onde eu parei" com a voz de quem orienta a rota.** Lote `retomada`, com as 25 falas da Emily, da Tainá e da Valéria que estão em `agenda_semanal.rpy`. Esses textos não têm identificador de fala. A chave é `semana_` mais os oito primeiros caracteres do md5 do texto em português. Se o texto mudar, a chave some e a fala volta a ser só escrita. Quem liga na tela é a `evo/vozes-tocador`.
3. **Um áudio por rota no Papo.** Lote `papo`: Mateus na Saúde, Davi na Startup e Jorge no Corporativo, todos no grupo, depois da festa da semana 4. O caminho do arquivo está no `audio=` de `conversa_entregar`, por isso eles não entram no `voz_cena.json`. O botão "Ouvir" toca mesmo com "Voz das cenas" desligada, no volume da voz. Sem o arquivo, ou com o jogo em inglês, o balão mostra só o texto.

Ficou guardada a quarta ideia: na segunda chegada a um lugar, ainda na fachada de `cenario_chegada`, quem você já conheceu ali diz uma frase curta. Ela pede cerca de oito frases novas, com legenda e tradução.

## Por pessoa

"Todas" quer dizer que a fala pode ser ouvida em qualquer rota. A linha exata de cada fala está no roteiro, pelo identificador do lote.

<!-- Daqui para baixo quem escreve é tools/voz_cena.py. -->

| Pessoa | Prontas | Em espera | Rotas | Onde, e quantas em cada arquivo |
|---|---|---|---|---|
| Aline (`favor_aline`) | 28 |  | Todas | `data/robo_tiras.rpy` 6, `favores/13_voluntariado.rpy` 5, `favores/23_robo.rpy` 8, `interiores/ladeira.rpy` 6, `intermissoes/convivencia.rpy` 3 |
| Antônio (`favor_malu`) | 6 |  | Todas | `favores/12_academia.rpy` 4, `intermissoes/convivencia.rpy` 2 |
| Bento (`favor_bento`) | 15 |  | Todas | `data/robo_tiras.rpy` 9, `favores/14_animais.rpy` 5, `intermissoes/convivencia.rpy` 1 |
| Bia (`st_estudante`) | 27 |  | Startup | `intermissoes/startup/mentoria.rpy` 1, `rota_startup/st_05_entrevista.rpy` 26 |
| Celina (`favor_celina`) | 6 |  | Todas | `favores/06_cineclube.rpy` 4, `intermissoes/convivencia.rpy` 2 |
| Claire (`st_claire`) | 4 |  | Startup | `rota_startup/st_15_gestao.rpy` 4 |
| Colega da optativa (`favor_colega`) | 4 |  | Todas | `favores/02_prova.rpy` 4 |
| César (`developer_test`) | 10 |  | Saúde, Todas | `act1_descoberta/scene_2_escritorio.rpy` 1, `act2_levantamento/scene_8_cafe_informal.rpy` 1, `act4_arquitetura/scene_15_aniversario_surpresa.rpy` 1, `ligacoes.rpy` 7 |
| Daiana (`developer_quality`) | 3 |  | Saúde | `act1_descoberta/scene_2_escritorio.rpy` 1, `act1_descoberta/scene_3_reuniao_inicial.rpy` 1, `act4_arquitetura/scene_15_aniversario_surpresa.rpy` 1 |
| Danilo Moura (`copa_danilo`) | 7 |  | Todas | `favores/16_campeonato.rpy` 6, `intermissoes/convivencia.rpy` 1 |
| Davi (`st_mobile`) | 16 |  | Startup, Todas | `ligacoes.rpy` 8, `rota_startup/st_01_chegada.rpy` 3, `rota_startup/st_02_reuniao_ciclo.rpy` 1, `rota_startup/st_07_social.rpy` 2, `rota_startup/st_14_comemoracao.rpy` 2 |
| Dona Célia (`saude_npc_celia`) | 10 |  | Saúde, Todas | `intermissoes/convivencia.rpy` 2, `intermissoes/saude/mentoria_encontros.rpy` 6, `intermissoes/saude/retornos_pessoas.rpy` 2 |
| Dona Nair (`favor_nair`) | 7 |  | Todas | `favores/04_feira.rpy` 6, `intermissoes/convivencia.rpy` 1 |
| Dora (`favor_dora`) | 6 |  | Todas | `favores/07_varal.rpy` 4, `intermissoes/convivencia.rpy` 2 |
| Dra. Michelle (`doutora_1`) | 17 |  | Saúde | `act2_levantamento/scene_6_entrevista_stakeholders.rpy` 17 |
| Dra. Nathalia (`doutora_2`) | 25 |  | Saúde | `act2_levantamento/scene_6_entrevista_stakeholders.rpy` 21, `intermissoes/saude/mentoria_encontros.rpy` 4 |
| Edson (`co_solicitante`) | 15 |  | Corporativo, Todas | `interiores/ladeira.rpy` 1, `ligacoes.rpy` 8, `rota_corporativo/co_05_entrevista.rpy` 3, `rota_corporativo/co_16b_incidente.rpy` 3 |
| Emily (`developer_requirements`) | 42 |  | Saúde | `logic/agenda_semanal.rpy` 9, `act1_descoberta/scene_2_escritorio.rpy` 13, `act2_levantamento/scene_6_entrevista_stakeholders.rpy` 17, `act4_arquitetura/scene_15_aniversario_surpresa.rpy` 2, `act4_arquitetura/scene_16_reuniao_gerenciamento.rpy` 1 |
| Guto (`favor_guto`) | 6 |  | Todas | `favores/05_jantar.rpy` 3, `intermissoes/convivencia.rpy` 3 |
| Heitor (`developer_project`) | 9 |  | Saúde, Todas | `act1_descoberta/scene_2_escritorio.rpy` 1, `act4_arquitetura/scene_14_discussao_arquitetura.rpy` 1, `intermissoes/saude/s02.rpy` 2, `ligacoes.rpy` 5 |
| Helena Duarte (`favor_helena`) | 11 |  | Todas | `favores/01_mostra.rpy` 6, `favores/02_prova.rpy` 3, `intermissoes/convivencia.rpy` 2 |
| Iara (`favor_iara`) | 6 |  | Todas | `favores/07_varal.rpy` 4, `intermissoes/convivencia.rpy` 2 |
| Ingrid (`co_qualidade`) | 15 |  | Corporativo, Todas | `ligacoes.rpy` 9, `rota_corporativo/co_01_chegada.rpy` 2, `rota_corporativo/co_14_comemoracao.rpy` 1, `rota_corporativo/co_16b_incidente.rpy` 3 |
| Joana (`st_npc_joana`) | 6 |  | Startup, Todas | `intermissoes/convivencia.rpy` 2, `intermissoes/startup/mentoria.rpy` 4 |
| Joice (`joice`) | 20 |  | Todas | `favores/03_concurso_joice.rpy` 6, `joice.rpy` 3, `joice_celular.rpy` 9, `ligacoes.rpy` 2 |
| Jorge (`co_legado`) | 25 |  | Corporativo, Todas | `ligacoes.rpy` 6, `rota_corporativo/co_01_chegada.rpy` 3, `rota_corporativo/co_02_ciclo_legado.rpy` 3, `rota_corporativo/co_14_comemoracao.rpy` 4, `rota_corporativo/co_16b_incidente.rpy` 9 |
| Joseph (`developer_coding`) | 3 |  | Saúde | `act1_descoberta/scene_2_escritorio.rpy` 1, `act2_levantamento/scene_8_cafe_informal.rpy` 1, `act4_arquitetura/scene_15_aniversario_surpresa.rpy` 1 |
| Kauã (`co_dev`) | 36 |  | Corporativo, Todas | `ligacoes.rpy` 2, `rota_corporativo/co_01_chegada.rpy` 2, `rota_corporativo/co_02_ciclo_legado.rpy` 2, `rota_corporativo/co_14_comemoracao.rpy` 2, `rota_corporativo/co_16b_incidente.rpy` 28 |
| Lia (`favor_lia`) | 7 |  | Todas | `favores/05_jantar.rpy` 5, `intermissoes/convivencia.rpy` 2 |
| Lorena (`st_qualidade`) | 15 |  | Startup, Todas | `intermissoes/startup/mentoria.rpy` 5, `ligacoes.rpy` 4, `rota_startup/st_01_chegada.rpy` 2, `rota_startup/st_07_social.rpy` 2, `rota_startup/st_14_comemoracao.rpy` 2 |
| Lucas (`developer_ai`) | 4 |  | Saúde | `act1_descoberta/scene_2_escritorio.rpy` 1, `act2_levantamento/scene_8_cafe_informal.rpy` 1, `act4_arquitetura/scene_15_aniversario_surpresa.rpy` 2 |
| Mateus (`developer_security`) | 4 |  | Saúde | `act1_descoberta/scene_2_escritorio.rpy` 1, `act4_arquitetura/scene_15_aniversario_surpresa.rpy` 3 |
| Nara (`favor_nara`) | 6 |  | Todas | `favores/10_portfolio.rpy` 4, `intermissoes/convivencia.rpy` 2 |
| Neusa (`neusa`) | 5 |  | Corporativo | `intermissoes/corporativo/s07.rpy` 5 |
| Nina (`favor_nina`) | 7 |  | Todas | `favores/03_concurso_joice.rpy` 4, `intermissoes/convivencia.rpy` 3 |
| Otávio (`st_techlead`) | 10 |  | Startup | `rota_startup/st_01_chegada.rpy` 3, `rota_startup/st_02_reuniao_ciclo.rpy` 3, `rota_startup/st_14_comemoracao.rpy` 4 |
| Rafa (`npc_roommate`) | 23 |  | Saúde, Todas | `act1_descoberta/scene_1_quarto.rpy` 5, `act1_descoberta/scene_4_retorno_casa.rpy` 1, `favores/05_jantar.rpy` 4, `interiores/ladeira.rpy` 2, `intermissoes/convivencia.rpy` 2, `ligacoes.rpy` 9 |
| Rayane (`st_npc_rayane`) | 9 |  | Startup, Todas | `interiores/ladeira.rpy` 1, `intermissoes/convivencia.rpy` 2, `intermissoes/startup/mentoria.rpy` 6 |
| Renato Nakamura (`copa_renato`) | 7 |  | Todas | `favores/16_campeonato.rpy` 5, `intermissoes/convivencia.rpy` 2 |
| Robert (`developer_management`) | 4 |  | Saúde | `act1_descoberta/scene_2_escritorio.rpy` 1, `act4_arquitetura/scene_16_reuniao_gerenciamento.rpy` 3 |
| Rosângela (`co_supervisora`) | 17 |  | Corporativo, Todas | `intermissoes/convivencia.rpy` 1, `intermissoes/corporativo/s07.rpy` 1, `rota_corporativo/co_05_entrevista.rpy` 3, `rota_corporativo/co_16b_incidente.rpy` 12 |
| Samuel (`samuel`) | 56 |  | Todas | `data/robo_tiras.rpy` 6, `favores/23_robo.rpy` 11, `interiores/ladeira.rpy` 39 |
| Seu Ademar (`favor_ademar`) | 9 |  | Todas | `favores/06_cineclube.rpy` 5, `interiores/ladeira.rpy` 2, `intermissoes/convivencia.rpy` 2 |
| Seu Ivo (`saude_npc_ivo`) | 7 |  | Saúde, Todas | `intermissoes/convivencia.rpy` 2, `intermissoes/saude/mentoria_encontros.rpy` 3, `intermissoes/saude/retornos_pessoas.rpy` 2 |
| Sérgio (`favor_sergio`) | 7 |  | Todas | `favores/11_catalogo.rpy` 6, `intermissoes/convivencia.rpy` 1 |
| Sônia (`saude_npc_recepcao`) | 15 |  | Saúde, Todas | `encontros_semana7.rpy` 2, `intermissoes/convivencia.rpy` 2, `intermissoes/saude/mentoria_encontros.rpy` 2, `intermissoes/saude/s02.rpy` 4, `ligacoes.rpy` 5 |
| Tainá (`st_mentora`) | 34 |  | Startup | `logic/agenda_semanal.rpy` 10, `rota_startup/st_01_chegada.rpy` 6, `rota_startup/st_02_reuniao_ciclo.rpy` 1, `rota_startup/st_05_entrevista.rpy` 16, `rota_startup/st_14_comemoracao.rpy` 1 |
| Tomás Azevedo (`copa_tomas`) | 7 |  | Todas | `favores/16_campeonato.rpy` 5, `intermissoes/convivencia.rpy` 2 |
| Valéria (`co_mentora`) | 18 |  | Corporativo | `logic/agenda_semanal.rpy` 9, `rota_corporativo/co_01_chegada.rpy` 5, `rota_corporativo/co_14_comemoracao.rpy` 2, `rota_corporativo/co_16b_incidente.rpy` 2 |
| Vinícius (`st_ceo`) | 30 |  | Startup, Todas | `ligacoes.rpy` 12, `rota_startup/st_02_reuniao_ciclo.rpy` 4, `rota_startup/st_05_entrevista.rpy` 10, `rota_startup/st_14_comemoracao.rpy` 4 |
| Vó (`vo`) | 56 |  | Todas | `act1_descoberta/scene_1_quarto.rpy` 1, `vo.rpy` 55 |
| Yasmin (`yasmin`) | 96 |  | Todas | `data/robo_tiras.rpy` 37, `favores/23_robo.rpy` 26, `interiores/ladeira.rpy` 33 |
| Ítalo (`st_npc_italo`) | 5 |  | Startup, Todas | `intermissoes/convivencia.rpy` 2, `intermissoes/startup/mentoria.rpy` 1, `intermissoes/startup/retornos_pessoas.rpy` 2 |
