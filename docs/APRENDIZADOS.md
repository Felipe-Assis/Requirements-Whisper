# Aprendizados de manutenção

## Tradução órfã depois de excluir o fonte

O lint continuou indicando `start_46591c93` depois da remoção de `game/tl/english/script.rpy` em `bba6983f`. O motor ainda carregava o `.rpyc` sem fonte. Ao mover ou excluir um roteiro, confira o caminho antigo e remova apenas o compilado órfão confirmado. Preserve os compilados com fonte para manter a identidade das falas. Confira o relatório inteiro do lint, que pode sair com código zero mesmo com avisos.

## Histórico do celular com respostas abertas

PgUp e PgDn eram consumidos pela lista de respostas antes de chegarem às mensagens. Deixe as teclas de página no painel que precisa rolar o histórico. O teste `chat_roteiro.teclado_rola_historico_com_respostas_abertas` usa texto maior, relê mensagens e confirma uma resposta com Enter.

## Áreas de interação nas artes do campus

O teste assumia o tamanho da primeira arte para todas as salas. Confira a dimensão de cada PNG, o recorte aplicado pelo jogo e a margem do realce, inclusive depois de um gesto. Rode `python -B -m unittest tools.test_cena_olhar` ao trocar fundos ou coordenadas.

## Saves e relatórios de partidas automáticas

O SDK desktop 8.5.3 grava também em `game/saves` quando recebe `--savedir`. Rode testes em cópia exclusiva sem o perfil original. O script `game/tests/autopiloto.ps1` cria uma pasta por execução, descarta os dois destinos de saves por partida e preserva os relatórios anteriores. Verifique uma partida normal e um timeout comparando os hashes do perfil e do relatório anteriores.

## Consultas do mapa

O mapa podia migrar um save ou substituir o resumo semanal só para descobrir as ações disponíveis. Ler apenas o resumo em cache também ocultava mudanças recentes no bloco. Use `criar=False` e recomponha a semana sem gravá-la. O teste `NightBlocksTests.test_map_reads_do_not_migrate_or_rewrite_the_week` cobre o formato antigo e a leitura do bloco atual.

## Música descoberta na saída de um favor

O carregamento da Copa podia falhar por falta de `fx_alvo`. O observador de música chamava `retain_after_load()` na volta de um favor e retinha dados de uma chamada já encerrada. Preserve apenas a coleção no save. O teste `campeonato.aguardar_recebimento_salvar_e_retomar` desliga o observador periódico para impedir que uma redescoberta esconda uma faixa perdida na retomada.

## Capturas com avisos temporários

Se o aviso da mochila expirar durante uma captura, a nova interação pode descartar o movimento de saída do ponteiro. A suíte `mochila_dica` mantém o aviso ativo durante a captura, verifica a saída e deixa o motor avançar antes de restaurar o limite de tempo. Confira o resultado com os dois tamanhos de texto. O jogo mantém a duração normal dos avisos.

## Texto e dados no gerador do guia visual

A função que troca aspas retas por curvas em `tools/guia/montar.py` foi usada também no JSON do atributo `data-poses`, e a ficha dos personagens parou de abrir. As imagens e os links continuavam certos, então `--check` não acusou. Use `t()` só em texto para leitura e `escape()` em dados. Depois de mudar o gerador, abra a ficha de um personagem no navegador.

## Câmera com perspectiva e fundos

Declarar `zpos` no fundo dentro da cena encolhe a imagem e deixa borda. Reconstruir o fundo só pelo nome troca por um aviso de imagem ausente os fundos criados com `what=` ou `expression`. Reaproveite o que está na tela e feche a câmera antes de usar outra. Os testes `camera25d` cobrem esses casos.

## Gravação automática da janela do jogo

Em 22/12/2026, cliques e teclas do usuário chegaram à janela aberta pela captura e avançaram falas: as
variantes saíram com quadros a menos. Uma tela `modal True` para bloquear fez a `pause` nunca terminar.
Avise antes de abrir a janela, engula as entradas com `key ... NullAction()` e confira o número de
quadros (`tools/camadas/capturar.py`).

## Primeiro plano em cena de diálogo

A caixa de fala cobre cerca de 40% de baixo: objetos baixos em camada quase não aparecem. Use objetos
altos nas laterais ou momentos sem caixa (`docs/camadas/comparacao.html`).

## Camada de primeiro plano e fundo por expressão

Em 22/12/2026, a camada não aparecia em três cenas do quarto: `scene expression "bg x" as bg` deixa
`renpy.get_attributes("bg")` vazio. Não dá erro, a peça só some. Leia o nome na referência da imagem, por
dentro dos transforms. O teste `cenario_frente.fundo_por_expressao` cobre o caso.

## Recorte de rosto sem aviso ainda pode estar errado

Em 22/12/2026, `recortar.py` marcou "ok" em recortes que não mudavam a boca, ou que pegavam um olho ou a borda da célula no lugar dela. Olhe cada linha de `conferencia-NN.png` e corrija com `--ajustes`. A borda da célula já é descartada pela ferramenta.

## A boca fechada também pode redesenhar o queixo

Em 22/12/2026, 14 recortes de boca traziam o queixo (ou a armação) do desenho gerado, poucos pixels fora do original, e deixavam um traço falhado. A conferência por folha não mostrou. Amplie o queixo ao conferir. A correção é pôr a pose em `MANTER_CONTORNO` no `recortar.py`; aplicar a proteção a todas apaga bocas.

## Função sem nome no fundo impede salvar

Com `DynamicDisplayable(lambda ...)` na imagem de um `bg`, salvar o jogo falhou com `PicklingError`: a câmera 2.5D põe o fundo já resolvido na cena, e ele vai para o save. Use uma função com nome em `init python`. O teste `cenario_frente.fundo_por_expressao` salva com esse fundo à mostra.

## Teste que grava fora da própria pasta

Em 22/12/2026, uma suíte rodada direto criou 26 arquivos na pasta de capturas de outro trabalho: várias têm destino fixo em `X:/dev-tmp/`, e `--savedir` não muda isso. Antes de rodar, procure `X:/dev-tmp` em `game/tests` e defina `RW_INSPECAO_DIR`; para a rodada completa, use uma cópia do jogo com os destinos trocados.

## Trocar um fundo desloca os objetos soltos

Em 22/12/2026, o quarto de dia ganhou outra escrivaninha, e bloco e garrafa da exploração ficariam no ar: a posição deles é medida na arte antiga. Ao trocar um fundo, procure também `INTERIOR_EXPLORACAO_APOIO` e as âncoras do notebook. O teste `abertura_joice.luz_do_quarto_acompanha_relogio` cobre o quarto.

## Figurante pintado no fundo segue o traço do elenco

Em 22/12/2026, o dono apontou que o atendente do café destoava: os fundos traziam pessoas realistas ao lado de personagens em cel. No pedido de cenário com gente, inclua a referência do elenco. Para corrigir um lugar pronto, `tools/cenarios/figurantes.py` troca só a pessoa em todos os horários.

## Mudança de estado no teste não redesenha a tela

Em 23/12/2026, o teste dos avisos falhou porque `$ cg_mostrar(...)` não reinicia a interação: a tela seguia com o estado anterior. No jogo, a fala seguinte faz isso. No teste, use `run Function(cg_mostrar, "c1")`. Além disso, a partida começa dentro de uma CG; retire-a no preparo quando ela interferir.

## Dissolve com a mesma pessoa nos dois quadros mostra quatro mãos

Em 23/12/2026, o dono viu Valéria com mãos duplicadas por um instante. A arte estava certa: o dissolve mistura o quadro de antes com o de depois, e ela mudava de lugar entre os dois porque a câmera voltava junto. O mesmo acontece ao trocar pose, posição ou plano, e quando a pessoa também está pintada na ilustração. Tire a pessoa antes (`hide ... with dissolve`) ou troque a pose de uma vez, e mova a câmera depois. `tools/cenarios/fusoes.py` aponta os casos; quadro parado não mostra o defeito.

## Save antigo guarda o fundo e o lugar da pessoa, não o plano novo

Em 23/12/2026, a revisão achou poses com cadeira sobre a sala antiga, Joice com o torso flutuando e áreas do "olhar" fora dos objetos. O save guarda o fundo e o transform de antes; `show` sem `at` herda esse transform. Ao trocar fundo, pose ou área de uma cena que já existia, repita o `at` e confira um save feito antes da mudança com `game/tests/compatibilidade_planos.rpy`. Em Python, recoloque a pessoa com `config.show`, não `renpy.show`: sem os transforms de vida, a pose seguinte aplica o zoom duas vezes.

## Ordem do diálogo com câmera: mostrar, transição, câmera

Em 23/12/2026, a volta suave da câmera antes de um `with` dobrou pessoas em mais de cem pontos das três rotas. A ordem é `show`, `with`, `cam25_foco`. Para cortar, use `cam25_sai(0)`: `cam25_corta()` mantém `cam_ativo` e a cena seguinte herda o enquadramento. Entre `cam25_foco(..., t=0)` e a volta, ponha uma fala ou pausa; sem ela o fundo some. `tools/test_transicoes_camera.py` cobre a ordem e `tools/cenarios/fusoes.py`, a troca de pose.

## Plano próximo precisa da mesma hora do plano aberto

Em 23/12/2026, na junção dos grupos, havia sol no tampo de planos noturnos feitos por tingimento, sala com luz da manhã no fim da tarde e café de dia às 19 h. Compare o plano com o fundo aberto da mesma hora e confira o relógio da cena, não só o nome da imagem. `time_at_least` só avança a hora; `set_time` para uma hora anterior vira o dia. `tools/cenarios/luz_noturna.py` refaz as artes noturnas.

## O que uma pose ou um plano novo exige além da arte

Em 23/12/2026, vários grupos deixaram um destes passos para trás. Pose: `rostos.json`, `python tools/emotes_cabecas.py` e a pose inteira em todo `show` (`mesa_positive`, não `positive`, que traz a versão de pé). Plano: entrada em `CENARIO_PLANOS`, apelido de som em `init 25` (`RW_AUDIO` só existe depois do `init 20`) e móvel que cubra o corte do corpo também sem a caixa de fala. O que está preso à parede entra em `CAM25_NO_FUNDO`. Pasta nova de arte entra em `category()` de `tools/build_full_catalog.py`.

## Converter save antigo antes da primeira linha da cena

Em 23/12/2026, corrigir o plano só no início da interação falhou: o Python da cena roda antes e já mistura a pessoa nova com o fundo antigo. Converta em `config.after_load_callbacks` e dê `default` a variável criada em label que já existia. Os testes são `game/tests/compatibilidade_*.rpy` e `evolucao25d_g3_saves`; cada um diz no cabeçalho em que versão gravar o save.

## Suíte de favores parada no menu "Trocar contato"

Em 23/12/2026, suítes que passavam na rodada completa estouravam o tempo quando rodavam sozinhas, porque a história abre esse menu. Chame `rw_contatos_trocados()` antes de entrar na história. Se a falha for por tempo, leia a pilha antes de culpar a cena.

## Duas suítes na mesma cópia do jogo disputam o arquivo persistente

Em 23/12/2026, uma suíte sem defeito terminou com `PermissionError` em `game/saves/persistent`: o SDK grava ali mesmo com `--savedir` próprio. Use uma cópia do jogo por fila e congele a cópia enquanto a fila roda. Repita sozinha antes de tratar como regressão.

## Nome de imagem repetido só aparece depois do merge

Em 23/12/2026, dois grupos declararam `npc_roommate mesa` com artes diferentes. O Git juntou sem conflito e uma arte trocou a outra em silêncio. Depois de juntar branches, procure declarações repetidas de `image`, `define` e `label`, e rode `python tools/linhas_citadas.py --corrige`, porque as falas citadas em JSON mudam de linha.

## Teste de pose fica para trás quando a cena ganha pose nova

Em 23/12/2026, `cgs_ganchos`, `gestos_figurinos`, `gestos_figurinos_favores`, `preparacao_visual_cgs` e `corpos_favores` falharam depois da junção, e as cenas estavam certas: as listas esperavam poses e posições antigas. Ao trocar a pose de uma cena, procure o nome antigo em `game/tests/` e rode essas suítes no mesmo trabalho.

## Expressão geradora dentro de `python:` num testcase não enxerga as variáveis do bloco

Em 23/12/2026, `all(f(x) for x in lista if x != dentes)` deu `NameError: dentes` em `game/tests/rostos_vivos.rpy`, embora `dentes` tivesse sido definida duas linhas antes. Use lista (`all([...])`), que o Python 3.12 resolve no próprio bloco. Rode a suíte no motor: a lint não acusa.

## Copiar o jogo sem os `.rpyc` deixa os órfãos ativos

Em 23/12/2026, um teste avulso apagado continuou mandando fotos para a pasta antiga: o `robocopy /MIR /XF *.rpyc` não remove o `.rpyc` que ficou na cópia, e o Ren'Py o carrega. Apague os `.rpyc` sem `.rpy` na cópia antes de rodar.

## Campo novo num displayable próprio quebra os saves antigos

Em 23/12/2026, `RostoVivo` ganhou `formas` no `__init__` e um save anterior caiu com `AttributeError` ao desenhar: o displayable vai inteiro para o save e o `__init__` não roda ao carregar. Refaça no `__setstate__` o que depende da versão, como as peças do rosto, e repita as suítes `*_carregado` depois de mexer em classe própria. No teste, o erro aparece como `Block is not a TestHook`; o motivo real está no `traceback.txt`. Confirmado por `save_antigo_recebe_as_pecas_de_hoje`.

## `--savedir` não isola as preferências: `game/saves` também é lido

Em 23/12/2026, `celular_feedback` e `emotes_personagens` passavam na cópia usada o dia todo e falhavam (3 e 5 casos) em worktree limpo, já na `main`. O motor junta o `persistent` de `game/saves`, e suítes anteriores tinham deixado as transições desligadas. Com elas ligadas, `pause until screen "say"` vale antes da primeira fala da abertura; o `Jump` sai sem ponto de retorno, e carregar ou voltar cai no começo. `game/tests/global.rpy` agora fixa as transições antes de cada caso. Apague `game/saves` da cópia antes de cada suíte para o resultado valer.

## Posição com vírgula em `pos` vira fração da tela

Em 23/12/2026, a sombra de vários objetos apareceu ao lado deles: `pos=(1.8, 4)` coloca o x em 180% do contêiner. No Ren'Py, `float` em posição é fração; use `int` ou `absolute(1.8)`.

## `blur` corta reto na borda do desenho

Em 23/12/2026, sombras desfocadas terminavam numa linha reta. O desfoque não passa da caixa do displayable: ponha folga em volta, num `Fixed` maior, antes de aplicar `blur` (ver `objeto_apoiado`).

## O mesmo fundo 3:2 cai em alturas diferentes na tela

Em 23/12/2026, os objetos da galeria ficaram 100 px acima do lugar. `bg_cobrir` corta no centro, `fit="cover"` dentro de tela alinha no topo e o mesmo `fit="cover"` em `scene` alinha embaixo. Meça a posição numa captura do lugar onde o objeto aparece.

## Conferir uma variante do fundo não vale pelas outras

Em 23/12/2026, objetos aprovados de dia foram reprovados pelo dono à noite. Meça a base contra o contorno do tampo e olhe todas as horas, a chuva e os estados depois das escolhas: `tools/test_tampos.py` faz a medida e falha se surgir um fundo não conferido.

## Imagem recortada pelo motor derruba o jogo no desenho por software

Em 23 e 24/12/2026, partidas caíram com 0xc0000005 em `librenpython.dll` (`0x59b834`). Sem placa de vídeo utilizável, o Ren'Py desenha por software e, ao reduzir ou girar uma imagem, lê uma linha além do fim dela. A primeira correção só desligou o recorte automático e não bastou: o celular do aviso do HUD, inteiro e girado, derrubava a abertura em toda partida com `--safe-mode`. As superfícies que o motor cria já têm margem de 2 px; `game/options.rpy` dá a mesma margem às texturas carregadas (teste `desenho_software`). Para reproduzir, rode com `--safe-mode`; `RENPY_RENDERER=sw` não serve, porque a 8.5.3 ignora o valor e usa `gl2`. Ao validar uma versão, faça ao menos uma partida automática com `--safe-mode`.

## Fala reescrita precisa guardar o `id` da tradução

Em 23/12/2026, 25 blocos em inglês ficaram sem fala depois que o texto em português mudou, porque o identificador vem do texto. Ao reescrever uma fala que já tem bloco em `game/tl/english`, ponha `id <identificador antigo>` no fim da linha. `documentos_estudos` acusa em três cenas; para ver todas, compare `language_translates` com `default_translates` no motor.

## Captura com o mesmo nome em casos diferentes

Em 24/12/2026, `sopa_com_e_sem_joice` gravava a mesma imagem em casos parametrizados diferentes. O segundo caso era comparado com a foto do primeiro e falhava, ou a apagava quando a suíte rodava com `--overwrite-screenshots`. Ponha no nome tudo o que muda a imagem: cada parâmetro do caso e a hora.

## Os testes de `tools/audio` rodam à parte, com outro Python

Em 24/12/2026, os fundos do ponto de ônibus entraram sem ligação em `game/data/audio_local.json`. O som tocava, porque `RW_AUDIO_PLANOS` em `game/ui/styles/cenas_saude.rpy` emprestava o da rua, e só `tools/audio/test_bindings.py` acusou. `python -m unittest discover -s tools` não entra nessa pasta, e o Python comum não tem `soundfile` nem `pyloudnorm`. Rode também `X:/audio-local/repos/chatterbox/.venv/Scripts/python.exe -m unittest discover -s tools/audio`.

## O controle ligado ao PC também mexe nas janelas de teste

Em 24/12/2026, quatro suítes falharam enquanto outro jogo era jogado na mesma máquina: umas pararam na tela de carregar, outras no modo que esconde a janela. O Ren'Py inicia todo controle conectado, e o botão apertado no outro jogo chegava aos testes. `game/tests/global.rpy` agora bloqueia os controles com o comando `test` e no autopiloto. O mesmo trecho ignora os avisos de foco da janela: a cada foco perdido, o motor soltava o botão que o teste estava clicando, e menus ficavam sem resposta. Quando a falha citar `screen_load_save.rpym` ou `00keymap.rpy` sem o teste ter aberto essas telas, procure `controller:` no `log.txt` antes de culpar a cena.

## Pose gerada pode sair com mão a mais

Em 27/12/2026, o dono achou a Valéria com três mãos nas três poses sentadas (`co_mentora/mesa_*.png`), já dentro do jogo. Conferir só a cena não basta: depois de gerar poses, monte folhas com todas lado a lado e conte mãos e braços. Para corrigir, edite só o trecho errado e cole sobre o original, sem mexer no rosto nem no canal alfa, senão o piscar e a boca desalinham.

## Proposta sem contexto não se aprova

Em 28/12/2026, o dono não entendeu as imagens de "como poderia ser" da varredura do jogo: o "hoje" e a proposta mostravam cenas diferentes, sem rota, semana nem quem era a pessoa. Toda proposta visual mostra o mesmo assunto antes e depois, diz onde e com quem, e segue a escolha do quadro anterior. Antes de entregar, peça a um leitor que nunca viu o material para contar de volta o que entendeu; foi assim que apareceram os quadros que ainda confundiam.

## Shader próprio: uma variável por linha

Em 29/12/2026, `renpy.register_shader` recusou `variables` com várias declarações na mesma linha ("Spurious tokens after the name"). No Ren'Py 8.5.3, escreva um `uniform`, `attribute` ou `varying` por linha. Com isso, o efeito de vento com máscara rodou a 60 quadros por segundo no gl2, fora do jogo. Exemplo: [prova de vento](evolucao-2026-12-28/achados/rodada-4/prova-vento-renpy.rpy.txt). Falta testar na web e em computador fraco.

## Voz de referência brasileira não garante sotaque brasileiro

Em 29/12/2026, o dono ouviu sotaque de Portugal nas falas geradas com o Qwen3-TTS, embora as referências do elenco fossem brasileiras. A medida por fonemas confirmou: vogais mantidas em 0,87 nas falas, perto de 1 nas referências e 0,79 num controle de Portugal. Com as mesmas referências, o Chatterbox Multilingual pt-BR deu 0,99 e ficou mais parecido com cada voz. Antes de gerar falas em volume, meça o sotaque com controles pt-BR e pt-PT (`docs/evolucao-2026-12-28/achados/rodada-5/ferramentas/sotaque.py`) e peça uma escuta.

## Queda de luz pode deixar downloads com conteúdo zerado

Em 29/12/2026, o PC reiniciou durante um download. O cache do Hugging Face dava os arquivos como completos, com o tamanho certo, mas alguns tinham só bytes nulos. O sintoma foi "source code string cannot contain null bytes". Depois de uma queda, confira os arquivos pelo hash publicado e baixe de novo só os que não batem.

## Protótipo embutido precisa ser testado na página final

Em 29/12/2026, um protótipo correto quando aberto sozinho ficou espremido na página de propostas, porque usava `main` e `section` e herdou margens da página. A primeira comparação de capturas deu "0 diferentes" porque as duas já tinham o defeito. Use classes próprias no protótipo, teste dentro da página que vai para o dono e confirme que o teste acusa o defeito quando ele é recolocado.

## Leia as instruções do modelo de voz antes de dirigir a fala

Em 29/12/2026, as falas geradas no Higgs Audio v3 saíram lentas e picotadas. Havia uma marca de pausa entre quase todas as frases, e cada uma vale meio segundo ou mais. Além disso, uma marca de emoção no meio apagava a velocidade e a expressividade pedidas no começo, porque o grupo novo substitui o anterior inteiro. Parte do problema era o texto, com frases curtas cortadas por ponto. Leia a documentação do fabricante, repita o conjunto de marcas quando mudar a emoção e escreva a fala para ser dita. Gerar as cinco tentativas em um lote foi várias vezes mais rápido do que uma por vez. Detalhes em [voz da rodada 7](evolucao-2026-12-28/achados/rodada-7/voz.md).

## Dois modelos de voz não cabem juntos na placa de 16 GB

Em 29/12/2026, o Higgs (cerca de 10 GB) e o VoxCPM2 (cerca de 8 GB) rodaram ao mesmo tempo. A memória da placa encheu e os dois ficaram parados, sem mensagem de erro. Rode um de cada vez. Medir com o Whisper ao mesmo tempo que um deles funcionou.

## Guarde no repositório a gravação usada como referência de voz

Em 29/12/2026, as referências da versão H, aprovada pelo dono, estavam só na pasta temporária e foram apagadas na limpeza. Deu para continuar usando os próprios mp3 da H. Referência de voz nova vai para `vozes/rodada-N/referencias/` antes de limpar.

## Meça a idade da voz, não só a semelhança

Em 29/12/2026, o dono recusou três vozes da Vó porque não soavam idosas. Um modelo que estima idade dava 27, 40 e 45 anos a elas, e a terceira soava masculina. As novas foram escolhidas entre trinta por essa medida, mais voz feminina e palavras certas. A estimativa serve para comparar candidatas, não para provar idade. Script: `docs/evolucao-2026-12-28/achados/rodada-8/ferramentas/mede8.py`.

## Alongar letras não dá ênfase na voz

Em 29/12/2026, "Éééégua" e "Huuum" fizeram o Higgs errar a palavra nas oito tentativas. O que funcionou foi `<|style:shouting|>` só no trecho de impacto, com ponto de exclamação, e outro grupo de marcas para o resto da frase.

## Cada pessoa tem uma gravação de referência só

Em 29/12/2026, o dono ouviu duas falas do Edson e achou que eram pessoas diferentes. Cada fala da rodada 8 partia de uma referência diferente (a gravação do elenco, uma tomada aprovada, outra tomada). Toda fala de uma pessoa sai da mesma matriz, guardada em `docs/vozes/matrizes/`. A matriz sozinha não bastou: com `elation` as duas falas seguiam em 0,896 de semelhança; com `amusement` foram a 0,945. Para medir a constância, compare áudios com o mesmo tratamento: o filtro de telefone sozinho derruba a semelhança.

## Descreva a voz a partir da ficha, sem inventar biografia

Em 29/12/2026, sete descrições de voz contradiziam os personagens: Dora virou professora aposentada e trêmula, Seu Ivo virou resmungão, e os três da Copa trocaram de tom entre si. O dono pediu a conferência, e sete vozes foram refeitas. Antes de gerar, abra `docs/personagens.md` e a ficha, copie de lá e marque como parâmetro de som o que for escolha sua. Profissão, luto e temperamento não se deduzem do papel na cena.

## Três VoxCPM2 na mesma placa ficam mais lentos que um

Em 29/12/2026, dois processos do VoxCPM2 ocuparam 13 a 14 GB dos 16 e andaram bem. O terceiro encheu a placa, e todos ficaram cerca de dez vezes mais lentos. No máximo dois.

## Escreva para o ouvido só no texto enviado à voz

Em 29/12/2026, o dono ouviu falas engessadas quando havia muitas vírgulas ou um termo curto entre vírgulas. A tela pode manter a pontuação da escrita. O texto que vai para o gerador passa por `docs/vozes/fala.py`, que troca só a pontuação e confere que nenhuma palavra mudou. Cuidado com "Espera, não" e com enumerações: tirar a vírgula dali muda o sentido. Os casos estão em `docs/vozes/testes.py`.

## Exclamação e pergunta sem emoção saem monótonas

Em 29/12/2026, tirei todas as marcas de emoção do Higgs porque a melodia média abria mais sem elas. O dono ouviu exclamações e perguntas monótonas e preferiu a versão anterior. A medida premiava variação e queda no fim, não ânimo. Agora toda frase com `!` ou `?` leva emoção no começo dela, como manda o guia oficial, e o `gera.py` recusa a que vier sem. As regras estão em `docs/vozes/diretrizes-higgs.md`, e os casos, em `docs/vozes/testes.py`.

**Regra prática:** antes de adotar uma medida nova, confira se ela dá nota maior ao que o dono já preferiu. Se contrariar o ouvido dele, a medida está errada.

## Crie a pasta de trabalho sem a mídia de docs

Em 29/12/2026, três `worker-start` do Orca com pasta nova falharam no limite de 180 segundos, porque o repositório tem 6 GB e 4 GB são imagens em `docs/`. Crie com `git worktree add --no-checkout`, use `git sparse-checkout` para deixar de fora `docs/arte`, `docs/catalogo`, `docs/validacao` e `docs/reviews`, faça o checkout e só então chame o worker com `--worktree path:<pasta>`. Leva segundos.

## Depois de uma queda de luz, prove que o worker morreu antes de recomeçar

Em 29/12/2026, o Orca mostrou os workers como `restart_offered` e não reabriu nenhum por mensagem. `worker-stop` devolveu `stop_unknown`. O caminho que funcionou: comparar a hora do boot com os processos vivos, conferir os arquivos não salvos, usar `worker-abandon` e recomeçar a mesma tarefa com `--retry-of` na mesma pasta, contando ao agente o que já estava feito. Peça commits ao fechar cada parte e grave áudio em lotes pequenos: o `gera.py` só publica no fim do lote.

## Confira cada tag no vocabulário do modelo que roda aqui

Em 29/12/2026, `<|reset|>` estava na página oficial de tags do Higgs, mas só vale na versão 3.1. O modelo local não a conhece e falou "reset" no meio da fala. A conferência de palavras pegou parte dos casos, não todos. Agora o `docs/vozes/hig.py` compara as tags com o vocabulário e para antes de gerar. Na nossa versão, a tag vale só para a própria frase, então a frase comum vai sem nenhuma.

## Meça como cada frase termina, não só o áudio inteiro

Em 29/12/2026, as falas marcadas como "Entonação ruim" tinham passado por todas as conferências. A nota olhava semelhança, palavras e variação geral, e nenhuma medida dizia se a última frase descia. O corte de silêncio ainda comia até um quarto de segundo da última sílaba. `docs/vozes/mede.py` agora mede cada frase e preserva a cauda.

## Confira pelo som qual voz a pessoa escolheu

Em 29/12/2026, o dono escolheu a "Terceira" voz do Joseph. A gravação guardada como `joseph-3-3` era a segunda opção da página: o número do arquivo é o da descrição, não o da ordem mostrada. A comparação das ondas do MP3 com cada gravação deu 0,997 com `joseph-2-5`. Antes de trocar uma voz, ligue o que a pessoa ouviu ao arquivo de origem, por som ou pelo recibo, nunca pelo número.

## Ao resumir um item aprovado, leve o detalhe que dá sentido a ele

Na auditoria de 29/12/2026, o plano dizia que a ficha da Saúde "retoma o rascunho com os dados digitados". Na cena aprovada, a última resposta volta cortada, e um rascunho perfeito apagaria o motivo dela. O mesmo resumo tirou a voz da versão web. Copie para o plano o que faria a entrega ser recusada e ligue o esboço aprovado.

## Recurso do SDK que não vai no pacote

Em 30/12/2026, os letreiros usavam a Quicksand de `_theme_awt`, do SDK. Vinte suítes passaram, mas o pacote do Windows parou com `Could not find font`, porque `gui.init` deixa os temas antigos fora da distribuição. Copie para `game/` a fonte ou imagem que o jogo usa, com a licença, e teste que o arquivo existe ali. Mudança em fonte ou recurso compartilhado precisa abrir ao menos uma cena no pacote gerado, não só no SDK.

## Esconder a interface sem mexer em variável salva

Em 30/12/2026, a câmera punha `quick_menu`, `show_clock` e `inventory_enabled` em `False` enquanto estava aberta. Se outra tela tinha chamado `retain_after_load` na mesma fala, o save feito ali guardava os valores desligados, e a barra, o relógio e a mochila não voltavam. Treze testes passaram sem ver isso. Tela temporária esconde a interface por condição própria, e o teste salva e carrega com ela aberta, depois de `retain_after_load`. Prova em `rev-2f.md`, item 1, nas provas da evolução.

## Espera em Git Bash que ocupa o processador

Em 30/12/2026, a fila de testes da evolução chamava `find` e `cat` para cada senha a cada dois segundos. Com quatorze esperas, foram mais de mil processos novos em doze segundos, e o processador marcava 100% com os testes usando cerca de 20%. No Windows, abrir processo é caro: laço de espera em bash usa comandos internos (`read`, `kill -0`, `[ -d ]`) e deixa a limpeza com programa externo para uma vez por minuto.

## Suíte parada sem a placa de vídeo

Em 30/12/2026, `planos_startup` ficou 84 minutos no primeiro teste e segurou uma das quatro vagas da fila. O `log.txt` da cópia terminava em `Initializing sw renderer`: o jogo tinha aberto sem a placa de vídeo. Quando uma suíte não avança, leia esse arquivo antes de esperar mais. Encerre só o processo conferido pelo número e pela linha de comando, e repita com limite de tempo. O estouro é falha a investigar, não aprovação.

## Teste de git com GIT_DIR gravou no repositório de verdade

Em 30/12/2026, um teste que cria repositórios temporários (`test_full_catalog`) rodou numa cópia com `GIT_DIR` apontando para o repositório compartilhado. Por 40 segundos, `core.worktree` apontou para a cópia, e uma branch recebeu o commit "Fixture". Nada se perdeu; a conferência usou reflogs, configuração e `git fsck`. Não defina `GIT_DIR` nem `GIT_WORK_TREE` em testes. Rode esse teste em um clone ou na pasta principal.

## Suíte que compara capturas com as de outra rodada

Em 30/12/2026, `seis_pontos_espaciais` acusou 18 falhas depois de os cenários melhorarem. As fotos iam para uma pasta fixa, e o Ren'Py compara cada captura com o arquivo que já existe lá. Use `rw_insp.cap(nome, maior)` e defina `RW_INSPECAO_DIR` numa pasta nova por rodada. Corrigido em `b6c733f5`, também em `audio_cenarios` e `cgs`.

## Duas funções com o mesmo nome em arquivos diferentes

Em 30/12/2026, `foto_titulo` da câmera apagou a função da foto da equipe, e o jogo caía no fim da cena da semana 8. O recorte do Ateliê tinha o mesmo defeito, com `atelie_corte`. O motor fica com a última definição e não avisa; o lint passa. As suítes da junção não cobriam a cena atingida. `tools/test_nomes_unicos.py` agora acusa o caso. Rode-o antes de cada junção.

## Suítes em paralelo na mesma cópia dividem `game/saves`

Em 30/12/2026, `campeonato` e `favores_portas` caíram com erro de arquivo, e `g1_planos` leu a preferência que `evo_luz` deixou. As três passaram depois. Antes de rodar em paralelo, ponha um arquivo vazio chamado `saves` dentro de `game/` da cópia: o motor desiste dessa pasta e cada suíte fica só com o próprio `--savedir`.

## Teste só de teclado que perde o foco

Um caso de `evo_celular` falhou depois da junção da opção Só o texto, e a primeira suspeita foi a mudança. O mesmo caso falhava na versão sem ela. O registro do foco mostrou duas causas, as duas do ambiente de teste: o mouse de quem usa o PC, ao passar sobre a janela, tirava o foco posto por `renpy.set_focus`; e, sem um clique antes, a primeira tecla do teste sorteia uma posição e move o mouse. `rw_teste_sem_foco`, em `game/tests/global.rpy`, dá uma posição inicial ao mouse e ignora movimento que não veio do teste. Antes de culpar a mudança, rode o caso na versão sem ela. Use `suite::caso` para rodar um caso só.

## Imagem que guarda números, no pacote web

O pacote web regrava as imagens em WebP com perdas. Os mapas `beira_*.png` da água guardam medidas nos pixels, e a praia ganharia riscos verticais só no navegador. Toda imagem lida como dado entra em `keep_original`, em `tools/build-itch-web.py`, com um caso em `tools/test_build_itch_web.py`.

## Dica de um botão lida por outra tela

Em 31/12/2026, no jogo do robô, passar o mouse num botão derrubava o jogo. O botão usa `tooltip` com um par de valores, e a mochila lia `GetTooltip()` sem dizer de qual tela, tentando escrever o par como texto. Use sempre `GetTooltip("nome_da_tela")`. O teste próprio do robô não pegava porque começava sem a mochila; `evo_robo::com_a_mochila` cobre o caso.

## Favor novo fica fora da suíte de percursos

`revisao_percursos` joga os favores pela campanha, mas só os que estão em `GRUPOS`. O favor do robô entrou sem isso e foi a lista de faltantes, no fim da suíte, que acusou. Todo favor novo entra em `GRUPOS` e num caso de `casos_complementares`. A suíte precisa de `RW_COBERTURA_DIR`; `joice_celular_fotos` precisa de `RW_JC_FOTOS`; `cgs_final` só roda com `RW_CGS_FINAL=1`.

## Ilustração some quando a cena entra em outro label

Em 31/12/2026, a ilustração do pitch e a da prova da Helena sumiam no meio. Entrar num label fecha a ilustração aberta. Entre `cg_mostrar` e `cg_retirar` não pode haver `call` nem `jump`; `tools/test_cgs.py` confere todo o `game/story`.

## Tarefa interrompida não é pedido para parar

Em 30/12/2026 a gravação das vozes apareceu como interrompida pelo usuário. Ela não foi religada, e os registros passaram a dizer "parada a pedido dele", o que ele nunca escreveu. Ele descobriu no dia seguinte. Anote o que aconteceu com as palavras certas, pergunte de forma direta se pode religar e não transforme um aviso do sistema em decisão do dono.

## Voz que passa na medida pode soar robotizada

Em 31/12/2026, o dono ouviu a entrevista da Bia gravada em lote e achou a voz robotizada, pior que as amostras que ele já tinha aprovado. Dos 72 trechos, 49 foram ao gerador sem emoção, e “Égua! Eu achei…” virou “Égua, eu achei…”. O programa aceitava isso e dava nota máxima às frases neutras. Tom e energia medidos eram quase iguais aos das versões aprovadas. Escreva a fala enviada para o ouvido, com direção em toda frase, interjeição solta e exclamação onde há reação. Antes de gravar em volume, ponha uma cena curta para o dono ouvir ao lado da última versão aprovada. A voz do Samuel que ele achou abafada tinha 10 dB a menos de agudos que a escolhida: isso dá para medir. Regras em [diretrizes-higgs.md](vozes/diretrizes-higgs.md).

## Cena com escolha nova pode ficar mais curta

Em 31/12/2026, as cenas do tempo livre da Startup ganharam escolhas, o arquivo cresceu de 84 para 115 falas numa das semanas e a conta parecia boa. Quem joga, porém, lia de 10% a 37% menos: cada pessoa vê só uma alternativa, e as respostas tinham virado frases de três palavras. Contar falas do arquivo não mostra isso. Antes de juntar, rode `python tools/palavras_por_cena.py main <branch> game/story` e devolva a cena que encolheu.

## Vários lotes de teste ao mesmo tempo travam a fila

Em 31/12/2026, sete lotes de junção passavam à frente da fila comum e cada um repetia suítes do anterior. As outras frentes ficaram mais de uma hora sem rodar nada. Quando uma versão nova contém as anteriores, pare os lotes antigos, guarde o que já passou e rode só o que falta, uma vez, na versão nova. Deixe duas vagas para a fila comum (`VAGAS="6 5 4 3"`).

## Referência de voz animada demais muda a pessoa

Em 31/12/2026, 49 pessoas ganharam uma gravação de referência com emoção. Seis não passaram e sete passaram com o tom muito acima da voz aprovada: o Heitor, que é calmo, foi de 146 para 201 Hz. As emoções `surprise` e `elation`, com `!!`, empurram a voz para o agudo, e a faixa de tom do elenco é larga porque vale para as falas da cena.

**Regra prática:** na gravação de referência, use a emoção do temperamento da pessoa e aceite só até 3,5 semitons de distância do centro da faixa dela. Confira o tom de cada uma antes de trocar a matriz. Está em [vozes](vozes/README.md).

## Matriz de voz com tom médio certo pode ter gritos

Em 31/12/2026, as sete falas do Sérgio foram recusadas por tom e semelhança. A mediana da matriz dele era boa (94 Hz), mas um décimo dela passava de 419 Hz, e toda fala copiava o grito.

**Regra prática:** ao aceitar uma matriz, confira também o percentil 90 do tom: acima de 1,8 vez a mediana, recuse. Se quase todas as falas de uma pessoa são recusadas, meça a matriz antes de mexer nas falas.

## Fala recusada não é refeita sozinha

Em 31/12/2026, o `gera.py` pulava as falas em "revisar" porque o recibo tinha a mesma chave. Para gravar de novo sem mudar a direção, mova o WAV e o recibo para fora da pasta de saída. Mudar trecho, emoção ou matriz muda a chave e já basta.

## Aviso que aparece por cima da viagem

Em 31/12/2026, o aviso "Jogo salvo" cobria a dica de pular durante o trajeto no mapa. A captura do teste mostrou o que parecia só um teste velho. O aviso agora espera a tela `im_transicao` sair (`93847038`, caso `movimento_reduzido_trajeto_estatico`).

**Regra prática:** aviso rápido novo precisa esperar as telas de transição. Antes de culpar o teste, abra a captura da falha.

## `_()` com `.format()` não traduz

`_("{x} (Esc)").format(x=y)` só marca o texto para extração: o botão fica em português mesmo com a tradução pronta. Use `__("{x} (Esc)").format(x=__(y))`. A releitura de 31/12/2026 achou 136 casos.

## Trocar a letra do jogo não troca só a letra do jogo

Em 31/12/2026, a letra nova das falas entrou também em botões do celular, do notebook e do sistema antigo, porque os estilos herdam uns dos outros. A busca por nome de fonte não via isso. A guarda `tools/test_regra_de_tela.py` agora segue a herança; ela achou 50 casos na versão que parecia pronta.
- 01/01/2027 | Sombreadores | `pow(x, 2.0)` com x negativo desenhava certo nesta placa e não é definido em GLSL: em outra placa ou no navegador pode virar mancha. Seis efeitos tinham isso | Para o quadrado de um número com sinal, use `x * x`. `tools/test_sombreadores.py` confere.
- 01/01/2027 | Medida de movimento | 39 quadros de viagem estavam parados e 24 lugares passavam no teste com variação que ninguém vê | O teste precisa exigir variação visível e percorrer tudo que o sorteio pode trazer, não só os fundos das cenas.
- 01/01/2027 | Suítes antigas | Quatro falhas em 80 suítes eram do próprio teste: pasta de fotos não informada (`RW_EV_DIR`, `RW_SONIA_CAPTURAS`), caso parado numa bancada nova e suíte que depende do save de outra (`revisao_apoio_salvar` antes de `revisao_apoio_novo_processo`) | Antes de tratar como defeito, procurar no arquivo da suíte a variável pedida e a suíte que cria o save.
- 01/01/2027 | Medir animação com `periodic_callbacks` | Uma foto da tela por chamada, com a máquina cheia, ocupava o tempo todo e a animação aparecia parada por 29 s | Deixar livre, depois de cada foto, o tempo que ela gastou, e medir por ciclos completos em vez de janela fixa (`game/tests/evo_alerta.rpy`).
- 01/01/2027 | Imagem solta sobre a cena | Três telas do GranaGo e do SGC foram corrigidas e salvas sem a transparência, e uma faixa escura apareceu em volta dos celulares. Lint, suítes e partidas passaram. | Ao regravar uma imagem com recorte, conferir o canal alfa contra a versão anterior. `tools/test_artefatos_transparentes.py` cobre as telas soltas.
- 01/01/2027 | Bateria de testes | Uma lista passada por caminho relativo não foi achada depois do `cd`; só o lint rodou e a saída foi 0. | Conferir quantos itens rodaram, não só a saída. `bateria.sh` recusa lista ausente ou vazia.
- 01/01/2027 | Céu e relógio | A viagem escolhia a fachada pela hora da chegada e a cena adiantava o relógio logo depois, sem trocar o fundo. | Quem adianta a hora com um lugar na tela refaz o fundo. `retornos_continuidade::fachada_anoitece_com_o_relogio` cobre a Saúde.
- 01/01/2027 | Download no navegador | A conexão caía no meio do `game.zip` e o jogo não abria; na retomada, pedaços de versões diferentes podiam se misturar | Retomar por faixa e só juntar pedaços da mesma versão (`tools/web_retoma.py`, `tools/test_build_itch_web.py`)
- 01/01/2027 | Código que só roda no toque | A ligação travava no celular e a bateria de computador passava inteira | Mudança em tela também roda com `RW_CELULAR=1` e `RENPY_VARIANT="phone small touch mobile web"` (`game/tests/modo_celular.rpy`)
- 01/01/2027 | `parameter` de testcase | Uma lista vinda de `define` funcionava com `.rpyc` antigo e dava `NameError` em compilação limpa | O motor lê o parâmetro antes dos `define`: escrever a lista no próprio teste e conferir a contagem com uma asserção (`game/tests/celular_pe.rpy`)
- 01/01/2027 | Teste que passa e não fecha | `celular_pe` terminava com as Preferências abertas; o motor de testes girava para sempre ocupando um núcleo, e o resumo só recebia a linha quando alguém encerrava o processo | Fechar menus no fim do caso. Diante de processo preso, ver a pilha com `faulthandler.dump_traceback_later` antes de culpar o jogo; fora dos testes, sair com a tela aberta funciona
- 01/01/2027 | Medida com o processador cheio | `evo_alerta` reprovou a suavidade da luz com 35 a 44 quadros em 9 s e passou com 84 a 94, sem mudança na cena | Medida por quadro roda com a máquina folgada; comparar o número de quadros das duas execuções antes de mexer no efeito
- 01/01/2027 | Tarefa em fundo encerrada | O `bash` e o jogo que ela abriu continuavam vivos, segurando vaga e pasta | Depois de parar a tarefa, conferir os processos pelo caminho da pasta e encerrar só os do próprio trabalho
- 31/12/2026 | Movimento de cena | A câmera 2.5D trocava o móvel e o fundo por `Image(...)` e apagava luz, vapor e folha; o teste só media sem câmera, e as partidas automáticas rodam com as transições desligadas | Fundo, móvel e frente entram com `rw_vivo(...)`. Efeito só conta como pronto depois de medido com a câmera ligada (`evo_cenas::a_camera_nao_apaga_o_movimento`) e com a foto conferida: uma medição feita no lugar errado dá zero e parece defeito
- 31/12/2026 | Publicação de vozes | Os áudios do Papo têm o caminho no roteiro, não no `voz_cena.json`, e o `publica.py` os ignorava sem erro | Quem leva arquivo ao jogo conta também o que o roteiro cita e ainda não existe
- 31/12/2026 | Movimento de cena | Os testes mediam a chegada ao lugar, que se mexia; o clique seguinte punha a imagem parada por cima e ninguém viu | Medir todo lugar também depois do segundo clique, na segunda visita da mesma hora e depois de carregar
- 31/12/2026 | Letra nova | Trocar a letra mudou onde as linhas quebram, e três respostas certas ficaram sozinhas no tamanho | Depois de mudar letra ou tamanho, rodar `evo_saude::leitura_tela` e as iguais das outras rotas
- 31/12/2026 | Nome do fundo | Fundo mostrado com `what=` ou `scene expression ... as bg` fica sem nome, e toda regra que pergunta o lugar falha calada | Mostrar sempre com o nome cadastrado; conferir fala a fala com o jogo rodando, não só no código
- 31/12/2026 | Voto que "começa por" alguns lugares | A luz na roupa entrou nas seis cenas do exemplo e foi marcada como pronta | Marcar como parcial até cobrir todos os lugares, com a lista do que falta
- 31/12/2026 | Resposta de pergunta de leitura | Alongar uma resposta errada para igualar as linhas na tela quebrou a regra de tamanho do texto (máximo 1,35 vez a menor) | Ao mexer numa opção, rodar as duas: `tools.test_leitura_<rota>` e `evo_<rota>::leitura_tela`
- 01/01/2027 | Teste de fonte | O Ren'Py refaz o objeto da fonte a cada começo de jogo; comparar com `!=` acusou 14 falhas falsas no notebook | Comparar o conteúdo (`FontGroup.map`), como em `evo_notebook.letras_fora`
- 01/01/2027 | Vento por máscara | A área do vento entrava em prédio, viga, fio e vidro: eles entortavam, e a janela apagada era redesenhada acesa | A máscara termina na borda do pano ou da folha; conferir cada recorte ampliado com o vento no máximo
- 01/01/2027 | Testes com o computador cheio | O Ren'Py acusou “Possible infinite loop” em duas suítes que passavam sozinhas. A checagem é por tempo: 10 segundos sem desenhar a tela, em `renpy/execution.py` | Antes de procurar laço no jogo, ver se a máquina estava cheia. Os testes agora têm um minuto, em `game/tests/global.rpy`
- 01/01/2027 | Imagem nova de cenário | `startup_terraco_poente` entrou com luz, sombra e planos, mas sem linha em `audio_local.json`, e ficou sem o som do lugar | Imagem de cenário nova entra em todos os registros; `tools.audio.test_bindings` acusa a falta e roda a cada junção
- 01/01/2027 | Testes do Ren'Py | Suíte marcada como FAILED com todos os casos aprovados: o `teardown` devolvia `_test.timeout` a 5 s e a saída do jogo estourava com a máquina cheia | Ler o resumo até o fim (`Test hooks`) antes de culpar um caso. No `teardown`, devolver 45 s, o prazo comum de `game/tests/global.rpy`.
- 01/01/2027 | Gravação de voz | Falas da Vó ao telefone recusadas seis vezes: em `surprise` o tom dela passa de 380 Hz, fora da faixa de 135 a 260 | Antes de regravar, ler as medidas do recibo. Tom alto pede outra emoção; palavra trocada pede outro texto. Repetir igual dá a mesma recusa.
- 01/01/2027 | suítes divididas em partes | `RW_PARTE` foi ignorada e rodaram os 254 lugares: o motor resolve `parameter` ao compilar e o lint já tinha deixado a lista inteira no `.rpyc` | dar a cada parte a sua cópia por links e refazer só o `.rpyc` da suíte (`ferramentas/junta6.sh`); conferir o número de casos no resumo, não só o PASSED
- 01/01/2027 | lugar vivo na história e parado no mapa | `im_mostrar_local` mostrava o largo da ladeira pelo nome, na composição parada | medir o movimento também na chegada pelo mapa e no painel do lugar, não só na cena da história
- 01/01/2027 | grafia falada dos nomes no Higgs | trocar "Daiâna" por "Daiana" no lote quebra o contrato de `tools/voz_cena.py` | mudar emoção ou pontuação; a grafia falada vem da tabela de `voz_cena.py`
- 01/01/2027 | comparação de fotos em cenário vivo | 25 casos de `camera25d` passaram a falhar quando o escritório ganhou vento e nuvem | prender o relógio com `rw_movimento_pausar("teste", 12.0)` dentro do palco do teste; sem animações, usar outra foto de referência
- 01/01/2027 | pessoa posta em cena por Python | `renpy.show` não passa pela luz do lugar, pelo destaque de quem fala nem pela respiração | usar `config.show`; no teste, reconhecer gente pelo arquivo do desenho, não pelo filtro que se quer conferir
- 01/01/2027 | legenda de filme | a página dizia que a árvore do casarão se mexia, e a medição do filme mostrou que não | medir onde o quadro muda antes de escrever o que mudou
- 01/01/2027 | fundo posto por Python depois de `scene black` | a imagem preta continua na lista de camadas, e a sombra do piso foi desenhada atrás dela e do fundo | limpar com `scene` vazio antes de `gente_calcada` ou `renpy.show` de fundo; conferir a ordem com `renpy.get_showing_tags("master", sort=True)`
- 01/01/2027 | Partidas automáticas | primeira e última opção nunca visitaram a ajuda ao Mateus na praça; uma partida sorteada achou a pessoa sem luz na primeira vez | inclua partidas com escolhas sorteadas (`aleatorio:<semente>`) na prova final, e guarde a semente que achou o defeito
- 01/01/2027 | Tabela de luz dos lugares | a linha dizia "ninguém em cena" e a agenda do mapa punha gente ali em cinco semanas | confira a afirmação contra a agenda (`ROUTES[...]["intermissoes"]`) por teste, não por leitura
- 01/01/2027 | Câmera 2.5D com peça na frente | os testes mediam movimento e passavam; a pintura atrás da árvore tinha um risco que só se via com a câmera deslocada | fotografe cada lugar nos dois extremos dos movimentos que a história usa e olhe a borda da peça da frente
- 31/12/2026 | Transcrição de voz | Em 35 de 49 recusas, o conferidor estranhou grafias como “avó” por “vó” | Conferir o áudio e tratar equivalências confirmadas em `docs/vozes/mede.py` antes de regravar (`b5fa8539`)
- 01/01/2027 | Objeto próximo sem transição | A troca atrasada da camada da frente apagava as flores da feira na primeira fala | Em `objeto_foco`, acertar a camada antes de pôr o objeto e testar vindo de outro lugar com primeiro plano (`evo_objetos::feira`, `d08df2e2b`)
- 01/01/2027 | Posição dos efeitos | O vapor apareceu fora da xícara em dez fundos | Conferir um recorte da cena em cada ponto de aplicação antes de estender o efeito a outros fundos (auditoria dos interiores, lote 2)
- 01/01/2027 | Movimento desligado | O monitor ficava apagado e a xícara parecia vazia | Manter o conteúdo na imagem parada e conferir a cena com e sem movimento, inclusive na volta (`vida_lugares`)
- 01/01/2027 | Onde eu parei | Ao carregar, a pilha e os registros ainda podiam mostrar o passo anterior | Gravar a história com `retomada_contexto()` e comparar o resumo antes e depois de carregar (237 saves na terceira revisão da retomada)
- 01/01/2027 | Janelas de teste | Jogos em paralelo disputam a tela e o processador com quem usa o computador | Passar pelo `vez.sh`, que usa `lanca.py` para abrir no Desktop 1, e respeitar a fila e o limite de jogos em vigor
- 01/01/2027 | Movimento na janela | A medição da cena inteira deixou passar 63 interiores com a árvore quase parada | Medir só dentro do vão da janela, sem parede nem moldura (auditoria, `pedidos/janelas-restantes.txt`)
- 01/01/2027 | Contorno no Aterro | No lote 60, `camera_na_borda` contou pássaros na faixa medida e havia um defeito real em outro canto | Ver a faixa ampliada e testar o contorno contra a pintura antiga e a corrigida com as aves presentes (`24bc9b535`)
- 01/01/2027 | Folhas atrás da janela | O teste de movimento passava, mas a folha deslocada copiava a cor da moldura. O primeiro medidor acusava o filete creme da própria arte e escondia a diferença entre antes e depois | Em efeito com máscara, conferir a máscara também no ponto de onde a cor vem; provar o medidor na versão com defeito e na corrigida (`bainhas::caixilhos`)
- 01/01/2027 | Pacote web reaproveitado | O build parou com `KeyError` numa imagem que o pacote anterior já deixava de fora | Ao reaproveitar imagens de outro ZIP, aceitar só as ausências previstas na regra de exclusão (`tools.test_build_itch_web`)
- 01/01/2027 | Toque simulado no navegador | O teste tocou num ponto fixo, caiu no cartaz de uma vaga e acusou o portal, que funcionava | Achar o botão pelo foco antes de tocar e confirmar a tela seguinte (`tools/verificar-toque-web.cjs`)
- 01/01/2027 | Bateria com o processador cheio | `bainhas` reprovou duas vezes por passar de 45 s e a lista de prontos não mostrou; repetida com prazo maior, passou nos dois casos | Ler a situação de cada log, não só a contagem de prontos, e dar prazo próprio à conta feita em um quadro só (`vida_lugares`)
- 01/01/2027 | Página do itch.io | O pacote passou em todos os testes locais, mas na página o botão de tela cheia cobria o número da versão | Depois de publicar, fotografar o jogo dentro da página pública e olhar os quatro cantos (`provas/vivo-202`)
- 01/01/2027 | Espaço em disco | A pasta de trabalho do projeto passou de 270 GB com cópias do jogo por teste, capturas PNG aprovadas e limpeza deixada para o fim | Apagar a saída de cada frente ao integrá-la e respeitar o teto da regra global "Orçamento de disco"
- 01/01/2027 | Modelos de voz | O Higgs roda no ambiente da pasta `MOSS-TTS`; apagar pela aparência do nome teria parado a gravação | Antes de apagar ambiente ou modelo, conferir `python_motor` e `cache_hf` em `docs/vozes/elenco.json`
- 01/01/2027 | Objeto pequeno em cenário | A caneca do quarto era o ícone plano do portfólio e cobria a gaveta, fora do tampo | Objeto sobre fundo pintado pede arte com o ângulo e a luz do lugar e entra na medida de apoio (`tools/test_tampos.py`)
