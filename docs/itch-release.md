# Publicações no itch.io

## Edição 2.0.3 · 01/01/2027

Enviada aos quatro canais a partir da revisão `0aefb25d5`. O Butler confirmou o processamento de web, Windows e Linux; o macOS ainda processava às 21h28.

| Canal | Upload | Compilação | Anterior |
| --- | --- | --- | --- |
| Web | 20555053 | 3033637 | 3031443 |
| Windows | 20554972 | 3033836 | 3031586 |
| Linux | 20556388 | 3033921 | 3031643 |
| macOS | 20556536 | 3033974 | 3031677 |

O que mudou está em [novidades](itch/novidades-2.0.3.md). Tamanhos e SHA-256 ficam em [pacotes](itch/pacotes.json); o estado da página, em [publicação](itch/publicacao.json).

**Provas.** 102 itens no computador e 20 no modo celular. `portal_vagas` ficou sem vaga na fila e passou ao repetir; `bainhas` reprovou uma vez e passou ao repetir. As canecas entraram depois dessa bateria e têm prova própria: lint e 29 casos. Na `main`, 1.065 testes Python. O pacote do navegador abriu a tela de título em cinco tamanhos e o do Windows abriu sem erro. As três rotas por toque rodaram no pacote anterior às canecas. Linux e macOS não foram abertos.

**Página.** Falta ver a 2.0.3 rodando na página pública: o itch.io pediu verificação antirrobô ao navegador de teste, com a VPN ligada.

## Edição 2.0.2 · 01/01/2027

Publicada nos quatro canais a partir da revisão `e672ff9da`. O Butler confirmou o processamento dos quatro. Às 19h48, o jogo abriu na página pública até a tela de título, sem erro.

| Canal | Upload | Compilação | Anterior |
| --- | --- | --- | --- |
| Web | 20555053 | 3031443 | 3027907 |
| Windows | 20554972 | 3031586 | 3028028 |
| Linux | 20556388 | 3031643 | 3028093 |
| macOS | 20556536 | 3031677 | 3028113 |

O que mudou está em [novidades](itch/novidades-2.0.2.md). Tamanhos e SHA-256 ficam em [pacotes](itch/pacotes.json); o estado da página, em [publicação](itch/publicacao.json).

**Provas.** Lint e 95 itens no computador: 93 passaram de primeira. `presenca_elenco` e `bainhas` estouraram o prazo com o processador cheio e passaram ao repetir. No modo celular, 20 de 20. A rota da Saúde chegou ao epílogo em modo seguro. No Chromium com toque simulado, o pacote do navegador passou nas três rotas. O Windows abriu nesta máquina. Linux e macOS tiveram só a integridade conferida; iPhone, Safari e celular físico ficaram sem teste.

**Depois de enviar a versão do navegador**, a página ficou 15 minutos em "Loading game for the first time...". Saiu cerca de 20 segundos depois de aberta num navegador. Abra a página logo após o envio, em vez de consultar só o HTML; não está provado que a visita dê a partida.

**Página.** Descrição e fundo creme publicados pelo dono. O número da versão fica sob o botão de tela cheia do itch.io; corrigido para a 2.0.3.

## Edição 2.0.1 · 01/01/2027

Publicada nos quatro canais a partir da revisão `a02e34aee`. O Butler confirmou o processamento dos quatro, e a página pública abre a compilação nova do navegador.

| Canal | Upload | Compilação | Anterior |
| --- | --- | --- | --- |
| Web | 20555053 | 3027907 | 3025318 |
| Windows | 20554972 | 3028028 | 3025002 |
| Linux | 20556388 | 3028093 | 3025362 |
| macOS | 20556536 | 3028113 | 3025676 |

O que mudou está em [novidades](itch/novidades-2.0.1.md). Tamanhos e SHA-256 ficam em [pacotes](itch/pacotes.json); o estado da página, em [publicação](itch/publicacao.json).

**Provas.** Lint e 92 itens no computador: 82 passaram na primeira lista. Oito ficaram sem vaga na fila e passaram na repetição; um deles, `evo_alerta`, reprovou antes a medida de luz com o processador cheio. `evo_lugares` travou ao abrir e passou na repetição. `celular_pe` passou em todos os casos sem fechar; corrigido o fim do teste, o caso das Preferências fecha. No modo celular, 18 suítes: três apontaram defeito do teste ou da página Texto das Preferências, que ficou para a 2.0.2. No Chromium com toque simulado, em pé e deitado, o pacote do navegador passou sem erro. O Windows abriu nesta máquina. Linux e macOS tiveram só a integridade conferida; iPhone, Safari e celular físico ficaram sem teste.

**Depois de enviar a versão do navegador**, a página mostra "Loading game for the first time..." enquanto o itch.io extrai o pacote. Nesta edição levou cinco minutos. Espere o quadro voltar antes de anunciar.

**Página.** Banner, fundo e fundo do quadro saem de `tools/arte/tema_itch.py`. Falta colar `itch/descricao.html` e marcar Mobile friendly.

## Edição web 1.8.2 · 21/12/2026

O Butler confirmou o build `2799316` no canal `web`, upload `20555053`. O botão **Run game** passou a apontar para esse build e o HTML do jogo respondeu com HTTP 200. A edição usa a revisão local `26582194` com a versão do jogo ajustada para `1.8.2` e reúne as correções de dezembro no mapa, na agenda, no tocador e nas três campanhas. [Relatório da revisão](validacao/revisao-2026-12-12.md)

O lint do Ren’Py 8.5.3 e os 54 testes de agenda e rotina passaram. O ZIP passou na verificação de integridade, com 672 arquivos e 397.023.861 bytes. A validação local no Chromium cobriu currículo, rotação, candidatura, escrita, evidência, chamado e campus nas três campanhas, com os perfis Pixel 7 e iPhone 13.

O [pacote web e seu SHA-256](<X:/Releases/Requirements-Whisper/1.8.2/>) foram arquivados localmente. Os downloads de Windows, Linux e macOS exibem a edição `1.8.1-epilogo`. O texto público ainda menciona `1.8.0-trilhas`.

As pastas temporárias da compilação concluída, do teste e do envio foram removidas. A política de execução bloqueou a exclusão da pasta da tentativa interrompida, `X:/dev-tmp/Requirements-Whisper/itch-web-build/release-tyzkm2_4`. Esta publicação dispensou Docker e worktrees.

## Edição 1.8.1-epilogo · 22/11/2026

A edição publicada inclui o quarto interativo do fim do estágio, as pistas de favor, o tocador e as correções de áudio e de toque. A versão `1.8.1-epilogo` vem de `game/options.rpy` na revisão `e6b4c779`. O Butler e a consulta pública do itch.io confirmaram a edição nos quatro canais.

| Canal | Arquivo local | Build ativo |
| --- | --- | --- |
| Web | `TheRequirementsWhisperer-1.8.1-epilogo-web.zip` | `2466869` |
| Windows | `TheRequirementsWhisperer-1.8.1-epilogo-win.zip` | `2466912` |
| Linux | `TheRequirementsWhisperer-1.8.1-epilogo-linux.tar.bz2` | `2466922` |
| macOS | `TheRequirementsWhisperer-1.8.1-epilogo-mac.zip` | `2466929` |

Os pacotes e seus SHA-256 ficam em `X:/Releases/Requirements-Whisper/1.8.1-epilogo/`. O Ren’Py 8.5.3 gerou as distribuições em cópias isoladas. A edição web passou no Chromium em tela pequena antes do envio. A página pública continua com `1.8.0-trilhas` no texto descritivo. Os downloads e o canal web já apontam para a nova edição. O [build para iOS](ios-build.md) tem fluxo próprio.

## Atualização de Windows, Linux e web em 20/11/2026

Todos os canais do itch.io agora têm o jogo da revisão `f176523c732d47670e7e6cf86f579ddb1247a4d9`, com a versão exibida `1.8.0-trilhas`. O Butler confirmou os builds abaixo nos mesmos uploads.

| Canal | Upload | Build ativo | Build anterior |
| --- | --- | --- | --- |
| Windows | 20554972 | 2449400 | 2396351 |
| Linux | 20556388 | 2449406 | 2396586 |
| Web | 20555053 | 2449357 | 2396302 |
| macOS | 20556536 | 2449118 | 2396562 |

O Ren’Py 8.5.3 gerou Windows e Linux em uma cópia isolada após o lint. O envio Linux usou a extração temporária e `--fix-permissions` do uploader. O canal web recebeu o arquivo já validado por toque na revisão do jogo. Os SHA-256 dos quatro arquivos foram conferidos em `X:/Releases/Requirements-Whisper/candidatos/f176523c/`. A execução em Safari/iOS e em Linux físico ficou sem teste nesta publicação.

As cópias temporárias desta atualização foram removidas. Nenhum worktree ou recurso Docker foi criado. O daemon do Docker estava indisponível na conferência. Espaço livre em GiB ao encerrar — C 77,5 · D 603,1 · E 241,3 · X 346,0.

## Atualização do macOS em 20/11/2026

O canal `osx` do itch.io recebeu o build `2449118`, derivado de `2396562`, no upload `20556536`. O Butler confirmou o processamento. A versão exibida continua `1.8.0-trilhas`. A revisão do jogo no ZIP é `f176523c732d47670e7e6cf86f579ddb1247a4d9`.

Foi usado o SDK Ren’Py 8.5.3 no Windows, selecionando só o pacote `mac` no procedimento de `tools/build-itch.py`. O lint passou. Foram conferidos a integridade do ZIP, o executável universal Intel e Apple Silicon, a permissão de execução e os 280 roteiros fonte em relação ao commit. A abertura em um Mac e a notarização continuam sem verificação. O Butler aplicou um patch de 6,85 MiB ao canal existente.

O ZIP de 1.585.181.268 bytes e seu SHA-256 foram preservados em `X:/Releases/Requirements-Whisper/candidatos/f176523c/`. SHA-256 do ZIP `a8a574bb4487eb3ec0c4368c593e3a46d5ac43241bd2b768d9d43f12ae80db36`. A distribuição anterior permanece arquivada na pasta da publicação original.

As cópias temporárias da geração e do envio foram removidas. Os cinco worktrees preexistentes foram preservados. O ambiente local fez todo o trabalho sem recursos Docker e o daemon estava indisponível na conferência. Espaço livre ao encerrar em GiB — C 76,0 · D 603,1 · E 241,3 · X 348,9.

## Publicação original

- [x] Localizar o arquivo local de credenciais e excluir `.env` do Git.
- [x] Identificar a conta e o projeto no itch.io: `Felipe-Assis/requirement-whisper`.
- [x] Gerar distribuições em uma cópia isolada, preservando os saves locais.
- [x] Verificar conteúdo dos pacotes e calcular SHA256.
- [x] Enviar os pacotes e confirmar os canais no itch.io.
- [x] Gerar e testar a versão web, respeitando os limites de HTML5 do itch.io.
- [x] Adicionar capa, descrição, instruções e capturas.
- [x] Tornar a página pública e verificar o acesso sem login.
- [x] Remover o chat HTTP e suas dependências; manter somente conversas predefinidas.
- [ ] Excluir as cópias e os logs residuais listados abaixo: exclusão bloqueada pela revisão automática.

Publicação concluída. Web, Windows, Linux e macOS estão disponíveis e com processamento confirmado no itch.io. Resta apenas a limpeza residual bloqueada, registrada abaixo.

| Canal | Upload | Build | Versão |
| --- | --- | --- | --- |
| web | 20555053 | 2396302 | 1.8.0-trilhas |
| windows | 20554972 | 2396351 | 1.8.0-trilhas |
| linux | 20556388 | 2396586 | 1.8.0-trilhas |
| osx | 20556536 | 2396562 | 1.8.0-trilhas |

[publicacao.json](itch/publicacao.json) registra a conferência anônima final: HTTP 200, título, descrição, botão para jogar, iframe HTML5 e os três downloads presentes.

## Verificação da versão web

- Canal `web`, upload `20555053`, build `2396302`, versão `1.8.0-trilhas`; processamento confirmado pelo Butler.
- ZIP: 394.765.364 bytes; 672 arquivos extraídos, total 394.645.828 bytes; maior arquivo 94.453.029 bytes. SHA256 `faf90ee68953aa40690e360136ceda1b6713f10c207f19a0a1f87b4dbc58da34`.
- Abertura no navegador local e dentro do iframe do itch.io; menu, objetos, currículo, portal e conversa predefinida com resposta/histórico verificados. O contato foi preparado pelo bridge de testes do motor para verificar o chat sem atravessar a campanha inteira.
- Acesso anônimo à página: HTTP 200, título correto, botão `Run game` e iframe HTML5 presentes. Descrição confirmada na resposta pública, além do editor.
- 587 testes Python aprovados, sem falhas ou skips; testes no Ren'Py: `chat_contextual` 7 casos/42 asserções e `chat_presenca` 4 casos/10 asserções. Evidências resumidas em `docs/itch/`.

## Arquivos e limpeza

Pacotes finais e SHA256 ficam em `X:/Releases/Requirements-Whisper/1.8.0-trilhas` como entregáveis, listados em [pacotes.json](itch/pacotes.json). Não contêm `.env`, saves, testes ou documentação de desenvolvimento. Os snapshots usados na geração foram removidos; nenhum worktree ou recurso Docker foi criado nesta publicação.

Os servidores locais de teste nas portas 8767 e 8820 foram encerrados. A revisão automática bloqueou a exclusão recursiva de `X:/dev-tmp/Requirements-Whisper/itch-web-smoke` com o motivo `blocked by policy`; a cópia temporária ficou preservada, sem servidor ativo. A remoção da pasta vazia `itch-web-build` também foi bloqueada no worker. Não houve tentativa de contornar esses bloqueios. Logs compactos de validação ficam preservados como evidência desta publicação; saves reais e trabalho anterior de outros agentes foram mantidos.

A revisão automática também bloqueou a exclusão dos sete logs descartáveis de build/upload em `X:/dev-tmp/Requirements-Whisper/itch-build`, com o mesmo motivo. Responsável pelos resíduos desta publicação: coordenador/Felipe; revisar na próxima limpeza autorizada, até 22/11/2026. Os diretórios temporários de geração, extração Linux e fixtures foram limpos automaticamente pelos próprios processos; não há upload nem servidor de teste ativo.

Conferência final: `docker ps -a` e `docker image ls` responderam; nenhum recurso Docker foi criado, removido ou alterado. Nenhum worktree foi criado nesta publicação; os cinco worktrees anteriores foram preservados. Espaço livre ao concluir: C: 75,20 GiB; X: 282,08 GiB. Os pacotes finais no X: são entregáveis e ficam preservados.

## Repetir a publicação

### Ensaio da 2.0.0 em 01/01/2027

Base `b7fe643f`, sem gerar pacotes nem consultar a loja. A última publicação registrada no [histórico](../CHANGELOG.md) é a web 1.8.2. Os testes de dezembro na versão leve ficaram locais.

- **Navegador** — estimativa de 650 arquivos e 450 MB extraídos. O [ensaio de 31/12](evolucao-2026-12-28/achados/implementacao/entregas/4d/relatorio.md) mediu 661 arquivos e 433 MB, com 153,8 MB no `game.zip`. Desde então saíram 15 efeitos externos. As imagens e os roteiros mudaram, e as vozes dentro do ZIP passaram de 144 para 301. A diferença estimada é de 16 MB, contando WebP das imagens alteradas, som e texto comprimido. O tamanho dos compilados e a divisão das imagens dependem da montagem final.
- **Contagem** — até 500 imagens externas entre as maiores após a conversão, sujeitas às exclusões de [progressive_download.txt](../progressive_download.txt), mais 165 áudios externos e cerca de 26 arquivos do motor e da página, incluindo `game.zip`. As vozes vão dentro dele para a primeira fala tocar de imediato. Entram os grupos `cena` e `fora-do-higgs`, a mensagem da Vó e os arquivos `papo_*.ogg`. O computador leva as 838 gravações disponíveis nesta revisão.
- **O que falharia hoje** — nesta máquina, `python` abre o 3.10.5 sem `soundfile` e sem `hashlib.file_digest`. A web pararia antes da montagem e o desktop na geração do SHA-256. Use os interpretadores abaixo. Há ainda cinco entradas de `voz_cena.json` sem OGG nesta revisão. O montador não acusa essa falta. Conferir com a frente de voz as ligações `lig_lorena_02`, `lig_davi_06`, `lig_edson_02` e as apresentações `co_05_entrevista_f91460a2` e `scene_2_escritorio_07531bbe` antes do fecho.

### Trocar a versão para 2.0.0

1. Na revisão conjunta aprovada, integrar o commit de versão. Conferir `config.version` em `game/options.rpy`, README, BASE-DO-PROJETO, AGENTS, CLAUDE, [guia](README.md) e [jogo atual](jogo-atual.md). Manter o diretório de saves. Regenerar o guia visual com a captura final, que exporta a versão para `tools/guia/mundo.json`. A fonte de iOS em `tools/ios-itch-source.py` continua presa ao download antigo até haver novo arquivo Windows publicado e verificado.
2. Conferir o resultado da bateria final, os [créditos](itch/creditos.md) e a lista de arquivos de voz. Usar a raiz de um checkout limpo. Os montadores usam os arquivos rastreados no disco, inclusive mudanças locais. Guardar o SHA de `git rev-parse HEAD` com os recibos.
3. Em PowerShell, gerar os três pacotes completos e a edição leve em uma pasta nova. Os dois scripts isolam o projeto e os saves no X:, fazem lint e recusam conteúdo indevido. O script alternativo `tools/build-windows.ps1` só gera Windows e roda o motor na pasta de origem. Usá-lo apenas em cópia isolada, fora deste fluxo.

```powershell
$pc = 'C:/Python312/python.exe'
$web = 'X:/audio-local/repos/chatterbox/.venv/Scripts/python.exe'
$sdk = 'C:/Program Files (x86)/renpy-8.5.3-sdk'
$fila = 'X:/dev-tmp/requirements-whisper/evolucao/vez.sh'
$raiz = 'X:/Releases/Requirements-Whisper'
$destino = "$raiz/2.0.0"
if (Test-Path $destino) { throw 'Use uma pasta nova para este candidato' }
if (!(Test-Path "$sdk/web/hash.txt")) { throw 'Falta o complemento web do SDK' }
if ((Get-Content "$sdk/web/hash.txt") -ne (Get-Content "$sdk/launcher/game/web_hash.txt")) { throw 'SDK e web diferentes' }
& $web -B -c "import PIL, soundfile as sf; print(PIL.__version__, sf.__version__)"
if ($LASTEXITCODE) { throw 'Confira Pillow e soundfile 0.13 ou superior' }
bash $fila $pc tools/build-itch.py --sdk $sdk --output $destino
if ($LASTEXITCODE) { throw 'Falha no desktop' }
bash $fila $web tools/build-itch-web.py --sdk $sdk --output $destino
if ($LASTEXITCODE) { throw 'Falha na web' }
```

A web usa Pillow e soundfile (aqui, 12.3.0 e 0.14.0). Sem o complemento instalado, o montador tentaria baixá-lo. Na cópia, converte imagens elegíveis para WebP de qualidade 64 e WAV para Vorbis quando ficam menores, mantendo os nomes. Conservar o `.media.json` para comparar originais em builds futuros.

4. Exigir quatro linhas `VERIFIED` e conferir os quatro SHA-256. A linha `HTML5 limits` deve indicar até **1.000 arquivos, 500.000.000 bytes extraídos e 200.000.000 bytes por arquivo**, inclusive `game.zip`. O aviso começa em 90%. Se ultrapassar, parar antes do envio. Conferir os dois ZIPs da web, inclusive créditos, fontes e vozes dentro de `game.zip`. O HTML deve estar na raiz como `index.html`.

```powershell
foreach ($fim in 'win.zip','linux.tar.bz2','mac.zip','web.zip') {
    $arq = "$destino/TheRequirementsWhisperer-2.0.0-$fim"
    $hash = (Get-FileHash -LiteralPath $arq -Algorithm SHA256 -ErrorAction Stop).Hash
    if ($hash -ne ((Get-Content "$arq.sha256" -ErrorAction Stop) -split '\s+')[0]) { throw $arq }
}
```

5. Testar as cópias extraídas de computador sem internet, inclusive os executáveis e a permissão de execução no Linux. Servir o conteúdo do ZIP web por HTTP local. Com cache vazio e depois com rede lenta, conferir abertura, toque, tela cheia, texto maior, movimento desligado, salvar e carregar, português e inglês. Ouvir a primeira fala das entrevistas da Saúde e da Startup e da ligação do incidente no Corporativo, a Vó, Claire e o Papo. Conferir o som de viagem e a tela Sobre nas duas edições. Registrar sistemas e aparelhos efetivamente testados.

### Envio e conferência após autorização

Antes de alterar qualquer canal, guardar a descrição, as opções da página e os números de upload, build e versão em uso. Conferir os pacotes de volta e seus SHA-256. O comando de consulta também exige a credencial local do responsável pela publicação. Não registrar a chave.

```powershell
$jogo = 'Felipe-Assis/requirement-whisper'
$canais = @('--channel','windows','--channel','linux','--channel','osx','--channel','web')
& $pc tools/upload-itch.py $jogo --packages $destino @canais --status-only
```

Após conferir a consulta, enviar uma vez. O uploader valida os hashes, extrai o Linux e aplica `--fix-permissions`. Sem canais explícitos, enviaria só o desktop.

```powershell
& $pc tools/upload-itch.py $jogo --packages $destino @canais
```

Se um envio falhar, consultar o estado antes de repetir e selecionar só o canal pendente. Repetir a consulta após o processamento. Confirmar 2.0.0 e os novos builds nos quatro canais. No editor, manter HTML, canal web jogável e tela cheia. Aplicar [descrição](itch/descricao.html), [novidades e rótulos](itch/novidades-2.0.0.md) e créditos. O envio dos arquivos não atualiza a página.

Abrir a [página pública](https://felipe-assis.itch.io/requirement-whisper) sem login. Conferir descrição e créditos, **Run game**, versão em Sobre, carregamento do iframe, áudio e uma partida salva. Conferir os três downloads e abrir as cópias baixadas. Registrar SHA do código, arquivos, tamanhos e hashes locais em [pacotes.json](itch/pacotes.json), uploads, builds e verificação pública em [publicacao.json](itch/publicacao.json) e a operação no histórico.

### Voltar à edição anterior

Se a publicação falhar, identificar os canais alterados. Para o estado documentado em dezembro, a web era **1.8.2** (build `2799316`) e Windows, Linux e macOS eram **1.8.1-epilogo** (builds `2466912`, `2466922` e `2466929`). Se a consulta anterior mostrar outras versões, usar os respectivos arquivos verificados. Para voltar os quatro canais ao estado de dezembro, executar cada linha separadamente e conferir o resultado. Para voltar só um, indicar apenas seu `--channel`.

```powershell
& $pc tools/upload-itch.py $jogo --packages "$raiz/1.8.2" --channel web
& $pc tools/upload-itch.py $jogo --packages "$raiz/1.8.1-epilogo" --channel windows --channel linux --channel osx
```

O reenvio pode criar novos números de build. Restaurar a descrição e as opções guardadas, repetir a consulta e a conferência sem login, registrar o motivo e os builds resultantes. Preservar os arquivos das duas edições e os saves.

## Arte de divulgação

Capa da 2.0: [capa-2.0.png](itch/capa-2.0.png), 630x500, com o mestre ao lado. Só a Joice, com o Rio ao fundo, e o subtítulo “Oito semanas para se virar no Rio”, escolhidos pelo dono em 01/01/2027. Prompt, referências e letreiro em [capa-itch-2.0.json](arte/capa-itch-2.0.json). A versão larga, sem texto, é [capa-joice-2027.png](arte/capa-joice-2027.png).

Galeria da 2.0: 12 capturas em `X:/Releases/Requirements-Whisper/pagina-itch/`, todas abaixo de 3 MB. Para usar cinco: rua e escolhas, escolha do estágio, tintas da Joice, mapa e notebook com aplicativos. A da escolha do estágio mostra os cartazes da 2.0.1.

Na página, marcar **Mobile friendly** sem fixar a orientação, e **No payments** por causa da licença do Higgs.

Estudos da tela de título, à espera do voto: [depois da Startup](arte/titulo-estudo-startup.webp) e [depois das três rotas](arte/titulo-estudo-tres-rotas.webp).

Capa anterior: [capa-1.8.0.png](itch/capa-1.8.0.png). Criada com a ferramenta integrada `imagegen`, usando `game/gui/main_menu_cidade_2026.png` como referência, sem substituir os assets do jogo.

Direção do prompt: capa de visual novel educativa no estilo ilustrado atual; duas personagens colaborando à mesa com o Rio ao fundo, luz dourada e sombras verde-petróleo; título legível “The Requirements Whisperer” e subtítulo “Escolhas, amizades e software”; composição horizontal próxima de 630:500, legível em miniatura, sem realismo fotográfico ou botões de interface.

O [HTML local](itch/descricao.html) já traz o texto da 2.0.0, ainda não publicado. A publicação do jogo e a atualização do texto da página são etapas separadas. A galeria usa capturas reais já existentes, todas abaixo de 3 MB; a captura `cidade_oficina_daiana.png` foi rejeitada pelo tamanho e substituída por `hud_dialogo.jpg`.

Credenciais ficam apenas no `.env` local, fora do Git e dos pacotes. O usuário autorizou a publicação pública, incluindo a versão web como principal forma de jogar.

## Texto de divulgação da edição 1.8.0-trilhas

**Título:** The Requirements Whisperer

**Resumo:** Viva um estágio em software: faça escolhas, construa amizades e descubra três histórias no Rio de Janeiro.

Você chegou para um estágio e logo percebeu: criar software envolve muito mais do que escrever código. É preciso ouvir pessoas, negociar prioridades, entender o problema e cuidar das relações ao longo do caminho.

**The Requirements Whisperer** é uma visual novel educativa em português brasileiro. Entre reuniões, conversas no celular e passeios pela cidade, suas escolhas acompanham o desenvolvimento de um produto — dos requisitos à entrega.

### Escolha sua história

- **Saúde:** colabore no ByeByeFumo, um sistema clínico desenvolvido em parceria com uma universidade.
- **Startup:** entre para a equipe do GranaGo, um aplicativo de finanças para estudantes, e prepare-se para o demo day.
- **Corporativo:** conheça o Grupo Vértice e os desafios de evoluir um sistema legado sem perder o conhecimento de quem o utiliza.

### Explore, converse e experimente

- Conheça equipes diferentes e desenvolva amizades.
- Explore a cidade, organize seu tempo e acompanhe sua energia.
- Use o celular, o notebook, o calendário e a mochila dentro do jogo.
- Participe de atividades e minigames sobre planejamento, requisitos, testes e decisões de projeto.
- Receba orientações e reveja suas escolhas enquanto aprende.

### Como jogar

Clique em **Run game / Jogar** para iniciar no navegador. Recomendamos jogar em um computador, em tela cheia. O primeiro carregamento pode levar algum tempo; imagens e músicas adicionais são carregadas durante a partida.

Use o mouse para escolher e interagir; **Enter/Espaço** avança o diálogo e **Esc** abre o menu. Você pode salvar seu progresso pelo menu do jogo. Os saves da versão web ficam no navegador: evite limpar os dados do site e use a exportação de saves antes de trocar de navegador.

As conversas do celular são roteirizadas e não exigem serviços externos de IA. A versão web precisa de internet para carregar os arquivos do jogo.

Também há versões para Windows, Linux e macOS. Extraia o pacote antes de executar; no Windows, abra `TheRequirementsWhisperer.exe`.

Projeto educativo desenvolvido no contexto da disciplina de Game Design da UFRJ, com Ren'Py. O jogo oferece situações para reflexão e prática; seu resultado final não é uma certificação de domínio profissional.

**Versão:** 1.8.0-trilhas. **Idioma:** português brasileiro.
