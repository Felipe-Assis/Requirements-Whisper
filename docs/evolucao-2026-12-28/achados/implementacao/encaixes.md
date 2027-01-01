# O que uma frente deixou para a outra

Lista viva. Todo combinado entre frentes entra aqui no mesmo dia, com quem faz e quando. Ao cumprir, marque e cite o commit; não apague. A tabela de andamento fica no [plano](../../../plans/2026-12-29-evolucao-implementacao.md). Conferida em 30/12/2026 contra todos os relatórios de entrega.

## Aplicar logo que as duas partes estiverem na main

- [x] **Chegadas (1A e 1C).** Em `story/interiores/cenarios_novos.rpy`, `cenario_chegada`, trocar o final `what=cenario_cobrir(cn_fachada)` por `what=rw_ambiente(cn_fachada)`.
- [x] **Pular a chegada (1A e 1C, M08).** Em `cenario_endereco`: na primeira vez, Continuar aparece quando a câmera para; depois, Pular desde o começo. A 1A entrega o patch.
- [x] **Letreiro do lugar (1I, M09), na main em `b2bcc4a9`.** Só aparece depois de dois patches em [entregas/1i](entregas/1i/relatorio.md): `encaixe-1c-cartao.patch` (depois da 1A e da 1C, por cima do patch da 1A) e `encaixe-visitas.patch` (depois da 2A). Levar junto `evo_lugar_chegada.rpy`. Na mesma hora: nomes do mapa iguais aos do letreiro, primeiro bando de aves da 1A começando fora da tela, e "Instituto de Saúde Respiratória" no Texto maior sem encostar nos avisos.
- [x] **Web (1A e 4C).** Em `progressive_download.txt`, pôr `- image game/images/movimento/**` antes de `+ image game/**`.
- [x] **Folhas da prova (1C).** Em `story/favores/02_prova.rpy`, `favor_prova_mostrar_folha`: sombra curta atrás de cada folha e `TintMatrix("#e9bc97")` em `bg campus_sala_noite`. Avisado em 30/12.
- [ ] **Guia e 1C.** O guia já está na main. Ao juntar a 1C, conciliar `tools/guia/curadoria/*.json` e gerar a página de novo.
- [x] **Cabeçalho "Consentimento" (depois do Encaixe).** `st_vidro_coluna` em `planos_startup.rpy`: título branco cortado.
- [x] **Emotes (1F, depois da 1C e do Encaixe).** Rodar [aplicar.py](entregas/1f/aplicar.py) com o [mapa](entregas/1f/mapa.json), somar as trocas da revisão e aplicar os [ajustes de testes](entregas/1f/encaixe-testes.patch). Em `chat_screen.rpy`, `CHAT_EMOTES_ROTEIRO`: `developer_requirements` exclamacao, `st_mentora` gota, `st_mobile` exclamacao (vale o `mapa.json`). Na mesma junção, retirar da pasta `emotes/` os desenhos antigos que ficarem sem uso, começando por `riso`, `preocupacao` e `confusao`, e procurar os nomes antigos em todo o `game/`. Frescobol usa `cara="riso"` para desenhar o próprio jogador, não é emote.
- [ ] **Luz (1E, depois do Encaixe).** Conferir âncoras se pose ou escala mudou em `planos_startup`, `cenarios_g1` e `evolucao25d_g3`.
- [x] **Sombra (1E, aprovada em 30/12).** Ligar em todas as cenas com pés à mostra, depois que o Encaixe fechar poses e escalas.
- [x] **Sons (1G, aprovados em 30/12).** Arquivos e telas entram pela branch da 1G. A 1C aplica o trecho das cenas do [patch](entregas/1g/encaixes.patch), com a vibração em `1.0` (opção C) no lugar de `.708` e a confirmação A. Conferido em 30/12, 17h50: as onze linhas do patch estão na main.
- [ ] **Pausa do incidente (1A, 1B e 1C).** Falta parar respiração e piscada em `co_16b_incidente.rpy`. Os avisos do canto ainda aparecem na pausa.
- [x] **Palavra tocável de J10 (1B entrega, 1C usa).**
- [x] **Bancadas de `co_16` (1D).** Já estão no fluxo; falta ligar as imagens.

- [ ] **Aplicativos (2A, 2B, 2D, 2E e 2F).** Cada um é `app_<id>(aparelho="celular")`, modal, zorder 115, e termina com `Return()`. Uma moldura só por aparelho: `celular_moldura` é da 2A e `notebook_moldura`, da 2B. Cena abre com `call celular_abrir("<id>")`. Textos de aviso em `CEL_AVISOS`. Ao juntar, conferir que 2D e 2E não ficaram com moldura própria. As peças do celular estão na main em `6e1659d9`; a tela só aparece no jogo quando a 2A trocar o botão da mochila.
- [x] **Estilos (1B para 1D, 2A, 2B, 2D e 2E).** `ui/styles/produtos.rpy`, `icones.rpy` e `gui/icones/` vêm da 1B. As outras seguem os nomes e só ligam depois da junção.
- [x] **Papel do GranaGo (1G e 1D).** O commit `7f14f04d` entra pela branch da 1D; não aplicar duas vezes.

- [ ] **Pausa dramática (1B, para a 1A).** Em `movimento_ambientes.rpy`, somar a `RW_MOVIMENTO_TELAS`: `chat_with_backend`, `escrita_input`, `escrita_revisao`, `escrita_exemplo`, `planejamento_quadro`, `aprendizagem_oficina_orientacao` e `glossario_termo`. Em `rostos_vivos.rpy`, `trocas()` devolve `[], None` com `rw_pausa`. Em `hud_faixa.rpy`, `hud_avisos_esperam()` também segura os avisos com `rw_pausa`.
- [x] **Pausa do incidente (1B, para a 1C).** `$ rw_pausa_comeca()` antes da fala e `$ rw_pausa_termina()` depois, em `co_16b_incidente.rpy`, com as pessoas já em cena.
- [x] **Palavras tocáveis (1B, para a 1C).** `deploy` e `ci` na fala do Lucas em `scene_3_reuniao_inicial.rpy`; `sprint`, `homologacao` e `carga_tabagica` na folha da wiki de `intermissoes/saude/s01.rpy`. Manter o ID da tradução.
- [ ] **Palavras guardadas (1B, para a 2B).** `use glossario_palavras(tam)` na aba Registros.
- [x] **"Limpar motivo" (1B, para a 1D).** Em `oficina_farol.rpy`, `selected False` no botão, que hoje parece escolhido com o campo vazio.

- [x] **Emotes (1F), prontos em `020daf47`**, com as medidas das nove poses e o momento 73 conferido. Resta aplicar por ID os textos da 1C (`provas/1f/aplicar.py`), aplicar `encaixe-testes.patch` e ligar os três do celular (2A).

- [ ] **Guia visual.** Atualizações agendadas em [guia-visual.md](guia-visual.md): fim das ondas 1, 2 e 3 e antes de publicar.
- [ ] **Final com Joice (3D).** `finais_fim_de_tarde`, em `epilogue/desfecho.rpy`: a fala diz banco da praça e caderno no colo; a ilustração mostra terraço ao pôr do sol, vestido de festa e copo. Escolher um lugar só.
- [x] **Marcos do salvamento automático (1B).** São cinco no computador e três no celular, mais a saída. Conferir os textos que dizem outro número.

- [ ] **Câmera (2F), pronta em `d0f08c9b` revisada pelo Opus e em ajuste.** Guarda 12 fotos por partida, não 24: o Ren'Py não gravou JPEG em memória, e o PNG pesa mais (contingência já aprovada). Patches em `X:\dev-tmp\requirements-whisper\evolucao\provas\2f\`: papel de parede (2A), botão e tecla C na barra (2B) e marcas de privacidade nas cenas (2C, depois da 1C). GranaGo com gasto real marca `foto_restricao = "restrita"` (2D). Acabamento a corrigir: marca de escolhido sobre o texto, quadro “Tirar foto” e frase de ajuda no álbum. **Depois da revisão:** a câmera não abre em ligação; o pedido “Quer que eu te mande?” marca `enviada_a`, e a 2C mostra a foto no Papo; nova tentativa de JPEG para voltar às 24.

- [ ] **Sombra (1E) e Encaixe.** Depois de juntar o Encaixe, medir de novo os pés das poses mudadas e conferir os apoios. No terraço da Startup, na posição `roda`, o pé direito já coincide com a mesa sem a sombra: a posição é do Encaixe. Rodar `py -3 tools/sombra_solas.py` e `py -3 -m unittest tools.test_sombra_solas` depois da junção. Kauã correndo na praça (`co_18_implantacao_avaliacao.rpy:391`): `foto_vem(1330, 1115, 0.60)`, testado pelo Astra.
- [ ] **Imagem lida pelo código na web.** `renpy.load_surface` recebe imagem provisória enquanto a verdadeira não baixou. Conferir `atelie.rpy`, que lê os moldes das tintas assim, no pacote web (4C).

- [x] **Marca de escolhido (1B).** ✓ da altura da letra, junto do texto, e botão sem marca com texto centrado. Peça comum `painel_botao` e `rw_marcas`: notebook, bancadas, celular, câmera (2F) e menus usam a mesma.
- [x] **Ligação recebida.** Vibra e só toca se a pessoa ligou o toque. Na main em `6edb5f45`.

- [x] **Objetos pequenos (1H), prontos em `da8d853b`.** Onze cenas; os lembretes do Compasso saíram porque o vidro não aparece. Ao juntar a 1C, aplicar `objetos-1c.patch`, nas provas da `1h-b`, provado sobre `aeeeb1b0`. Independe da posição da Emily no Encaixe.
- [x] **Faixa da feira.** O texto vem da camada `servico_local` e já aparece na cena; a prova antiga mostrava só o fundo.
- [ ] **Hora do céu (1C, segundo lote).** A história se passa em janeiro e fevereiro; no Rio escurece perto das 19h. Regra e faixas em [consistencia.md](consistencia.md). Terraço da Startup às 18:00 com noite fechada é erro certo; a lista completa vem no `consistencia-1.md`.

- [x] **Junção da 1C, ponto `4ed88ad0`.** Conflito só com o Encaixe, em `17_versoes_joice`, `18_conta_sopa`, `21_pagina_joice`, `evolucao_kaua`, `st_02` e `st_15`: pose e câmera do Encaixe, texto da 1C. Paulo (`s01`) e Edson (`s03`) já vieram na 1C. Depois, `python tools/linhas_citadas.py --corrige`.
- [x] **Avisos sobre artefatos (1B).** Passam a esperar em onze cenas com artefato na tela e na pausa dramática. O rosto da mentora em `co_18:351` ficou como está: o cartão não cabe acima dele.
- [x] **Fonte (D14).** Depois do voto, trocar em `gui.rpy`, `screens.rpy`, joguinhos e cartazes, e medir de novo os textos em Texto maior nas telas novas.

- [ ] **Falas da 1C, dez contradições.** Achadas na leitura do Astra e conferidas pela coordenação em 30/12; correções com a 1C. Regra fixada: a rotina das 72 h roda de hora em hora e grava o momento em que as 72 h se completaram.

## Chuva e horários

- [ ] **1A, arte:** `bg transito_noite` é pintado com chuva e aparece em sextas secas. Fazer a versão seca.
- [ ] **1C, texto:** escolher a versão conforme o tempo e conferir a fala de chuva em `favores/09_foto_joice.rpy:48`.
- [x] **1A:** na Saúde, a tabela prevê chuva em duas noites em que o Mercado está pintado seco (semana 1 e terça da semana 6).

## Chamadas que as próximas frentes precisam fazer

- [ ] **Sinais novos (1F, segunda entrega):** [pedido](pedidos/1f-novos-sinais.md). A junção dos emotes espera por ela. O sinal pequeno no canto da foto fica com a 2A, e a 2C marca quais mensagens têm sentimento.
- [ ] **2C, emojis no texto:** livres e conforme a personalidade. Anotar em `docs/personagens.md` quem usa muito, pouco ou nenhum, e conferir as conversas por essa lista.
- [ ] **História (1C), duas revisões completas em 30/12:** falas (62 propostas) e lógica (oito ajustes), as duas "entra com ajustes" e já repassadas. Próximo passo é a junção, no SHA que ela avisar. A lista de tradução deve ser gerada depois da última fala.
- [ ] **1D, tela do GranaGo da semana 1:** sem lixeira, com sinal de que a lista continua. Conferir na junção.
- [x] **Câmera (2F), corrigida em `5300c57e`:** 24 fotos em JPEG, 33 casos passando. Falta a segunda conferência do Opus. Os patches novos estão em `provas/2f-b/`, e valem no lugar dos de `provas/2f/`.
- [x] **Hora do céu (1J), logo depois da 1C:** [pedido](pedidos/1j-hora-do-ceu.md).
- [ ] **3A, público da versão (J01):** `st_18_lancamento.rpy:67,94-102` e `estado_startup.rpy:80-84` liberam a exclusão para metade e depois para todos; a decisão mantém uma pessoa em dez até o plantão de quarta.
- [ ] **3A, página da loja:** `st_17:276` dá o texto como aprovado antes do encontro de quarta em que Vinícius ainda pede ajuda (`encontros_semana7.rpy:242,287`). A 1C já recebeu a mudança da fala; conferir a ordem.
- [x] **3C, 3D e 3E, nome da entrega:** painel, epílogo e prévia da Joice mostram "SGC" onde a entrega é o Compasso. Usar "Compasso no SGC"; "SGC" sozinho só para o legado.
- [ ] **3D, abertura do epílogo:** os cartões cobrem o título impresso no fundo. Usar fundo sem letras.
- [ ] **Planos de arte antigos:** marcar `docs/rotas/startup-assets.json` e `corporativo-assets.json` como históricos (cabelo de Lorena e Edson).
- [ ] **Fim da onda 1:** repetir `tools/consistencia/confere.py` e `pranchas.py` depois das junções, com outras escolhas. As provas da primeira volta ocupam 17,5 GB em X; apagar as imagens soltas quando a segunda estiver conferida e guardar as pranchas.
- [x] **2A, conversa nova:** nenhum caminho pode continuar abrindo a tela escura antiga (`chat_with_backend` com a moldura velha), nem nas suítes. O sinal ao lado do retrato precisa caber na moldura nova, no Texto normal e no maior. Corrigir os cantos tortos da borda das respostas e o vazio embaixo delas. *Na main com a 2A, em `8bbf15a0`.*
- [x] **2A:** ícone dos joguinhos com `call joguinhos_abrir`. Cabeçalho do chat sem a linha vazia. Pausa ao abrir menu continua valendo. *Na main com a 2A, em `8bbf15a0`.*
- [ ] **2A, 2C, 2D, 2E, 2G:** ligar `RW_APPS_EVENTOS` no instante em que o aplicativo é apresentado, também nos favores opcionais.
- [ ] **2C:** IDs fixos nas novas entregas, retorno de `conversa_entregar` conferido e reescrita do resto de `chat_roteiros.rpy`, que ainda soa escrito.
- [ ] **2C e cenas, convites dos joguinhos:** `$ jogos_tem.add("frescobol")` (ou `"louca"`, `"pombo"`); `call joguinhos_abrir(pausa=True)` na pausa do trabalho; `call jogos_partida("frescobol", "joice")` dentro da conversa; `$ jogos_segredo = True` e `$ jogos_fixar_revanche()`. Pontos de entrada no [relatório da 2G](entregas/2g/relatorio.md).
- [ ] **3A:** `rw_app_apresentar("copia_rafa", "startup", 6)` só na entrega da cópia em casa, em `st_16_codificacao.rpy`.
- [ ] **3A, P14:** o dono mandou comparar com a ANPD e seguir. Comparado em 31/12: faltavam dizer que a equipe soube na sexta, que a lista tinha nome e telefone, e o risco. Texto novo com a 3A; falta entrar. Fonte: https://www.in.gov.br/en/web/dou/-/resolucao-cd/anpd-n-15-de-24-de-abril-de-2024-556243024
- [x] **3C:** `rw_app_apresentar("implantacao_compasso", "corporativo", 8)` depois da fala das 3h52, nos dois caminhos.
- [ ] **3A, 3B, 3C e 3D:** as rotas fornecem os IDs dos avisos; 3D usa o primeiro para o efeito e acha a omissão.
- [ ] **3D:** `$ jogos_epilogo = True` antes da tabela em `epilogo_vivo.rpy`.
- [x] **1D e 2D:** `rw_fase_produto("startup", 6, outro_lado=True)` mostra a outra candidata sem mudar a escolha.
- [ ] **1B, T04:** para mostrar os dez marcos e a saída na lista nova, usar `slot=True` e retirar o mapeamento da grade em `autosave_slot`.

## Textos fora das frentes

- [ ] **H14, sem dona até 30/12.** 2C: Neusa, Dora e Celina com perto de 60 anos em falas e `docs/personagens.md`. 3C: o visto da Ingrid às 23h12, dois minutos depois do recorde da TIA NEIDE (23h10), em `co_18`. Bento e gírias da Copa: conferir nas falas da 1C.
- [x] `data/finais.rpy` e `epilogo_vivo.rpy` dizem "O primeiro dia no prédio do projeto"; usar o mesmo nome do mapa.
- [ ] Falas ainda não revistas: `logic/evolucao_saude.rpy`, `logic/joice_previa.rpy`, `logic/universidade.rpy`, `agenda_semanal.rpy`, `mundo_rotina.rpy`, `objetos_uso.rpy` e retornos dos interiores.
- [x] Três falas sobre a energia (D5), recusadas pelo aplicador: conferir com o texto que a 0B deixou.
- [ ] `docs/arte/catalogo-final-elenco-copa-2026-11-13` ainda cita `blusa.webp`.
- [ ] Joguinhos: decidir se a voz relê a coluna de regras ao voltar da pausa.

## Tradução, no fim de cada etapa

- [ ] Joguinhos: [538 textos](entregas/2g/textos-novos.md); "Aperte Q para ouvir seus pontos." substitui a frase antiga.
- [ ] Falas da 1C: textos alterados e 511 blocos do inglês que ainda são cópia do português. As listas ficam com a entrega da frente até a junção.
- [ ] Produtos e tempo (0A), "Ao sair do jogo" e "Explorar o quarto ou apagar a luz." (0C), orientação do Compasso (0C), mural "RN-07 · 72 h" (letreiros), nove leituras de emote (1F).

## Provas que dependem de aparelho ou ambiente

- [ ] Celular de verdade: movimento, luz, joguinhos e toque.
- [ ] Web completa: pacote, toque e voz.
- [ ] Mac, Linux e placa de vídeo sem suporte ao efeito.

## Espera o dono

- [x] Votos da [página curta](../../para-aprovar-2.html): respondidos em 30/12, ver [votos](../../votos.md).
- [ ] Letreiros prontos nos 17 lugares e os três estudos de letra (1I), só para ele ver. Entram na página da fonte.
- [x] P14, aviso dos telefones: trocado pela comparação com a ANPD, por decisão do dono em 31/12.
- [ ] RF08A (3B, J05): são quatro pares de fronteira, 2/3, 4/5, 5/6 e 7/8, mais a recusa do 11. Autorizada a mudar `artefatos_vivos.rpy:20` e as falas da Emily (scene_12) e da Daiana (scene_19). Ao juntar, conferir que os três dizem o mesmo.
- [ ] **Vozes, contagem de 31/12, 10h:** cenas principais 142, mais 22 em espera de texto; apresentações 119; secundários 210; Yasmin e Samuel 14, depois da escuta do dono. A tabela por pessoa está em `docs/vozes/quem-fala.md` (`evo/vozes-falas`). Ao juntar 3B (J05) e 3C (J05), rodar `tools/voz_cena.py` e gravar os dois lotes `-espera`.
- [ ] **Divisão das falas:** ao juntar 3B (J05), 3A, 3C e J19 Saúde, contar de novo as falas da história principal. Meta: ninguém acima de 25%, Emily em 24% ou menos.
- [ ] **3C J05 para o guia:** depois da junção de `89967da6`, corrigir `tools/guia/curadoria/corporativo.json` (686 e 690) e `tools/guia/quadros.json` (1359), que citam texto antigo. Na junção com a J19 e a 3B, repetir `leitura_pecas evo_leitura_corporativo temas_ataque evo_corporativo evo_mensagens` e o autopiloto do Corporativo.
- [x] **4B para 4C, web:** o tocador (`b63f0449`) passou em 15 casos no computador. Falta provar no navegador, com cache vazio e rede lenta, que a fala não atrasa o texto; e escolher a regra de baixar cada fala só quando toca. O programa de prova da frente falhou ao gravar o diagnóstico, não no jogo.
- [ ] **3E:** áudio da Vó no Papo, para ouvir de novo, e pelo menos três falas dela com voz.
- [ ] Vozes: autorizadas de novo em 31/12. Frentes `vozes-falas` e `vozes-tocador`. O Higgs usa cerca de 10 GB da placa e os testes, de 6 a 7: a gravação segura três das seis vagas enquanto roda (`grava.sh`) e começa pelas falas que nenhuma frente aberta muda (`falas-estaveis.json`). Antes de publicar, `test_voz_cena` compara o texto gravado com o da tela; só a fala que mudou é refeita. Yasmin e Samuel precisam de voz e da escuta do dono.
- [ ] Página da rodada 11, que depende das vozes.

## Anotado em 30/12, 15:00

- **Nome alegre com imagem pensativa.** `developer_management positive` e `enthusiastic` e `developer_security enthusiastic` mostravam `thinking.png`. O Encaixe troca para as imagens `base_positive`, que já existem, usa a pose alegre em `scene_20` ("Parabéns, equipe!") e soma um teste. Conferir também `st_18:475` e `epilogue/desfecho.rpy:96` e `98`.
- **Sinais (1F).** Os 21 desenhos, os gestos e a direção foram vistos e aprovados pela coordenação. Tamanho mínimo e lugar corrigidos em `4f697312`. Página `sinais-em-movimento.html` aberta para o dono em 30/12. Falta a revisão do código e a junção depois de 1C, Encaixe e 2A.
- **Bancadas (1D), `evo/1d` em `a5a921b8`,** voltou da revisão com seis ajustes: a régua substitui o botão fixo, a hora do fechamento é sempre a das 72 h completas, carregar no meio do toque, movimento só enquanto a tela está aberta, alvo zero e duas capturas. Na junção: em `game/data/audio_local.json` vale o lado da main; não aplicar de novo o papel do GranaGo (`e8832861`).
- **1C depois da 1D:** `st_01_chegada.rpy:96` passa a usar `st_app_gastos_beta.png`; `st_09_historias.rpy:123` fala os gastos que a imagem mostra (dois almoços, livros e transporte); conferir as falas do SGC em `co_01:87`, `co_04:25` e `co_09:26`.
- **2E:** trocar "Ideias da aula" por "Material de apoio" em `universidade.rpy:691` e `transferencia_reserva.rpy:136`.
- **3A, 3B e 3C:** chamar `teste_animado` nas cenas e criar o segundo caso de cada rota. Antes disso, ensinar o autopiloto a responder a `teste_animado_tela`.
- **1A e 1B:** somar `teste_animado_tela` e `co_limite_tela` a `RW_MOVIMENTO_TELAS`; `painel_principal` precisa de cor de texto para botão desligado; a etiqueta verde mostra emendas finas em algumas escalas.

## Anotado em 30/12, 15:45

- **1C pronta em `d433a5fc`,** em bateria final. O Encaixe já junta a `evo/1c` na branch dele. Ordem: 1C, objetos da 1H, Encaixe, sinais.
- **Conferência sobre a main com a 1C:** de nove achados, restam quatro de chuva (1A), um de hora (1C) e o plantão J01 (3A).
- **Sinais:** 77 das 92 falas do mapa mudaram. A lista atual está em `provas/1c/emotes-do-mapa.tsv`; usar com `aplicar.py --textos-1c`.
- **Tradução:** `provas/1c/textos-para-traducao.tsv` e `ids-sem-ingles.tsv` (494 blocos do inglês são cópia do português e já eram assim).
- **Folhas da prova à noite** ficam mais laranja que o livro ao lado. Ver na conferência final.

## Anotado em 30/12, 16:00

- [x] **Fonte (D14), resultado às cegas.** Seis personas simuladas: A 12, B 13, C 18, hoje 23, D 24 (soma das posições, menor é melhor). O Astra, também às cegas: B, A, D, C, hoje. **O dono votou na A em 30/12** e pediu outra letra dentro do celular e do notebook.
- [ ] **2E:** o estilo `app_t` está preso à `DejaVuSans.ttf`; usar `gui.interface_text_font`, para a troca da fonte valer lá também.
- [ ] **2D para 2B:** o ícone do SGC no notebook abre `app_sgc`. A moldura `7ea0c61b` já está na 2D como `fbde76d8`.
- [ ] **2D para 3A:** `rw_app_apresentar("copia_rafa", "startup", 6)` quando a cópia do Rafa for instalada.
- [x] **2D para 3C:** `rw_app_apresentar("implantacao_compasso", "corporativo", 8)`.
- [ ] **2D para 2C e onda 3:** chamar os eventos `chegada_*` nas cenas em que cada aplicativo aparece; hoje a história ainda não chama.
- [ ] **2D, tradução:** 252 textos em `relatorios/2d/textos.md` da pasta de trabalho.
- [ ] **2D na versão conjunta:** repetir `evo_produtos` e `evo_celular` depois da 2A e da 2B.
- [x] **Sombra (1E), revisão de `2f627447`.** Corrigido em `2b269d3f`, em releitura. Nitidez entra. Faltavam medidas de Valéria, Edson, Davi, Sérgio e colega da optativa, o lado da luz em alguns lugares e a borda entre as pernas. Não vista em web nem em celular: conferir antes de publicar.
- [x] **Sinais (1F), revisão de `4f697312`.** Corrigido em `c85fcfd5`, em releitura. Eram: cinco falas em que o sinal some ou a câmera corta, teste que exige lugar em todas, pose alegre nas falas 19 e 88. Os 21 continuam na história.
- [x] **Sinais depois da 1C na main:** gerar de novo `encaixe-testes.patch`, usar `chat_sinal` no caso `retratos`, rever as poses das falas 23 e 66 e apagar as 15 imagens antigas (menos `riso`, do Frescobol, e `reflexao`, enquanto a 2A usar). *Na main com a 2A, em `8bbf15a0`.*
- [x] **Aplicativos (2D), revisão de `0afcb0d7`.** Sete ajustes feitos e relidos (`relatorios/rev-2d-c.md`).
- [x] **2D para 3A, 3B e 3C:** "Publicado" depende do acontecimento na história. As quatro linhas já estão nas cenas (`cf1f4f48`).
- [ ] **Câmera (2F), revisão de `5300c57e`.** Entra depois de três acertos: foto que não grava, falas de Davi, Joseph e Kauã sem a cabeça no quadro e teclado na legenda. Falta conferir na web e em celular.
- [ ] **Partidas salvas (1B), `48823662`.** Entregue e em revisão. Falta repetir as suítes das bancadas e do `hud_modal` com a margem nova dos botões (`a2b5cf09`).
- [ ] **"Onde eu parei", textos da história.** O esboço aprovado (`parei7`) lembrava o acontecimento: "Na sexta, a Bia mandou a foto do caderno". Hoje a frase é geral, como "Você terminou a semana 3." Depois das falas da 1C e das cenas da onda 3, escrever por semana e rota uma frase do que aconteceu, uma do que ficou no meio e uma do que vem, sem contar o que a pessoa ainda não viu.
- [ ] **Peso dos saves:** com a foto maior, cada save vai de cerca de 165 KB para 330 KB. Conferir na web e no celular antes de publicar.
- [x] **Partidas salvas, revisão de `b1ef24fd`.** Não entra ainda: gravar por cima sem pergunta quando falta a foto, Delete no cartão errado e clique que passa por baixo do resumo. Mais quatro acertos menores. A 2B já trabalha sobre `48823662` e precisa juntar a correção depois.
- [x] **Letra dos aparelhos (D14).** Comparar nas telas de 2A, 2B e 2D: Nunito, Source Sans 3 e, no SGC, a DejaVu de hoje, com cara de sistema antigo. O dono escolhe. Na troca, uma ou duas variáveis de fonte lidas pelos estilos dos aparelhos.
- [ ] **Notebook com Texto maior (2B).** Dois casos de `notebook_acoes` não alcançam "Revisitar bancada" sem rolar; já era assim antes da 1C.
- [x] **Falas (1C), ponto `c8951f46`.** Junção provada em `ca781356`: lint e quatro suítes, cinco avisos de consistência (quatro ruas com chuva, da 1A, e a liberação J01, da 3A). Entra na main quando as suítes longas terminarem.
- [ ] **Só o texto (T07).** Sem a caixa, a parte de baixo das cenas fica à mostra. A lista de pés cortados, emendas e objetos que a caixa escondia vai para o Encaixe. A receita de contorno precisa ler também com a letra A.

## Contra a volta de versão antiga, 30/12

- [ ] Antes de cada junção, conferir se algum arquivo da main voltaria ao estado antigo (`sem_volta.py` na pasta de trabalho) e ler à mão os que mudaram dos dois lados. Hoje são quatro na 1C e dois na 1D.
- [ ] Toda frente junta a main antes da última rodada de testes e das capturas.
- [x] Depois de 2A e 1F na main, todas as frentes abertas trazem a main, para os testes mostrarem a conversa e os sinais novos.
- [ ] No fim da onda 1, uma busca confirma que não sobrou carinha antiga, tela antiga de conversa nem função retirada em uso.
- [x] **Sinais (1F), `c85fcfd5`: liberado na releitura.** Na junção, ligar as medidas à pose da cena e medir de novo as falas 19 e 88.
- [x] **Bancadas (1D), `b277d0ae`: liberada na releitura.** Junta a main e a 1C na própria branch e entra logo depois das falas.
- [x] **Celular (2A), revisão de `bc44f752`.** Seis correções: conversa que troca de pessoa e dá amizade errada, semana da mensagem de sexta, lugar no mapa, relato do concurso da Joice, prévia e tiques. Só a 1F ainda chama função retirada da conversa antiga; nenhuma outra frente. *Na main com a 2A, em `8bbf15a0`.*
- [x] **Sombra e nitidez (1E) na main,** junção `ed7f800f`. O Encaixe roda `tools/sombra_solas.py` depois de mexer em arte. Sobras antigas: os dois Joões das camisas e Bento passeando ficam fora do teste, por terem imagem de outro tamanho.
- [x] **Falas (1C) e bancadas (1D) na main,** junções `820dd8b6` e `95f8aa4c`.
- [ ] **Testes Python na main.** Em `f44a8d2a` restavam cinco módulos; `tampos` passou com o Encaixe em `1fbb231e`. Faltam quatro: `chat_contextual`, `chat_roteiro` e `autopiloto_prioridades` (2A), e `identidades_ui` (1B). Toda entrega passa a rodar todos. `test_full_catalog` passou em `7c327e60` (32 casos, 115 s); repetir no fim da onda.
- [ ] **Encaixes da 1D.** 2A: ensinar o autopiloto a responder `teste_animado_tela`. 2B: `coworking_tela_material("demonstracao")` tem dois desenhos, e o da 1D vale com revisão incorporada. 3A: `call teste_animado("st_excluir")` devolve "A" ou "B"; o caso da semana 4 é novo em `TESTES_ANIMADOS`.
- [ ] **Fotos (2F), `eeaf9c25`: liberadas na releitura.** A frente junta a main e liga as quatro cenas à mão, sem trazer falas antigas do patch; `encaixe-2a.patch` espera o celular novo. 37 casos na branch. Falta traduzir os textos de `provas/2f-c/textos.md` e testar na web e em celular.
- [x] **Objetos próximos (1H) na main,** junção `db9db138`. O teste das salas aceita a luminária na chegada da Startup.
- [ ] **Patches feitos antes das falas novas.** Todo patch de cena guardado em `provas/` ou `entregas/` antes de `820dd8b6` pode trazer fala velha. Conferir com `git apply --check` e, se falhar, pôr só as linhas novas à mão.
- [x] **Letra dos aparelhos (D14), votada em 30/12 e ligada em 31/12 (`e6eb1d0d`):** opção 1 (Source Sans 3 ajustada) no celular e no notebook, DejaVu no SGC, letra A nas bancadas. Falta ligar. Os estilos `nb_documento_*`, `miudo_*`, `compasso_*` e `byebyefumo_*` precisam de versão própria para o aparelho. Arquivos e ligação em `provas/fonte/aparelhos/`; as letras também estão em `r17/`.
- [x] **2B com 2D:** o ✓ não cobre mais o texto nos botões de semana (`cf1f4f48`).
- [x] **Conversa no Texto maior (2A):** não separar "R$" do valor na quebra de linha.
- [ ] **Aplicativos pessoais (2E), `7d42c67d`,** revisados, com dez ajustes. Os dois graves: a wiki ensinava a rotina das 72 h errada, e a Copa publicava horário diferente do confirmado; as onze telas foram vistas e aprovadas pela coordenação. A própria 2E liga as cinco cenas que eram da 2C.
- [x] **Aplicativos das empresas (2D).** Na main em `df8573a6`; as cópias do SGC se chamam "com a regra nova" e "com a regra antiga".
- [ ] **Tradução das falas (1C).** Lista em [1c-textos-para-traducao.tsv](entregas/1c-textos-para-traducao.tsv), mais o quadro e o mural de `provas/1c/testes-python.md`. Fazer num lote só, depois que as frentes da onda 1 entrarem.
- [ ] **Notebook (2B), `615a25dc`,** revisado, com nove ajustes. Os graves: citava falas que a pessoa pode não ter ouvido, prazo da exclusão da conta e horário da janela do CAB; telas vistas pela coordenação. Junta depois da 1B, porque contém o `48823662`. Pedidos: "Para continuar" com o que falta de verdade e foto no Papo.
- [ ] **Palavra "selected" em inglês** na leitura em voz dos botões escolhidos, no jogo inteiro. Da 1B.
- [ ] **Pastas criadas por engano:** `C:\x` e `C:\Users\Felipe\dev-null`, de um comando da 2B. Só apagar com a palavra do dono.
- [ ] **Catálogo desatualizado:** `docs/catalogo/data.js` e `map-manifest.json` ainda trazem o aviso antigo da sala de servidores. Gerar de novo no fim da onda 1.
- [x] **Sinais (1F)** se preparam sobre `1fbb231e`; a parte do chat espera a 2A. *Na main com a 2A, em `8bbf15a0`.*
- [x] **Sombra dos bancos** (junção `4c5d7f8c`) com assento na própria arte (Guto e Rafa), da frente Encaixe.
- [x] **Movimento (1A), `06858c73`,** em revisão pelo Astra; telas vistas pela coordenação. A própria 1A liga as chegadas, os momentos da história e o letreiro da 1I.
- [x] **Câmera (2F).** Na main em `e7d325a2`. Não abre sobre o mapa do tempo livre, e o motivo do bloqueio tem fundo.
- [x] **Navegador: "Warning: write error" ao gravar.** O progresso não se perdia; os avisos cobriam a tela. Corrigido na main em `5c324a1b`.
- [x] **Navegador: pacote acima do limite do itch.io.** A versão leve ficou em 703 arquivos e 442 MB (`5c324a1b`).

## Deixado pelas partidas salvas (1B, `17d61187`), aplicar depois da junção

- [x] **1A:** somar a `RW_MOVIMENTO_TELAS`: chat_with_backend, escrita_input, escrita_revisao, escrita_exemplo, planejamento_quadro, aprendizagem_oficina_orientacao, glossario_termo.
- [ ] **Rostos vivos:** `trocas()` em `rostos_vivos.rpy` devolve `[], None` também quando `rw_pausa`.
- [x] **História (1C):** `{termo=...}` nas falas, com o ID preservado (`scene_3_reuniao_inicial.rpy:107`, `intermissoes/saude/s01.rpy`), e `rw_pausa_comeca()`/`rw_pausa_termina()` em `co_16b`.
- [ ] **2B:** `use glossario_palavras(tam)` em `notebook_screen.rpy`.
- [ ] **Coordenação:** `$ rw_audio_chamada()` em `mensagens_recebidas.rpy:102`; retirar de `autosave_marcos.rpy` o mapeamento sem uso.
- [x] **Coordenação, salvamento automático:** `autosave_saida` e `autosave_localizar_marco` leem com `partida_dados`, para um automático estragado não impedir o próximo marco. Com teste. Os automáticos continuam girando sem perguntar, como hoje.
- [x] **Oficina do farol:** “Limpar motivo” aparece escolhido com o motivo vazio; pedir `selected False`.
- [ ] **Vozes:** quem tocar voz de cena consulta `persistent.rw_voz_cenas`.
- [ ] **Textos novos para traduzir:** `provas/1b/relatorio.md`.
- [ ] **Câmera (2F):** conferir no jogo aberto carregar, voltar e pular com o mapa aberto. O sinal do personagem não sai na foto, provado em `evo_camera_sinal`.

## Navegador e vozes (E01, `a838a278`)

- [ ] **Vozes completas não cabem no itch.io (4B, 4C, 4D).** São 5.572 falas, um arquivo cada, para um teto de 1.000 arquivos e 500 MB; o total passaria de 670 MB. O piloto de 29 minutos cabe. Caminhos a medir: juntar as falas por cena em poucos arquivos, reduzir a taxa, guardar as vozes fora do pacote ou pedir limite maior. Levar ao dono antes da 4C. No PC não há esse limite.
- [ ] **Espaço recuperável no pacote leve:** efeitos em WAV (46,8 MB), “Stay Focused” repetida (5,6 MB) e `home_dreamy-Ian-Post-Closer.ogg`, sem uso achado (3,1 MB). Confirmar antes de tirar.
- [ ] **1A com a Web:** na junção, `progressive_download.txt` fica com a versão da `evo/web`. Medir o pacote de novo depois da 1A, da 1E e da 2F.
- [x] **`--reuse-media`** confere o original de cada imagem por hash (`170615ca`). Montar sem ele se a qualidade da compressão mudar.
- [ ] **Celular de verdade:** conferir a versão leve num aparelho real antes de publicar.
- [ ] **Startup, `st_18_lancamento.rpy:103` (3A):** a fala anuncia metade e depois todos; o aplicativo mantém uma pessoa em dez até o plantão de quarta. Acertar a fala.

## Abertura, mar e fotos (votados em 30/12)

- [ ] **Abertura (H16, frente 3F).** Textos e lugares em `achados/implementacao/abertura/`. A pergunta do motivo entra dentro da confirmação do portal, antes de a rota ser gravada (`portal_vagas.rpy:372–388`). Um só Enviar.
- [ ] **Rafa na cozinha, semana 2 (H17, frente 3F).** Troca a praia, por voto do dono. `momentos_da_semana`; o nome vai à caneta no papel da geladeira e volta no epílogo. Sem pose nova.
- [x] **Água viva (M10, frente 3G).** Areia livre, passeio com a Joice, Aterro com a barca. Movimento desligado mostra a ilustração. A 1A já põe brilho na orla e no Aterro: não somar dois efeitos.
- [x] **A onda vira o mês (M11, frente 3G)** e **nome na areia com a Joice (H18, frente 3G).**
- [ ] **Fotos (2F).** Mostrar a quem não estava na cena amplia a C14 (aprovado em 30/12). Câmera de verdade em `09_foto_joice.rpy`. As falas do muro e do pijama nunca aparecem hoje.
- [ ] **Optativa de verão.** `01_mostra.rpy:21` e `02_prova.rpy:19`: chamar assim, porque o semestre só começa na semana 8.
- [x] **Baía no refeitório da Torre.** `intermissoes/corporativo/s01.rpy`, `s04.rpy` e `s07.rpy`: o texto fala das árvores que a imagem mostra.

- [x] **3G em `09_foto_joice.rpy`:** a areia com a Joice entra no fim do passeio, por duas linhas. A 2F preserva a chamada ao pôr a câmera de verdade.

## O que a caixa de fala escondia (T07), para o Encaixe

Fotos em `provas/caixa/defeitos/`. Conferir no código atual antes de mexer.

- [x] `st_02_reuniao_ciclo.rpy:33` a `137`: corpo do Otávio sentado termina num corte reto. O mais visível; precisa das pernas.
- [x] `st_15_gestao.rpy:46`, `107` a `140`: perna de Lorena e Davi termina em ponta ao lado da mesa.
- [x] `st_16b_duas_noites.rpy:66`, `71`, `155`: corpo do Otávio acaba na quina da mesa.
- [x] `st_01_chegada.rpy:99`, `126` e `st_16_codificacao.rpy:37`: a mesa some enquanto o aplicativo está na tela.
- [x] `st_14_comemoracao.rpy:36`: pés da Tainá encostam na mesinha.
- [x] `co_18_implantacao_avaliacao.rpy:332` a `393`: pessoas grandes demais para a entrada da torre.
- [x] Texto e cena não combinam: Rayane "sentada na mureta" em pé (`convivencia.rpy:529`); Dra. Michelle "no computador" em pé (`intermissoes/saude/s04.rpy:150`); Rosângela "não levanta da cadeira" em pé (`intermissoes/corporativo/s02.rpy:114`).

## Vindo da 1A e da 2C (30/12, noite)

- [x] **`RW_MOVIMENTO_TELAS` deixa de existir** quando a 1A entrar: tela nova já para o fundo. Só entra em `RW_MOVIMENTO_SEGUE` a tela que não se lê. Os pedidos antigos de somar telas à lista perdem o sentido.
- [ ] **Planos de rua `cidade_*`:** a câmera antiga anda por 9 s e não para na pausa.
- [ ] **2C, depois da 2A:** sinal no canto da foto nas mensagens com sentimento; `enviada_a` com a resposta de quem recebeu a foto (junto com C14, na 2F).
- [ ] **2C:** o aplicativo tocador recebe `primeiro_favor` quando tiver tela (2E).
- [ ] **Guia visual:** mensagens que chegam sozinhas (aviso no quarto, Papo aberto pelo aviso, foto do grupo) e o papel do mural do campus.
- [ ] **Celular:** no favor concluído, a visita extra não deve aparecer como "pendente" no pé do cartão; esperando a opinião do Astra.

## Esperando o voto do dono (30/12, noite)

- [x] **J17, página `rua-da-ladeira.html`:** largo B2 ("Na porta de casa", minha preferência) ou C2 ("Debaixo da árvore"); Yasmin A (coques, minha preferência), B ou C. Depois do voto: noite do largo, expressões da Yasmin e ligação pela 3H.
- [ ] **"Da Joice" no jogo todo.** A 1A troca os lugares (casa, mesa, jardim). Restam cerca de 45 textos visíveis com "de Joice", como "Caderno de Joice" e "Lojinha de Joice", contra 36 com "da Joice". Passada única depois das junções da onda 1, junto com as chaves em inglês. Fica "desenho de Joice" só onde é assinatura da obra. Vale também para "o nome de Guto".
- [x] **T07, só o texto:** fotos mostradas e opção aprovada pelo dono em 30/12, 23h40.
- [ ] **Página da Joice, encontro da cor à noite na Saúde:** `pagina_joice` falhou uma vez na linha 163 e passou nas duas repetições. Se voltar, anotar o fundo e `cam_ativo` na falha.

## Depois do celular na main (30/12, 22h49)

- Já vieram com a 2A: `encaixe-2a.patch` (foto no fundo do celular) e `encaixe-testes.patch` (sinais). Não aplicar de novo.
- [ ] **2C:** "Rafa mandou um jogo" (`celular_home.rpy:56`) vira o nome de quem mandou.
- [x] **Todas as frentes abertas** juntam a main em `8bbf15a0` antes da próxima entrega.
- [x] **Ladeira, jogos do celular:** cabe como uma troca só, no passeio (`comunidade/final-2.md`, seção 5).
- [x] **Ladeira:** voto dado em 30/12, 23h17: Samuel de tranças (C), vista B, visitas e piada do Pingo. Falta desenhar a dupla de costas, as expressões do Samuel e a versão de dia da laje.

## Notebook e mensagens, 31/12 à 1h

- **2B, terceiro lote (`6a8685d4` em diante):** conversa na largura do notebook, Agenda dentro da moldura, cartões de Favores fechados como no esboço, `agenda_semana_visivel()` e `favor_etapa_situacao()` corrigidas. A 2B recebeu `chat_screen.rpy`, `favores_mundo.rpy` e `agenda_semanal.rpy`. Depois, o Astra relê tudo desde `615a25dc`.
- **2C, Startup:** faltam a vaga do apoio na semana 7, a resposta adiada, o remetente de Joguinhos e a semana em `temas_restantes`.
- **3G:** a frase da sandália vale nos dois passeios (`a5e9c6d6`). Falta traduzir.
- **Ladeira, giz no chão do largo:** a 3H-arte desenha `giz_metade` (chegada) e `giz_inteiro` (fim, com xis e amarelinha), dia e luz dourada. As frases ficam. `evo_lugar_titulo` passa a aceitar só "ladeira" fora do mapa.

- **Escolhas de resposta no tempo livre** (voto de 31/12, item 7): 3A na Startup (9 momentos em 15 mil palavras) e 3C no Corporativo (2 em 16 mil). Toda cena opcional ganha ao menos uma escolha com reação própria, sem aumentar o texto. Depois do J05; em arquivo que esteja com outra frente, espera a junção dela.
- **Roupa nova da Nina e uniformes:** J19 arte entrega, J19 história usa; o sprite entra na lista de figurinos e no guia visual.
- **Encaixe 2, duas observações:** `im_saude_retorno_ivo` (`intermissoes/saude/retornos_pessoas.rpy`) fala em corredor com fundo de consultório, para a 3B; `hud_avisos` (`hud_faixa.rpy`) cobre Valéria em `co_05_entrevista.rpy` perto da linha 82 durante o avanço rápido, conferir no ritmo normal no fim da onda. Traduzir a frase nova de `convivencia_rayane_orla`.
- **2C, recado de Nathalia:** a cena e o Papo dizem "bem mais rápido"; a imagem do ponto de parada (`mapa_screen.rpy`) diz "rapidinho". Igualar ao da cena na passada final de textos.
- **2C, foto larga no balão do grupo:** pedida à 2B em 31/12.
- **H14, respostas extras da TIA NEIDE:** `jogos_conversas` não é gravado por ninguém; a 3C liga depois da junção da 2C (conversa com Ingrid ou Jorge sobre o jogo do pombo).
- **3D, resumo final:** checar `co_bastao_faltou()` antes de ler o primeiro ID (devolve `None` sem bilhete).
- **J05, receita para 3B e 3C** (parecer do Astra, 31/12): acordo e dados na tela bastam para decidir; três respostas paralelas, e a certa não é a soma das outras nem a única que repete a regra; posição à mão; resposta própria a cada engano, sem ditar a certa; o caso muda a evidência e pode ser errado; no erro repetido, apontar o dado a olhar. O acerto do caso não chama `decisao(..., True)` na Saúde nem `co_acerto` no Corporativo: mudaria elogio, ponto e conquista.
- **J03, áudio curto do sábado:** entra agora como balão de áudio com transcrição e som de ambiente já existente; a voz fica para a 4C, só com pedido do dono.
- **P14:** resolvido pela comparação com a ANPD (31/12); conferir só se o texto novo entrou.
- **J01, na junção da 2E e da 3A:** abrir o GranaGo pelo ícone depois do plantão, nas seis combinações.
- **Testes de partidas antigas:** `planos_base` (`game/tests/compatibilidade_planos.rpy`) procura uma fala de Joice que mudou. É gerador de partida da versão anterior e o dono dispensou essa compatibilidade: decidir no fim da onda se sai, junto com `compatibilidade_*`. `preservacao_integracao::save_original_defaults_e_continuidade` é opcional e fica desligado de propósito.
- **Catálogo, fim da onda 1:** `check_catalog_preservation` tem 20 erros e 16 avisos já na main (medido em 31/12 no `03e94a1c`). Separar o que é contrato atrasado do que é perda de verdade antes de regerar o catálogo.
- **`game/tests/autopiloto.ps1`:** nas duas execuções da J18, a limpeza entre rotas parou (causa ainda não investigada; suspeita: `game/saves` vazio como arquivo na cópia) em "Confira a pasta antes de remover" e a segunda rota não roda. Rodar uma rota por chamada ou ensinar o script a pular quando `saves` é arquivo.
- **J18, tradução:** 33 textos novos e 10 que saíram, em `X:/dev-tmp/requirements-whisper/evolucao/j18/comparacao/provas/textos-novos-e-removidos.txt`.
- **J05, peças comuns:** papel com a regra, contagem de enganos do caso e coluna das respostas vão para `game/scripts/mechanics/leitura.rpy` (3A faz). 3B e 3C usam depois que a 3A entrar na main.
- **Ensaio da junção, 31/12 7h05:** 2B, 3H, J18, 3F, 3B e 3C se juntam sem conflito. Quem entrar depois ajusta: 2E com 3F em `portal_vagas.rpy` (duas colunas com o motivo da 3F e estilos `app_nb_` da 2E); 2E com 3H em `tools/test_music_player.py` (somar os campos); J19 com 3H em `lugar_titulo.rpy` e no teste (`ladeira` e `campo` juntos); 2C com 2B em `chat_screen.rpy`; 2C com 3H em `intermissao_fluxo.rpy`; 3A com todas em `autopiloto.rpy` e `tools/test_encaixe.py`.
- **J05:** `leitura.rpy` entra na main antes do resto da 3A (branch `evo/3a-leitura`). No Corporativo, o caso do RF-05 se chama "proposta de emenda".
- [ ] **J17, depois da junção:** traduzir 329 textos (`X:/dev-tmp/requirements-whisper/evolucao/3h/textos-novos.md`); README da arte ainda cita `ladeira_luz(passeio=True)`; `esbocos.md` sem entrada para a J17; `robo_pingo_sentado.webp` sem uso; quem entra às 19h em ponto e começa a missão no mesmo minuto passa da rua de noite para a luz dourada.
- [ ] **Fim da onda 1, limpeza da narração antiga:** conferir com a lista do `brazilian-humanizer` (lida em 31/12, sem instalar). Casos já achados: "refletindo sobre os desafios e aprendizados do dia" (`scene_4_retorno_casa.rpy:69`), "destacando que todos colaboraram" (`scene_21_avaliacao_final.rpy:80`), "explorar não só o que o…" (`scene_9_retorno_casa_sem2.rpy:47`), "rapidamente" sem função (`scene_4:83`, `scene_5:32`), "ambientes dinâmicos" no portal e travessão em 28 textos de tela e narração. Não mexer nos que são de propósito: a etiqueta da mochila, o anúncio exagerado da feira e os requisitos vagos dos exercícios. Mudar o português antes da 2ª leva da tradução.
- [ ] **Abertura (3F):** `scene_1_quarto_vaga_legado` só servia a partidas antigas; tirar junto com os testes de compatibilidade dispensados.
- [ ] **"Jogo salvo" por cima do aviso de conquista** no mapa (31/12): com os miúdos.
- [ ] **Regra das ilustrações:** nenhum `call` de label entre `cg_mostrar` e `cg_retirar`; `tools/test_cgs.py` confere o roteiro inteiro a cada junção.
- [x] **Lote 2 na main em `74254d6c` (31/12, 9h42):** 2C e tempo livre da 3C.
- [ ] **Suítes largas que passaram das frentes para a junção (31/12, 9h48).** 3B: `cena_olhar documentos_estudos evolucao_saude mentoria_saude_sonia oficina_saude retornos_continuidade rotas sa_cadastro_demonstracao temas_restantes`. 3A: `ponta_a_ponta intermissoes retornos_continuidade`. Tradução: `evo_celular evo_conversas evo_letreiros evo_lugar_chegada evo_lugar_titulo evo_preferencias evo_produtos`. Jogos (`cda2fdba`, em revisão pelo Astra): `intermissoes convivencia planos_g2 jogos_convivencia evo_mensagens evo_conversas joice_celular joice namoro encontros_semana7 evo_jogos evo_retomada autosave_marcos evo_tempo_livre_corporativo evo_emotes evo_celular rede` e autopiloto `startup:primeira startup:aleatorio:1 corporativo:ultima`; com a J19, manter `if cv_id != "rafa_cozinha"` na despedida de `convivencia_encontro`; para a 3D, `jogos_epilogo` e `jogos_fim_rafa` em `epilogo_vivo.rpy`. Miúdos: `audio_local retomada_interface`. 2E: as nove do parecer.
- [ ] **Lote 3, conflitos medidos com a main de 9h42:** 2B em `chat_screen.rpy`; 2E em `audio_voice_cues.json`; 3A em `emotes_cenas.json`, `st_16`, `st_17` e `st_18`; jogos-conversas nos três catálogos de som e emotes. Sons, J18, J19, 3B, 3D, fotos, miúdos e tradução entram sem conflito. A 2B repete a leitura cruzada do notebook (`evo_mensagens.rpy:223–263`) e a largura das fotos de grupo.
- [ ] **Nina (J19):** conferir na junção as quatro roupas: vestido no concurso, folhagem no cineclube, uniforme no campeonato e andorinhas (`passeio_*`) no lugar de `alternativo_*`.
- [ ] **Sons dos lugares:** `evo/sons` `b1e7b702` aprovada pela coordenação em 31/12, entra no lote 3. O dono ainda não ouviu: pôr as cinco prévias (`X:/dev-tmp/requirements-whisper/evolucao/sons-d99669/entrega/*.ogg`) no guia do fim da onda. O patch da J19 vai com a história.
- [ ] **Saúde (3B), parecer do Astra em 31/12:** oito achados em correção (`relatorios/rev-3b-a.md`). Encaixe da 3D: Emily no epílogo usa o primeiro bilhete, a omissão e o resumo.
- [ ] **Nina, roupa de passeio:** arte pronta em `evo/mapa-arte` `87421587`, aprovada pela coordenação em 31/12. A história (J19) liga nas cenas. As poses `alternativo_*` ficam no projeto porque rosto e sombra do passeio leem os registros delas.
- [ ] **Suíte de percursos:** o favor do robô entrou no grupo K de `revisao_percursos`. Todo favor novo precisa entrar em `GRUPOS`.

## Yasmin, Samuel e falas da Saúde (31/12)

- Yasmin e Samuel: vozes e falas reprovadas pelo dono. Nada deles é gravado nem traduzido de novo até a proposta de `evo/criancas` ser aprovada. Depois, atualizar `docs/personagens.md`, `23_robo.rpy`, `robo_tiras.rpy`, `ladeira.rpy`, a tradução e o lote `presenca-robo-espera`.
- Divisão das falas: aprovada em 31/12 (`debate-falas-saude.md`). 3B aplica na Saúde, 3C traz `evo/3c-falas`. Ao juntar, conferir por `presenca.py` e que nenhuma cena perdeu fala nem informação.

- [ ] **J17, revisitas das crianças** (pedido de 31/12, 11h30): progressão de aprendizado, desafio nos jogos do celular e "como se faz um jogo", com os dois. Astra escreve em `comunidade/criancas-revisitas.md`, Opus critica, o dono lê. Substitui `ladeira_pingo_no_pombo` como única conversa.
- [ ] **4B, revisão do Opus (31/12):** dois consertos só do navegador antes de juntar: voz que não baixa derrubava o jogo uns 3 minutos depois, e "Onde eu parei" não tocava sozinha. Juntar no mesmo lote de `evo/vozes-falas`, porque o texto de Preferências já promete as falas. Depois, traduzir "Repetir fala", "Repetir" e a frase de Voz das cenas.
- [x] **4D, web:** `+ voice game/audio/voz/**` antes de `+ music game/audio/**` em `progressive_download.txt`. A regra atual aponta para `game/voice/`, que o jogo não usa.

## Junção em andamento (31/12, 12h45)

Branch `evo/junta` em `X:/dev-tmp/requirements-whisper/trabalho/evo-junta`, por cima de `c7547600`:

- [ ] Lote 5: conversas dos joguinhos (`5c7f26bc`). Lote 6: mais aplicativos (`586beec7`). Lote 7: mais notebook (`6d8fcf2a`), Histórico e tocador (`091ce25a`) e falas (`89650915`). Lote 8: mais Startup com P14 (`376a0380`). Lote 9: mais Corporativo com a divisão das falas (`1213e114`).
- [x] `evo/gente-historia` traz `evo/junta` antes de entrar; é a única com conflito.
- [ ] **Guia:** `tools/guia/quadros.json:2050` cita a pergunta antiga da senha; agora é "A senha só muda depois de confirmar a identidade. Que caminho a central usa?"
- [ ] **2B:** clique perdido em `fim_da_semana`, uma vez, sem repetir; pista no relatório da 2B. Lista repetida de aplicativos com a 2E (`NOTEBOOK_APPS` e `CEL_APPS`).
- [ ] **2E:** no quarto do epílogo, o Notebook abre a nota da entrega, não a Mesa. Conferir se é o que queremos.
- [x] **Cabelo da Nina** (`evo/nina-cabelo`): entra depois de `evo/gente-historia`.
- [ ] **Provas (13h):** no lote 5, a `rede` falhou em três casos da Startup, porque a mensagem de Davi sobre o joguinho agora chega antes do convite de Rafa. O jogo está certo; o teste foi corrigido em `ff8a771f`, no `evo/junta`. Os pilotos dos lotes 5, 8 e 9 não rodaram (o `junta.sh` não conhece esse formato) e vão no lote 10 com `junta2.sh`: três jeitos na Startup e três no Corporativo. A junção na main é o conjunto inteiro do lote 10, quando os lotes 5 a 10 passarem.
- [ ] **Startup, tempo livre:** as escolhas novas da 3A encurtaram o que se lê em cerca de 60 cenas (10% a 37%). Voltou para a 3A repor com fala natural; o conjunto só entra na main depois disso. Medida: `python tools/palavras_por_cena.py main <branch> game/story`. As outras frentes não encurtaram nada, salvo três blocos da 3B (`scene_17b_hoje` −18%, `scene_17b_requisito` −13%, `scene_19` −1%).

- [ ] **Falas naturais** (`7c555217`): já na junção. Faltam 15 trocas da 3B, 8 da gente-historia, as do tempo livre com a 3A e as mensagens do Papo. Depois, `tools/guia/quadros.json:4864`, `tools/guia/curadoria/saude.json` 317 a 319 e `curadoria/startup.json` 304, 828, 832 e 836 guardam textos antigos.
- [x] **Curtir mensagem** (`evo/curtir`, sai da junção): entra depois das mensagens do Papo.
- [x] **Continuidade no Corporativo:** a inspeção dura "cinco horas" em `co_11:205` e "quatro horas" em `s03:40`; a cena vai das 14h às 19h25.
- [ ] **Provas (13h40):** os lotes 5 a 11 pararam, com 41 suítes aprovadas, porque repetiam teste e passavam à frente das outras frentes. O resto roda uma vez só no lote 12, sobre `7c555217`. Com a 3A: `evo_mensagens` (a mensagem de Lorena na semana 8 não chega), `evo_emotes`, `temas_restantes`, `interiores_integracao`, `emotes_curadoria_20261115`, `hud_faixa`, `ponta_a_ponta` e os três pilotos da Startup.
- **Inglês (31/12):** `evo/trad` e `evo/traducao-2a` não entram uma a uma. Entram juntas, no fim, com uma religação só: [pedido](pedidos/ingles-final.md).
- **"Rafa" fixo (31/12):** a cada junção, procurar o nome escrito em texto de tela e trocar por `NOME_NPC_ROOMMATE`. A `evo/gente-saude` faz a primeira passada sobre `evo/junta`; faltam 3D, 3B, 3E, gente-historia e jogos-conversas.
- [ ] **Fotos (`a475dec4`), revisão do Astra em 31/12:** corrigir antes. Em correção: câmera comum copiava o retrato privado da Joice, falas sobre gestos que a foto não mostra, gente que reconhecia quem ainda não conheceu e duas escolhas sem resposta.
- [x] **Luz da Startup e café da Joice:** na junção desde 31/12, 14h33 (`db4e55a1`). Falta a arte de dia da sala de arquivo e da coxia, e as quatro imagens da Joice no café sem gotas no vidro; em produção na mesma frente.
- [x] **Referências de voz:** as 50 animadas estão no elenco (`aa696dd1`). As crianças ficam com a voz B e a C aprovadas.
- [ ] **Lote 13:** `evo_notebook_rotas` achou o fim de semana da semana 4 da Startup sem lembrete no caderno, corrigido em `a3924fac`. `jogos_conversas` corrigida em `0b73dca5`. `retornos_continuidade` falhou num caso por limite de 5 s; repetindo sozinha.
- [ ] **Saúde completa (`1e601d4e`):** na junção desde 31/12, 14h45 (`cbaed6dc`). Emily foi de 200 para 157 falas (28% para 21%) e o total subiu de 724 para 731. Revisão do Astra em andamento sobre as nove perguntas e as falas divididas. Depois dela, gravar `entrevista-doutoras-espera` (15 falas).
- [ ] **Bilhete da mesa:** há uma tela por rota; juntar numa só depois das três rotas na `main`, se não mudar o que aparece.
- [ ] **Branch `evo/3b-vozes`** (`0d92ffed`): obsoleta, substituída pela divisão nova; apagar na limpeza final.
- [x] **Voz no navegador (31/12, 14h50):** resolvido em `evo/junta`. Baixar cada fala na hora deixaria a primeira vez muda, então as três cenas e a mensagem da Claire vão dentro do pacote (cerca de 8 MB) e as outras falas ficam só na versão de computador. `build-itch-web.py` separa pelo `grupo` de `voz_cena.json`.
- [ ] **Saúde, revisão final do Astra (14h47):** cinco perguntas ainda aceitavam duas respostas ou davam pista (tempo de resposta, resumo, cópias no chat, campo "outra" e caso da HAD) e o exemplo do Fagerström falava em teste já feito. Em correção na 3B.
- [ ] **Curtidas no Papo (`525b8703`):** na junção desde 31/12, 15h, revistas pela coordenação. 37 respostas de quem joga recebem curtida de 20 contatos e de um grupo; Davi e o colega de casa comentam a primeira. Rodar na junção: `evo_curtir chat_roteiro evo_conversas evo_celular evo_papo_audio evo_mensagens evo_notebook`. Cinco textos para o inglês em `X:/dev-tmp/requirements-whisper/evolucao/curtir/relatorio.md`.
- [ ] **J18, Feche a saída (`08179616`):** na junção desde 31/12, 15h. Dez pontos do Astra resolvidos; o último, a simulação que andava durante a leitura, com 8 casos que falhavam antes. Rodar na junção: `rede` e `rede_centro`.
- [ ] **Céu da areia (pergunta do dono, 31/12, 15h10):** na vista da areia (`praia_areia_*`, abertura e visita livre) o mar anda, mas as nuvens ficam paradas; no calçadão da orla e no Aterro elas já andam. Pôr nuvens lentas ali com as peças que já existem, parando com o movimento desligado. Com a frente da luz, depois da arte.
- [x] **Yasmin e Samuel (`c6d807f8`):** na junção desde 31/12, 15h08 (`cf199873`), com as 36 trocas e nenhuma fala gritada (eram 84). O tom da mão da avó foi acertado em `76dc052e`. Rodar na junção: `evo_voltas evo_robo evo_ladeira`. Gravar os três lotes `-espera`.
- [ ] **Fim da história e quarto, 3D (`7e01694a`):** na junção desde 31/12, 15h10; revisão do Astra aberta. Rodar na junção: `epilogo_vivo evo_final finais finais_telas quarto_interativo quarto_progresso` e o piloto da Saúde. A 3E liga `epi_vaga_explorada` ao mostrar a vaga. `final_joice.png` ficou sem uso: decidir na limpeza e acertar o guia (`tools/guia/curadoria/joice.json`, `mundo.json`). 296 textos para o inglês.
- [ ] **`test_fusoes`:** Lorena se funde consigo mesma em `st_16_codificacao.rpy:295`; com a frente da luz.
- [ ] **Saúde e Rafael (`fb79f212`), gente da cidade (`ea74da6b`) e cabelo da Nina (`f1a3b657`):** na junção desde 31/12, 15h12 (`f36dafea`, `fff7ef7a`, `a85931e1`), lint limpo e 119.363 palavras (eram 115.926 antes das três). Releituras abertas: Opus na Saúde, Astra na gente da cidade. Rodar na junção: `evo_gente evo_gente_saude convivencia jogos_conversas mapa_convites mapa_presenca evo_lugar_titulo evo_lugar_chegada intermissoes agenda_semanal cidade_aberta cidade_viva planos_g2 favores campeonato audio_local fachadas_transporte encontros_semana7 joice` e o piloto das três rotas.
- [x] **Conferência do sol:** a regra das 16h no coworking, no café e no Aterro virou 17h30, igual a `sol_baixo()`. Ela achou a cena da Bia no fim da história com pôr do sol às 17h20; agora são 17h40. Restam quatro avisos conhecidos: a areia, que é montada por código, e três recados de voz que ainda serão gravados (`resto-3`).
- [x] **Releitura da Saúde (Opus, 31/12, 15h16):** pode ficar. O relógio do café da `scene_20` e as duas falas entraram na junção. Falta uma captura do SMS na sala de reuniões, chegando pelo mapa, e o piloto da Startup e do Corporativo para ver a conversa do nome na ordem nova.
- [ ] **Parecer do fim da história (Astra, 31/12, 15h18):** corrigir antes. Com a 3D: lembrança do dia seguinte no quarto, foto retirada que volta e coração herdado, celular que escurece a regra da Bia, pessoa que se apresenta duas vezes, ponto da semana 7 sem explicação, prova de zerar rotas e seleção perdida ao carregar. Com a 3E: gravar `epi_vaga_explorada` e tirar "Rafa" fixo de `outras_vagas_telas.rpy`. A junção não vai para a main antes disso. Parecer em `EVO/relatorios/rev-3d.md`.
- [ ] **Segunda leitura da gente da cidade (Astra, 31/12, 15h24):** corrigir antes. Decidido pela coordenação: a semana 6 fica para a padaria e a novidade da cozinha espera; no máximo duas pessoas por tarde, contando quem está junto; os encontros novos e a cozinha do Rafa não somam na nota, como a página prometia; os avisos da Copa citam 16h e 16h30; o almoço dos primos é só na semana 7. Parecer em `EVO/relatorios/rev-gente-2.md`. A junção não vai para a main antes disso.
- [ ] **Ligações, Vó, outra vaga e print riscado, 3E (`2a641d1b`):** na junção desde 31/12, 15h56 (`9d9a378d`), lint limpo e 120.889 palavras. O convite do epílogo já lê a vaga aberta. Revisão do Astra aberta. Rodar na junção: `evo_ligacoes evo_ligacoes_percurso joice_celular mundo_rotina dispositivos rolagem_toque evo_celular evo_mensagens encontros_semana7 revisao_percursos rotas` e o piloto das três rotas (`evo_mensagens::percurso` leva uns 17 minutos). 533 textos para o inglês, em `EVO/3e/textos-novos.md`.
- [ ] **Gravar depois da revisão da 3E:** `ligacoes` (118 falas) e os 13 áudios da Vó, agora em `papo.json`. Uma fala que a revisão trocar não pode ser gravada antes.
- [ ] **Texto maior no grupo da Saúde:** "Projeto ByeByeFumo" quebra a linha no cabeçalho e a lista de pessoas vaza para a conversa (`chat_screen.rpy`). A revisão da 3E propõe a correção.
- [x] **Limite de 5 s nos testes:** `gestos_figurinos` e `retornos_continuidade` estouraram o tempo com o computador cheio. Passaram a 45 s em `a862f6b4`, como as outras. Rodar as duas de novo no próximo lote.
- **Vagas de teste (31/12, 16h02):** o dono perguntou se dá para paralelizar mais. O gerador de vozes ocupa uns 10 GB da placa de 16 e segura três das seis vagas; cada jogo usa cerca de 0,6 GB. Aberta a vaga 7 durante a gravação (`VAGAS="7"`, `EVO/junta3.sh`). Quando a gravação acabar, voltam as seis, mais a sétima se a placa e o processador aguentarem.
- [x] **Ajustes da Saúde, 3B (`ad39e4d7`):** na junção desde 31/12, 16h07 (`63c0eff8`). As 15 falas da entrevista das doutoras saíram da espera. Rodar na junção: `evo_saude mainquest_documentos documentos pausas_conversa revisao_aprendizagem`.
- [ ] **Parecer das ligações, 3E (Astra, 31/12, 16h07):** corrigir antes. Decidido pela coordenação: a Vó retoma de onde parou; a conversa com Jorge não fica no Histórico; nunca duas ligações no mesmo dia; a Vó e o Davi contam entre as três mensagens da semana; a comparação das vagas fica no notebook; o print congela os lançamentos. Parecer em `EVO/relatorios/rev-3e.md`.
- [x] **Três cenas com voz (31/12, 16h05):** 144 de 149 falas no jogo (`1ee0ddf2`), 10,4 MB. As outras cinco ganharam direção nova e vão no lote `fecha-1`, com as 15 das doutoras. A hesitação da Bia virou "Sei lá... modo escuro, acho?" (`st_05_entrevista_247e6a9c`, no lugar de `8e1425b0`): na religação do inglês, usar o identificador novo.
- [ ] **Voz nas tiras do robô (`6070c197`, 31/12, 16h11):** as falas de `game/data/robo_tiras.rpy` são dado e estavam sem quem as tocasse. Agora `robo_voz()` toca, a chave sai do texto e Bento e Aline entraram junto com as crianças (58 falas). Falta gravar (`criancas-1..3` e `fecha-1`) e publicar.
- [x] **Limite de tempo dos testes (`6070c197`):** o motor desistia com 5 segundos sem mudar de passo, e três suítes falharam só porque o computador estava cheio. O mínimo passou a 45 segundos em `game/tests/global.rpy`; quem pede mais continua com o seu.
- [ ] **Lote 13 (`aabf0411`):** 51 de 56 passaram. As cinco que falharam já têm correção: `jogos_conversas`, `evo_notebook_rotas`, `gestos_figurinos` (repetindo no `rep13`), `retornos_continuidade` (passou) e `planos_g2` (no lote 14). Recibos em `EVO/provas/lote13`.
- [x] **Correções do fim da história, 3D (`ff887c6c`):** na junção desde 31/12, 16h22 (`d39f7c32`), com um teste por defeito. Rodar na junção: `epilogo_vivo evo_final finais finais_telas quarto_interativo quarto_progresso` e o piloto da Saúde. Quem concluiu rotas numa versão anterior precisa concluir de novo para liberar o caso da Bia.
- [ ] **Notebook citando fala que ninguém disse (`97248804`):** a divisão das falas da Saúde tirou da reunião a frase do Lucas que o registro "Ciclo de vida do software" cita. Agora a página cita a Daiana, na mesma cena, e entra logo depois da fala dela. O `rep13` pegou; repetir `evo_notebook_rotas` no próximo lote. As outras três repetições passaram.
- [x] **Mensagens de voz da Claire (`5cc76bcf`, 31/12, 16h28):** as quatro falas estão no jogo, no Maya1, com receita em `docs/vozes/claire.py`. Falta a escuta do dono. O modelo, o SNAC e `X:/dev-tmp/requirements-whisper/maya1/deps` ficam no disco até ele aprovar, para poder refazer; depois, apagar.
- [x] **Miúdos, segunda entrega (`ca4c1dba`):** na junção desde 31/12, 16h33 (`66f600a9`). Cada cena diz o próprio dia com `cena_dia()`, e o celular segue. As sete cenas novas já levam a marca. O "Jogo salvo" por cima da fala não acontece em jogo. Rodar na junção: `evo_tempo cidade_viva hud_faixa_colisoes agenda_semanal evo_startup evo_corporativo evo_sabado joice_tintas envio_e_passos evo_retomada retomada_interface interface evo_telas evo_camera evo_movimento dispositivos_capturas fachadas_transporte` e os pilotos.
- [ ] **Faixa do aviso com Texto maior:** a barra colorida dos cartões de três linhas fica 7 px mais curta que o cartão (`hud_aviso_cartao`, altura fixa de 84 em `hud_faixa.rpy`). Desenhar a faixa como `foreground`. Feito na junção em 31/12; falta olhar a captura `hud_simultaneos` no próximo lote.
- [x] **Arte que faltava e nuvens da areia (`7ba52143`):** na junção desde 31/12, 16h36 (`ff6c1037`). Sala de arquivo de dia e de noite, coxia do Demo Day de dia, quatro imagens da Joice no café sem gotas e nuvens lentas na vista da areia. `test_fusoes` passou depois do acerto em `st_16`. Conferi as nove imagens e as nuvens. Pranchas em `EVO/provas/luz-da-hora`. Rodar na junção: `arte_luz_da_hora evo_mar evo_abertura cgs cgs_favores_reuso`. Falta registrar as nove no catálogo ao fechar a onda.
- [ ] **Lote 14 (`97248804`):** 36 dos 43 grupos passaram, mais o piloto da Saúde. Sete falharam. Seis esperavam cenas ou frases antigas (nome do Rafael, ficha apagada, fala da Joice, menu da mudança no SGC, letreiros da padaria e do campo, domingo da semana 7) e foram acertados em `74674b9e`. `fachadas_transporte` e um caso de `rede` estouraram o tempo com a máquina cheia. Os sete repetem em `rep14`. Recibos em `EVO/provas/lote14`.
- [ ] **Sinal de escolhido:** o ✓ cobria a primeira letra em "Normal" e "Movimento na tela" (teste animado) e o nome da página de partidas. Corrigido em `48be1fe8` e no commit seguinte. Olhar no próximo lote: `evo_saude evo_corporativo evo_partidas`.
- [x] **Gente da cidade corrigida (`09710362`):** na junção desde 31/12, 17h04 (`3678651f`). Duas pessoas por tarde, contando quem entra na conversa. Encontros e cozinha do Rafael fora da pontuação. A semana 6 é da padaria, e a novidade da cozinha espera a 7 ou a 8. Almoço dos primos só na 7. Conferi o diff do jogo inteiro. Na Startup, quando Rayane e Guto estão livres, só Rayane entra na cena da academia. A Lorena dobrada em `st_16` já estava corrigida na junção. Rodar: `evo_gente evo_gente_saude convivencia jogos_conversas finais evo_aplicativos mapa_convites mapa_presenca evo_lugar_titulo evo_lugar_chegada intermissoes agenda_semanal cidade_aberta favores campeonato encontros_semana7 joice audio_local` e pilotos. `evo_aplicativos` inteira estourou o tempo em 18 casos na frente; repetir com o limite novo.
- [x] **4D, créditos e versão leve (`f0354fd5`):** na junção desde 31/12, 17h09 (`e28446a6`). Tela Sobre em quatro páginas, com a frase da Boson AI. Textos da loja em `docs/itch/`. Pacote leve de 476,8 para 433,0 MB, medido antes das vozes do elenco. Na junção, os efeitos antigos sem origem saíram dos pacotes e a linha de créditos do epílogo foi acertada (`f454395e`). Rodar: `evo_sobre evo_telas capa_menu_principal music_player audio_direction audio_reacoes evolucao_corporativo` e som de viagem no pacote.
- [ ] **Pergunta ao dono antes de publicar: dez músicas antigas sem licença registrada** (11 arquivos em `game/audio/music`, já presentes na 1.8.0 publicada). Quatro trazem etiqueta da Artlist, e duas delas dizem "All Rights Reserved". Se não houver licença que cubra jogo distribuído, trocar por trilhas próprias: basta mudar as 11 definições de `audio_library.rpy`, os créditos e a lista de `docs/itch/creditos.md`. Preparar as trilhas novas depois das gravações de voz, porque as duas usam a placa. Só trocar com a resposta.
- [ ] **Higgs Audio v3 e jogo público:** o dono já sabia que a licença é só sem fim comercial (`votos.md`). A seção III permite demonstração sem fim comercial acessível ao público, com crédito. Na página do itch.io, conferir antes de publicar que não há preço, anúncio nem pedido de doação.
- [ ] **Conferir na internet:** licença dos pesos do Stable Audio 3 Small-SFX (se pede frase de crédito) e do Maya1; origem do som do despertador, ou trocar por um próprio.
- **Licenças conferidas em 31/12, 17h16:** a Artlist diz, na própria ajuda, que música dela em jogo exige o plano Enterprise. As assinaturas comuns não cobrem. O Maya1 (voz da Claire) é Apache 2.0, na página do modelo. A licença comunitária da Stability não pôde ser lida: a página veio sem o texto. Falta confirmar a frase de crédito dos efeitos.
- [x] **Abertura:** quem ia direto ao currículo ficava sem o áudio da Vó e sem o contato dela. Os dois caminhos agora guardam a mesma mensagem (`234e3622`).
- **Vozes, 1ª parte do elenco na junção (`dae99a03`):** 54 falas novas, 202 arquivos no total. Seis falas recusadas voltam no fim da fila (`refaz-2`): quatro sem grito, uma por grafia de "backend" e uma porque o nome da Daiana saía "Diana".
- [x] **Fotos, 2ª parte corrigida (`a4d5f9da`):** na junção desde 31/12, 18h (`a5414ed9`), lint 0 e 44 testes Python. Releitura do Astra aberta (`rev-fotos-3`), junto com a do que entrou hoje sem segunda leitura (`rev-hoje`). Rodar na junção: `evo_fotos evo_camera favores_integracao favores_historias evolucao_favores_06_10 cgs_favores_reuso evo_mensagens`. Aberto: fundo montado com `scene expression` grava "Rio de Janeiro" como lugar da foto (`st_sabado.rpy`).
- [x] **Mapa do celular na padaria e no campo:** não dizia onde a pessoa estava. Corrigido (`93c25f2e`); era a falha de `evo_celular` no lote 15.
- **Ligações nos testes:** quem entra direto numa cena com ligação precisa marcar `ligacoes[...] = "atendida"`. Corrigidos `cidade_viva`, `temas_restantes`, `cronologia_semanal` e outros quatro.
- [x] **3E corrigida (`9e85970d`):** na junção desde 31/12, 18h (`05c5b449`), lint 0, 44 testes Python, 121.633 para 122.141 palavras. Otávio (semana 2) e Vinícius (semana 7) falam ao vivo quando o celular já tem três conversas na semana. Releitura do Astra aberta (`rev-3e-2`). As 135 falas (`ligacoes` 119, `papo` 16) só vão para a gravação depois dela.
- **Lote 17 (31/12, 18h):** roda sobre a junção com fotos e ligações e leva o que faltava do lote 15, encerrado porque a base tinha ficado velha. Recibos dos lotes 15 e 16a em `EVO/provas`.
- **Três releituras do Astra (31/12, 18h), todas "corrigir antes":** pareceres em `EVO/relatorios/rev-fotos-3.md`, `rev-hoje.md` e `rev-3e-2.md`.
  - [x] (na junção em `0d2f92eb`, 31/12, 19h; o lote 18 confere) `evo/fotos`: orla, reentrada ao guardar, álbum cheio, apresentação da Joice, recusa no teste, Papo depois de voltar, falas e lugar da foto.
  - [ ] `evo/3e`: ligação e print pela mochila (A), duas ligações no mesmo dia (B), foto do Rafa, hora da Sônia, Vinícius ao vivo.
  - [ ] `evo/relogio` (frente nova): itens 1 a 3 do `rev-hoje` e item C do `rev-3e-2`, com teste de dia e hora nas três rotas.
  - [x] Coordenação: emoção de dez falas (`3b71cf20`), crédito do Maya1 na loja, "parte das músicas" com IA, áudio da Vó no navegador (`5e686da4`, `evo_sobre` certo).
  - [ ] Antes de publicar: origem do despertador, dez músicas (resposta do dono), `config.version` 2.0.0.
- **Vozes na fila (31/12, 18h):** `ligacoes-1..3` com 135 falas, depois de `refaz-3`.
- **Costura (31/12, 18h16):** três frentes abertas, `evo/costura-cena` (Opus), `evo/costura-telas` e `evo/costura-historia` (Astra). Cada uma faz o mapa, aplica o que pode e deixa para depois os arquivos das frentes de correção. A revisão é do outro modelo.
- **Lote 17 (31/12):** quatro partidas inteiras, percursos das ligações e das mensagens e mais 22 suítes certas. As quatro falhas eram testes que não conheciam a padaria, a frase nova do convite e a ligação da Sônia (`2e398581`).
- [ ] Olhar de novo se voltar: `favor_com_a_camera` (orla, texto maior) seguiu uma vez pelo caminho sem câmera e não repetiu em 120 tentativas.
- **Vozes (31/12, 19h):** 361 arquivos no jogo; dez falas refeitas em `refaz-4`, no fim da fila.
- [x] **Costura da história (`evo/costura-historia`, 26 pontos):** na junção em `3e34f463`, 122.146 para 122.716 palavras, nenhuma cena menor. Opus relê e procura mais quinze.
- [x] **Costura das telas (`evo/costura-telas`):** na junção em `6ca2623c`. Regra em `docs/design/regra-de-tela.md` e guarda em `tools/test_regra_de_tela.py`. Opus relê e olha as pranchas. A letra dos aparelhos agora sai de `gui.aparelho_text_font`, à espera da D14.
- [x] Ajuda: coluna das teclas de volta (`e6eb1d0d`).
- [x] **História, segunda leva:** na junção em `a6b3a893`, 122.716 para 123.148 palavras. A terceira leva, com trechos da Saúde que ainda resumem, está com o Astra.
- [x] **Ligações relidas:** na junção em `ed34cf35`. Faltam os dois casos de duas ligações no mesmo dia, o print da Ladeira e o avanço automático (`relatorios/rev-3e-3.md`).
- [x] **"Jogo salvo" na viagem:** cobria a dica de pular; agora espera a chegada (`93847038`).
- [x] Medidor de linhas repetido com as falas da terceira leva: 11.118 blocos, nenhum corte (`7bcd55d0`).
- [ ] Dono ouvir os sons ao abrir e fechar celular, documentos e atividades: ficaram mais frequentes, e na rodada 12 ele os achou abafados.
- [x] **História, terceira leva:** na junção em `e5a1204d`, 123.149 para 123.240 palavras. A costura da história está completa. Textos para o inglês em `entregas/costura/textos-novos-historia.md`.
- [x] **Letra certa dentro dos aparelhos e seis alinhamentos:** na junção em `1a5d5d48`, com guarda que segue o estilo herdado. O Astra fez depois da releitura do Opus (`relatorios/rev-telas-2.md`).
- [ ] **Voz do Sérgio:** as sete falas foram recusadas porque a matriz tinha trechos em 419 Hz. Matriz nova a partir da voz aprovada, no fim da fila (`EVO/vozes/sergio`). Se nenhuma servir, as falas ficam sem voz.
- [ ] 118 textos com `_()` e `.format()` fora das telas costuradas não traduzem: `entregas/costura/textos-sem-traducao.md`, para a religação do inglês.
- [ ] **Perguntas de quem joga no Papo** (voto de 31/12, 21h25): frente `evo/perguntas`, Opus escreve e Astra relê. Aberturas do mesmo molde e perguntas de questionário.
- [ ] **Acabamento das cenas** (voto de 31/12, 21h35): `evo/ar-ladeira` (Opus) e `evo/acabamento` (Astra), a partir de `evo/costura-cena`. Página de antes e depois em movimento no fim.
- [ ] **Auditoria independente** (voto de 31/12, 21h55): visual (Opus) e história, sistemas e junções (Astra), sobre `evo/junta`. Repetir na versão final.
- [ ] **Mesmo lugar, mesmos efeitos em todos os planos:** na sala dos servidores, no plano da Neide, só a máquina antiga pisca e os racks do corredor ficam parados. Com `evo/acabamento`, com guarda em teste.
- [ ] **Piso de acabamento em todas as cenas** (voto de 31/12, 22h05): tabela por fundo do que a arte mostra e do que se mexe, com teste que reprova a cena abaixo do piso. Com `evo/acabamento`; a ladeira segue em `evo/ar-ladeira`.
- [ ] **Partida com os efeitos ligados:** os pilotos desligam as transições e, com elas, todo movimento de cena. Na prova final, uma partida por rota com tudo ligado, medindo se cada fundo se mexe.
- [ ] **Lugares abertos inteiros** (voto de 31/12, 22h15), com `evo/abertos`: Aterro com mar, barca, nuvens, folhas e aves na mesma cena, e o bondinho; depois orla, praia, praça, ruas e terraço.
- [ ] **Cada cena contra a melhor versão que já teve:** planos, paralaxe, reflexo, luz, filtro, transição e pequenos movimentos. Com a auditoria visual.
