# Base para as propostas do celular (rodada 8)

29/12/2026. Levantamento só de leitura. Caminhos a partir de `game/`. Nada foi alterado no jogo.
Já aprovados (rodada 7): Papo, Mapa, Agenda, Fotos, Notas, Contatos/Ligações, apps de empresa, Vagas, Wiki, Copa, Joice, Contas, Portal do Aluno, Tocador. Sugeridos e ainda abertos: chamadas recentes, tempo de hoje, câmera. Fora: banco, Adeus Cigarro, rede social, assistente de IA.

## 1. O que hoje se faria no celular

| Assunto | Onde | Trecho |
|---|---|---|
| Alarme | `story/act1_descoberta/scene_1_quarto.rpy:13` | "O som do alarme ecoa pelo quarto" |
| Alarme | `story/act2_levantamento/scene_5_preparacao_entrevista.rpy:19` | "Hoje o alarme toca mais uma vez" |
| Despertador | `story/act5_implementacao/scene_18_codificacao_implementacao.rpy:216` | "Quando o despertador toca" |
| Lembrete | `story/favores/17_versoes_joice.rpy:96` | "Combinar um dia fixo, com lembrete no celular" |
| Lembrete | `story/favores/07_varal.rpy:140` | "Encerrar meu lembrete" |
| Ônibus | `scene_5_preparacao_entrevista.rpy:27` | "Enquanto espera o ônibus" |
| Ônibus | `story/favores/22_um_convite.rpy:368` | "A gente mora perto e pega ônibus diferente" |
| Metrô | `story/rota_startup/st_01_chegada.rpy:7` | "perto da estação de metrô" (planos de metrô em `data/cidade_viva.rpy:37`) |
| Bicicleta | `story/intermissoes/convivencia.rpy:529` | "com a bicicleta encostada ao lado" |
| Bandejão | `story/intermissoes/startup/mentoria.rpy:85` | "lançar o bandejão de R$ 4,50" |
| Receita | `story/encontros_semana7.rpy:122` | "A receita está presa na geladeira" |
| Receita | `story/favores/04_feira.rpy:89`; `story/favores/05_jantar.rpy:164` | "Copiar a receita"; "Lia oferece a receita" |
| Mercado | `story/intermissoes/convivencia.rpy:466` | "sempre acaba numa ida ao mercado" (não há lista de compras) |
| Empréstimo de livro | `story/intermissoes/convivencia.rpy:130` | "Um romance emprestado" (única menção; não é da biblioteca) |
| Contas da república | `story/momentos_curtos.rpy:334` | "somei no papel pq achei caro" (+ favor `18_conta_sopa`) |
| Pix / vaquinha | `story/act4_arquitetura/scene_15_aniversario_surpresa.rpy:39, 43` | "Até no Pix a equipe trabalha junto" |
| Áudio | `story/joice.rpy:8` | "a foto de um caderno cheio de recortes e um áudio curto" |
| Áudio de grupo | `story/rota_corporativo/co_14_comemoracao.rpy:69` | "É um áudio da [...]: a central inteira cantando" |
| Gravação | `story/intermissoes/corporativo/s05.rpy:173` | "Quarta eu gravei o primeiro causo" |
| Gravação | `story/encontros_semana7.rpy:284` | "Me manda a gravação depois?" |
| Foto | `story/cartaz_sopa.rpy:87`; `story/encontros_semana7.rpy:123` | "Mandar uma foto"; "foto da panela" |
| Foto e permissão | `story/favores/08_campus_avesso.rpy:54-69` | "Não quero aparecer na foto" |
| Foto recebida | `story/rota_corporativo/co_16b_incidente.rpy:122` | "O Edson mandou uma foto. É o sanduíche" |
| Vídeo | `scene_14_discussao_arquitetura.rpy:157`; `story/intermissoes/corporativo/s07.rpy:78` | "chamada de vídeo"; "sessão por vídeo amanhã" |
| QR code | `story/interiores/rede.rpy:27` | "com um código para ler no celular" (golpe) |
| QR code | `story/favores/20_plaquinha.rpy:151, 294` | "a câmera encontra o código e abre a página" |
| Música | `scene_13_retorno_casa_sem3.rpy:17`; `st_14_comemoracao.rpy:43-44` | "fones de ouvido"; "A playlist final" |
| Jogo online | `story/intermissoes/startup/s02.rpy:91` | "O link já está no seu celular" |
| Telefone anotado | `story/encontros_semana7.rpy:83` | "anota o telefone no verso" |
| Academia | `story/favores/12_academia.rpy:21` | "academia Passo Livre" |
| Cineclube | `story/favores/06_cineclube.rpy:84` | "É dia de sessão" |

Voluntariado e animais são favores (`13_voluntariado.rpy`, `14_animais.rpy`), sem uso de app escrito. Feira é o favor `04_feira`. Não achei tradução de texto como necessidade do jogador (`co_13` usa "tradutor" como arquitetura).

## 2. Quem gosta de jogo, competição ou celular

| Quem | Rota | Fonte | Fala |
|---|---|---|---|
| César (`developer_test`) | Saúde | `data/chat_roteiros.rpy:270` | "No começo digo que é só por diversão." |
| César | Saúde | `chat_roteiros.rpy:271-277` | "Pego o celular e esqueço até o que eu tava esperando."; "Você gosta de explicar um jogo novo? Gosto." |
| César | Saúde | `chat_roteiros.rpy:615, 693` | "se eu disser que é só uma partida, não acredita"; "Depende da companhia" (rápido ou longo) |
| Davi (`st_mobile`) | Startup | `story/rota_startup/st_07_social.rpy:91` | "Sábado tem partida online." |
| Davi | Startup | `story/intermissoes/startup/s03.rpy:29` | "meu sonho é fazer um jogo. De ritmo. Sobre pegar ônibus." |
| Heitor (`developer_project`) | Saúde | `story/intermissoes/saude/comum.rpy:481-484` | tabuleiro dobrável; "uma partida por semana, por correspondência" |
| Daiana | Saúde | `comum.rpy:391` | "E o recorde ainda é meu." (de melhor bug) |
| Renato (`copa_renato`) | todas | `chat_roteiros.rpy:183-186` | narra jogos por diversão (de campo) |
| Tomás (`copa_tomas`) | todas | `story/intermissoes/convivencia.rpy:406` | "Gosto mais ainda. Quero aparecer, jogar" (de campo) |
| Otávio | Startup | `chat_roteiros.rpy:709` | tem paciência com jogo de tabuleiro "se alguém aceitar explicar" |
| Rafa | todas | nenhuma fala sobre jogo | ri do celular: `story/favores/22_um_convite.rpy:617` |

### Três candidatos para a pessoa do joguinho

Linhas contadas em `story/`. Os lugares da equipe vêm de `data/intermissoes_saude.rpy`; só valem se a pessoa escolher visitar.

| Candidato | Por que | Onde e quando | Ressalva |
|---|---|---|---|
| **Rafa** | Homem da república, 70 falas, presente nas três rotas; o jogo entre os dois cabe em casa | Casa na semana 1 (`scene_4_retorno_casa`, `st_03`, `co_03`); praça nas semanas 4-8 (`data/convivencia.rpy:47`); golpe na 7 (`rede.rpy`); cartaz, jantar e conta da sopa; epílogo | O gosto por jogo seria fato novo. O dono decide |
| **Heitor** | Pouco espaço (50 falas) e já joga xadrez por turnos, que casa com nível de habilidade no celular | Saúde: refeitório semanas 1, 3, 5; sala de reuniões 2, 4, 6, 7, 8 | Só na Saúde. O jogo dele é xadrez |
| **César** | É quem mais mostra gosto por jogo, sem inventar nada | Saúde: café 1 e 3; refeitório 2 e 4; mesa 5 e 7; praça 6 e 8 | Só na Saúde e já tem espaço (145 falas) |

Alternativas por rota: Davi (Startup, mesa nas semanas 1-6 e 8, sala de vidro na 7; já tem 257 falas). No Corporativo não há fala clara de gosto por jogo (Kauã só teria a curiosidade de desenvolvedor).

## 3. Minijogos que já existem

Nenhum declara duração no código. Não cronometrei.

| Jogo | Arquivo (`scripts/mechanics/`) | Mecânica e controles | Guarda | Não repetir |
|---|---|---|---|---|
| Shiu! | `jogo_shiu.rpy` | esconder pessoas vistas de cima; arrastar, clicar, setas/Enter | `jl_feitos` | posicionar em planta |
| Lâmpada que apagou | `jogo_lampada.rpy` | achar a queimada prendendo a garra; arrastar ou setas | `jl_feitos` | busca por eliminação |
| Sombra na tela | `jogo_sombra.rpy` | formar imagens com objetos e distância da luz | `jl_feitos` | silhueta/encaixe |
| Só a lanterna | `jogo_lanterna.rpy` | mover a luz e pegar; mouse, toque, setas | `jc_feitos` | achar objeto no escuro |
| Tapa certo | `jogo_tapa.rpy` | descobrir sequência e limpar o bilhete | `jc_feitos` | tentativa e erro com máquina |
| Todo mundo de olho aberto | `jogo_foto.rpy` | escolher uma entre 24 fotos numa tira | `jc_feitos` | escolher a melhor foto |
| Fita e fio / Passa o celular / Recortes | `mj_*.rpy`, `mj_base.rpy` | arrastar peças; lista de critérios; ajuda em 3 passos | resumo, 1a conclusão | montar com checklist, colagem |
| Porta fechada, luz acesa | `co_porta_luz.rpy` | mandar pessoas a lugares, por rodadas | 1a conclusão | turnos de ordens |
| Página da Joice (6) | `pagina_joice.rpy`, `atelie_tela.rpy` | sombra, olhos, ateliê, bilhetes, painel, robô | `favor_historia_valor` | peças de cor, puzzle de luminária, triagem de pedidos |
| Tintas da Joice | `joice_tintas.rpy` | misturar cores | resposta da cor | mistura de cor |
| Feche a saída | `rede_arena.rpy`, `rede_telas.rpy` | arena em tempo real (setas/WASD, Espaço) ou passo a passo | estado `rede` | tiro/ação em tempo real |

Espaço livre para o joguinho: partida curta por turnos contra um amigo (pontos, níveis, revanche), memória, palavras ou ritmo.

## 4. Momentos para uma foto

| Rota, semana | Onde | Momento |
|---|---|---|
| Saúde 1 | `story/act1_descoberta/scene_2_escritorio.rpy:30` | apresentação à equipe (já tem CG s1) |
| Saúde 4 | `story/act4_arquitetura/scene_15_aniversario_surpresa.rpy:91-94` | sala montada para a surpresa (CG s4 em `:110`) |
| Saúde 4 | idem `:158` | "Alguém pede mais uma foto antes de guardar tudo" |
| Saúde, intermissão | `story/intermissoes/saude/comum.rpy:438-451` | Heitor desenha tridentes no guardanapo |
| Saúde 7 | `story/encontros_semana7.rpy:135-141` | risoto da Sônia na república |
| Saúde 8 | `story/act5_implementacao/scene_21_avaliacao_final.rpy:209-219` | "Foto!"; Joseph aperta o timer e corre |
| Startup 1 | `story/rota_startup/st_01_chegada.rpy:72` | os três celulares de teste, um que trava |
| Startup 2 | `story/rota_startup/st_07_social.rpy:38` | pão de queijo, três cafés e o celular que Davi não larga |
| Startup 3 | `story/rota_startup/st_10_almoco.rpy:13-15` | marmita coletiva e o bolo que ninguém assume |
| Startup 4 | `story/rota_startup/st_14_comemoracao.rpy:51` | quadro "Valeu, beta testers!" |
| Startup 8 | `story/rota_startup/st_18_lancamento.rpy:167` | Davi segura o celular como um bolo |
| Startup 8 | idem `:478` | foto da equipe na coxia |
| Corporativo 2 | `story/rota_corporativo/co_07_cafe.rpy:15, 119` | tapa na máquina de expresso |
| Corporativo 4 | `story/rota_corporativo/co_14_comemoracao.rpy:36` | bolo com o chamado 48213 "Resolvido" |
| Corporativo 4 | idem `:46` | cartão com o servidor Tia Neide de chapéu |
| Corporativo 8 | `story/rota_corporativo/co_18_implantacao_avaliacao.rpy:22` | sala de guerra com pizza fria, 23h30 |
| Corporativo 8 | idem `:382` | foto na calçada |
| Todas, favor | `story/favores/14_animais.rpy` (`:52`) | Pingo estica a pata |

### Como o jogo guarda o que foi visto

| O quê | Onde | Observação |
|---|---|---|
| `cg_vistas` (lista da partida) | `scripts/mechanics/cgs.rpy:21, 63-64, 77-78` | entra no save |
| Catálogo `CGS` | `data/cgs.rpy` | id, momento, variante de noite |
| Fotos do final (até 6, por semana) | `logic/finais.rpy:256-268` | usa `cg_vistas` e a foto da equipe |
| Álbum entre partidas | `scripts/mechanics/finais_tela.rpy:531` (`finais_album`) | de finais e rotas, não galeria de cenas |
| Foto da equipe | `jc_feitos["foto"]` | número de 0 a 23 (`logic/jogos_convivencia.rpy:11`) |

Não achei galeria de CGs para o jogador. Fotos da câmera: o mais simples é guardar o id do momento e o filtro, sem gravar arquivo (`epilogo_vivo.rpy:453`: "O jogo não grava imagem nem arquivo").

## 5. Clima

**Não existe fonte única de tempo por semana ou dia.** O relógio só dá hora (`logic/state_time.rpy:27`, `time_period()`: manhã, tarde, noite). A chuva é decidida cena a cena.

| Onde chove | Fonte |
|---|---|
| Semana 5 com Joice (roupa e casa de chuva) | `data/joice.rpy:14`; `logic/joice.rpy:63`; `logic/favores_mundo.rpy:798` |
| "A previsão do tempo decidiu que hoje tem pausa" (semana 5) | `story/joice.rpy:338-339` |
| Volta para casa na Saúde, semana 6, só se ficar até tarde | `story/act5_implementacao/scene_18_codificacao_implementacao.rpy:154-156` |
| Passeio no café com Joice (chuva em qualquer semana) | `story/favores/09_foto_joice.rpy:16-17, 48` |
| Varal: "A chuva forte já passou" (semanas 5-6) | `story/favores/07_varal.rpy:18` |
| Baixada alagada (Corporativo, semana 2, relato) | `story/intermissoes/corporativo/s02.rpy:146` |
| Ambulante vendendo guarda-chuva (Corporativo, semana 1) | `story/intermissoes/corporativo/s01.rpy:190` |
| Pingo sumiu "na terça, na chuva" | `story/favores/20_plaquinha.rpy:111` |

Melhor fonte: `JOICE_ROTINA[semana]["roupa"] == "chuva"`, já usada para o jardim. Ela só diz que a semana 5 é chuvosa. Para um app de tempo, proponho uma tabela pequena nova (semana e dia, uma linha cada) que concorde com as cenas acima, lida também por `cidade_viva`. Sem ela, o app mentiria na volta chuvosa da semana 6 e no café da Joice.

## 6. Quando cada app novo teria uso real

| App | Uso na história | Veredito |
|---|---|---|
| Câmera (botão em Fotos), com filtros | semana 1 em diante; momentos da tabela 4; `campus_avesso` e `foto_joice` pedem permissão; timer na semana 8 | **Natural.** Filtro só na própria foto, sem rosto de quem recusou |
| Leitor de código (dentro da Câmera) | plaquinha (favor `animais`/`plaquinha`) e golpe da semana 7 | **Natural** como função, não como app |
| Tempo | chuva das semanas 5 e 6; praia e orla na 7 | **Linha na tela**, app só com a tabela nova |
| Joguinho | espera no ônibus, noites na república, praça | **Natural** se ligado a um amigo |
| Receitas (lista curta) | jantar (favor), feira (7), risoto da Sônia (7) | **Possível**, melhor como pasta nas Notas |
| Lembrete | `17_versoes_joice`, `07_varal` | Já cabe na Agenda |
| Gravador | causos da Tia Neide (5), ensaio do pitch (7) | **Forçado** como app do jogador: quem grava é a Ingrid |
| Ônibus ao vivo | esperas das semanas 1-3 e 8 | **Forçado**: não há escolha que dependa do horário |
| Bandejão (cardápio) | mentoria da Startup, golpe da 7 | **Forçado**: o jogo não escolhe prato |
| Biblioteca | só o romance do Guto | **Forçado** |
| Pix/banco | vaquinha da festa (4) | **Forçado**: já fora na rodada 7; a conta da casa está em Contas |
| Treino / academia | favor `academia` (3-8); César corre | **Forçado**: o favor é sobre o quadro da recepção |
| Adoção, voluntariado, cineclube | favores | **Forçado** como app: são cartazes e páginas do próprio favor |
| Tradução, documentos | não há necessidade do jogador | **Forçado** |
