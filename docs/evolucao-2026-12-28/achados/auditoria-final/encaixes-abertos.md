# Encaixes da evolução em 1º de janeiro de 2027

Das **162 caixas** que estavam abertas em [encaixes.md](../implementacao/encaixes.md), **133 foram encerradas (82,10%)** e **29 continuam abertas (17,90%)**. Há itens repetidos e tarefas de conferência. As 29 caixas não equivalem a 29 defeitos do jogo.

| Situação | Caixas | Percentual |
|---|---:|---:|
| Feito | 123 | 75,93% |
| Superado | 10 | 6,17% |
| Parcial | 19 | 11,73% |
| Falta | 4 | 2,47% |
| Depende do dono | 0 | 0,00% |
| Depende de aparelho | 6 | 3,70% |
| **Total** | **162** | **100%** |

O despacho Orca `ctx_1aab51a341e8` configurou `gpt-6.3-astra` com esforço alto. A leitura usou `evo/junta` em `7b17ae9fc`, já na preparação da 2.0.2. A [2.0.1 publicada](../../../itch-release.md) saiu de `a02e34aee`. Os recibos citados são de execuções anteriores, identificadas por lote. Não abri o jogo. Consultei também os arquivos do catálogo diretamente no Git, pois esta cópia de trabalho é parcial.

**Como conferir.** Os números da primeira coluna são os da lista original. Nomes de roteiro sem extensão indicam arquivos `.rpy` em `game/`. O número após o nome de arquivo indica a linha. **AF** remete ao [registro da auditoria](README.md), **Guia** ao [relatório do guia](guia-final/relatorio.md), **Inglês** à [conferência da tradução](ingles-final/relatorio.md) e **Votos** aos [pedidos do dono](../../votos.md). Também consultei as [decisões na ausência](../../decisoes-na-ausencia.md), o [andamento](../../andamento.md), o [histórico](../../../../CHANGELOG.md) e a [lista anterior](pendencias/inventario.md).

**EVO** é a pasta local `X:/dev-tmp/requirements-whisper/evolucao`. **Pés** indica `EVO/provas/pes-e-ceu/relatorio.md`. **B** indica linhas de `EVO/provas/final/resumo.log` na base `814ed0e35`, contando quebras LF como no ripgrep. Para outros lotes, troque `final` pelo nome indicado. AF 191–200 explica falhas e repetições. A linha 117 conta falas diretas com identificador de personagem seguido de aspas, sem comandos de tela ou controle, nos arquivos numerados `act*/scene_*` a partir da cena 2, `rota_startup/st_[0-9]*` e `rota_corporativo/co_[0-9]*`. A contagem não mede o que se ouve em uma única partida.

| linha | item | situação | prova ou o que falta |
|---:|---|---|---|
| <a id="l12"></a>12 | Guia após as falas da 1C | Parcial | Guia 10–13 e 7c5c46636 atualizam citações e legendas. O HTML em dba3f73b8 ainda não incorpora essas legendas. Médio, gerar docs/catalogo/guia.html com a curadoria final. |
| <a id="l15"></a>15 | Âncoras de luz após as poses | Feito | O relatório Pés 13–16 compara luz e posição no terraço, na cadeira e na cozinha com os três planos citados. B 301,319. |
| <a id="l18"></a>18 | Silêncio do incidente | Feito | co_16b_incidente:187–189 chama a pausa. pausa_dramatica:13–39, rostos_vivos:107 e hud_faixa:186 seguram corpo, olhos e avisos. |
| <a id="l22"></a>22 | Molduras e saída dos aplicativos | Feito | celular_home:46,412–415,1029 abre e volta. app_wiki:294,344 e app_granago:296,316 usam as molduras comuns. B 100,305. |
| <a id="l26"></a>26 | Pausa dos painéis e do elenco | Superado | movimento_ambientes:94–103 passou a pausar por padrão. rostos_vivos:107 excetua quem fala durante a voz. hud_faixa:186 segura avisos. |
| <a id="l29"></a>29 | Glossário em Registros | Feito | notebook_paginas:296 usa glossario_palavras. B 70. |
| <a id="l34"></a>34 | Guia ao fim das ondas | Parcial | Guia 10–20 e b9697b83d preparam textos e clipes. O HTML não contém Frescobol nem Onde eu parei. Médio, regenerar e conferir guia-visual.md e a tela pequena. |
| <a id="l35"></a>35 | Desfecho com Joice | Feito | desfecho:150–188 mantém praça, lápis e caderno, sem mostrar a ilustração do terraço. |
| <a id="l38"></a>38 | Câmera, álbum e privacidade | Feito | fotos:10,133–153,274,391, eeaf9c25 e df58ae8bc. São 24 JPEG, envio pelo Papo e bloqueio em modal ou ligação. EVO/provas/2f/relatorio.md:21 identifica gastos fictícios. |
| <a id="l40"></a>40 | Solas, terraço e corrida | Feito | Pés 7–16 registra 818 apoios medidos, 4 testes aprovados e a escolha de 0,40 no novo enquadramento de co_18_implantacao_avaliacao:468. |
| <a id="l41"></a>41 | Moldes no pacote web | Feito | atelie:140–163 lê as superfícies. progressive_download.txt:13 e build-itch-web.py:49 incluem o ateliê de saída. |
| <a id="l48"></a>48 | Céu de janeiro e fevereiro | Feito | 1fc704de e AF 167,196. Em 7.937 quadros, os dois desvios confirmados foram corrigidos em 9f1038586. |
| <a id="l54"></a>54 | Contradições e rotina das 72 horas | Feito | 5ca9397d e a730f840. planos-historia/matriz.tsv, RN-07, segue co_04_preparacao:130 e co_16_codificacao:91,118 até o registro da hora exata. |
| <a id="l58"></a>58 | Arte de trânsito seco | Superado | Pés 24, sextas secas. A volta usa ponto_noite_onibus e o nome antigo serve ao áudio. 3f4251c59 ajustou a chuva dos trajetos. |
| <a id="l59"></a>59 | Trajeto e fala de chuva | Feito | 3f4251c59 liga a viagem ao tempo. 09_foto_joice:54–59 separa café seco e chuvoso. |
| <a id="l64"></a>64 | Novos sinais no retrato | Feito | chat_screen:20–22,266 lê a marca da última mensagem. B 68,318 confere emotes e encaixes. |
| <a id="l65"></a>65 | Emojis por pessoa | Feito | personagens.md:30–56 distingue grupos e perfis. andamento.md:162 e AF 68,78 registram a revisão do Papo. |
| <a id="l66"></a>66 | Revisões de texto e lógica | Feito | dc486ed5 e a730f840 entraram em 820dd8b6 (CHANGELOG.md:49). Inglês 7–14 conferiu a versão conjunta. |
| <a id="l67"></a>67 | GranaGo da primeira semana | Feito | st_01_chegada:103–109. Em st_app_gastos_beta.png a lista à esquerda tem reticências e só o rascunho à direita tem lixeira. |
| <a id="l70"></a>70 | Público da exclusão | Feito | estado_startup:84 e st_18_lancamento:70,94–104,156 mantêm 10% até o plantão. B 132. |
| <a id="l71"></a>71 | Aprovação do texto da loja | Feito | st_17_testes_seguranca:309 chama Vinícius antes da aprovação de quinta nas linhas 359–363. |
| <a id="l73"></a>73 | Cartões do epílogo | Feito | 26223c061 enquadrou uma área sem letras em epilogo_vivo:662–666. B 54. |
| <a id="l74"></a>74 | Planos antigos de arte | Parcial | startup.md:27 e corporativo.md:33 dão precedência ao jogo. Os JSON continuam sem aviso. Pequeno, sinalizar ambos para evitar refazer cabelo com a ficha antiga. Sem efeito direto na partida. |
| <a id="l75"></a>75 | Segunda conferência e limpeza | Parcial | AF 155,196 registra consistência e céu. EVO/provas/consistencia/main-7c12c93b conserva a primeira coleta. Falta confirmar a segunda série de pranchas e separar duplicatas. Médio, sem efeito direto no jogo. |
| <a id="l78"></a>78 | Liberação dos aplicativos | Feito | apps_dispositivos:10–24. Exemplos opcionais em 16_campeonato:117, 18_conta_sopa:481 e 21_pagina_joice:114. B 100,305. |
| <a id="l79"></a>79 | Identidade e texto das entregas | Feito | conversas:37–45 rejeita ID repetido ou citação inválida. AF 68,78 registra os 908 percursos e os 27 ajustes. B 24,222. |
| <a id="l80"></a>80 | Convites e revanche | Feito | jogos/pausa:11, jogos/joice:82, jogos/recados:12,86 e logic/conversas:61–62 ligam a partida, o segredo e a revanche. 77eaaeb44. |
| <a id="l81"></a>81 | Cópia do Rafa na cozinha | Feito | st_16_codificacao:361 chama st_rafa_cozinha:144–160. A instalação vem depois da escolha. |
| <a id="l82"></a>82 | Aviso das 212 pessoas | Feito | st_16b_duas_noites:207 chama o aviso. st_aviso:19–31 traz sexta, nome, telefone e risco de ligação falsa. evo_lancamento:70. |
| <a id="l84"></a>84 | Primeiro aviso e omissão | Feito | st_bastao:50, bilhete_da_mesa:69 e bastao_corporativo:66 guardam os pares. scene_epilogo_conquistas_final:99 chama bastao_depois:27–86. B 312. |
| <a id="l85"></a>85 | Placar no epílogo | Feito | epilogo_vivo:337 ativa jogos_epilogo ao entrar no quarto. joguinhos:127 lê a marca. |
| <a id="l87"></a>87 | Dez marcos e saída | Feito | partidas:99–107,307 usa os slots diretamente. evo_d4:61 exige dez. B 78,177. |
| <a id="l91"></a>91 | Idades, recorde e gírias | Feito | personagens.md:16, co_18_implantacao_avaliacao:418–426 e decisoes-na-ausencia.md:20–21. Ver Bento em 20_plaquinha:118 e Danilo em 19_camisas:114–132. |
| <a id="l93"></a>93 | Revisão dos textos fora das cenas | Feito | EVO/fala-natural/papo.md:55–57 inventaria os seis arquivos. cidade.md:62–66 inclui os interiores. andamento.md:160 registra a revisão. |
| <a id="l95"></a>95 | Blusa no catálogo antigo | Falta | matriz-uso.json:248073 e matriz-uso.md:1615 ainda apontam para blusa.webp, ausente em game/images/momentos. Pequeno, marcar a referência histórica para evitar busca inútil. Sem efeito no jogo. |
| <a id="l96"></a>96 | Leitura ao voltar da pausa | Feito | decisoes-na-ausencia.md, seção de 29/12 em diante, e 65bc661ef deixam de repetir as regras. |
| <a id="l100"></a>100 | Inglês dos joguinhos | Feito | tl/english/scripts/mechanics/joguinhos:88–89 traduz a tecla Q. Inglês 14 cobre as demais chaves. |
| <a id="l101"></a>101 | Inglês das falas da 1C | Feito | b93e5bed2 e Inglês 7–14 conferem os 10.357 blocos ativos e separam os antigos. |
| <a id="l102"></a>102 | Inglês de produtos, relógio e emotes | Feito | 2ffbd4d61 e Inglês 14–15. Ver tl/english em autosave_marcos:4, retomada:32 e informacoes_cenarios:64–65. |
| <a id="l106"></a>106 | Movimento, luz, jogos e toque | Depende de aparelho | itch-release.md:16 registra Chromium simulado. Repetir em celular físico e conferir fluidez e alcance dos controles. |
| <a id="l107"></a>107 | Pacote web, toque e voz | Parcial | AF 194 e itch-release.md:16 confirmam abertura e toque simulado. Falta prova de reprodução das vozes no pacote final. Médio, conferir o início e a repetição de fala com rede lenta. |
| <a id="l108"></a>108 | Mac, Linux e placa sem efeito | Depende de aparelho | itch-release.md:16 confirma apenas integridade nos dois sistemas. Executar os pacotes e verificar o desenho sem efeito em placa incompatível. |
| <a id="l113"></a>113 | Letreiros na página da fonte | Feito | letra-do-jogo.html:37 expõe os 17 lugares e os três estudos. |
| <a id="l115"></a>115 | Fronteiras de RF08A | Feito | logic/artefatos_vivos:19–20, scene_12_especificacao_requisitos:173 e scene_19_testes_seguranca:32 concordam nos quatro pares e na recusa de 11. |
| <a id="l116"></a>116 | Gravações em espera | Feito | quem-fala.md:9–19 e 1085da381 registram a incorporação dos lotes, inclusive as 15 falas das doutoras. AF 139 registra as exceções de áudio. |
| <a id="l117"></a>117 | Participação nas falas principais | Parcial | Na contagem por arquivos numerados, Emily tem 150/694, Valéria 176/753 e Tainá 201/793 (25,35%). Médio, repetir com as cenas chamadas fora desses arquivos antes de concluir se Tainá excede 25%. Votos 709–717. |
| <a id="l118"></a>118 | Guia e testes do Corporativo | Feito | Guia 10–13, 7c5c46636 e B 313,58,138,77,24,5,12 confirmam citações, cinco suítes e percurso. |
| <a id="l120"></a>120 | Vó no Papo | Feito | vo:403–404 entrega o áudio. São 13 arquivos papo_vo e mais de três falas em quem-fala.md:117. B 276. |
| <a id="l121"></a>121 | Gravação, texto e crianças | Feito | 3e/relatorio.md:156 registra test_voz_cena. quem-fala.md:17 e Votos 930–934 confirmam as crianças e a aprovação coletiva. |
| <a id="l122"></a>122 | Página de escuta da rodada 11 | Superado | Votos 338–344 e 930–934 delegam as escolhas e encerram a página de escuta. AF 172. |
| <a id="l145"></a>145 | Fonte dos aplicativos | Superado | O dono pediu fonte própria para os aparelhos em Votos 508–512. apps_moldura:46–47 usa gui.aparelho_text_font. |
| <a id="l146"></a>146 | SGC na Mesa | Feito | apps_dispositivos:15 libera o SGC. notebook_paginas:33–60,223–225 resolve app_sgc em app_compasso:155. |
| <a id="l147"></a>147 | Instalação na semana 6 | Feito | st_16_codificacao:361 chama st_rafa_cozinha:154, que registra copia_rafa. |
| <a id="l149"></a>149 | Aplicativos nas chegadas | Feito | scene_2_escritorio:151, st_01_chegada:182 e co_01_chegada:183 chamam os três eventos. |
| <a id="l150"></a>150 | Inglês da 2D | Feito | 2ffbd4d61 e 908f9741b incluem os produtos e os lançamentos do GranaGo. Inglês 14. |
| <a id="l151"></a>151 | Produtos e celular na junção | Feito | B 136 e 115 registram evo_produtos e evo_celular com saída zero. |
| <a id="l157"></a>157 | Câmera após a segunda revisão | Depende de aparelho | eeaf9c25 e B 74 cobrem gravação, recorte e teclado. EVO/provas/2f-c/relatorio.md registra JPEG web anterior. Falta repetir no pacote atual e em celular físico. |
| <a id="l158"></a>158 | Margem dos botões | Feito | B 172,98,198,321 registra evo_bancadas e as três suítes hud_modal. |
| <a id="l159"></a>159 | Resumo por semana e rota | Feito | 65579994e e AF 115 conferem as 24 semanas e 237 partidas salvas. B 81. |
| <a id="l160"></a>160 | Tamanho das partidas salvas | Depende de aparelho | B 78 verifica a interface. Falta medir armazenamento e retomada com foto grande no navegador e em celular físico. O valor inicial era uma estimativa. |
| <a id="l163"></a>163 | Bancada com Texto maior | Feito | 7f20fd91e ajustou o alcance. notebook_acoes:44–76 verifica anexo e documento nos dois tamanhos. B 240. |
| <a id="l165"></a>165 | Parte inferior sem caixa | Feito | Pés 7–16 confere apoios e emendas. andamento.md:150 e B 90,239 cobrem Só o texto e Preferências com a fonte escolhida. |
| <a id="l169"></a>169 | Conferência antes de juntar | Parcial | sistemas/relatorio.md:15–16 analisou 358 junções e 24 voltas. Não há recibo prévio de sem_volta.py em cada integração. Pequeno, manter a ressalva no histórico, sem perda confirmada. |
| <a id="l170"></a>170 | Atualização de cada frente | Parcial | Inglês 5–8 registra entradas da main e AF 193 a bateria conjunta. Faltam SHAs por frente antes de cada captura. Pequeno, limita a comparação histórica, sem defeito identificado no jogo. |
| <a id="l172"></a>172 | Retirada da interface antiga | Feito | 2be0ae3b3 retirou a conversão. chat_screen:266–269 desenha o sinal na conversa atual. B 115,318. |
| <a id="l178"></a>178 | Python e catálogo completo | Parcial | planos-visual/python.tsv:16,25–26,49 confirma os quatro módulos. O relatório, linha 30, exclui test_full_catalog. Falta recibo posterior em cópia completa. Médio, a consistência do catálogo fica sem prova. |
| <a id="l179"></a>179 | Bancada e testes animados | Feito | autopiloto:1101, st_13_arquitetura:69 e st_16_codificacao:97 ligam os dois casos. conteudos_localidades:90–92 testa a demonstração. |
| <a id="l180"></a>180 | Fotos nas cenas e aparelhos | Depende de aparelho | eeaf9c25, 97287fed2 e B 74,289 cobrem correções e tradução. Faltam os percursos de câmera da versão conjunta em web e celular físico. |
| <a id="l182"></a>182 | Patches anteriores à revisão | Superado | A junção 820dd8b6 passou a ser a base. encaixes.md:50,68,76 e sistemas/relatorio.md:15–16 registram a escolha de versões e os conflitos. |
| <a id="l186"></a>186 | Wiki, Copa e aplicativos pessoais | Feito | 586beec7 e EVO/provas/2e/relatorio.md:47–54. co_04_preparacao:160 e 16_campeonato:117 liberam wiki e Copa. B 100,246. |
| <a id="l188"></a>188 | Inglês do roteiro e mural | Feito | 44f9b3b6 corrigiu quadro e mural. b93e5bed2 e Inglês 14 cobrem o roteiro extraído após a junção. |
| <a id="l189"></a>189 | Notebook, prazos e foto | Feito | 7b833df77, df58ae8bc e 97248804 corrigem próximos passos, foto e citação. B 20,24,70,240. |
| <a id="l190"></a>190 | Leitura em voz da seleção | Parcial | notebook_screen:301,397,416 e notebook_paginas:272,322,456 traduzem a seleção. portal_vagas:547 ainda usa selected sem selected_alt. Médio, testar e localizar a leitura de botões fora do notebook. |
| <a id="l191"></a>191 | Pastas acidentais | Superado | pendencias/inventario.md:66 registra a ausência das duas pastas, confirmada localmente. Nada a apagar. |
| <a id="l192"></a>192 | Horário no catálogo | Falta | data.js:12017,12161 e map-manifest.json:6513,6657 dizem 23h30. intermissoes_corporativo:102 diz 0h às 4h. Pequeno, regenerar os dois arquivos de docs/catalogo para evitar orientação errada. |
| <a id="l203"></a>203 | Rosto de quem fala na pausa | Superado | rostos_vivos:107–108 conserva movimento só de quem fala. voz_cena:74–77 e tests/voz_cena:240–251 usam a pausa durante a fala. |
| <a id="l205"></a>205 | Palavras guardadas no notebook | Feito | notebook_paginas:296 contém as palavras na aba de registros. B 70. |
| <a id="l206"></a>206 | Toque e slots antigos | Feito | mensagens_recebidas:102 chama rw_audio_chamada. partidas:99–107 lê slots sem autosave_slot. B 177. |
| <a id="l209"></a>209 | Preferência de voz | Feito | logic/voz_cena:12 verifica rw_voz_cenas. tests/voz_cena:88 desliga a preferência. |
| <a id="l210"></a>210 | Inglês das telas da 1B | Feito | EVO/provas/1b/relatorio.md:124–238 lista telas e glossário. 2ffbd4d61 e Inglês 14–15 conferem as chaves. |
| <a id="l211"></a>211 | Câmera com mapa aberto | Parcial | evo_camera:169–173 bloqueia C no mapa e 490 testa salvar e voltar à parte. Falta combinar carga, retorno e pulo no mapa aberto. Pequeno, verificar se o visor ou o mapa fica preso. |
| <a id="l215"></a>215 | Limites de voz na web | Superado | 15773d4df selecionou cenas completas. Votos 930–934 aprovam 838 falas. AF 192 mede 663 arquivos e 458,2 MB. |
| <a id="l216"></a>216 | Tamanho dos efeitos e músicas | Feito | 46cf021f7 converte WAV para Vorbis e exclui sobras. tools/test_pacote_sem_sobras.py e encaixes.md:377 registram a redução. |
| <a id="l217"></a>217 | Download progressivo e tamanho | Feito | progressive_download.txt:13–16 inclui ateliê e áudio. AF 192,194 mede e abre o pacote conjunto. |
| <a id="l219"></a>219 | Versão leve no telefone | Depende de aparelho | itch-release.md:16 limita a prova ao toque simulado. Falta jogar a versão leve em telefone real. |
| <a id="l220"></a>220 | Fala sobre a liberação | Feito | st_18_lancamento:104 mantém uma pessoa em dez até quarta. A decisão ocorre na linha 156. |
| <a id="l224"></a>224 | Motivo antes de enviar | Feito | portal_vagas:545–572 exige o motivo antes do envio e 721–728 grava a vaga na volta. B 47. |
| <a id="l225"></a>225 | Nome de Rafael na geladeira | Feito | momentos_curtos:44,282, cfac7d12e e f89300400 levam o nome da cozinha ao epílogo em scene_epilogo_conquistas_final:87. |
| <a id="l228"></a>228 | Retrato da Joice, muro e pijama | Feito | 09_foto_joice:96 chama a câmera. evo_fotos:465–496 testa os dois comentários. a4d5f9da6 protege o retrato. |
| <a id="l229"></a>229 | Optativa de verão | Feito | 01_mostra:21 e 02_prova:19 apresentam Projeto e Sociedade como optativa de verão. |
| <a id="l249"></a>249 | Pausa do trajeto | Feito | 75caf1241 para a câmera e retoma do mesmo ponto. tests/cidade_viva:22–24 aciona a pausa. |
| <a id="l250"></a>250 | Retrato e foto enviada | Feito | chat_screen:266–269 desenha o sinal. fotos:390–391 e df58ae8bc ligam enviada_a ao Papo. B 24. |
| <a id="l251"></a>251 | Tocador após o favor | Feito | logic/music_player:36 chama primeiro_favor. apps_dispositivos:23 libera o tocador. |
| <a id="l252"></a>252 | Mensagens e mural no guia | Parcial | guia-final/fotos.tsv:103–106 prevê aviso e conversa. Faltam no guia.html final a sequência, a foto do grupo e a imagem do papel. Médio, revisar capturas e gerar a página. |
| <a id="l253"></a>253 | Visita extra depois do favor | Feito | evo_celular:776–779 distingue convite de pendência. B 115. |
| <a id="l258"></a>258 | Artigos de Joice e Guto | Feito | 5af24bf36 e fe8e84033 corrigiram telas, favores e cenas. pagina_joice:317 conserva a autoria do desenho. Inglês 14. |
| <a id="l260"></a>260 | Encontro da cor à noite | Feito | As duas repetições da linha 260 passaram e B 103 aprovou pagina_joice. Sem nova falha documentada que exigisse capturar cam_ativo. |
| <a id="l265"></a>265 | Nome do remetente do jogo | Feito | celular_home:149–150 consulta jogo_mandado_por e insere o nome. |
| <a id="l295"></a>295 | Ladeira às 19h e documentação | Parcial | Inglês 14 cobre os textos. logic/ladeira:26–34, favores_interacao:17 e evo_ladeira:447–461 permitem rua noturna e missão dourada às 19h. Médio, alinhar a luz, corrigir comunidade/arte/README.md:33, incluir J17 em esbocos.md e conferir robo_pingo_sentado.webp. |
| <a id="l296"></a>296 | Narração antiga | Feito | fe8e84033 revisou as três narrações restantes. Os exemplos citados saíram de scene_4, scene_5, scene_9, scene_21 e do portal. Inglês 14. |
| <a id="l297"></a>297 | Vaga legada | Falta | scene_1_quarto:72,279 ainda chama e declara o menu. traducao_abertura:17 e compatibilidade_vaga_legada:22 dependem dele. Pequeno, revisar o retorno alternativo e os testes antes de retirar. cenas-ineditas.md:24 confirma que o retorno inválido não ocorre no fluxo normal. |
| <a id="l298"></a>298 | Aviso de salvamento | Feito | 0f5563e05, 938470381 e d915f3bf6 adiam o aviso e testam os estados do percurso. Ver encaixes.md:371,405. |
| <a id="l299"></a>299 | Chamadas entre ilustrações | Feito | tools/test_cgs.py verifica o intervalo entre exibição e retirada. planos-visual/python.tsv registra test_cgs aprovado. |
| <a id="l301"></a>301 | Suítes transferidas à junção | Feito | B 23–24,45,62,91,93,100–101,115,165,214,221–222,224,232,275,295 e lote13:49. convivencia:49 exclui a cozinha da despedida. O epílogo chama jogos_fim_rafa na linha 94. |
| <a id="l302"></a>302 | Conflitos do lote 3 e leitura cruzada | Feito | sistemas/relatorio.md:15–16 registra a comparação dos conflitos. evo_mensagens:226–286 e chat_screen:134–138 cobrem respostas e largura das fotos. B 24,70. |
| <a id="l303"></a>303 | Quatro roupas da Nina | Feito | 03_concurso_joice:36, logic/convivencia:220, gente_imagens:23–25, gente/campeonato:400 e evo_gente:448–464 usam concurso, cinema, uniforme e passeio. B 49. |
| <a id="l304"></a>304 | Sons dos lugares e prévias | Parcial | b1e7b702d ligou os sons. O dono dispensou a escuta antes de publicar (Votos 930–934). Falta localizar as cinco prévias no guia versionado. Pequeno, conferir atividades.json e guia.html. |
| <a id="l305"></a>305 | Parecer da Saúde e bilhete | Feito | ad39e4d71, bastao_depois:26–42 e scene_epilogo_conquistas_final:99 cobrem revisão e efeito do par de avisos. B 32,312. |
| <a id="l306"></a>306 | Andorinhas da Nina | Feito | gente_imagens:30–34 conserva a referência alternativa. evo_gente:448–464 e b9ff782d1 exigem a roupa de passeio. |
| <a id="l307"></a>307 | Robô nos percursos | Feito | revisao_percursos:10–22 inclui robo no grupo K. AF 193 confirma 23 de 23 na repetição isolada. |
| <a id="l314"></a>314 | Revisitas de Yasmin e Samuel | Feito | andamento.md:158, Votos 749–770 e c6d807f89. interiores/ladeira:337–433 inclui quarta volta e desafio. B 113,118. |
| <a id="l315"></a>315 | Falha no download e voz da retomada | Feito | 091ce25ab, b63f0449b e f11be48c2 tratam falha e retomada. Ver tl/english/screens:168 e menus:132–140. B 156. |
| <a id="l322"></a>322 | Lotes 5 a 9 | Feito | 5c7f26bc, 586beec7, 6d8fcf2a, 091ce25a, 89650915, 376a0380 e 1213e114 constam na história da base. B 79,100,70,156,207,77. |
| <a id="l324"></a>324 | Pergunta da senha no guia | Feito | dba3f73b8 atualizou quadros.json e docs/catalogo/guia.html:476 com a confirmação da identidade. |
| <a id="l325"></a>325 | Clique semanal e lista de aplicativos | Feito | pendencias/inventario.md:17,25 registra a lista CEL_APPS compartilhada e 63 repetições sem perda de clique. |
| <a id="l326"></a>326 | Abrir a Mesa no epílogo | Feito | decisoes-na-ausencia.md:62 conserva a nota e inclui Abrir a Mesa. 2d3147fd4 e B 165. |
| <a id="l328"></a>328 | Rede e pilotos adiados | Feito | lote10:2 e rep14:8 passaram em rede. B 3,5–6,9–12,15–17 cobre primeira, última e aleatórias nas duas rotas. |
| <a id="l329"></a>329 | Tempo livre da Startup | Feito | andamento.md:162 registra a reposição de 14.360 para 15.545 palavras. B 92,102. |
| <a id="l331"></a>331 | Falas naturais e citações | Feito | 607363b67 e andamento.md:160–162 cobrem elenco, tempo livre e Papo. Guia 10–13 e 7c5c46636 atualizaram os arquivos de curadoria. |
| <a id="l334"></a>334 | Suítes interrompidas e Lorena | Feito | B 23,24,44,68,97,228,245 e pilotos 3,6,9. AF 85 confirma o percurso das mensagens. |
| <a id="l337"></a>337 | Proteção do retrato e reações | Feito | a4d5f9da6, 4062d4a54 e 1cc4c0793 separam o retrato, os gestos e a apresentação. evo_fotos:465–496 e AF 152. |
| <a id="l340"></a>340 | Lembrete da semana 4 e repetições | Feito | a3924fac2 e 0b73dca5f. rep13:2,5 aprovou retornos e jogos. B 20 aprovou o notebook. |
| <a id="l341"></a>341 | Saúde, distribuição e entrevistas | Feito | entregas/3b/relatorio.md:71–74 registra 157 de 731 naquela junção. ad39e4d71 e quem-fala.md:17 fecham perguntas e 15 gravações. |
| <a id="l342"></a>342 | Tela comum do bilhete | Feito | 2e6af74aa e 4f52a2c03 aplicam bilhete_mesa às três rotas. B 312. |
| <a id="l343"></a>343 | Branch antiga da Saúde | Falta | git branch ainda lista evo/3b-vozes em 0d92ffedc, fora da ancestralidade de 7b17ae9fc. Pequeno, coordenação deve conferir preservação antes da limpeza. Sem efeito no jogo. |
| <a id="l345"></a>345 | Perguntas ambíguas da Saúde | Feito | ad39e4d71 corrige as alternativas e o exemplo em scene_12 e scene_17b. B 32,107. |
| <a id="l346"></a>346 | Curtidas e sua tradução | Feito | 525b8703 e 2ffbd4d61. B 253,99,222,115,276,24,70 registra as sete suítes. |
| <a id="l347"></a>347 | Feche a saída | Feito | 08179616 e B 93,168 confirmam rede e rede_centro. AF 159,165 inclui a correção do placar e a repetição. |
| <a id="l348"></a>348 | Nuvens na areia | Feito | 7ba52143 e b63135ac levam o movimento à areia e às visitas. AF 146 e B 163,320. |
| <a id="l350"></a>350 | Fim da história, quarto e guia | Parcial | B 165,54,155,211,296,200 e Inglês 14. outras_vagas:74,134 grava a vaga. Ainda há final_joice.png e referência em tools/guia/mundo.json:7024. Pequeno, decidir o destino da arte para evitar uma prévia incorreta. |
| <a id="l351"></a>351 | Fusão da Lorena | Feito | c328bc4e6 preservou Lorena na troca. 3e/relatorio.md:156 registra test_fusoes aprovado. |
| <a id="l352"></a>352 | Saúde, gente da cidade e Nina | Feito | fb79f2129, 09710362c e fcdf65dac. B 49,161,170,79,187,215,148,141,45,75,277,126,196,246,62,265,43,128,283 e AF 191,193. |
| <a id="l355"></a>355 | Correções do epílogo e outra vaga | Feito | ff887c6c e 2a641d1bf. outras_vagas:74,134 grava a opção lida por epilogo_vivo:280. B 54,165,200,296. |
| <a id="l356"></a>356 | Encontros, cozinha e pontuação | Feito | 4a68b7840, 3ca752018 e 09710362c. Conferência das regras em encaixes.md:376. B 49,170,62. |
| <a id="l357"></a>357 | Ligações, Vó, vagas e print | Feito | 3e/relatorio.md:93–102,293–299 e Inglês 7–14. B 40,21,182,160,260,212,115,24,128,275. AF 193 cobre a repetição de percursos. |
| <a id="l358"></a>358 | Gravações das ligações e da Vó | Superado | A decisão em AF 139,172 e Votos 930–934 mantém só em texto os trechos lig_lorena_02, lig_davi_06 e lig_edson_02. Há 116 de 119 falas e os 13 áudios da Vó. |
| <a id="l359"></a>359 | Cabeçalho do grupo da Saúde | Feito | chat_screen:273 reserva 516 px antes do ajuste de toque. 3e/relatorio.md:102,164 registra a captura com Texto maior. |
| <a id="l363"></a>363 | Regras de ligações e print | Feito | 3e/relatorio.md:93–102 documenta os casos da Vó, Jorge, teto semanal, comparação e print. 2091523d4 protege o dia. B 21,24,40. |
| <a id="l365"></a>365 | Áudio das tiras do robô | Feito | jogo_robo:105,409 chama robo_voz. Há 58 chaves robo_tira com arquivo. quem-fala.md:17–19 e B 113. |
| <a id="l367"></a>367 | Cinco falhas do lote 13 | Feito | rep13:2,4,5 passou em três. lote14:7,30 aprovou planos e notebook. B 157,80,79,196,20. |
| <a id="l369"></a>369 | Citação da Daiana | Feito | 97248804 ligou o registro à fala ouvida. lote14:30 e B 20 confirmam evo_notebook_rotas. |
| <a id="l372"></a>372 | Faixa no aviso de três linhas | Parcial | f04af2109 e hud_faixa:601 usam foreground. B 97 passou. Falta conferir visualmente hud_simultaneos com Texto maior, gerada por tests/hud_faixa:290. Pequeno, a faixa pode ficar curta. |
| <a id="l374"></a>374 | Sete repetições do lote 14 | Feito | EVO/provas/rep14/resumo.log:2–8 registra as sete saídas zero, incluindo fachadas_transporte e rede. |
| <a id="l375"></a>375 | Marca sobre as letras | Parcial | 48be1fe80 abriu espaço. B 32,77,78 aprovou as suítes. Falta prova visual dos três rótulos em teste animado e Partidas. Pequeno, conferir a primeira letra. |
| <a id="l378"></a>378 | Autorização das onze músicas | Feito | Votos 922–928 e AF 171 registram a autorização do dono para publicar com as onze faixas. |
| <a id="l379"></a>379 | Página pública e Higgs | Parcial | itch/creditos.md:11 registra a condição de uso. itch/publicacao.json não verifica preço, anúncios ou doação. Pequeno, guardar evidência desses três pontos na página publicada. |
| <a id="l380"></a>380 | Créditos e despertador | Feito | AF 121,125 e 26ce6b9cc registram os créditos e o acordo. itch/creditos.md:10,18–20 documenta o bip e a voz da Claire. |
| <a id="l391"></a>391 | Mochila, ligações e continuidade | Feito | EVO/relatorios/rev-3e-3.md:16 e 3e/relatorio.md:275–299. Correções em 2091523d4, 0abdcfa09, 52aed92d9. B 21,40,73 cobre ligações e Ladeira. |
| <a id="l392"></a>392 | Dia e hora das três rotas | Feito | relogio/relatorio.md:11–14 segue fim de semana e Papo. AF 109,111 e B 36 confirmam a correção e o teste por rota. |
| <a id="l394"></a>394 | Pendências para a 2.0.0 | Feito | itch/creditos.md:10, Votos 922–928 e f50f74c3d fecham bip, autorização e versão. CHANGELOG.md:3–4 registra a publicação seguinte. |
| <a id="l398"></a>398 | Oscilação da câmera na orla | Feito | A condição era registrar nova falha. Após as 120 tentativas da linha 398, AF 152 registra fotos aprovadas. Sem nova ocorrência localizada. |
| <a id="l407"></a>407 | Escuta dos sons de interface | Superado | O dono dispensou a escuta prévia e aprovou os sons em Votos 930–934. AF 172. |
| <a id="l410"></a>410 | Sete falas do Sérgio | Feito | quem-fala.md:111 lista sete. Os sete caminhos de favor_sergio em voz_cena.json existem. AF 139 lista as cinco exceções, nenhuma dele. |
| <a id="l411"></a>411 | Tradução de mensagens formatadas | Feito | ad7245315 e Inglês 6 corrigem 117 formatos. A última pergunta já tinha saído. |
| <a id="l412"></a>412 | Perguntas naturais no Papo | Feito | AF 68,74,78 registra 908 percursos e os 27 acertos finais em 60bfc78d. B 222. |
| <a id="l413"></a>413 | Acabamento e página em movimento | Feito | AF 84,107,158,190 cobre Ladeira e interiores. antes-e-depois.html apresenta a comparação. |
| <a id="l414"></a>414 | Auditoria independente e repetição | Feito | AF 43,57 registra sistemas e visual. AF 129,132,178,181 repete por planos, cenas e viagens na versão conjunta. |
| <a id="l415"></a>415 | Luzes dos racks no plano da Neide | Feito | 7b42ec17a e e72bfb727. luz_ambientes:83–84 isola os racks do computador da frente. B 167. |
| <a id="l416"></a>416 | Movimento mínimo por fundo | Feito | AF 132,158,190 e lugares-quietos.md. O teste do ciclo distingue os dez fundos que precisaram de luz. |
| <a id="l417"></a>417 | Três rotas com efeitos ligados | Feito | AF 149,166,178 registra 21 partidas com efeitos, sete por rota, e revisão das 363 cenas sem visita. AF 190 mede o ciclo dos fundos. |
| <a id="l418"></a>418 | Aterro, bondinho e outros exteriores | Feito | AF 98,146,158,173 e B 30,163. Aterro e mapa ganharam verificação de movimento na visita e após a chegada. |
| <a id="l419"></a>419 | Cada cena contra sua melhor versão | Parcial | AF 34,42,53,62,132 recupera perdas e compara planos. Falta uma comparação histórica de cada cena nos sete aspectos pedidos. Grande, cruzar visual/perdas.tsv, planos-visual/matriz.tsv e juncoes para detectar regressões restantes. |

## O que falta, por alcance para quem joga

A ordem considera quantas rotas e telas podem expor o problema. Não há dados de frequência de jogadores. As primeiras cinco prioridades incluem testes em aberto. Um teste sem recibo não confirma um defeito.

1. **Celular físico e versão leve** (106, 157, 160, 180, 219). Percorrer menus, mapa e joguinhos, fotografar e retomar uma partida grande. Medir resposta ao toque, movimento e espaço usado.
2. **Voz e retomada no navegador** (107, 160). Conferir a primeira fala, a repetição e a carga do save depois de interromper o download.
3. **Leitura de botões selecionados** (190). Seguir do portal às escolhas dos aplicativos com leitura em português e identificar onde ainda se ouve “selected”.
4. **Guia visual** (12, 34, 252, 304, 350). Gerar a página com a curadoria atual e conferir o caminho até as mensagens, fotos, prévias de som e o final da Joice.
5. **macOS, Linux e placa sem suporte ao efeito** (108). Abrir cada pacote e verificar a alternativa visual na placa. A conferência de integridade só comprova o arquivo.
6. **Telas com Texto maior e efeitos** (372, 375, 419). Olhar avisos e marcas de escolha. Comparar os planos mais frequentes com suas versões anteriores e registrar as diferenças.
7. **Câmera no mapa** (211). Testar carregar, voltar e pular sem fechar o mapa. Registrar o estado da câmera ao sair.
8. **Distribuição das falas** (117). Incluir as cenas auxiliares obrigatórias e excluir favores e tempo livre. A margem de Tainá é pequena demais para decidir pela contagem parcial.
9. **Ladeira às 19h** (295). Conferir a troca de luz ao iniciar a missão no limite de horário e alinhar as instruções da arte.
10. **Catálogos e manutenção** (74, 95, 178, 192, 297). Corrigir primeiro a janela do servidor. Depois rever referências de arte, a proteção de retorno inválido e a prova do catálogo completo.
11. **Histórico e limpeza local** (75, 169, 170, 343). Conferir os recibos de junção disponíveis e a preservação dos arquivos antes de limpar. Nenhuma pasta ou branch foi apagada nesta leitura.
12. **Registro da página pública** (379). Conferir os três pontos da página e anexar a evidência ao registro da publicação.
