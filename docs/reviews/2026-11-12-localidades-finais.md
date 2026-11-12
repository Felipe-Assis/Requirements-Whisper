# Revisão das localidades finais — 12/11/2026

Escopo: código, inventário completo e inspeção visual amostral independente. Não executei SDK, campanha ou navegador nesta revisão; não alterei arte, scripts, catálogo ou estado Git. O JSON acompanha cada arquivo da matriz com hash verificado e nível de evidência, sem converter declaração em cena executada. O snapshot pode envelhecer durante a integração paralela.

## Resultado e correções concretas

Não encontrei P0/P1 de runtime confirmado. Há três P2 de documentação/catalogação:

1. **LF-01 — Os nove quadros dos três filmes ficam fora do cineclube no catálogo.** `tools/build_locality_catalog.py:79` reconhece uma referência dinâmica genérica para favores, mas não associa `/favores/cinema/` a `cineclube`; o conjunto cai em “Compartilhados / sem vínculo”. Os nove registros da matriz têm `localities: []`. O consumidor é concreto: `game/scripts/mechanics/cinema_projecao.rpy:10` registra os três filmes e `:42` monta seus caminhos; `game/story/favores/06_cineclube.rpy:5` chama a sessão, com etapas criadas em `game/data/favores_mundo.rpy:203`. Corrigir o vínculo do gerador e regenerar os dados. QA: abrir Cineclube e conferir seus nove quadros, três sessões e fundos público/vazio; nenhum quadro deve ser copiado ou removido para resolver catalogação.

2. **LF-02 — A matriz afirma uso dinâmico da copa vazia do Casarão sem demonstrar consumidor.** `tools/build_locality_catalog.py:97` atribui `im_poi_bg` por família inteira, incluindo `Copa interna Casarão`. `game/images/bg/copa_casarao_tarde.png` tem apenas declaração em `game/data/cenarios_novos.rpy:73` fora dos testes. O almoço executa `copa_casarao_almoco` em `game/story/rota_startup/st_10_almoco.rpy:10`; os POIs Startup em `game/data/intermissoes_startup.rpy:17` não incluem essa copa. Os testes que mostram a base vazia diretamente não provam visita narrativa. Classificar a vazia como reserva preservada, ou documentar um consumidor real se aparecer; não inventar visita apenas para consumir PNG. O mesmo filtro por família exige cautela nas bases vazias Polo/Compasso, pois a mesa/baia retorna `_ocupado` em `game/logic/intermissao.rpy:188`. QA: a legenda deve distinguir base reservada de variante selecionada pelo jogo.

3. **LF-03 — `main_screen_old.png` continua indevidamente oculto no catálogo final.** O snapshot atual mantém `archived: true`, embora `game/story/act5_implementacao/scene_18_2_codificacao_final.rpy:107` mostre explicitamente esse arquivo. `tools/build_locality_catalog.py:109` herda a marca de arquivo do catálogo anterior; `docs/catalogo/localidades.js:9` exclui esses registros. Retirar a classificação histórica do asset ativo e regenerar ambas as fontes, preservando seu caminho. QA: a imagem deve aparecer na localidade do Polo e abrir no lightbox; não arquivar pelo sufixo `_old`. É falha do catálogo, não arquivo ausente no jogo.

## Conferências fechadas neste snapshot

- Todos os arquivos enumerados na matriz existem e seus SHA-256 conferem; nenhuma imagem PNG de `game/images` ficou fora dela. A contagem exata e a lista completa estão no JSON, pois a matriz foi regenerada pelo integrador durante esta revisão.
- Varredura de literais completos `images/...png/jpg/webp` em `.rpy` de produção não encontrou arquivos ausentes. Isso não prova a totalidade dos caminhos construídos em execução.
- Os 83 movimentos do manifesto `arquivamento.json` têm destino existente e hash correspondente. Sete são fundos antigos em `game/images/_deprecated/bg`; aliases atuais de quarto, consultório e central apontam a substitutos em `game/data/backgrounds.rpy:23`, `:42` e `:61`. Seletores examinados constroem prefixos atuais, não esses caminhos antigos. Não há evidência para retirar bases vazias/horários alternativos adicionais.
- Os 12 hashes de código/dados/teste de `qa-foyer-aterro.json` conferem com os arquivos lidos. Os logs do integrador registram 11 casos/56 asserções de localidades e 43/99 de cinema; são execuções localizadas, não campanha completa. Os testes de localidades desativam transições em seu preparo, portanto não comprovam animação de viagem.
- Foyer: captura `foyer_startup_True.png` mostra Celina e cartaz legíveis, sem duplicação do atendente. `localidade_camadas_visita` recompõe camadas sobre fundos opacos em `conteudos_localidades.rpy:5`; visita e inspeção usam o helper. Painéis cobrem parte inferior do corpo, sem ocultar rosto/cartaz. “Bilheteria fechada” descreve o guichê, enquanto Celina confere o programa: não considero isso uma contradição demonstrada.
- Abrigo: `abrigo_14_True.png` confirma variante ocupada e fotos centrais na corda; `abrigo_19_False.png` confirma base sem visitantes à noite. O seletor em `game/logic/favores_mundo.rpy:192` exige dia e favor concluído; a composição das fotos continua em `game/scripts/mechanics/materiais_cenas.rpy:27`, dependente da escolha/troca. Fotografias diurnas exibidas à noite são impressões, não erro de horário da paisagem.

## Fachadas, deslocamento e retorno

`im_visitar` em `game/scripts/mechanics/intermissao_fluxo.rpy:111` verifica disponibilidade, desloca e mostra o interior. `im_deslocar:119` mostra a viagem, paga uma vez e só então chama a fachada ao mudar de lugar; a luz da fachada usa o relógio já atualizado. `cenario_chegada` em `game/story/interiores/cenarios_novos.rpy:1` mostra cada par lugar/período uma vez, salvo entrada forçada. Revisita sem repetir fachada é comportamento explícito, não imagem faltante.

`cenario_transicao` em `game/logic/cenarios_novos.rpy:130` escolhe pelo horário de chegada: ônibus/escada têm dia, fim de tarde 16–18h e noite; metrô usa luz artificial; campus/calçada/hall têm noite própria. Calçada é restrita a Botafogo/Laranjeiras. Elevador entre andares usa cartão, exceto quando `im_deslocamento_info` identifica térreo em `game/logic/intermissao.rpy:506`. A escada é o meio interno do Casarão em `game/data/mapa_cidade.rpy`; não foi generalizada ao Polo/Torre.

O retorno em `im_ir_para_casa:136` reaproveita as telas sem cobrar nem avançar relógio, conforme contrato de fim do bloco documentado em `im_deslocamento_casa_info`. Não tratar essa exceção como custo ausente. `im_trajeto_telas:148` distingue transições ligadas de cartão. `cenario_cafe_luz` mantém o caso de chuva diurna fora do seletor genérico; a cena de foto seleciona chuva/noite explicitamente em `game/story/favores/09_foto_joice.rpy:15`.

Inspecionei também as fontes `transicao_elevador_noite.png` e `transicao_onibus_dia.png`: o hall é térreo com catracas, exterior escuro e fontes artificiais; o ônibus tem avenida urbana diurna e passageiros discretos. Não reabro sua geometria aprovada. O abrigo noturno ainda usa a base tingida, com sombras da referência diurna perceptíveis: limite visual preexistente, não regressão desta integração e não pedido de regeneração nesta revisão.

## Evidência que ainda falta para afirmar cobertura integral

Não há comprovação nesta revisão de que **cada** variante final foi alcançada por uma campanha real. A matriz é inventário estático/dinâmico; 97 pendências do primeiro snapshot não significavam 97 bugs. Algumas foram reclassificadas durante a revisão, mas classificação automática continua sem equivaler a execução. Reservas devem permanecer identificadas e preservadas.

O integrador deve ligar a evidência já existente a cada família ou registrar a reserva: ida/chegada/interior/volta, fronteiras 15:59/16h/18h, transições ligadas/desligadas, custo único, térreo versus andares superiores, fechamentos de biblioteca/laboratório/praia e retorno ao contexto após CG. `game/tests/cenarios_novos.rpy:46` força fachadas, e o fixture de viagem em `:21` constrói o trajeto diretamente: úteis para composição, insuficientes isoladamente para provar acesso pelo mapa. O relatório anterior de integração registra testes de custo/chegada; não os reexecutei nem os apresento como uma nova campanha.

## Atualização: cinco CGs de Joice recebidas

Depois do primeiro snapshot, o coordenador informou a integração das cinco imagens. Abri todas com `view_image`: `game/images/cgs/j6_campus.png`, `j7_casual_preto.png`, `j8_chuva.png`, `j9_casa.png` e `j10_praia.png`. Conferi roupa e cenário contra o contrato `docs/design/joice-cgs-por-figurino.md` e os seletores existentes. Não identifiquei contradição concreta que justifique regeneração.

| CG | Consumidor em `game/story/joice.rpy` | Gate e continuidade |
|---|---|---|
| J6 | linha 92 | Semana 1, campus, roupa campus, 6–18h; lápis próprio e estudo, sem antecipar empréstimo da caneta. |
| J7 | linha 157 | Semana 2, café, casual preto, ramo pausa, 6–18h; celular virado para baixo, xícara e roupa compatíveis. |
| J8 | linha 265 | Semana 5, casa, chuva, ramo pausa, 6–18h; janela chuvosa e corta-vento azul-petróleo. |
| J9 | linha 297 | Semana 6, casa, roupa casa, ramo ouvir, 16–18h; luz dourada e dois estudos, sem prêmio/coleção concluída. |
| J10 | linha 329 | Semana 7, passeio, roupa praia, 6–18h; praça do campus, não areia, apesar do nome do figurino. |

Alcance: o dispatcher `game/logic/intermissao.rpy:858` chama `joice_encontro`; `game/story/joice.rpy:33` exige disponibilidade e o arco escolhe a semana. `joice_local` respeita convite de casa e usa campus quando não há convite; `joice_roupa` faz fallback de look. Os gates novos não permitem exibir casa/chuvosa quando o encontro é no campus. J9 não aparece na intermissão principal Startup da semana 6, iniciada às 18h (`game/data/intermissoes_startup.rpy:96`): isso é consequência coerente da restrição de luz, não motivo para alterar horário ou cobrar espera. Saúde e Corporativo têm inícios 16h/15h, mas viagem e escolha anteriores ainda precisam caber na janela.

As cinco entradas usam a camada `cg` existente, com arte opaca sobre os sprites; todas retiram a CG antes dos menus seguintes. Não há novo avanço de minutos, amizade ou conclusão atribuído à CG. A pausa de 1s é dispensável pelo comportamento padrão de Ren'Py, não `hard`. Fonte confirma desenho de limpeza/restauração, mas save/load, rollback, HUD, recorte e retorno ao sprite exigem os testes do integrador, cuja janela SDK está em andamento. Não reivindico tê-los executado ou aprovado. Mãos/desenhos inferiores de J6/J7/J9 pedem conferir a janela oculta e texto ampliado nas capturas.

Nenhum novo NPC ou geração é necessário para corrigir os três P2 acima.

Arquivos de saída desta revisão: somente este Markdown e `2026-11-12-localidades-finais.json`. Nenhum stage, commit, worktree ou temporário foi criado.

Atualização durante o fechamento: o integrador já alterou a regra de arquivamento em tools/build_locality_catalog.py:111 para excluir apenas caminhos físicos _deprecated; na última leitura, matriz-uso.json ainda mantinha main_screen_old como archived. LF-03 fica como fonte corrigida, regeneração/validação dos dados pendente; não reaplicar a correção já feita.


## Fechamento do snapshot

Dispatch de fechamento: `ctx_bbe195cc2eab`. Este relatório conserva os achados e hashes do snapshot revisado; não é aprovação das correções posteriores. Os três P2 foram encaminhados ao integrador `ctx_33c1729bbc0a`. A revalidação ocorrerá em follow-up do coordenador, verificando os dados gerados e sua apresentação no HTML, além da fonte do gerador.

Critérios de fechamento dos P2: os nove quadros existentes devem pertencer ao cineclube no HTML; `main_screen_old.png` deve permanecer ativo e visível por seu consumidor real; a copa vazia deve estar identificada como reserva enquanto não houver consumidor demonstrado. Nome de arquivo e associação por família não comprovam desuso ou execução.

J9: o coordenador solicitou ao produtor `ctx_2064dac786c1` uma variante noturna para atender o horário natural de 18h da rota Startup. A análise anterior da janela 16–18h descreve a versão inspecionada, não rejeita essa ampliação autorizada. A variante, seu hash, consumidor e QA ainda não fazem parte deste snapshot; não foram gerados nem testados por este revisor. Nenhuma nova geração ou execução do SDK foi realizada neste fechamento.

## Revalidação dos três P2 — ctx_4637e47eba12

**LF-01, LF-02 e LF-03 fechados por evidência de fonte e dados regenerados.** Executei somente `python tools/check_locality_catalog.py`, sem SDK: 753 arquivos/hashes/fontes, 2875 links HTML, 83 movimentos íntegros e três regressões de classificação aprovados. Conferi separadamente que `localidades-data.js` contém exatamente o objeto de `matriz-uso.json`; `integral.html` carrega esse arquivo e `localidades.js`. O filtro atual exclui apenas arquivos arquivados fisicamente, conserva `main_screen_old` ativo no Polo, mostra os nove quadros em Cineclube e mantém a copa vazia como alias declarado/reserva sem seletor. Não houve execução de navegador por este revisor; a validação do HTML é de fonte/dados/links, não nova captura de interface.

Os achados acima permanecem como histórico do snapshot anterior, não pendências atuais. O inventário continua sem provar campanha executada.

### Evidências Joice em atualização

Os logs individuais lidos registram CGs 10/41, gestos 8/54 e percurso 6/63 aprovados. O log de horários lido registra 3/9, mas é uma evidência anterior às asserções noturnas atuais; não estendo seu resultado a J9 noturna. O arquivo mutável `test-joice-final.txt`, hash `30c7e74bb672c6071ddb9037fd41c3208df80230bb10bc47f615c1f91f64e3d4`, contém 42 casos aprovados e dois falhos, não a rodada 40/255 anteriormente comunicada. As falhas são de preparação/registro e expectativa de agenda; não são prova isolada de defeito no jogo. O integrador está executando a rodada final e enviará evidência estabilizada.

Amostras antigas J7 Startup ampliada e J9 Corporativo ampliada apresentavam dois objetos cinza flutuantes sobre a CG. Em `msg_93a87ff0e03d`, o integrador identificou a causa no fixture: `Hide` seguido de `cg_retirar(False)` restaurava objetos da abertura T1. A preparação passou a `cg_retirar(False, False)`. Essas capturas ficam supersedidas, não aprovadas como composição final; conferir as novas antes de encerrar QA.

J9 noturna foi entregue em `game/images/cgs/j9_casa_noite.png`, com manifesto `docs/arte/producao-cenarios-2026-11-12/j9-casa-noite.json`. Abri a fonte: noite motivada, sem manchas solares, identidade/figurino/mãos/folhas preservados visualmente. O gancho de `game/story/joice.rpy:296` conserva semana 6/casa/roupa casa e escolhe noite por `time_period`, sem novo custo ou avanço de relógio; registro CG usa `noite=False` por padrão e evita aplicar filtro noturno sobre a arte já noturna. Arte e seleção estática conferidas; aprovação runtime permanece aberta até logs/capturas finais estabilizados.


## Fechamento da revalidação final

**Três P2 fechados; J9 noturna revalidada por arte, código e evidências localizadas do integrador.** Este resultado substitui as pendências dos snapshots anteriores.

Evidência estabilizada recebida em `msg_8be5266da77e`: `docs/arte/localidades-final-2026-11-12/qa-final.json` e `evidencias-finais/`. Conferi os 72 hashes sem divergência. Logs: Joice 50 casos/326 asserções, rollback noturno 1/5, localidades 11/56, conteúdos 9/30 e proposta Pontes 2/8, todos aprovados; lint de 19:36:40 limpo. Execuções do integrador, não deste revisor.

Reabri as capturas finais `joice_j7_casual_preto_startup_True.png`, `joice_dialogo_j9_casa_noite_startup_True.png` e `joice_retorno_j9_casa_noite_startup_True.png`: objetos flutuantes ausentes, J9 com janela noturna sem filtro adicional e retorno ao sprite casa no cenário noturno. A caixa ampliada cobre a parte inferior das folhas durante a fala; a entrada com janela oculta permite ver a composição. Rosto livre.

`alcance-joice-startup.json` registra semana 6 começando às 18h e terminando às 18h45 com J9 noturna vista. O fixture usa ação e agenda reais, com convite preparado; não equivale a campanha desde o início. O teste principal verifica custo de 30 min mais trajeto, save/load e retirada da CG; rollback noturno tem teste próprio. Critério localizado de J9 noturna fechado.

Checker final: 754 arquivos/hashes/fontes, 2868 links HTML, 83 movimentos íntegros e três regressões aprovadas. O acréscimo é J9 noturna; igualdade entre matriz e dados JS reconferida. LF-01/02/03 fechados. A busca de produção não encontrou referências literais a `_deprecated`; seletores dinâmicos relevantes foram examinados na revisão anterior.

Sem pendência concreta restante nesta revisão localizada. Limites: não campanha integral, não Web, não audição artística; nenhum SDK executado pelo revisor. Snapshots de 753 arquivos e logs intermediários falhos são históricos. Nenhum código, arte, HTML ou arquivo de outro dono alterado.
