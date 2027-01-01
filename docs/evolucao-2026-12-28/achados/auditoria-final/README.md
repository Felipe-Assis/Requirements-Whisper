# Auditoria final e retomada

Esta pasta guarda no Git o que as frentes acharam. O disco `X:/dev-tmp` é temporário; aqui fica o que precisa ser conferido depois. Para atualizar: `bash docs/evolucao-2026-12-28/achados/implementacao/ferramentas/guarda.sh`, a cada junção e no fim de cada sessão.

## Para retomar
1. Pedidos e votos do dono, na ordem: [votos.md](../../votos.md), do fim para o começo.
2. O que falta: caixas abertas em [encaixes.md](../implementacao/encaixes.md).
3. Onde parou: o fim de [andamento.md](../../andamento.md).
4. Versão reunida: branch `evo/junta`. Só vai para a `main` depois da prova completa.

## O que há aqui
| Pasta | Conteúdo | Quem fez |
|---|---|---|
| `visual/` | Auditoria independente do que se vê: cada ideia aprovada contra o jogo, e cada fundo com os seus efeitos | Opus |
| `sistemas/` | Auditoria independente de história, sistemas, sons e perdas nas junções | Astra |
| `juncoes/` | `voltas.txt`: arquivos que voltaram a uma versão antiga ou deixaram de existir. `resolucoes.diff`: o que foi decidido à mão em cada conflito. `voltas.py`: como refazer | coordenação |
| `acabamento/` | Mapa das cenas por tempo de tela e provas de cada lote de luz e movimento | Astra |
| `ar-ladeira/` | Movimento da Rua da Ladeira e as peças comuns | Opus |
| `costura-cena/` | Cortes, fusões e fim de semana iguais em todas as rotas | Opus |
| `perguntas/` | As falas de quem joga no Papo, antes e depois | Opus |
| `pendencias/` | O que estava planejado e ainda não tinha entrado | Opus |
| `3e/`, `relogio/` | Ligações, e hora e dia de cada cena | Opus |
| `pedidos/` | O que foi pedido a cada frente | coordenação |

Uma pasta que ainda não existe é de uma frente que não entregou relatório.

## Achados já confirmados
| Quando | Achado | Situação |
|---|---|---|
| 31/12, 21h55 | Sala dos servidores, no plano da Neide: só a máquina antiga pisca. As luzes dos racks do corredor ficam paradas, e no plano aberto elas piscam ([quadros e mapa do movimento](provas/servidores-movimento.jpg)). Não se perdeu em junção: nunca entrou nesse plano | com `evo/acabamento` |
| 31/12, 22h05 | As partidas de teste desligam as transições (`game/tests/global.rpy`, `autopiloto.rpy`), e isso para todo movimento de cena. Quem assiste a um teste vê tudo parado, e nenhum piloto acusa efeito perdido | fazer: uma partida por rota com os efeitos ligados na prova final |
| 31/12, 22h | Os cenários mais vistos (bandejão ocupado e chegada do coworking) estavam marcados para ficar parados | devolvido |
| 31/12, 22h05 | O primeiro lote de luz quase não se percebia | devolvido |
| 31/12, 22h09 | **Perdido de verdade:** ao ligar, a câmera 2.5D trocava o móvel da frente por uma imagem parada. Sumiam as luzes da máquina da Neide e o vapor da copa, nas cenas principais. O mesmo no quarto de manhã, com a folha e a cortina. Entrou em `8d4ba76b`, e os testes só mediam sem câmera | corrigido em `evo/junta`, com teste que mede com a câmera ligada |
| 31/12, 22h07 | Os 16 áudios do Papo estavam na fila de gravação, mas o `publica.py` não os levava ao jogo, sem avisar | corrigido; dois já entraram, catorze por gravar |
| 31/12, 22h20 | Aterro em duas metades: `RW_AMBIENTES` traz nuvens, folhas e aves, sem mar; `mar_aterro()` traz mar e barca e apaga o resto ("a luz da 1A não é composta por cima", `mar.rpy`). O bondinho só existe na narração (`s06.rpy`) | com `evo/abertos` |
| 31/12, 22h25 | Segunda entrega dos interiores (`7b42ec17`): nuvens e copas na janela aprovadas. Dois defeitos novos: quadrados escuros na coluna e nas esquadrias do laboratório à noite, e retângulo cinza na parede do consultório ([quadros](provas/acabamento-l1-defeitos.jpg)) | devolvido |
| 31/12, 22h23 | **Perdido de verdade:** o teclado aprovado para a candidatura (P07) sumiu em `5ba54139`, quando a abertura foi trocada. O arquivo ficou no jogo sem uso | voltou em `evo/junta`: toca ao escolher o motivo, com teste |
| 31/12, 22h31 | **A perda mais visível:** praça, orla, Aterro e entrada do Pontes se mexem só na chegada. No clique seguinte, `im_mostrar_local` põe a imagem parada por cima; da segunda visita na mesma hora em diante, nada se mexe. O mar da orla não se mexe em caminho nenhum. Lista em [perdas.tsv](visual/perdas.tsv) | com `evo/abertos`, prioridade |
| 31/12, 22h31 | Chuva pintada que não corre no café, na casa e no sofá da Joice; jardim na chuva sem água e com sombra de sol | com `evo/acabamento` e `evo/abertos` |
| 31/12, 22h31 | Em três perguntas de leitura da Saúde, a letra nova deixava a resposta certa sozinha no tamanho | corrigido em `evo/junta`; 27 combinações certas |
| 31/12, 22h31 | Câmera 2.5D: 46 planos com movimento medidos depois da correção, nenhum para. 364 junções conferidas nas linhas de imagem, sem perda visual causada por junção | certo |
| 31/12, 22h34 | **Auditoria de sistemas concluída** ([relatório](sistemas/relatorio.md), 2.817 linhas em [auditoria.tsv](sistemas/auditoria.tsv)). Nenhuma função aprovada se perdeu ao resolver conflitos nas 358 junções. Única perda: o teclado, já devolvido. Dos 383 itens parciais, 368 são gravação de voz ainda na fila; os outros estão corrigidos ou numa frente em curso | fechada; repetir na versão final |
| 31/12, 22h38 | Janelas da noite e consultórios refeitos em `59b7b322`, sem quadrados nem retângulo ([ampliação](provas/acabamento-l1-janelas-noite.jpg)) | falta a revisão do Opus; entra depois de `evo/costura-cena` |
| 31/12, 22h49 | **Cenário mostrado sem o nome do lugar.** Mais de vinte regras perguntam esse nome e recebem vazio: sombra na recepção da clínica (140 falas), painel do laboratório, objetos tocáveis do quarto à noite, e o plano da mesa de `scene_15`, que nunca apareceu | com `evo/nomes-fundo` |
| 31/12, 22h49 | **Luz do lugar na roupa (P01) ficou nas seis primeiras cenas.** Na Saúde, 24 falas têm a luz e 1.210 com gente não têm. O voto dizia que a forte é a regra | com `evo/luz-gente`, todas as cenas |
| 31/12, 22h49 | Planos que deslizam 3 segundos e param: mesa do quarto à noite (13 cenas), cabeceira, ônibus à noite, ponto de manhã, palco da mostra, oficina do Pontes | com `evo/acabamento` e `evo/abertos` |
| 31/12, 22h46 | Túnel da Startup volta com luz laranja às 14h20 | com `evo/costura-cena`, antes de juntar |
| 31/12, 22h48 | `audio_reacoes` falhou no lote 22 e passou três vezes seguidas sozinho: falha de tempo com o computador cheio | acompanhar no lote final |
| 31/12, 22h57 | **Correção de dois números acima.** 1.210 falas é o que falta conferir na luz, não defeito: inclui planos de dia com luz neutra. Nas 140 falas da clínica falta a camada de sombra, mas no balcão os pés ficam fora da tela. O painel da recepção hoje depende do fundo sem nome; dar o nome sem trocar a condição apagaria a TV e o botão | avisado às duas frentes |
| 31/12, 23h04 | As três rotas foram jogadas sozinhas até o epílogo (1.881, 2.003 e 1.875 falas), sem erro. **3.892 de 5.462 falas ainda acontecem em plano parado, e 104 das 145 janelas vistas não se mexem.** Tabela por plano em [planos.tsv](visual/planos.tsv) | com `evo/acabamento`, `evo/abertos` e `evo/ar-ladeira` |
| 31/12, 23h04 | Luz na roupa, falas com gente: noite 171 com e 385 sem; tarde ou poente 1 com e 953 sem; de dia 2.043 sem, onde pode não faltar nada | com `evo/luz-gente`, começando pela tarde |
| 31/12, 23h04 | Aproximações de câmera que saíram junto com trocas de texto: quatro na conversa com a supervisora (Corporativo, semana 2) e duas em `co_16b`, `co_18` e `scene_17b` | com `evo/nomes-fundo` |
| 31/12, 23h04 | Lote dos interiores `59b7b322` devolvido: venezianas verdes entortam com o vento e sobra contorno cinza na parede do consultório ([imagem](provas/acabamento-59b-defeitos.jpg)) | com `evo/acabamento` |
| 31/12, 23h00 | Lugares abertos continuam vivos depois do clique em `293a7fb3`, medido pela frente | entra depois de `evo/costura-cena` e dos interiores |
| 31/12, 23h04 | A chegada não toca de novo na segunda visita do mesmo período | **decisão:** fica assim; repetir cansa, e o lugar já fica vivo sem ela |
| 31/12, 23h07 | **Auditoria visual concluída** ([relatório](visual/relatorio.md), [70 itens](visual/auditoria.tsv)): 46 certos, 1 evoluiu, 19 parciais, 3 efeitos prontos que ninguém chama, 1 trocado por voto. Nenhum efeito aprovado sumiu por inteiro. Nos números finais, 3.860 de 5.515 falas em plano parado | repetir na versão final, com joguinhos, objetos na mão, transições e navegador |
| 31/12, 23h10 | Sem dono até aqui: 11 telas de monitor sem conteúdo, última imagem da semana 5 da Startup, telas pretas no fim de cinco semanas, letra em 12 arquivos, três efeitos sem uso | com `evo/pontas-visuais` |
| 31/12, 23h10 | Os quatro fundos do campo do campeonato estão parados, e o voto pedia movimento | com `evo/abertos` |
| 31/12, 23h14 | Revisão dos interiores fechada ([relatório](acabamento/revisao-59b7b322.md)): dois impedimentos e seis achados menores. Ritmo das luzes da noite e continuidade do movimento aprovados | com `evo/acabamento` |
| 31/12, 23h15 | **Ensaio das oito junções em sequência.** Ordem: costura-cena, relogio, pendencias, perguntas, acabamento, abertos, ar-ladeira, nomes-fundo. Seis conflitos: com relogio, `audio_voice_cues.json`, `emotes_cenas.json`, `agenda_semanal.rpy` e `st_sabado.rpy`; com nomes-fundo, `st_03_casa_sem1.rpy` e `st_07_social.rpy` | resolver à mão, mantendo os dois lados, e conferir fala, som e sinal desses arquivos |
| 31/12, 23h33 | **Cenários com nome e aproximações devolvidos** em `bb1c2999`, `05c695cf` e `0c813ba0` ([relatório](nomes-fundo/relatorio.md), [imagens](provas/nomes-fundo-ambiente.jpg)). Três rotas até o epílogo, 4.247 falas, nenhuma com fundo sem nome. O plano da mesa do quarto aparece pela primeira vez; voltaram caneca, bilhete e dez aproximações de câmera | pronto em `evo/nomes-fundo`; falta juntar |
| 31/12, 23h33 | 35 de 49 falas gravadas e recusadas estavam certas: o conferidor estranhava a grafia (“avó” por “vó”) | conferidor corrigido em `b5fa8539`; regravação na fila |
| 31/12, 23h33 | Interiores: madeira presa ao vidro e 46 lugares novos em `efafd9d8` e `090125c4` | em revisão pelo Opus |
| 31/12, 23h44 | Interiores `090125c4` devolvidos: a correção da madeira cortou a nuvem em quadrado dentro do vidro ([imagem](provas/acabamento-090-nuvem-quadrada.jpg)) em sete fundos | com `evo/acabamento`, com teste pedido |
| 31/12, 23h48 | **Juntados em `evo/junta` (`1e1973ac`):** cortes de cena (31 tipos de problema, `6d9ddea1`) e cenários com nome. Lint limpo, 123.240 para 123.237 palavras, sem citação de linha perdida. Lote 25 testando a versão conjunta | falta juntar relogio, pendencias, perguntas, acabamento, abertos, ar-ladeira, luz-gente e pontas-visuais |
| 31/12, 23h55 | Interiores, lote 1 (94 fundos): três defeitos de máscara que acaba antes da borda (nuvem, mancha de sol, brilho da noite). [Relatório](rev-acabamento/relatorio.md) | regra única e teste de degrau pedidos a `evo/acabamento`; não gerar filmes de `090125c4` |
| 31/12, 23h55 | Papo revisado em `evo/perguntas` `1ac2ff1f`: 908 percursos, nenhum menor; 182 despedidas diferentes | conferência pelo Astra; depois junta |
| 01/01, 0h02 | Interiores, lote 2 (56 fundos): vapor fora da xícara em dez fundos ([imagem](provas/acabamento-090-vapor.jpg)), postes do parque apagando, mais nuvem e sol cortados | devolvido; agora em lotes de 12, com recorte conferido de cada ponto |
| 01/01, 0h02 | Papo juntado em `evo/junta` `c2a77492`. Mesmo defeito achado nas escolhas de `convivencia.rpy` e vizinhas (cerca de 70) | `evo/perguntas` aplica; Astra revisa |
| 01/01, 0h02 | Pontas visuais prontas em `evo/pontas-visuais` `dee4c726`: 11 monitores, sete fins de semana com imagem, letra, resultado dos joguinhos | em revisão pelo Opus |
| 01/01, 0h04 | Interiores, lote 3 (44 fundos): nenhum defeito novo; nove grupos de lugares aprovados, oito fundos pela mesma regra | com `evo/acabamento` |
| 01/01, 0h08 | Interiores, lote 4 (60 fundos): o vento entorta prédios e moldura na casa da Joice; vapor da vitrine na padaria. Lista completa dos quatro lotes em [interiores-lotes.md](pedidos/interiores-lotes.md) | com `evo/acabamento` |
| 01/01, 0h08 | Papo conferido item a item: 74 de 101 resolvidos, 27 pedem um acerto pequeno (quem joga sai sem responder a pergunta) | com `evo/perguntas`, com texto pronto em [conferencia.md](rev-perguntas/conferencia.md) |
| 01/01, 0h20 | **Interiores, lote A (12 fundos) aprovado** com a regra única ([imagem](provas/interiores-lote-a.jpg)). Céu varia de 7 a 18 níveis, folhas de 17 a 96 no pico, sem borda reta | segue o lote B, 24 por vez |
| 01/01, 0h20 | Lote 26 da versão conjunta `c2a77492`: 13 de 15 suítes certas até aqui (três rotas, Papo, câmera, monitores, robô, sábados) | faltam `evo_mensagens` e `revisao_percursos` |
| 01/01, 0h20 | Ladeira `5805d015` e pendências `0259c5aa` entregues | em revisão pelo Astra |
| 01/01, 0h25 | Papo fechado: os 27 acertos entraram em `evo/junta` `60bfc78d` ([antes e depois](perguntas/acertos-27.tsv)). Conferi que cada despedida ligada a um assunto só aparece nele | faltam as escolhas das cenas e o inglês |
| 01/01, 0h28 | **Horários juntados** em `evo/junta` `6a797e51`, sem conflito; lint limpo, 123.237 para 123.236 palavras | em revisão pelo Astra; lote 27 com 17 suítes; `colega_jantar::abertura_e_recusa` a investigar |
| 01/01, 0h28 | Interiores `2eae2903`: nuvem, mancha de sol e brilho sem corte nas 254 entradas | faltam vapor, postes e pano, no lote B |
| 01/01, 0h31 | Pendências devolvidas: “Onde eu parei” dizia coisas que a história ainda não confirma e perdia a agenda ao virar a semana ([revisão](rev-pendencias/relatorio.md)) | com `evo/pendencias`, com textos prontos |
| 01/01, 0h31 | Ladeira devolvida: varal, fio e pregador cortados; viga, lâmpada e prédios entortam com o vento | com `evo/ar-ladeira`; a peça comum vem antes |
| 01/01, 0h35 | Interiores, lote B (24): 17 aprovados; sofá e chão da Joice voltam porque a prega da cortina se parte ([imagem](provas/interiores-pregas.jpg)) | com `evo/acabamento`; 29 fundos aprovados até aqui |
| 01/01, 0h35 | Ladeira juntada em `evo/junta` `459569bf` com a peça comum `ar_de_cena.rpy`. **Ainda faltam os recortes** de varal, fio, camisa, toldo e prédios | com `evo/ar-ladeira`; não levar à main sem eles |
| 01/01, 0h35 | Lote 26 (`c2a77492`): 14 de 15 suítes certas, inclusive `evo_mensagens`; `revisao_percursos` repetindo | lote 27 em andamento sobre `6a797e51` |
| 01/01, 0h40 | Interiores: 7 cortinas da Joice corrigidas e 15 cafés (lote C) aprovados, 51 fundos conferidos pela coordenação | faltam o retorno nos 254, as folhas do resto dos 111, peso web e filmes |
| 01/01, 0h43 | Pontas visuais devolvidas: quarto à noite às 15h29, folha com furo nas letras, mesa da festa flutuando, itálico desigual no fim da semana ([revisão](rev-pontas/relatorio.md), [pedido](pedidos/pontas-ajustes.md)) | com `evo/pontas-visuais`, depois da revisão do relógio |
| 01/01, 0h56 | Relógio, já em `evo/junta`, **tem quatro correções a fazer**: Joice repete o convite das tintas na mesma sexta; resumo no preto quando não há trajeto; tintas no epílogo como quarto recado, voltando para sexta; Papo sem hora para Davi e Joice ([revisão](rev-relogio/relatorio.md)) | com `evo/relogio`; não levar à main sem elas |
| 01/01, 0h56 | `colega_jantar` explicado: o teste procurava frase antiga, já corrigida nos dois lados | fechado |
| 01/01, 0h56 | `compatibilidade_continuidade` exige saves preparados na versão antiga e vem desligado por padrão; saves antigos não precisam funcionar | fora do lote, não é defeito |
| 01/01, 0h56 | `revisao_percursos` (lote 27) caiu na preparação com "Possible infinite loop", com o processador em 100% | repetir sozinho; causa não confirmada |
| 01/01, 1h07 | `revisao_percursos` **passou** no lote 26 (`c2a77492`): 23 casos em 51 min; 18 de 18 lugares, 22 de 22 favores e 8 de 8 condicionais alcançados | repetir na versão final; lote 26 completo, 15 de 15 |
| 01/01, 1h07 | `evo_celular` falha só na altura das respostas da Tainá: a tela está certa, o limite do teste supunha uma linha | com `evo/perguntas` |
| 01/01, 1h09 | Largo da ladeira à noite: o vento redesenha acesa a janela que devia apagar; a área da folha cobre os 24 grupos de janelas | com `evo/ar-ladeira`, junto dos recortes |
| 01/01, 1h13 | Ladeira: [parecer completo](rev-ladeira/relatorio.md). Novos: folhas e pétalas contra o vento das nuvens e do varal; sala do Pontes ainda parada. Custo por quadro dentro do limite; movimento desligado não altera nenhum pixel | com `evo/ar-ladeira` |
| 01/01, 1h20 | **Pontas visuais juntadas** em `evo/junta` `51ed61cb`: sete fins de semana com a hora e o céu certos ([imagens](provas/fins-de-semana.jpg)), monitores, letra e efeitos dos joguinhos; 123.236 palavras antes e depois | lote 28 em andamento |
| 01/01, 1h33 | Lote 27 (horários, `6a797e51`): `evo_ligacoes_percurso` e `evo_mensagens` passaram; 14 suítes certas. Sobram `evo_celular` (limite do teste) e `revisao_percursos` (repetindo no lote 28) | em andamento |
| 01/01, 1h33 | **Aterro com o bondinho** pronto em `evo/abertos` `652c9082`: dois carros se cruzam, cabine acesa à noite, barca, nuvens e folhas; composição igual ([quadros](provas/aterro-bondinho.jpg)) | suítes finais da frente, depois revisão pelo Astra |
| 01/01, 1h33 | `evo_notebook`: as 14 falhas eram a comparação de objeto da fonte, refeito pelo Ren'Py a cada começo de jogo; agora compara o conteúdo | repetindo |
| 01/01, 1h37 | **Pendências juntadas** em `evo/junta` `996c51bd`: “Onde eu parei” só conta o que já foi visto, botão “Abrir a Mesa”, bilhete único nas três rotas, joguinhos sem repetir as regras na volta da pausa ([relatório](pendencias/relatorio-2.md)) | Astra confere o que mudou; lote 29; falta a linha de `movimento_ambientes.rpy`, por `pendencias/encaixes.py`, depois de abertos e interiores |
| 01/01, 1h37 | `evo_corporativo::arquivo_por_teclado_com_texto_maior` oscilou duas vezes com a máquina lenta e passou 10 seguidas | causa não provada; olhar no lote 29 |
| 01/01, 1h40 | Pendências aprovadas pelo Astra, menos “Onde eu parei”: semana 5 pede planejamento já feito, fala da volta depois de 72 h repete tarefa, e a frase da Saúde 7 é ambígua ([segunda conferência](rev-pendencias/relatorio.md)). Save antigo no tempo livre dispensado | com `evo/pendencias`, com leitura das 24 semanas |
| 01/01, 1h45 | Interiores: as quatro folhas com os 81 fundos restantes aprovadas; 249 de 254 passaram na volta (segundo clique, segunda visita, carregar), cinco com sinal fraco em medição | três ajustes: vapor da mesinha do casarão, xícara vazia e monitor apagado com o movimento desligado |
| 01/01, 1h55 | Pergunta do dono: foto do jogo sai sem a caixa de diálogo? Sai, conferido no código e na foto do café com a Joice | falta teste que acuse se a caixa ou as escolhas entrarem na foto (`evo_camera`) |
| 01/01, 1h50 | Lote 29 (`996c51bd`, pendências): lint e 9 de 9 suítes certas. Recibos em `EVO/provas/lote29` | concluído |
| 01/01, 1h50 | Luz nas pessoas: prancha final aprovada na direção | `evo/luz-gente` confere claridade do rosto nas peles escuras e sombra no chão no largo da ladeira |
| 01/01, 2h | Cenários internos juntados (`fd781f9f` em `001bea12`): 111 fundos alterados vistos, volta à cena 762 de 762 medidas, lint e Python certos. Monitores e café continuam na cena com o movimento desligado | falta rodar as suítes na versão conjunta, com a ladeira e os lugares abertos (`bainhas`, `vida_lugares`, `vida_retorno`, `vida_acaso`, `luz_ambientes`, `vidros`, `evo_monitores`, `cidade_viva`, `evo_cenas`, `temas_restantes`) |
| 01/01, 2h05 | Lote 28 (`51ed61cb`): `revisao_percursos` passou, 23 casos em 39 min. O aviso de laço infinito do lote 27 não se repetiu; causa não confirmada, a máquina estava em 100%. `evo_notebook` falhou pela comparação da fonte e passou com o teste corrigido. Recibos em `EVO/provas/lote28` | concluído; lote 30 (cenários internos) em andamento |
| 01/01, 2h10 | Horários juntados (`7ce224da` em `c53e9e31`, mais `b13ee8b5`: no Papo, a linha da Joice na semana 7 virou “terminando mais um desenho”): quatro achados do Astra corrigidos, lint e Python certos | Astra confere os quatro em outra execução. `epilogo_vivo::quarto_gestos_teclado_e_toque` falhou uma vez num clique logo depois do Esc, sem causa achada: repetir no lote final |
| 01/01, 2h10 | Oito pares de antes e depois dos cenários internos prontos para a página do dono (`EVO/acabamento/oito.tsv`) | faltam os da ladeira e da luz nas pessoas; os do Aterro já existem |
| 01/01, 2h25 | Astra confirmou os quatro acertos dos horários ([conferência](rev-relogio/relatorio.md)) e achou dois casos raros das tintas na semana 8. Corporativo: a conta agora guarda o lugar da mensagem do Edson (`0dc4fae4`, com teste). Saúde e Startup: quem recusa na semana 7 não tem outra sexta; Joice não promete chamar de novo, então fica assim e o roteiro foi corrigido | lote 31 em andamento |
| 01/01, 2h25 | Lote 30: `vida_lugares` passou em 253 de 254; o café da esquina à noite, com câmera, mudou pouca área em 0,8 s. O teste agora espera até 2,4 s, com o mesmo limite (`1e85f495`) | lote 32 repete a suíte e mede o café 12 vezes |
| 01/01, 2h27 | 222 escolhas de quem joga reescritas como conversa nas cenas das três rotas (`013725b4` em `19756bdb`; [tabela](escolhas/menus-antes-depois.tsv)). Total de palavras das cenas igual. A sobra da tela do celular agora é medida no teste | Astra revisa dentro das cenas; 48 traduções da Saúde a refazer no fim (`escolhas/menus-traducoes-sem-par.tsv`); `prof_reuniao_capturas`, desligada, tem um clique velho |
| 01/01, 2h31 | Lote 31 (horários, tintas e Papo): lint e 5 de 5 suítes certas, com o caso novo do lugar do Edson. `epilogo_vivo` passou, 10 casos. Recibos em `EVO/provas/lote31` | concluído |
| 01/01, 2h50 | “Onde eu parei”, terceira rodada (`65579994` em `36568615`): 24 semanas lidas e 237 saves carregados ([relatório](retomada/relatorio-3.md)). Na virada da semana 6 do Corporativo, Valéria passa a dizer “camada”, e não “legado” (`7118bef6`) | lote 33 em andamento; quatro falas na fila de gravação (`refaz-7`) |
| 01/01, 2h50 | Astra leu as 222 escolhas nas cenas: 13 trocas sugeridas, todas aceitas ([relatório](rev-escolhas/relatorio.md)) | com `evo/perguntas` |
| 01/01, 2h50 | Vozes das ligações publicadas: 760 áudios no total. 21 das 135 ligações pedem nova tentativa e seguem só escritas | refazer depois da fila atual |
| 01/01, 2h50 | Lotes 30, 32 e 33: `vidros`, `bainhas` e `temas_restantes` certos. `vida_lugares` reprova só o café da esquina à noite com câmera; 12 medidas confirmaram que ele quase para (2 a 8 pontos, mínimo 10). Lotes 30 e 33 interrompidos a pedido, porque o dono está jogando | café com o Astra; repetir `vida_retorno`, `vida_acaso`, `cidade_viva`, `evo_cenas` e o lote 33 inteiro |
| 01/01, 3h | Terraço do casarão no fim da tarde sem linha de som: a imagem entrou em 31/12 (`2af1fe74`) e faltou o registro em `audio_local.json`. `test_bindings` acusou | corrigido em `235082fb` |
| 01/01, 3h | Conferência de todos os planos aprovados contra a versão conjunta, em duas frentes ([história](pedidos/planos-historia.md), [cenas](pedidos/planos-visual.md)); [inglês](pedidos/ingles.md) e [suítes nunca cobertas](pedidos/cobertura.md) começaram | em andamento; resultados em `EVO/planos-historia`, `planos-visual`, `ingles`, `cobertura` |
| 01/01, 3h | Licenças lidas na fonte: SNAC é MIT; Stable Audio 3 é Community License, que pede aviso, cópia do acordo e “Powered by Stability AI” à vista | conferir créditos e pacote |
| 01/01, 3h20 | Café da esquina à noite com câmera: a luz ficava no piso, atrás da caixa de fala. A vitrine ganhou um reflexo discreto (`3c37ab18`): de 2–8 para 153–254 pontos ([relatório](acabamento/cafe-camera/relatorio.md)) | na conjunta; lote 36 confere todos os lugares |
| 01/01, 3h20 | “Possible infinite loop” dos lotes 27 e 34: o motor acusa 10 segundos sem desenhar, não um laço. Com a CPU cheia, a troca de casos chega lá. Testes passam a ter um minuto (`69371462`) | `cidade_viva` repete no lote 36 |
| 01/01, 3h20 | Chegada à ladeira: a câmera descobre rabiscos brancos parecidos com letras atrás do muro. Vi no filme; as revisões não pegaram | com `evo/ar-ladeira`, que também regrava os filmes |
| 01/01, 3h20 | Crédito do Stable Audio completo: “Powered by Stability AI” na tela Sobre e aviso em `NOTICE.txt` (`3eaad352`) | lote 35 |
| 01/01, 3h20 | Página de antes e depois em montagem (`antes-e-depois.html`, gerador em `EVO/pagina/monta.py`) | espera os filmes finais da ladeira e as fotos da luz nas pessoas |
| 01/01, 3h35 | As 13 trocas das escolhas entraram (`4195184e` em `ed5f538b`): 2 com o texto do Astra e 11 com redação da frente, todas lidas pela coordenação ([relatório](escolhas/relatorio-final.md)) | na conjunta; `evo_quadro`, `convivencia`, `presenca_elenco` e `cenas_cafes` passaram na frente |
| 01/01, 3h35 | Revisões independentes de [lugares abertos](pedidos/rev-abertos.md) e [luz nas pessoas](pedidos/rev-luz-gente.md) começaram antes do fim dos testes das frentes; [guia visual final](pedidos/guia-final.md) em preparação | em andamento |
| 01/01/2027 | Conferência dos planos aprovados (história, mecânicas, telas e textos): 1.506 itens, 1.385 certos, 93 parciais, 24 trocados por voto posterior, 4 só em frente por juntar, nenhum perdido. Matriz em `planos-historia/matriz.tsv`. | Jorge e o placar corrigidos em `4ce6f52e`; vozes, inglês e quadro da senha já estão com as frentes |
| 01/01/2027 | Revisões de lugares abertos e de luz nas pessoas: quatro correções pedidas em cada (`rev-abertos`, `rev-luz-gente`) | com os autores |
| 01/01/2027 | 27 pontos de 20 suítes devolviam o limite de tempo a 5 s e a saída do jogo herdava esse limite, dando falha sem caso reprovado | corrigido em `ec375e57`, repetição no lote 39 |
| 01/01/2027 | Conferência visual final: 427 linhas, três faltas (foto final da Saúde, copa parada em dez recortes, saguão do elevador). Matriz em `planos-visual/matriz.tsv`; conferidor em `game/tests/conferir_fundos.rpy`. | frente `evo/janelas` |
| 01/01/2027 | Segunda visita e carga dos interiores: 253 de 254 vivos no lote 34; o restante estourou tempo com a máquina cheia | repetir na versão final em partes (`RW_PARTE`) |
| 01/01/2027 | Lugares abertos: borda espelhada no Aterro com a câmera no extremo, rede do gol ondulando e barca sumindo com o movimento desligado | com `evo/abertos` |
| 01/01/2027 | `evo_gestos::a_palmeira_passa_uma_vez` exige janela parada e reprova a vida nova do vidro | teste atualizado em `evo/abertos` |
| 01/01/2027 | Medida dentro do vão da janela: 63 interiores com árvore atrás do vidro quase parada, fora da lista da auditoria (`pedidos/janelas-restantes.txt`) | entram nesta versão; grupo A em `evo/janelas`, grupo B em `evo/janelas-b` (`pedidos/janelas-3.txt`) |
| 01/01/2027 | Largo da ladeira parado quando se chega pelo mapa | `evo/ar-ladeira`, com medição de todos os lugares visitáveis |
| 01/01/2027 | `evo_lugar_chegada::letreiro_sozinho_na_tela` reprovou na praça com a máquina cheia (21 e 25 s contra 12 s) | repetição isolada no lote 45 |
| 01/01/2027 | Cinco falas recusadas três vezes pelo conferidor: `co_05_entrevista_f91460a2` (Rosângela), `lig_davi_06`, `lig_edson_02`, `lig_lorena_02` e `scene_2_escritorio_07531bbe` (o gerador diz "Diana") | ficam só em texto; 838 de 843 com voz |
| 01/01/2027 | Grupo B das janelas: 28 copas e um vidro fosco, provas olhadas uma a uma (`janelas-b/relatorio.md`) | junta com o grupo A em `evo/janelas` |
| 01/01/2027 | `camera25d`: 25 casos comparavam fotos de um cenário vivo | teste corrigido em `922a1480`; suíte inteira passou no lote 47 |
| 01/01/2027 | Segunda revisão da luz nas pessoas (`rev-luz-gente/relatorio-2.md`): aprovada, com um erro: a sombra de Nair, Dora e Iara ficava atrás da calçada | corrigido em `78b92024`; o teste `sombra_sobre_a_calcada` reprova as três na versão anterior e passa na atual; o piloto acusa sombra coberta em qualquer cena |
| 01/01/2027 | Preferências ainda dizia "English (parcial)" e "As três rotas ainda não foram revisadas em inglês" | trocado em `16f67394` por "English" e "As vozes são em português." |
| 01/01/2027 | Guia visual preparado: textos, entradas novas e comandos das 165 fotos (`guia-final/relatorio.md`) | na junção; faltam as fotos da versão final |
| 01/01/2027 | Lotes 47, 48 e 49 na versão conjunta; partida do Corporativo pelas últimas escolhas até o epílogo, 112 escolhas, zero erro | `cgs_final` só roda com a variável `RW_CGS_FINAL`; passou na frente de cobertura |
| 01/01/2027 | Mapa inteiro medido (`ar-ladeira/relatorio.md`, 174 medidas, três rotas, oito semanas, quatro horas): largo e praia ficavam parados na visita, no painel e na troca de luz | corrigido em `b63135ac`, na junção em `e2e4dd1a`; teste `mapa_vivo` |
| 01/01/2027 | Lugares abertos, quarta rodada: contorno de folhas no céu do Aterro; flores da feira que nunca apareciam sem transições; terraço às 18h é poente de propósito | na junção em `85307281` |
| 01/01/2027 | `conferir_fundos` acusa só `transicao_elevador` e `transicao_elevador_noite` | resolve com `evo/janelas` (`1867e441`) |
| 01/01/2027 | Oito partidas inteiras na versão conjunta, três delas com transições e animações ligadas (`RW_AUTOPILOTO_EFEITOS=1`) | todas no epílogo, zero erro |
| 01/01/2027 | Proposta `encaixe-sombra-laje.patch` | dispensada: a revisão aprovou a sombra atual da laje |
| 01/01/2027 | Suítes sem aprovação recente (`cobertura/resumo.tsv`): 127 verdes, 2.356 casos. Reprovam e podem ser perda: `cgs_capturas` (gesto da Joice na orla), `corpos_favores` (Nina), `fachadas_transporte` (três viagens), `audio_reacoes`, `figurinos` e `gestos_figurinos_retornos` (índice 19), `preservacao_integracao` | com a frente de cobertura, nessa ordem |
| 01/01/2027 | Lotes 53 e 54: ladeira, mapa vivo, robô, voltas, fotos, celular, mar e cidade viva na versão conjunta | nove suítes aprovadas |
| 01/01/2027 | As 63 janelas paradas e mais onze (`janelas/relatorio.md`, `janelas-b/relatorio.md`): 80 sobreposições olhadas, só a folha se desloca; lista de pendentes vazia | na junção em `b9771cea` |
| 01/01/2027 | `favores_campanha` inteira: 33 histórias completas e três jantares, 36 de 36, em duas horas | agora aceita `RW_PARTE`; em quatro partes, perto de meia hora |
| 01/01/2027 | O conferidor de consistência não conhecia os cenários registrados por Python | corrigido; zero achados em 480 fontes |
| 01/01/2027 | Cobertura das suítes fora dos lotes (`cobertura/relatorio.md`): as falhas eram testes desatualizados por mudanças aprovadas (Joice sentada na orla, roupa de passeio da Nina, passagens das viagens, gestos do Rafael, pausa dramática); nenhuma perda no jogo | na junção em `08a1e4f23`; cada troca cita o commit da mudança |
| 01/01/2027 | Viagens pela cidade sorteiam entre artes vivas e 17 quadros antigos, alguns parados (`pedidos/viagens.md`) | com a frente das janelas: medir, dar vida e criar teste que reprove quadro parado |
| 01/01/2027 | Lote 55, na versão com as janelas: 255 cenários na chegada e na volta (510 casos), janelas, luz, interiores e ligações, sem falha. Lote 56: suítes corrigidas pela cobertura | recibos em `EVO/provas/lote55`; `audio_favor_piloto` precisa das amostras de `docs/catalogo`, que o `junta7.sh` agora leva |
| 01/01/2027 | Arena da rede: a seta cobria "60 fichas"; o texto agora procura lugar livre (`cobertura/rede-antes.png`, `rede-depois.png`) | na junção em `f3a4a9f35`; 186 de 187 suítes verdes na cobertura, e a campanha de favores à parte |
| 01/01/2027 | Seis partidas sorteadas com efeitos ligados (lote 57): todas chegam ao epílogo; a da Saúde com semente 11 acusa gente sem luz, Mateus na praça (17) e Rafa na Praça das Palmeiras à noite (6) | com a frente da cobertura (`pedidos/luz-mapa.md`), que procura a classe inteira e deixa teste |
| 01/01/2027 | Aterro: com a câmera à direita, a árvore da frente descobre um risco claro e manchas na pintura de trás (`EVO/tras/achado-risco.jpg`); aparece no sábado da Startup | frente `evo/tras` (`pedidos/tras.md`), com busca em todo lugar que tem peça de primeiro plano |
| 01/01/2027 | `evo_abertos::camera_na_borda` falha uma vez em seis: folha solta passa na faixa medida | a frente `evo/tras` mede em três instantes |
| 01/01/2027 | Gente sem luz: a praça da Saúde nas três luzes, os bancos do Rafa e do Guto e mais 12 passeios que perdiam o filtro ao mudar de posição; a praça voltava à imagem da manhã no fim da tarde (`luz-mapa/relatorio.md`) | na junção em `9f1a6114c`; o teste `evo_luz_mapa` percorre 694 combinações em 20 s |
| 01/01/2027 | Às 18h a praça do prédio tem céu azul, e os outros lugares já estão dourados | com a mesma frente (`pedidos/ceu-18h.md`), que confere todos os lugares abertos entre 17h30 e 19h |
