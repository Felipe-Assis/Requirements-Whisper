# Plano de implementação da evolução

**Situação em 29/12/2026: planejado. Nada começou em `game/`.** A execução só começa depois do ok do dono na [página da nona rodada](../evolucao-2026-12-28/index.html).

Este plano diz em que ordem fazer, quem faz, em quais arquivos, como saber que ficou pronto e como voltar atrás. Ele não repete o que já está escrito em outro lugar:

| Pergunta | Onde está |
|---|---|
| O que foi aprovado, com qual ajuste | [decisoes.md](../evolucao-2026-12-28/decisoes.md). Os códigos daqui (J01, C07, D3...) são os de lá |
| O que o dono disse, com as palavras dele | [votos.md](../evolucao-2026-12-28/votos.md) |
| Onde encaixa no código, que estado cria, que teste cobre | [mapa-tecnico.md](../evolucao-2026-12-28/achados/rodada-6/mapa-tecnico.md) |
| O que cada produto tem em cada semana | [linha-do-tempo-produtos.md](../evolucao-2026-12-28/achados/rodada-6/linha-do-tempo-produtos.md) |
| Quem é cada pessoa e como a voz dela soa | [personagens.md](../personagens.md) nos fatos, [fichas de voz](../evolucao-2026-12-28/achados/rodada-9/fichas-de-voz.md) no som |
| Como gerar uma fala gravada | [blueprint das vozes](../evolucao-2026-12-28/vozes/blueprint/README.md) |
| Como escrever as falas | [guia-de-texto.md](../evolucao-2026-12-28/achados/rodada-6/guia-de-texto.md) |
| Como deve parecer e se comportar | os protótipos citados em cada linha de `decisoes.md` |

Se este plano e `decisoes.md` divergirem, vale `decisoes.md`, e o plano é corrigido no mesmo dia.

## Regras de todas as frentes

- **Nada aprovado some.** Uma frente só fecha quando cada código dela tem prova. A lista de aceite de um código é a coluna "Vale hoje" dele em `decisoes.md`, mais o parágrafo dele em ["Comportamento aprovado, item a item"](../evolucao-2026-12-28/decisoes.md#comportamento-aprovado-item-a-item), quando houver. As suítes citadas aqui se somam a isso, não substituem. O que não couber volta para a coordenação com motivo; ninguém corta sozinho.
- **Um dono por arquivo em cada onda.** Quem precisar de um arquivo de outra frente pede a mudança a quem o tem.
- **Mover sem renomear.** Labels, variáveis salvas e retornos `from` conservam o nome. Estado novo usa `default` uma vez, com nome descritivo. Veja `CLAUDE.md` e `docs/restricoes-e-decisoes.md`.
- **Saves.** O dono aceita recomeçar o jogo na versão nova, então não há conversão de partida antiga. Na versão nova, salvar, carregar e voltar a fala precisam funcionar em toda cena e tela criada.
- **Inglês.** Todo texto novo entra no fluxo de tradução. Fala reescrita conserva o `id` quando já existe tradução. Voz só em português (E04).
- **Protótipo é guia.** O jogo não copia o HTML ao pé da letra, mas não pode ter menos acabamento nem menos função.
- **Joice é coadjuvante, quem joga não desenha e não tem gênero definido.** Nada depende de turma, professor ou internet.
- **Movimento, voz e Texto maior** são preferências de quem joga. Desligar qualquer uma deixa o jogo inteiro.

## Como o trabalho roda

1. **Uma pasta de trabalho por frente**, criada pelo Orca a partir da `main` local, com nome da frente (`evo-1b-telas`). A coordenação fica na sessão principal.
2. **Reserva de arquivos.** Antes de abrir uma onda, a coordenação confere a tabela de arquivos e a de conflitos do mapa técnico. Dois donos no mesmo `.rpy` na mesma onda é erro de plano.
3. **Entrega de cada frente:** código, teste do comportamento novo, capturas olhadas, e um relatório curto com código a código, o que foi provado e o que faltou.
4. **Revisão conforme o risco.** Alto: outra execução do GPT-6.2-Sol em High. Médio: Sonnet 5.6 ou Sol em Medium, uma vez por lote. Baixo: testes e capturas conferidos pela coordenação. Quem fez não revisa.
5. **Junção pela coordenação**, uma frente por vez, na ordem de cada onda. Depois de cada junção: lint e as suítes da frente.
6. **Fechamento da onda** na versão junta: o portão descrito abaixo, um commit local por entrega, linha no `CHANGELOG.md`, lições em `docs/APRENDIZADOS.md`, pastas de trabalho e temporários removidos.
7. **Sem push e sem publicação.** Cada um depende de pedido do dono.

O dono vê o jogo ao fim de cada onda, com um roteiro curto do que abrir. Se a próxima onda espera ou não por ele, vale o que ele escolher em "Posso começar?" na página da rodada mais nova. Sem escolha, a coordenação espera.

### Portão de cada onda

Rodar em cópia exclusiva, sem o `game/saves` de quem joga, com as pastas de captura apontadas para `X:\dev-tmp\requirements-whisper\<frente>\` (há suítes com destino fixo; veja `docs/APRENDIZADOS.md`).

```powershell
$sdk = 'C:\Program Files (x86)\renpy-8.5.3-sdk'
$python = Join-Path $sdk 'lib/py3-windows-x86_64/python.exe'
$renpy = Join-Path $sdk 'renpy.py'
& $python $renpy $copia lint
& $python $renpy $copia test rotas --savedir $savesTeste        # e as suítes da frente
powershell -File game/tests/autopiloto.ps1 -Rotas saude         # um processo por rota
```

O preparo da cópia, a lista de suítes por área, os comandos de build e a conferência no navegador estão prontos em [mapa-tecnico.md, "Comandos de verificação"](../evolucao-2026-12-28/achados/rodada-6/mapa-tecnico.md#comandos-de-verificação).

- Lint limpo, lido inteiro. Suítes da frente e as da vizinhança aprovadas.
- Autopiloto nas três rotas, com primeira escolha, última e pelo menos uma aleatória.
- As suítes rodam em filas paralelas, **uma cópia do jogo por fila** (duas na mesma cópia disputam o arquivo persistente). No máximo três filas, para não travar o computador.
- Janelas de teste abrem na tela. Com a pessoa usando o PC, avisar antes e rodar o mínimo.
- Capturas de toda tela mudada em três situações: normal, Texto maior e movimento desligado. Alguém olha as capturas; arquivo gerado não é prova.
- Teclado, toque e contraste nas telas novas.
- Se a onda muda imagem ou som, medir o peso do jogo antes e depois.

### Voltar atrás

Cada entrega é um commit separado na `main` local, então desfazer é `git revert` dela. Antes da onda 0, criar a branch `backup/antes-da-evolucao`. Efeitos de movimento e voz têm chave desligável, e o arquivo de dados de cada catálogo permite retirar um item sem mexer no resto.

## O que a rodada 7 fechou

M05 (telas acesas, com a luz em **150%**), C07 (teste animado), T05, H03 e H11 estão aprovados. A foto da Vó é o autorretrato torto. O estágio tem bolsa. HAD e AUDIT são ditas como palavra. O ByeByeFumo entra no celular na semana 1, como página do projeto. O dono pretende ter **voz em todo o jogo**, então as falas do jogo inteiro foram reescritas para serem ditas em voz alta.

Valem nas ondas:

- **C07.** A peça comum do teste animado (palpite, passos, velocidade, versão sem movimento) nasce na 1D, em arquivo próprio. 3A, 3B e 3C só a usam, nas cenas listadas em [celular.md da R7](../evolucao-2026-12-28/achados/rodada-7/celular.md).
- **C09.** A arrumação do celular é o terceiro dado que atravessa partidas, com teste de zerar e revisão da 3D. A posição de cada aplicativo entra no contrato da 0A. Um aviso novo não muda ninguém de lugar.

## O que a rodada 8 fechou

- **H10.** As falas do jogo inteiro, em `achados/rodada-8/falas/`, estão aprovadas, com as exclamações como estão. Entram junto com a revisão da R6, frente por frente.
- **H13.** Os 31 consertos entram todos.
- **C09, C14, C16.** Celular, câmera e tempo aprovados. As fotos valem só na partida em que foram tiradas: vão no save, não no `persistent`.
- **C15.** Cabe Mais Um aprovado como está, sem ficar mais difícil. No trabalho, a rodada gasta a pausa.
- **H12.** Até cinco ligações por partida. O telefone vibra, e dá para ligar o toque em Preferências (1B). Escutar o Jorge sem ele saber fica.
- **H04.** Texto da Vó aprovado, com a primeira voz.

## O que espera o voto da rodada 9

Nenhum destes itens bloqueia as ondas 0 e 1.

| Código | O que espera | Se ele não aprovar |
|---|---|---|
| V02, V05 | As matrizes de voz e as vozes novas das pessoas mais velhas | 4B e 4C esperam; o resto do jogo segue |
| H04, H12 | Só a voz das ligações. Os textos já estão aprovados | Entram em texto |
| C17 | Frescobol, Xô, Pombo!, a tabela de recordes e os dez fatos novos | Fica só o Cabe Mais Um, com Rafa e Léo |

## Ondas

O tamanho é relativo: P, M, G.

| Onda | Entrega para quem joga | Depende de |
|---|---|---|
| 0 | Quase nada visível: doze defeitos resolvidos e a base comum pronta | ok do dono |
| 1 | O jogo se mexe, as telas têm a mesma cara, os textos e pausas aprovados entram | 0 |
| 2 | Celular e notebook novos, mensagens, mapa e aplicativos | 0; telas da 1 |
| 3 | Atividades e cenas novas nas três rotas e no fim do jogo | 1 e 2 |
| 4 | Voz nas três rotas, versões leve e completa, créditos | textos fechados da 3 |

### Onda 0. Base e defeitos

| Frente | Códigos | Quem faz | Revisão | Tam. |
|---|---|---|---|---|
| 0A Estado comum | D11 e a base de C03, C07, C11, C16, J01, J14, M06, T03, T04 | GPT-6.2-Sol High, **único a criar estado usado por mais de uma frente** | outra execução Sol High | G |
| 0B Defeitos de regra e texto | D1, D2, D5, D6, D8 e as duas músicas "Trocado" | GPT-6.2-Sol Medium | Sonnet Medium | M |
| 0C Salvamento e quadro de atividades | D3, D4, D9 | GPT-6.2-Sol High | outra execução Sol High | M |

**0A. Estado comum.** Estado que só uma função usa fica com o dono dela, com o nome combinado antes com a coordenação: a nota do livro (H06, 2B), as três empresas e o coração da foto (J04 e H05, 3D) e o print riscado (H09, 3E).

Contratos com teste, sem tela nova:

| Contrato | Arquivo novo | O que garante |
|---|---|---|
| Conversas | `game/logic/conversas.rpy` | Uma conversa por pessoa ou grupo, itens de texto, citação, foto e áudio, lido em um aparelho vale nos dois, entregar duas vezes não duplica |
| Produtos por semana | `game/data/fases_produtos.rpy` (funções comuns) e um de dados por rota: `fases_startup.rpy`, `fases_saude.rpy` e `fases_corporativo.rpy` | Quatro momentos por produto, amostra de dados por versão, soma sempre certa. Única fonte para J01, J02, J09, C06, C07, C08 e D12 |
| Versão do GranaGo | `fases_startup.rpy` e `estado_startup.rpy` | Candidata A ou B escolhida na bancada; o que aconteceu em casa com o Rafa; o que foi liberado e para quantos |
| Aplicativos por aparelho | `game/data/apps_dispositivos.rpy` | O que vive no celular, no notebook ou nos dois, e quando aparece |
| Pausa do movimento | `game/logic/movimento_ambientes.rpy` | Escolha, bancada, leitura e pausa dramática seguram o movimento; preferência desligada mostra a imagem parada |
| Marco da partida | `game/logic/retomada.rpy` | Semana, assunto e pendência gravados no save, para Carregar e Onde eu parei |
| Tempo do jogo | `game/data/tempo.rpy` | Uma tabela por semana e dia, nas três rotas. Celular, mapa e falas leem dela; um teste compara com toda cena que tem chuva escrita |
| Avisos do bastão | `default rw_bastao_avisos` | Escrito em cada rota, lido no epílogo |

Aceite: suítes `chat_roteiro`, `chat_contextual`, `chat_presenca`, `correspondencia`, `autosave_marcos` e `retomada_interface` continuam aprovadas; teste novo por contrato, com salvar, carregar e voltar fala; nenhum ponto de amizade muda.

Arquivos existentes reservados à 0A: `logic/chat_contexto.rpy`, `logic/chat_roteiro.rpy`, `logic/correspondencia.rpy` e `scripts/mechanics/mensagens_recebidas.rpy`. Na onda 2 eles passam para a 2C; 2A e 2B só leem. Os dados de produto saem um por rota, para 3A, 3B e 3C não disputarem o mesmo arquivo.

**0B e 0C.** A 0B mexe em `logic/avaliacao_projeto.rpy`, `logic/evolucao_saude.rpy`, `logic/intermissao.rpy`, `story/favores/00_comum.rpy`, `portal_vagas.rpy` e `data/music_player.rpy` (os dois textos "Trocado" passam a dizer GranaGo; a chave interna fica). A 0C, em `logic/autosave_marcos.rpy` e `learning_activities.rpy`; ela entra na `main` depois da 0A, porque usa o marco da partida. Cada defeito tem a prova de antes e depois. D3 começa por reproduzir em partida real; se não acontecer, registrar e fechar. D4: onze escolhas seguidas não apagam um marco da semana. Suítes: `evolucao_saude`, `finais`, `intermissoes`, `favores`, `portal_vagas`, `oficina_farol`, `chat_contextual`, `autosave_marcos`, `g1_planos`, `planos_g2`.

Os outros defeitos vão com quem mexe na tela: D7 e D12 na 1D, D10 na 2B.

### Onda 1. O que se vê e se lê

| Frente | Códigos | Quem faz | Revisão | Tam. |
|---|---|---|---|---|
| 1A Movimento | M01, M02, M03, M05, M06, M07; M04 como terceiro lote, depois que o dono vir os dois primeiros | Claude Opus 5.6 High | Sol High na pausa do movimento (M06), que toca escolha e bancada; Sonnet Medium no resto; coordenação nas capturas e no ritmo | G |
| 1B Telas do sistema | T01, T02, T03 (com a opção de toque do telefone, H12), T04, T05, J10 | Claude Opus 5.6 High | Sol High no Carregar e na retomada; Sonnet no resto | G |
| 1C História e texto | H01, H02, H03, H10, H13 | Claude Opus 5.6 High escreve | Sonnet confere fatos, vozes e `id`; o dono lê uma amostra | G |
| 1D Bancadas | D7, D12, J07, J08, J15 e a moldura das três bancadas de T02 | GPT-6.2-Sol High na regra das 72 horas; Claude Opus 5.6 Medium na tela | outra execução Sol High | M |

**1A. Movimento.** Arquivos: `ui/styles/movimento_ambientes.rpy`, `data/movimento_ambientes.rpy`, `data/cidade_viva.rpy`, `data/backgrounds.rpy`, `data/cenarios_corp.rpy`. As cenas chamam o efeito pelo nome do lugar. A 1A não escreve em `game/story/`, `screens.rpy` nem nas bancadas: 1C, 1B e 1D colocam a chamada nos arquivos delas, a pedido da 1A.
**Piloto primeiro:** uma chegada só (Mercado), no jogo de verdade, no navegador e em um celular. Mede quadros por segundo, texturas aceitas e peso. Sem piloto aprovado pela coordenação, o lote não começa. Se o celular não aguentar, ele recebe a ilustração parada.
Primeiro lote: as oito cenas da R4, as seis chegadas aprovadas (Torre, Saúde, Mercado e Cineclube no ritmo da R6; Café da esquina e Copa da Torre como na R5), o escritório com as telas acesas e o café com vapor. Segundo: os doze momentos de M03. Terceiro, só depois de o dono ver os dois primeiros: M04.
Aceite: coerência com a hora e o clima da cena; nada treme em rosto, letreiro ou desenho; imagem parada idêntica com a preferência desligada; escolha e bancada sem distração; quadros por segundo medidos no desktop e no navegador. Suítes: `camera25d`, `cenarios_vida`, `cenarios_novos`, `cenarios_transicoes`, `quadros_cena`, `cenario_frente`, `cgs`, `rostos_vivos`.

**1B. Telas do sistema.** Dona única, nesta onda, de `game/screens.rpy`, e também de `chat_screen.rpy` e `learning_activities.rpy`, onde entra a pausa do movimento (M06). Inclui as quatro páginas de Preferências, Salvar e Carregar por assunto e semana, Onde eu parei, controles de voz e movimento, e a palavra difícil que se toca.
Aceite: verde do GranaGo e ícones presentes; Preferências sem rolagem com texto normal; Texto maior desligado por padrão; carregar abre a cena certa e a tela de retomada uma única vez. Suítes: `interface`, `retomada_interface`, `plano_retomada`, `paletas_interface`, `teclado_toque`, `rolagem_toque`, `dispositivos`, `destaque_nomes`, `localizacao`.

**1C. História e texto.** Dona dos arquivos de `game/story/` nesta onda, `interiores/cenarios_novos.rpy` incluído. Coloca nas cenas o que as outras pedem: efeitos da 1A, termos marcados de J10 (1B) e a entrada das bancadas em `co_16_codificacao.rpy` (1D). Ordem: a foto da blusa (H01), as onze falas (H02), as quatro pausas (H03, com a das doutoras), as quatro pontas soltas da tabela abaixo e depois H10 e H13, em onze lotes, os mesmos de [achados/rodada-8/falas](../evolucao-2026-12-28/achados/rodada-8/falas/LEIA.md). O dono deu liberdade para reescrever, "desde que seja natural e humano": a fala pode mudar inteira, mas fato, efeito de escolha e voz da pessoa não. O que já soa natural fica.
**Como aplicar H10.** São 4.554 falas em `<lote>.jsonl`, por arquivo e linha do commit `a651dc6c`. Um script troca pela frase exata, nunca só pelo número da linha, e para se a frase mudou. No mesmo commit do lote mudam: `audio_voice_cues.json` e `emotes_cenas.json`, que casam pela frase; o `id` das falas já traduzidas, preservado; e os testes que esperam texto antigo (`compatibilidade_continuidade.rpy:106` e `:113`, `prof_reuniao_capturas.rpy`). Faltam as 46 falas de figurantes e os textos guardados em dados, listados em `incoerencias.md`. As exclamações passaram de 497 para quase 1.200, e o dono as aprovou na R8. Se cansarem na gravação, são o primeiro corte.
Aceite: nenhuma escolha muda de efeito; `id` preservado; ninguém sabe o que ainda não podia saber; as traduções correspondentes revistas. Suítes: `temas_restantes`, `joice_celular`, `revisao_percursos`, `revisao_aprendizagem`, `localizacao`, `traducao_abertura`, `narracao_continuidade`, `rotas`.

**1D. Bancadas.** Dona de `oficina_trocado.rpy`, `oficina_farol.rpy`, `oficina_saude.rpy` e dos testes delas. A régua mostra 71h59, 72h00 e 72h01 e a hora equivalente em Manaus. As três cópias do Kauã: uma fecha cedo, uma na hora certa e uma tarde. Os valores da imagem do GranaGo passam a vir dos dados da 0A. A imagem do chamado 48213 passa a mostrar a VPN do Wellington, aberta pelo Edson, como na história.
Suítes: `oficina_trocado`, `oficina_farol`, `oficina_saude`, `st_fluxo_duplicado`.

**Pontas soltas do roteiro.** A página da rodada 6 as mostra em "O que resolvi sem perguntar". Se ele discordar de alguma, ela sai.

| O que não batia | Dono | Pronto quando |
|---|---|---|
| Quem desenhou a tela de excluir | 1C | Tainá rascunha na semana 1, Davi faz a clicável na 3, e nenhuma fala diz o contrário |
| O conserto do gasto repetido chegou às pessoas sem ninguém contar | 1C | Uma linha entre as semanas 6 e 7 conta a entrega, antes do discurso que a cita |
| O Compasso é "só leitura" e reabre chamado | 1C | `co_13_arquitetura.rpy` diz que o chamado continua no SGC e o Compasso envia o pedido |
| Ficha sem CPF na semana 8 | 1C | Uma linha diz quem da clínica confirmou a regra |
| A imagem do GranaGo soma errado; a do 48213 fala de rede | 1D | As imagens batem com os dados e com a história |
| Duas músicas ainda dizem "Trocado" | 0B | O tocador diz GranaGo |
| O rascunho da Saúde nunca aparece funcionando (H11; ele pediu a cena na R6) | 3B | A ficha interrompida volta com o que já tinha sido digitado |

### Onda 2. Celular, notebook e cidade

| Frente | Códigos | Quem faz | Revisão | Tam. |
|---|---|---|---|---|
| 2A Celular | C01, C02, C05, C12, C13 | Claude Opus 5.6 High | Sonnet Medium | G |
| 2B Notebook | C10, C11, D10, H06, H07 | Claude Opus 5.6 High | Sonnet Medium | M |
| 2C Mensagens | C03 nas cenas, C04 | GPT-6.2-Sol High; falas por Claude Opus 5.6 | outra execução Sol High | M |
| 2D Aplicativos das empresas | C07 | Claude Opus 5.6 High | Sol High no contrato das fases e na versão do GranaGo; Sonnet Medium nas telas, contra a linha do tempo | G |
| 2E Outros aplicativos | C09 | Claude Opus 5.6 High | Sonnet Medium | G |
| 2F Câmera | C14 | Claude Opus 5.6 High | Sol High no que vai para o save; Sonnet Medium nas telas | M |
| 2G Joguinhos | C15, C17 | GPT-6.2-Sol Medium na regra, contra o protótipo; Claude Opus 5.6 no desenho e nas falas | Sonnet Medium | G |

**2A.** Inclui o quadro de novidades que some, a lista Avisos, o tempo embaixo da hora e Chamadas recentes dentro de Contatos, todos aprovados na R7. Dona de `contacts_screen.rpy`, `chat_screen.rpy`, `inventory_screen.rpy`, `mapa_screen.rpy`, `favores_screen.rpy` e do novo `celular_home.rpy`. Entrega primeiro a casca que carrega aplicativos, para 2D e 2E encaixarem os deles. Suítes: `chat_roteiro`, `celular_feedback`, `contatos_completos`, `mapa_convites`, `mapa_presenca`, `favores`, `dispositivos`.
**2B.** Dona de `notebook_screen.rpy` e da tela do Histórico. Entrega a casca do notebook junto com a 2A. Suítes: `notebook`, `notebook_acoes`, `notebook_leitura`, `correspondencia`.
**2C.** Dona, nesta onda, de `conversas.rpy`, `chat_contexto.rpy`, `chat_roteiro.rpy`, `correspondencia.rpy` e `mensagens_recebidas.rpy`. Liga as mensagens que já existem nas cenas à conversa única e acrescenta as novas, uma leva por rota. Até três mensagens pessoais por semana, sem prazo e sem cobrança, nunca de quem está na sala. Startup e Corporativo recebem na semana 8. Suítes: `chat_presenca`, `presenca_elenco`, `cronologia_semanal`, `joice_celular`.
**2D.** Um arquivo por produto. Cada momento é conferido contra a linha do tempo, com as ações que a história cita e nenhuma a mais. O SGC nunca some.
**2E.** Um arquivo por aplicativo. Só aparece o que a história já apresentou. Suítes: `portal_vagas`, `universidade`, `music_player`, `pagina_joice`, `campeonato`.

**2F.** Começa por um teste, não pela tela: gravar JPEG em memória no Windows, no Linux e na web; se falhar, PNG menor e 12 fotos. Depois captura com a 2.5D parada, salvar e carregar, voltar fala. Donos: `logic/fotos.rpy`, `scripts/mechanics/camera.rpy`, `story/fotos_retorno.rpy`. Faltam as falas de Joseph e Kauã. Detalhes em [celular.md da R8](../evolucao-2026-12-28/achados/rodada-8/celular.md).
**2G.** Donos: `scripts/mechanics/cabe_mais_um.rpy`, `story/louca.rpy` e, com C17 aprovado, `scripts/mechanics/joguinhos.rpy` (ícone, capa e tabela), `frescobol.rpy`, `xo_pombo.rpy`, `data/joguinhos.rpy` (recordes por rota e semana) e `story/joguinhos.rpy` (convites e conversas). O encaixe nas rotas é pedido ao dono de cada arquivo. Os convites dependem da fila de mensagens da 2C: sem ela, a 2G entrega os jogos e a tabela, e os convites entram depois. As conversas saem de [jogos-na-historia.md](../evolucao-2026-12-28/achados/rodada-9/jogos-na-historia.md), com um teste que compara cada número falado com a tabela. Antes, resolver a lista de [revisao-codigo.md](../evolucao-2026-12-28/achados/rodada-9/revisao-codigo.md). As mesmas peças têm de dar o mesmo resultado no JavaScript do protótipo e no Python. Os cortes de nível são recalibrados com gente jogando. Autopiloto nas três rotas sem abrir o jogo e outra vez com nível 5.

Quem é dono de quê, além dos já citados: 2A também de `intermissao_fluxo.rpy`; 2B de `screens.rpy` (só o Histórico, H06); 2C das cenas de `game/story/` e do papel no mural (parte de C12); 2E de `portal_vagas.rpy`, `pagina_joice.rpy`, `universidade.rpy` e `music_player.rpy`.

2D e 2E começam pelas telas isoladas e encaixam quando as cascas da 2A e da 2B estiverem na `main`.

### Onda 3. O que se joga

Cada rota tem um só dono das suas cenas. Isso evita que plantão, exercícios e bastão disputem `st_18_lancamento.rpy`, por exemplo.

| Frente | Códigos | Quem faz | Revisão | Tam. |
|---|---|---|---|---|
| 3A Startup | J01, J03, J06, J09, J12, C06, parte de J05 e J14 | Claude Opus 5.6 High | Sol High na versão do aplicativo e na liberação; Sonnet no resto | G |
| 3B Saúde | J02, H11, parte de J05 e J14 | Claude Opus 5.6 High | Sol Medium; ficha sempre fictícia | M |
| 3C Corporativo | J13, parte de J05 e J14 | Claude Opus 5.6 High | Sol Medium | M |
| 3D Fim do jogo e quarto | J04, J11, H05, H08, leitura de J14 | Claude Opus 5.6 High | Sol High no que atravessa partidas; Sonnet no resto | G |
| 3E Cenas comuns | C08, H04 (com o áudio da semana 2 e a resposta da semana 8), H09, H12 | Claude Opus 5.6 High | Sonnet Medium | M |

Donos: 3A, 3B e 3C, cada uma só da sua pasta de rota e da sua bancada. 3D, de `epilogo_vivo.rpy`, `finais_tela.rpy`, `logic/finais.rpy`, `story/epilogue/` e `quarto_objetos.rpy`. 3E, só de arquivos novos; o encaixe nas rotas é feito pelo dono da rota. As ligações (H12) ficam em um arquivo próprio da 3E, com os roteiros de [ligacoes.md](../evolucao-2026-12-28/achados/rodada-8/ligacoes.md); a rota só chama. J06 e J13 ganham telas próprias, para ninguém disputar `learning_activities.rpy`.

**3A.** Ordem interna: J09 e J05 (servem de medida de tom), J06, C06, J01, J12, J03. A versão escolhida na bancada é candidata na semana 6 e só é liberada na 8, parada em 10% até o plantão. Aceite do conjunto: as quatro combinações de bancada feita ou não e de casa com o Rafa ou não chegam ao fim com falas coerentes. Suítes: `rotas`, `ponta_a_ponta`, `oficina_trocado`, `revisao_aprendizagem`, `kanban_granago`, `favores`, `cronologia_semanal`.
**3B.** O balcão usa o mesmo sistema antigo de C07 e não quebra a perda de ficha da semana 3. Suítes: `retornos_continuidade`, `oficina_saude`, `mentoria_saude_sonia`, `evolucao_saude`.
**3C.** Duas das três fontes, com as três combinações testadas. Suítes: `documentos`, `evolucao_corporativo`, `co_cartao_chamado`, `rotas`.
**3D.** O curta conserva o que já estava aprovado: até três lembranças vistas, uma imagem na parede, outra que pode ser salva ou mandada, uma frase opcional embaixo e, depois de duas rotas, os dois curtas para rever. O coração na foto e as rotas concluídas são os únicos dados que podem viver entre partidas; cada um com teste de zerar. Suítes: `epilogo_vivo`, `finais`, `finais_telas`, `quarto_interativo`, `quarto_progresso`.
**3E.** Tudo opcional, sem ponto e sem prêmio. Suítes: `joice_celular`, `mundo_rotina`, `dispositivos`, `rolagem_toque`.

J05 começa como piloto na 3A. Só depois de o dono jogar o piloto as outras rotas recebem o mesmo tratamento.

### Onda 4. Voz e entrega

| Frente | Códigos | Quem faz | Revisão | Tam. |
|---|---|---|---|---|
| 4A Escolha da voz | V02, V05 | coordenação com Claude Opus 5.6 | **escuta do dono**, que decide | M |
| 4B Tocador da fala | V01 | GPT-6.2-Sol High | outra execução Sol High | M |
| 4C Gravação | V03, V04 | Claude Opus 5.6 dirige; geração local | escuta fala a fala; dono ouve a cena inteira | G |
| 4D Versões e créditos | E01, E02 | GPT-6.2-Sol Medium | Sonnet Medium | M |

Candidatas e licenças da 4A: [voz.md](../evolucao-2026-12-28/achados/rodada-6/voz.md). A preferida do dono é a K, no Higgs, ainda com ajustes (V02). O crédito à Boson AI entra visível na tela Sobre (E02), e a licença é relida antes de qualquer venda.
4A pode correr desde já, em paralelo com qualquer onda, porque não toca no jogo. Sem voz aprovada, 4B e 4C esperam e o resto é entregue do mesmo jeito.
4C só grava texto fechado e só pelo [blueprint](../evolucao-2026-12-28/vozes/blueprint/README.md): uma matriz por pessoa, seis tomadas, recibo por fala. Quem ganhou voz nova também tem as reações curtas de `game/audio/local/voice/` regravadas, para o "ah" e a fala não parecerem de duas pessoas. Figurantes sem gravação de referência ganham uma antes do lote deles. Ordem: entrevista da Saúde, entrevista da Bia, ligação do incidente. Cada cena entra inteira ou não entra. Aprovadas as três, a gravação segue para o jogo inteiro: cerca de 91.500 palavras, de 9 a 10 horas de áudio, pela conta da coordenação. É por lote e por rota, com escuta de uma amostra por pessoa. Antes de gravar em volume, medir a idade e a semelhança entre vozes do elenco ([voz.md da R8](../evolucao-2026-12-28/achados/rodada-8/voz.md)).
4D: a versão web leve e a completa para computador saem do mesmo código. Créditos de arte e voz por IA na tela Sobre e no texto da loja, com licença de cada modelo usado.
Suítes: `audio_direction`, `audio_reacoes`, `evolucao_corporativo`, `localizacao`; `tools/test_build_itch_web.py`.

**Já feito:** E03, guias dos agentes. **Guardado:** E04, voz em inglês; T03 e V01 só garantem que a voz em português não toque com o jogo em inglês.

### Por que o movimento vem antes

O mapa técnico sugere deixar o movimento para depois das rotas, porque ele toca as mesmas cenas. Preferi a onda 1: as chegadas foram o que o dono mais gostou, são desligáveis e entram por um catálogo à parte. O custo é que a 1C coloca as chamadas nas cenas, e a 1A confere os planos de novo no fim da onda 3, quando as cenas novas existirem.

## O que ainda pede resposta

Nada disto bloqueia a onda 0. Cada linha tem um padrão, usado se não houver resposta.

| Pergunta | Afeta | Padrão |
|---|---|---|
| As vozes novas dos mais velhos e a matriz por pessoa servem? (V02, V05) | 4B, 4C | Sem voz aprovada, a onda 4 entrega só versões e créditos |
| O correio de trabalho do notebook continua separado das conversas? | C03, C10 | Continua, em pasta própria |

## Riscos que pedem atenção

| Risco | Onde | O que fazer |
|---|---|---|
| Mensagem duplicada ou perdida ao carregar | 0A, 2C | Chave estável por entrega, teste de carregar e voltar fala em cada cena que envia |
| Falas da semana 8 que não combinam com a versão do aplicativo | 3A | Tabela única de versões; percorrer todas as combinações no autopiloto |
| Movimento atrapalhar a leitura ou pesar no navegador | 1A | Pausa por contrato, medição no navegador, chave desligável |
| Regravar voz porque o texto mudou | 1C, 3, 4C | Texto fechado antes; clipe ligado ao `id` da fala |
| Telas lindas no protótipo e apertadas com Texto maior | 1B, 2, 3 | Captura com Texto maior é parte do aceite |
| Cenas novas alongarem demais o jogo | 3 | Medir a duração das três rotas antes e depois; o que é opcional continua opcional |
| Peso do jogo na loja | 1A, 4C, 4D | Orçamento por onda e versão leve. Voz no jogo todo a 64 kbps dá perto de 280 MB; só na versão completa |
| Save grande por causa das fotos | 2F | JPEG ou menos fotos; medir o tempo de salvar com o álbum cheio |
| Trocar 4.554 falas de uma vez | 1C | Um lote por vez, script que para na divergência, lint e autopiloto por lote |

## Documentos que mudam junto

Quem entrega a frente atualiza o que ela tornou falso: `CLAUDE.md` e `AGENTS.md` (telas, mecânicas, estado), `docs/jogo-atual.md`, `docs/guia/mecanicas.md`, a ficha da rota em `docs/rotas/`, `docs/personagens.md`, `docs/PERSONAS.md` quando surgir função nova, `tools/audio/README.md` na onda 4 e `docs/itch/` na 4D. A lista por frente está no fim do mapa técnico.

Dois já estão desatualizados hoje: `docs/restricoes-e-decisoes.md` (linhas 79 a 85) e `.claude/README.md` ainda descrevem um chat que consulta servidor e dizem que não há testes. Os dois têm mudanças de outra sessão ainda não commitadas; corrigir quando essa sessão fechar, ou com autorização do dono.

## Acompanhamento

A coordenação atualiza esta tabela a cada junção. Estados: a fazer, em andamento, em revisão, junto na main, visto pelo dono.

| Frente | Estado | Commit | Provas | Pendências |
|---|---|---|---|---|
| 0A | a fazer | | | |
| 0B | a fazer | | | |
| 0C | a fazer | | | |
| 1A | a fazer | | | |
| 1B | a fazer | | | |
| 1C | a fazer | | | |
| 1D | a fazer | | | |
| 2A | a fazer | | | |
| 2B | a fazer | | | |
| 2C | a fazer | | | |
| 2D | a fazer | | | |
| 2E | a fazer | | | |
| 2F | a fazer | | | |
| 2G | a fazer | | | |
| 3A | a fazer | | | |
| 3B | a fazer | | | |
| 3C | a fazer | | | |
| 3D | a fazer | | | |
| 3E | a fazer | | | |
| 4A | em andamento, só amostras | | K preferida em 16 de 17 falas na rodada 8; elenco inteiro na rodada 9 | escuta do dono |
| 4B | a fazer | | | |
| 4C | a fazer | | | |
| 4D | a fazer | | | |
