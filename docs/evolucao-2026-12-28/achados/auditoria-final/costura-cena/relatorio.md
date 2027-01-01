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
| 27 | erro | Vinícius e Lorena encolhiam depois do túnel: 461 para 207 px e 573 para 321 (achado da revisão; já vinha da base) | Lugar, tamanho e luz numa transform só | `st_tunel.rpy` |
| 28 | erro | No sol baixo, o escritório da Saúde ficava parado: sem poeira e com os monitores apagados para a sala. A arte nova apontava para quatro mapas de luz que não existem. O terraço perdia o plano da câmera | Os mesmos registros e mapas da arte da tarde. Um teste compara arte nova e antiga em todas as tabelas e exige que os mapas existam | `telas_vivas.json`, `movimento_ambientes.rpy`, `planos_startup.rpy`, `fachadas_progresso`, `evo_cenas` |
| 29 | inconsistência | Nas apresentações da Saúde, duas fusões por pessoa e sala vazia depois da ilustração | Uma fusão por troca; as duas pessoas já estão lá quando a ilustração sai | `scene_2_escritorio.rpy` |
| 30 | inconsistência | Dois pretos seguidos a caminho do Instituto; plano que abria e já fechava no Compasso | Um corte só em cada lugar | `scene_5_preparacao_entrevista.rpy`, `co_17:146` |
| 31 | erro | A volta da avaliação mostrava janela laranja mesmo antes das 17h30 | A hora escolhe a janela | `scene_21_avaliacao_final.rpy:178` |

O silêncio do fim de semana voltou a 1,2 s. Na semana 4, o toque de fim do dia toca no fechamento, depois da ligação do Heitor.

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

## 4. Provas

| O que | Antes | Depois |
|---|---|---|
| Túnel, largura de Vinícius e Lorena (px) | 461 e 573 viravam 207 e 321 | 461 e 573 |
| Escritório da Saúde, pontos que mudam às 14h, às 18h e depois de carregar | 569, 6 (com a poeira e ainda sem os monitores) | 509, 557, 507 |
| Arte trocada sem todos os registros | 3 tabelas e 4 mapas de luz | nenhuma falta |
| Entradas secas (`estalos.py`) | 250 | 0 |
| Fusão no lugar errado (`fusoes.py`) | | 0 |

**No commit entregue, `13ef26df`:** lint limpo. Passaram evo_cenas (20 casos), evo_monitores (21), cronologia_semanal (21), evo_lancamento (17), fachadas_progresso (106) e direcao_cena (14). Autopiloto da Saúde e do Compasso, primeira e última escolha: quatro partidas até o epílogo, 8 de 8 registros, nenhum erro, imagem ou áudio faltando.

**Em commits anteriores da mesma branch:** autopiloto das três rotas, e as suítes rotas, evo_mensagens, planos_startup, ultima_imagem, co_cartao_chamado, evo_lugar_chegada, tutorial_guiado e as demais de `suites.resumo`.

**Python:** 12 falhas em 8 módulos, as mesmas de antes da frente: test_catalog_preservation (5), test_catalogo_extras_manifest, test_harmonizacao, test_interiores_integracao, test_localizacao, test_revisao_rayane_italo, test_tampos e test_varal_serie.

**Não concluí:** evo_saude (4 casos de `leitura_tela` falhavam antes de ef1011cc, que já está no commit entregue), evo_notebook e revisao_percursos. A coordenação roda as três na versão conjunta.

**Imagens:** antes e depois lado a lado em `pares-saude.jpg`, `pares-startup.jpg` e `pares-corporativo.jpg`, nesta pasta. As fotos inteiras estão em `provas/costura-amostras/`.

**Limpeza:** apaguei minhas cópias do projeto, os saves de teste e as capturas das suítes. Ficaram relatórios, pranchas, recibos e as capturas da revisão em `rev-pontas/insp-*`, que podem sair quando as pontas visuais entrarem. Nenhum recurso Docker foi criado.

## 5. Textos para a tradução

- Mudou: `intermissoes/saude/s05.rpy:147`. Agora é "A sala de espera do ambulatório está cheia: cadeiras azuis ocupadas, gente em pé perto do bebedouro, uma criança desenhando no verso de uma senha." `tools/guia/quadros.json:5581` ainda cita a frase antiga.
- Saíram: a fala "..." de `scene_1_quarto.rpy:106`, com a tradução dela, e o texto "Noite no campus" da agenda.

## 6. O que fica

- `evo/relogio` ainda não entrou na `evo/junta`. Quando entrar: trocar os nomes antigos em 22_um_convite, joice_tintas e intermissao_fluxo:230, tirar essas cenas de `ESPERA` em `tools/test_passagens.py` e resolver o painel de tempo livre, que ora abre sobre a cena, ora no preto.
- Terraço em pôr do sol às 19h50 para quem chegou antes das 19h: fica com a `evo/abertos` (`im_mostrar_local`).
- De `encaixes.md`, "Hora do céu" avançou com as fachadas, as ruas, o ônibus, o terraço e os escritórios. Não fiz: âncoras da Luz 1E, `sombra_solas`, Pausa do incidente, Céu da areia, Patches antes das falas e chuva em `bg transito_noite`. "Final com Joice 3D" foi superado.
- As fotos do depois são anteriores aos nº 23 a 31; esses foram provados por teste e, nas nuvens, olhando a arte.

## 7. Commits e arquivos

Entregue em `13ef26df`, juntado na `evo/junta` em 6d9ddea1. Depois disso, `207145d6` acerta uma fala esperada pelo teste `temas_ataque::cena_inteira`, trocada no roteiro em `30137a8d`; 3 casos passaram. Falta juntar esse. Os 201 arquivos tocados estão em `arquivos.txt`, nesta pasta.

```
67412e31 Ponha o sol baixo no escritório do Compasso e na central
afb3b6bb Abra as noites do campus com o cartão de dia
711ad559 Use as mesmas passagens, chegadas e fim de semana nas três rotas
a8a6b953 Acerte a hora do teste na central com a luz laranja da janela
39b0ecf9 Aproxime a câmera no ponto alto da negociação do Compasso
85dec45f Tire o quadro preto com caixa vazia da abertura
e75a59ad Faça todo mundo entrar e sair de cena com a mesma fusão
e65cce29 Escreva a regra de cena
6decb78e Acerte a hora do cartão de sábado e tire a hora fixa do ambulatório
4b6bc28d Toque o som da rua em todas as fachadas
2b6e4b24 Espere a passagem terminar antes de abrir a câmera no teste
4990b207 Combine a luz da rua, do terraço e do escritório com a hora do relógio
eda40668 Junte a costura da história e das telas
af6ca44e Merge branch 'evo/junta' into evo/costura-cena
846d8838 Leve a sopa, a foto da Joice, os encontros e as ligações para as passagens comuns
70022bc1 Junte a terceira leitura da história e a letra nova
f8e8bd0f Faça entrar e sair com fusão quem ajuda na codificação final
85a20b3f Deixe branca a nuvem rosada das ruas vistas de dia
bd11c3e2 Junte os últimos acertos das ligações e da câmera
a57215fe Procure no teste a frase nova do jantar
4933725f Mantenha a luz do dia depois do túnel e a da tarde depois das 19h
2af1fe74 Devolva a poeira ao escritório e o plano ao terraço no sol baixo
38a0e2ed Mantenha o tamanho das pessoas depois do túnel
889008ab Junte as trocas repetidas nas apresentações e nos caminhos da Saúde e do Compasso
fcf06fa4 Acenda os monitores do escritório da Saúde no sol baixo
13ef26df Merge branch 'evo/junta' into evo/costura-cena
```

Modelo configurado e usado: claude-opus-5-6, esforço high.
