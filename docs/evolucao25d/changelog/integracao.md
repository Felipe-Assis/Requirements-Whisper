# Changelog da integração

- Branch: `evolucao25d-integracao`, criada de `e6563980` (`main`) em 22/12/2026.
- As branches de produção partem de `26e1753e`. O que vier depois está em "Depois da base das branches".
- Um commit não contém o próprio SHA: a linha de cada mudança entra no commit seguinte, só de registro.

## Juntado

| Data e hora (-03) | SHA | O quê |
|---|---|---|
| 2026-12-22 21:35 | `ce9e4b97` | `evolucao25d-rostos` (`16d9abe4`): rostos vivos, com a última correção da linha do queixo |
| 2026-12-22 21:37 | `785c611f` | `evolucao25d-profundidade` (`b30e6fb7`): sala de estudo e chegada na Saúde |
| 2026-12-22 21:37 | `a785b4e9` | `evolucao25d-prof-escritorios` (`833200d7`): chegada na startup e no corporativo |
| 2026-12-22 21:38 | `e071cd52` | `evolucao25d-prof-casa` (`93d8d2cf`): quarto da manhã e avenida à noite |
| 2026-12-22 21:38 | `bba70475` | `evolucao25d-prof-cafes` (`d716416c`): café da empresa e refeitório da Saúde |
| 2026-12-22 21:38 | `444aec0d` | `evolucao25d-prof-reuniao` (`c0c7070e`): entrevista na torre |

## Conflitos resolvidos

- `docs/APRENDIZADOS.md` e `processo.md`: ficaram os dois lados.
- `tools/cenarios/planos.py` existia em três versões diferentes: viraram `planos.py`, `planos_escritorios.py` e `planos_casa.py`.
- As camadas "mesa" e "meio" faziam o mesmo papel: ficou só `meio` (`cenario_frente.rpy`, `camera25d.rpy`, `vida_transforms.rpy`, `universidade.rpy` e testes).
- `rostos_vivos.rpy`: os limites de cada branch foram combinados. `rostos.json` e `emotes_cabecas.json` foram unidos por chave.

## Retirado (`a2b8234b`, 2026-12-22 22:44)

A primeira rodada (`evolucao25d-cenarios`) foi recusada. Saíram da árvore, mas continuam no histórico das junções:

- 17 fundos repintados: o lugar ou horário voltou à arte original;
- 18 arquivos de `game/images/bg/profundidade/`, 13 de `game/images/frente/` e os prompts deles;
- os registros de primeiro plano dessa rodada e o suporte a "tom" em `cenario_frente.rpy`.

A lista de lugares com camada é a do teste `cenario_frente.sem_barreira_no_resto`. A situação de cada cenário está em `../processo.md`.

## Corrigido

| Data e hora (-03) | SHA | O quê | Arquivos compartilhados |
|---|---|---|---|
| 2026-12-22 23:44 | `aa35b165` | Os avisos esperam a ilustração (CG): cobriam o rosto de Valéria no corte corporativo | `hud_faixa.rpy` |
| 2026-12-22 23:45 | `8819187a` | Volta a câmera 2.5D das cenas 14, 20 e co_18, retirada por engano em `a2b8234b` | roteiros das três cenas, `emotes_cenas.json` |
| 2026-12-22 23:52 | `50e1a136` | Atendentes dos três cafés de rua (dez horários) e passageiros da avenida no traço do elenco | dez `game/images/bg/cafe_*.png`, `transito_noite_meio.webp`, `tools/cenarios/figurantes.py` |
| 2026-12-23 00:00 | `9f1889d3` | Bloco e garrafa pousados na escrivaninha nova do quarto de dia | `interiores_exploracao.rpy` (dados e tela) |
| 2026-12-23 00:02 | `26e1753e` | Teste dos avisos na ilustração | `hud_modal.rpy` (testes) |

## Depois da base das branches (`26e1753e`)

- `e8a18bf5`, só teste, sem mudar o jogo: `tools/test_hud_resumo.py` passa a conhecer a ilustração ativa.
- `6864db7e`, muda o jogo: a mesma pessoa não aparece mais dobrada (dois rostos, quatro mãos) no meio de um dissolve. Corrigido em `co_01`, `co_05`, `st_01`, `scene_2`, `scene_8` e na sala de estudo de `joice.rpy`: ela sai antes de o plano, a pose ou a ilustração mudar, e a câmera só volta depois da troca de colega. As linhas citadas em `emotes_cenas.json` e `audio_voice_cues.json` acompanham.
- `tools/cenarios/fusoes.py` acha esses casos e `tools/test_fusoes.py` guarda as cenas já conferidas. Ao juntar, rode-o nas cenas da sua branch.
- `8eb3841e`, 2026-12-23 03:51, muda o jogo: correções da revisão independente.
  - Save antigo no encontro com Joice: toda troca de pose em `joice.rpy` repete `at campus_enquadramento()`; antes sobrava um torso flutuando.
  - Save antigo no meio de `co_05` ou no "olhar" do andar corporativo: `game/logic/planos_save_antigo.rpy` põe em cena o plano para o qual as poses e as áreas foram feitas.
  - A reunião à mesa (`bg torre_reuniao_mesa`) usa o som da sala; o teste `audio_local.todo_plano_tem_som_de_sala` cobra isso de todo plano novo.
  - O objeto ampliado (`objeto_detalhe`) sobe 30 px, em todas as cenas que o usam: a cama cobria a base do celular.
  - `game/tests/compatibilidade_planos.rpy` grava saves em `e6563980` e os carrega na versão atual.
  - Ao juntar em `evolucao25d-g1` e `evolucao25d-joice` há conflito em `joice.rpy`: fique com o texto da sua branch e o `at` em toda pose de Joice.

## Pendências

- `campus_sala_noite` continua em imagem única, sem mesa na frente das pessoas. Fica com o grupo das cenas paralelas.
- Com "Transições: desligadas", a troca de plano é um corte seco, sem quebrar nada. Manter o plano aberto nesse modo exigiria outra versão das poses e dos objetos do plano próximo.
- `fusoes.py` ainda aponta 37 trocas de pose ou posição com dissolve fora das nove cenas aprovadas: `scene_16`, `co_15` a `co_18`, `st_02`, `st_13` e `st_15`. Já existiam na `main` e ficam com as branches dessas cenas.
- As outras ilustrações (`cg_mostrar`) podem dobrar quem já está em cena; a ferramenta não enxerga quem está pintado nelas.

## Onde a arte original deixou de aparecer

Os arquivos continuam no repositório. Nos demais lugares ela segue como plano aberto.

| Lugar | Original fora do jogo | Motivo |
|---|---|---|
| Quarto de manhã, todas as cenas | `evolucao/quarto/quarto_manha_base.png` e `celular_manha.png` | O quarto novo tem outro ângulo; o celular foi redesenhado para a escrivaninha nova |
| Avenida à noite, todas as cenas | `bg/transito_noite.png` | A cena nova tem calçada e ponto, por onde a câmera anda até a porta |
| Escritório da Saúde à tarde, vazio | `bg/escritorio_interior_tarde.png` | Aberto e próximo são o mesmo desenho novo, para um ser recorte do outro. A versão com a equipe segue no jogo |
| Sala de estudo de dia | `evolucao/campus/campus_mesa.png` | A mesa era pintada no fundo e não podia ficar na frente de quem senta |
| Cafés da esquina, do casarão e da torre | 10 fundos `cafe_*.png` | Mesmo desenho; só o atendente foi refeito, por cima do arquivo. O original está no Git |
