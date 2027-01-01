# Interiores: foto final da Saúde, janelas com copa parada e saguão do elevador

Base `evo/junta`, ramo `evo/janelas`. Modelo pedido e usado: claude-opus-5-6, esforço high.

Entregue em `ec7d0b827` e juntado pela coordenação na `evo/junta` em `b9771cea2`.

## Conferência a olho dos recortes com vento no cadastro e sem programa que desloque a copa

| Lugar | O que a arte mostra atrás do vidro | Decisão |
|---|---|---|
| campus_sala_noite | buganvílias, folhas e canteiro em onze vidros | máscara |
| bandejao_universitario_noite e _ocupado | copa no vão da esquerda, palmeiras e árvore no da direita | máscara |
| cafe_esquina_noite | árvore no vidro da porta e na vitrine | máscara sem toldo, luminárias e poste |
| cozinha_risoto_noite | copas abaixo dos prédios em três vidros | máscara; o vão ia até o caixilho |
| favor_republica_cozinha_noite | o mesmo pátio | máscara |
| escritorio_noite_bancada | árvores em sete vidros | máscara; o vão pegava o teto |
| laboratorio_noite_ativo | copa em catorze vidros | máscara sem postes, tronco e prédio |
| quarto_noite_mesa | galho no alto à direita, arbusto à esquerda e três copas | máscara; o morro ao longe fica parado |
| demo_day_auditorio | copas em três colunas de vidro | máscara. Não estava na lista da auditoria: só o sol do piso andava |
| casarao_reuniao_quadro | nenhuma folha: é a porta para a sala de dentro | cadastro corrigido; o vão caía na parede acima da porta |

## Grupo A dos 63 (34 lugares), conferidos a olho um a um

| Lugar | Folha atrás do vidro | Máscara |
|---|---|---|
| favor_republica_cozinha; favor_cozinha_mesa_g3 e _noite | pátio da cozinha | republica; risoto |
| startup_coworking_manha, _tarde, _noite, _aberto | árvores nos vidros do fundo | coworking |
| startup_sala_vidro_noite; startup_coworking_mesa_tarde; startup_coworking_parede_tarde | idem, em cada plano | sala_vidro; coworking_mesa; coworking_parede |
| joice_casa_tarde, joice_casa_vela | galho perto e árvores do morro | joice_casa; o morro distante, as casas e o trinco parados |
| joice_chao_tarde; joice_tapete_tarde | árvores entre as casas | joice_chao; joice_tapete |
| joice_sofa_chuva, _chuva_noite, _apagao, _vela | idem, com chuva | joice_sofa, contorno à mão |
| casarao_reuniao_dia; casarao_reuniao_mesa | copas amarelas e galho na bandeira da janela | casarao_dia; casarao_mesa |
| cidade_casarao_escada_gente | árvore atrás do caixilho, com pessoa e planta na frente | casarao_escada |
| mostra_auditorio; mostra_palco | árvores abaixo da persiana | mostra; mostra_palco |
| favor_republica_porta e _noite | copas sob os prédios | republica_porta |
| atelie_livre_noite, _camisas_noite; atelie_mesa_noite; atelie_mesa_camisas_noite | árvore da praça | uma por desenho: as folhas mudam do dia para a noite |
| favor_mercado_atelie_noite | árvore da praça | mercado_atelie |
| favor_cine_foyer_noite | árvore da calçada | cine_foyer; as janelas acesas seguem piscando |
| favor_galeria_balcao e _noite | samambaias e planta do corredor | galeria_balcao |
| favor_galeria_artistas_g3_noite | árvores da rua e samambaias do corredor | galeria_artistas |

O dia correspondente (ateliê, mercado, cinema, galeria) já se mexia pela cor e passou para a mesma máscara, para o dia e a noite andarem igual.

## Dois casos que a primeira rodada da suíte acusou

- `casarao_reuniao_quadro`: a porta dá para outra sala, sem folha. O que varia ali é a claridade, devagar: 143,5 a 144,2 de média na região em 3 s. O caso do vento não servia. Ganhou caso próprio, `claridade_da_porta`.
- `parada_mostra_o_mesmo` na recepção: a média ficou 8,2 acima do limite 8 que eu tinha escolhido sem olhar o programa. A sombra de nuvem do `rw.plano` escurece até 5%, e a diferença medida é 5% nos três canais. O limite agora é 3 + 5% da média, mais apertado nos lugares escuros.

## Um terceiro ajuste, achado na sobreposição do movimento sobre a arte

`provas/encaixe/<lugar>.png` mostra em verde o que se desloca em cada janela. Nos lugares do grupo A, três máscaras estavam fora do lugar e foram corrigidas em 9d6123fe8:

- `favor_mercado_atelie` e `favor_cine_foyer` (dia e noite): usam `bg_cobrir`, que corta a arte no centro. Eu as tinha passado para a arte inteira junto com as que usam `fit="cover"`, e a folha caía cerca de 60 pontos abaixo.
- `startup_sala_vidro_noite`: a máscara passava do vidro e pegava o peitoril.

## Foto final da Saúde (5633e64cd)

`scene_21_avaliacao_final.rpy` mostrava a arte da recepção direto, fora do cadastro. Agora mostra o plano cadastrado, com o mesmo enquadramento, e ele segue vivo nas duas aproximações da câmera.

- Prova: pontos da janela que mudam em quatro momentos da cena, de 420. Antes [0, 0, 0, 0]; depois [274, 335, 274, 140].
- Imagens: `provas/foto_final_aproximacao1_antes.png` e `_depois.png`; `provas/foto_final_aproximacao2_antes.png` e `_depois.png`.
- Filme curto: `provas/foto_final_antes.mp4` e `provas/foto_final_depois.mp4`.

## Saguão do elevador (1867e441a)

A chegada do Corporativo e o almoço com Edson passam pelo mesmo plano, `transicao_elevador`, com copa, nuvens, reflexo, luz e som baixo de saguão (`cine_foyer.ogg`, já existente no jogo).

- Prova: antes, nos dois pontos, nenhum plano vivo e o som de `casa.ogg` continuava. Depois, `cine_foyer.ogg` e o plano vivo nos dois.
- Imagens: `provas/saguao_antes.png`, `provas/saguao_depois.png` e `provas/saguao_o_que_mexeu_antes_depois.png`. Em 3 s mudam 39.204 pontos antes (só as pessoas) e 119.217 depois.
- O saguão noturno aparece só na tela do trajeto, nunca como fundo de cena. A frente da luz o tinha cadastrado em `LUZ_PLANOS`, e `conferir_fundos` reprovou o nome depois da junção. Saiu do cadastro e da tabela `luz.tsv` (9487cc734); nada muda na tela.

## Ônibus do sábado (5c73fca3c)

`cenario_mostrar` tirava o prefixo `cidade_` do nome da arte. O ponto perdia o movimento e o som, e a janela com chuva perdia o som. Agora o nome fica inteiro.

- Prova: antes, `casa.ogg` nos quatro quadros e o ponto sem movimento. Depois, `cidade_noite.ogg` no ponto e `onibus.ogg` dentro do ônibus.
- Imagens: `provas/onibus_ponto_noite_antes.png` e `_depois.png`; `provas/onibus_janela_chuva_antes.png` e `_depois.png`. O "antes" foi capturado com a função da versão anterior, sem alteração, dentro da cópia de teste. No ponto não mudava nenhum ponto da tela em 3 s; agora mudam 460.296.
- O plano cadastrado do ponto é o que a cidade já usa: a câmera anda um pouco e uma pessoa passa em primeiro plano. O quadro de antes era a arte crua, sem esse passante.
- `onibus_noite_vermelho` e `transicao_onibus_noite` ganharam o som certo; a arte dos dois continua parada.

## Textos novos e encaixes pedidos

Nenhum texto novo. Nenhum encaixe pedido a outra frente.

## Para outra frente ou para depois

- `bg transicao_escada` não tem cadastro, mas nunca fica em repouso na tela.
- Arte parada de `onibus_noite_vermelho` e `transicao_onibus_noite` (quadros de trajeto escolhidos em `game/logic/intermissao.rpy`): só o som foi acertado.
- Em `cozinha_risoto_noite`, `favor_republica_cozinha_noite` e `demo_day_auditorio` o vão antigo não tinha nenhum ponto legível dentro do vidro; a medida de "antes" deles vem da máscara nova.
- A exceção do ônibus em `luz_ambientes.rpy` é da frente `evo/janelas-b`.

## Suítes

| Suíte | Antes da correção | Depois |
|---|---|---|
| janelas, parte 1/2 e 2/2 (123 + 123 casos) | foto 0 de 420; saguão 2 falhas; ônibus 4 falhas; janela viva 12 falhas | 246 passaram |
| conferir_fundos | 1 falha depois da junção: `transicao_elevador_noite` | 2 passaram |
| vida_lugares, 4 partes | | 64 + 64 + 64 + 63 passaram |
| evo_abertos, evo_lugares, evo_cenas | | 78, 27 e 19 passaram |
| intermissoes, vidros, luz_ambientes, vida_acaso | | 47, 20, 17 e 15 passaram |
| audio_saidas, nomes_fundo, bainhas | | 9, 7 e 1 passaram |
| evo_luz, evo_luz_lugares, evo_sombra, evo_sombra_fluxo | | 3, 5, 1 e 2 passaram |
| lint | | sem avisos |
| tools/audio | | 49 passaram |
| tools/test_*.py | | passaram, menos os seis abaixo |

Seis testes de ferramenta param em `FileNotFoundError` porque procuram documentos que não estão nesta cópia de trabalho: test_catalog_preservation, test_catalogo_extras_manifest, test_harmonizacao, test_interiores_integracao, test_revisao_rayane_italo e test_varal_serie. `test_full_catalog` não foi rodado, por regra.

Os pares `provas/<lugar>_antes.png` e `_depois.png` do grupo A mostram a composição igual. A contagem de pontos da tela inteira não serve de prova neles, porque a claridade da sala já variava. A prova do vento é `copa_cadastrada_anda`, que mede dentro do vidro, e a sobreposição em `provas/encaixe/`.

No SHA entregue, `ec7d0b827`: janelas completo (246), `conferir_fundos` (2), `mapa_vivo` (7), lint sem avisos, `test_janelas` e `test_vida_lugares`. As demais suítes da tabela rodaram nas junções anteriores do mesmo dia, `4553be4c9` a `2b473a64c`.

`vida_retorno`: a primeira rodada estourou 15 minutos com 66 lugares e nenhuma falha. Repetida em quartos, o 1/4 e o 3/4 passaram (64 cada). O 2/4 e o 4/4 foram parados a pedido da coordenação, que os roda.

## Commits

5633e64cd foto final; 559834f2e onze janelas e quadro do casarão; 1867e441a saguão; 5c73fca3c ônibus; 5d6a76efc teste da copa; 28fd71786 máscara pelo cadastro; f0b083e01 coworking e cozinha; 9926e1c4c Joice, casarão, mostra, ateliê, cinema e galeria; a1d646535 medida da porta e da sombra de nuvem; 16a495ddf enquadramento dos favores; f6e2baa69 junção do grupo B; 9487cc734 saguão noturno fora do cadastro de luz; 9d6123fe8 três máscaras alinhadas.

## Arquivos tocados

- Jogo: `game/data/vida_lugares.json`, `luz_ambientes.rpy`, `luz_planos.rpy`, `audio_local.json`, `cenarios_novos.rpy`; `game/logic/audio_local.rpy`, `cenarios_novos.rpy`; `game/ui/styles/ar_lugares.rpy`; `game/story/ligacoes.rpy`, `rota_corporativo/co_01_chegada.rpy`, `act5_implementacao/scene_21_avaliacao_final.rpy`; `game/images/movimento/vivo_janela_*.webp`.
- Testes: `game/tests/janelas.rpy`, `janelas_pendentes.txt` (vazio), `luz.tsv`; `tools/test_janelas.py`.
- Ferramenta: `tools/movimento/janelas.py`.

## Limpeza

Apagados: as cópias `projeto` e `depois`, as capturas brutas, os saves de teste e as cópias intermediárias de `guarda`. Ficam `relatorio.md`, `provas/`, `ferramentas/`, `logs/` e as listas em texto. O worktree `evo-janelas` fica para a coordenação remover.

# Viagens vivas e luz das 18h

Dispatch ctx_d54caa59c8f6, modelo claude-opus-5-6, esforço high. Entregue em `e2e89e22a`, com a evo/junta `38ff13f4e` dentro.

## O que mudou

- Os 39 quadros que a viagem usava estavam parados, sem nenhum ponto mudando fora da câmera. Agora são 43, e todos se mexem. Tabela em `provas/viagens/tabela.md`, um antes e depois por quadro na mesma pasta.
- Dentro do ônibus e do metrô, a rua ou as luzes correm e as alças balançam. Na rua e no campus, mexem-se folha, nuvem, água e, à noite, janela e reflexo. Na escada e nos saguões, folha e luz.
- O correr da paisagem é uma entrada nova, `corre`, na tabela de efeitos que já existia. `im_transicao` entrou na lista de telas que seguem o movimento.
- Os seis quadros pedidos ganharam a versão dourada com `tools/cenarios/poente.py`. Os dois do saguão da torre (`transicao_elevador` e `torre_elevador`) tinham o mesmo problema e também ganharam. Folha única: `provas/viagens/seis_as_18h.webp`.
- As fachadas com gente (prédio, república, aceleradora e bandejão) ganharam vida, de dia e às 18h. Como são planos da cidade, isso vale também nas cenas da história que as usam.
- `onibus_dia_azul`, `metro_dia_plataforma` e `casarao_escada_gente` saem do sorteio entre 17h30 e 19h. `transicao_calcada` fica, porque o céu dela já é dourado.
- Depois das 19h a arte dourada não volta para a de dia, regra que `tools/test_passagens.py` cobra.

## Prova

| O quê | Resultado |
| --- | --- |
| Teste novo `viagens`, primeira versão, no código de antes | 39 quadros reprovados |
| Teste novo `viagens`, agora | 67 passaram |
| cidade_viva, fachadas_transporte, cenarios_novos, intermissoes, conferir_fundos | 36, 144, 15, 47 e 2 passaram |
| fachadas_progresso, evo_alerta, cenarios_transicoes, luz_ambientes, evo_movimento, evo_fachadas | 106, 11, 12, 17, 4 e 29 passaram |
| lint | sem avisos |
| tools/test_*.py | 83 passaram; os seis de sempre param em FileNotFoundError |
| tools/audio | 49 passaram |

Antes da última junção, com o mesmo código de viagem: janelas (223), vidros (20), evo_abertos (78), evo_lugares (27), evo_cenas (19), evo_interiores (8), cenarios_ambientes (27), vida_acaso (15), mapa_vivo (48) e vida_retorno (255).

Custo: o quadro de viagem mais caro leva 0,82 ms, contra 1,23 ms da fachada mais pesada na mesma rodada. Das fachadas com gente, a mais cara leva 1,64 ms contra 2,20 ms, em outra rodada com a máquina mais ocupada.

## O que não passou

- `vida_lugares`: 252 passaram e três falharam, todos em `favor_cine_sala_escura`. Nas três cópias que falharam, "texto maior" ficou ligado nos saves de teste; nas que passaram na mesma comparação, estava desligado. A caixa maior cobre parte da área medida. Não repeti o teste trocando só essa opção, então é a explicação mais provável, não provada. A base sem o meu código também falhou uma vez, porque a medida fica no limite. Está com evo/quietos.
- `cidade_viva_cenas`: 17 passaram e uma estourou o tempo (`finais`, startup, credenciamento). Falha igual na cópia de antes.

## Limites

- No antes e depois de `campus_manha` e `transicao_campus`, a foto de antes é das 9h; a arte usada às 18h era a mesma.
- `casarao_escada_gente` numa cena da história às 18h continua com luz de dia.
- Sem texto novo e sem nome novo de fundo.

## Commits

525f1d945 vida nos quadros; 046fbe957 luz das 18h e fachadas; 749612513 depois das 19h; e2e89e22a junção.

## Limpeza da segunda etapa

Junto na evo/junta em `d3f368fa6`. Apagados, todos meus: as cópias `projeto`, `depois`, `depois2`, `depois3`, `depois4`, `limpo`, `merge`, `um`, `base` e `base2`, as capturas brutas, os saves de teste e as folhas PNG de conferência. Ficam `relatorio.md`, `provas/`, `ferramentas/`, `logs/` e as listas em texto. O worktree `evo-janelas` fica para a coordenação remover.
