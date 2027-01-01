# Costura das cenas: mapa e entrega

Branch `evo/costura-cena`, a partir de `evo/junta`. A regra está em `docs/arte/regra-de-cena.md`.
Cada achado leva um tipo: **erro**, **inconsistência**, **qualidade** ou **lacuna**. A ordem é a do que mais aparece
para quem joga.

## 1. Conserta já (feito)

| Nº | Tipo | O que se via | O que mudou | Onde |
|---|---|---|---|---|
| 1 | qualidade | Gente aparecendo e sumindo de estalo: 260 lotes, quase todos na Saúde. Nas outras rotas a entrada já era por fusão | Todo mundo entra e sai com a mesma fusão. A pose de quem fica não entra nela | 65 arquivos de `story/`; `tools/cenarios/estalos.py` acusa |
| 2 | inconsistência | Cinco peças de corte feitas por frentes diferentes, com cores e durações próprias | Três peças comuns, uma por sentido, na mesma cor escura | `ui/styles/passagens.rpy` |
| 3 | inconsistência | As pessoas sumiam e a sala ficava vazia por meio segundo ou mais antes do corte: mais de 50 lugares | Saem no próprio corte | três rotas |
| 4 | erro | Cerca de 100 trocas de trilha a seco no começo das cenas, com o diretor de áudio recomeçando a música logo depois | As linhas repetidas saíram; o diretor troca as trilhas com fusão | três rotas |
| 5 | erro | A luz da janela trocava no meio da conversa quando o relógio pulava | O salto acontece com a tela escura (`tempo_passa`, `passa_o_tempo`) | co_02, co_04, co_16, co_16b, co_17, scene_10, scene_20, st_16, st_17, st_rafa_cozinha |
| 6 | qualidade | "Fim da semana" com três desenhos; o som de fim de dia tocava em 6 das 24 semanas | `call fecha_semana` nas 24, com o som | três rotas |
| 7 | erro | Central e escritório do Compasso em sol cheio às 18h, com a fala dizendo que metade das luzes já apagou | Versão de sol baixo dos dois lugares, pelo relógio | `cenarios_corp.rpy`, `telas_vivas.rpy`, `tools/cenarios/poente.py`; s02:117, s08:95 |
| 8 | erro | "Luz laranja nas persianas" às 14h30, com sol de dia | A cena passa para 17h40 e usa a baia de sol baixo, que já existia | co_17:230 |
| 9 | inconsistência | Noite no campus aberta por uma caixa de fala sobre a sala anterior | O mesmo cartão de dia do resto do jogo | `agenda_semanal.rpy` |
| 10 | erro | Quadro preto com uma caixa de fala só com "..." logo na abertura das três rotas | Saiu; o trajeto entra direto | scene_1_quarto:107 |
| 11 | qualidade | Quem chegava de pé surgia no lugar, ou andava em três velocidades | Vem da porta em 1,5 s, com a mesma peça | co_05, co_18, louca_segunda, mentorias 1, 4 e 5 |
| 12 | erro | Quatro reencontros em que a pessoa surgia seca e a fusão vinha uma fala depois, sem mudar nada | A fusão veio para a entrada | s03 e s04 do Corporativo, s04 da Saúde e da Startup |
| 13 | erro | Fusões sem nada a mostrar, que só paravam o jogo por meio segundo | Saíram | scene_1, scene_8, scene_10 |
| 14 | qualidade | A câmera parada durante toda a negociação entre Rosângela e Edson, ao lado de reuniões com câmera viva | Uma aproximação no dado dos 18% e uma volta | co_05; st_01 ganhou uma nas avaliações da Lorena |
| 15 | inconsistência | Passagens que obedeciam a "Movimento na tela" em vez de "Transições" | O motor cuida das transições; "Movimento" governa só o que anda | peças antigas de g1, g2, corp e 25d |
| 16 | erro | Fachada da república com luz de manhã às 18h40 e 19h10 | Versão de fim de tarde, pelo relógio | `cenarios_novos.rpy`, `movimento_ambientes.rpy` |
| 17 | erro | Rua do casarão e da torre com céu de pôr do sol às 13h50 e 14h30; janela do ônibus laranja às 14h | Luz de dia até 17h30, sol baixo depois | `cenarios_novos.rpy`, `cidade_viva.rpy`, `bg onibus_dia` |
| 18 | erro | Terraço em azul de meio-dia às 18h20, logo depois da sala laranja | Versão de sol baixo | `cenario_cafe_luz` |
| 19 | erro | Cartão de sábado marcando 21h30 com luz de manhã; "Quatro da tarde" no ambulatório com o relógio em 17h40 | Hora acertada antes do cartão; a fala deixou de citar a hora | `st_sabado.rpy`, `intermissoes/saude/s05.rpy:147` |
| 20 | lacuna | Fachadas sem som próprio: o som do lugar anterior continuava tocando na rua | Cada fachada toca o som da rua | `audio_local.rpy` |
| 21 | inconsistência | O escritório da Saúde não tinha sol baixo; o das outras duas rotas tinha | Ganhou a versão dele | `bg/escritorio_interior_poente_ocupado.webp` |
| 22 | inconsistência | Cortes próprios na conta da sopa, na foto da Joice e nos encontros da semana 7; quatro trilhas repetidas nos encontros; ligações trocando de lugar por fusão curta | Peças comuns, trilha pelo diretor de áudio, `fade` ao trocar de lugar | `18_conta_sopa`, `09_foto_joice`, `encontros_semana7`, `ligacoes`, `vo` |
| 23 | erro | No túnel da semana 8, às 14h20, a janela do ônibus ficava laranja ao entrar e seguia laranja ao sair (achado da revisão) | Luz de dia dentro e fora; `evo_lancamento` confere a saída | `st_tunel.rpy` |
| 24 | erro | Das 9h às 15h30 com um simples corte de ângulo, na codificação da Saúde | `passa_o_tempo` | `scene_18_codificacao_implementacao.rpy:106` |
| 25 | erro | Quem ficava na central, no Compasso, no escritório da Saúde ou na rua depois das 19h via o dia claro voltar | Fica na luz de fim de tarde; `test_passagens` acusa | `telas_vivas.rpy`, `cidade_viva.rpy` |
| 26 | qualidade | Nuvens rosadas nas ruas e na janela do ônibus vistas de dia | Nuvem branca, mesmo desenho | `tools/cenarios/poente.py` e três artes |

## 2. Conserta depois da junção das outras frentes

As frentes fotos e 3e já entraram e a parte delas está no nº 22. Falta a `evo/relogio`, que ainda não está na `evo/junta`.

| Tipo | O quê | Onde |
|---|---|---|
| inconsistência | Cortes com nome antigo (`corte_g1`, `g1_escurece`, `cidade_corte`). Já apontam para as peças comuns, então na tela está certo; falta trocar o nome | 22_um_convite, joice_tintas, intermissao_fluxo:230 |
| erro | Terraço em pôr do sol às 19h50 para quem chegou antes das 19h: o nome do fundo só é escolhido na chegada. Fica com a `evo/abertos`, que já mexe em `im_mostrar_local` | intermissao.rpy:1046 |
| inconsistência | Painel de tempo livre sobre a cena em umas semanas e no preto em outras | intermissao_fluxo:52, 112 |

## 3. Exceções que ficam

| O quê | Por quê |
|---|---|
| `vn_reacao_suave`, `surge_g1`, ilustrações de beijo | Reação do rosto e gosto aprovado (votos M02, M06 a M09, P10, P16) |
| Alameda (2,4 s), corridas para a foto, entrada na festa, lanterna | O tempo é da comédia ou da distância |
| Saúde s05, st_05, st_10, st_15 e bandejão entram por fusão | Mesa ou enquadramento de busto: o corpo cortado não anda |
| Hora do relógio diferente da luz em momentos_curtos, desfecho, bastao_depois, tres_empresas e cartaz_sopa | O relógio fica escondido nessas cenas |
