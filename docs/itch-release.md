# Publicações no itch.io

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

```powershell
X:\audio-local\repos\chatterbox\.venv\Scripts\python.exe tools/build-itch-web.py --output X:/Releases/Requirements-Whisper/2.0.0
C:\Python312\python.exe tools/build-itch.py --output X:/Releases/Requirements-Whisper/2.0.0
C:\Python312\python.exe tools/upload-itch.py Felipe-Assis/requirement-whisper --packages X:/Releases/Requirements-Whisper/2.0.0 --channel web
```

O pacote web é a versão leve. Requer Pillow e soundfile 0.13 ou mais novo; o Python do Chatterbox já tem os dois. Instala apenas o complemento web oficial compatível com o SDK 8.5.3 e confere seu SHA256. Os originais ficam intactos: numa cópia temporária, as imagens viram WebP de qualidade 64 e os WAV viram Vorbis, sem mudar de nome. As regras de carregamento progressivo mantêm o pacote dentro dos limites padrão de HTML5 do itch.io. Use `--reuse-media` somente quando as imagens estiverem comprovadamente inalteradas; a opção reaproveita o conteúdo de uma versão anterior.

Os pacotes de computador são a versão completa. Saem dos mesmos originais, sem compressão.

Para desktop, execute `tools/build-itch.py --output <pasta-no-X>` e o uploader sem `--channel`. Ele confere os SHA256 antes de enviar. Linux é extraído numa pasta isolada e enviado com `--fix-permissions`, para que o itch.io receba o jogo instalável; os ZIPs de Windows e macOS são enviados diretamente. A API key é lida do `.env` local e passada ao Butler pelo ambiente. `--status-only --channel web` permite conferir um canal sem novo envio.

No editor do itch.io, selecione HTML, marque o arquivo do canal web como jogável, habilite tela cheia e publique a página. As configurações da página exigem uma sessão autenticada no site; a API de envio não altera sua visibilidade.

## Trocar a versão para 2.0.0

Só na publicação, num commit só. O nome da janela, o menu, a tela Sobre e o nome dos arquivos leem `config.version` e mudam sozinhos.

| Onde | O que mudar |
|---|---|
| `game/options.rpy`, `config.version` | `1.8.2` para `2.0.0` |
| `AGENTS.md` e `CLAUDE.md`, seção "O jogo" | versão declarada |
| `README.md`, "A versão declarada no código" e os dois comandos de pacote | versão, pasta de saída e soundfile no pacote web |
| `BASE-DO-PROJETO.md` | versão declarada, que ainda diz 1.8.1-epilogo |
| `docs/README.md` e `docs/jogo-atual.md`, primeiro parágrafo | versão descrita |
| `CHANGELOG.md` | entrada nova. As antigas ficam |
| `docs/itch/publicacao.json` e `docs/itch/pacotes.json` | gravar depois do envio, com os arquivos e SHA256 novos |
| `docs/guia/` e `docs/catalogo/` | gerar de novo pelas ferramentas; `tools/guia/mundo.json` guarda a versão lida do jogo |
| `tools/ios-itch-source.py` | `VERSION`, os dois SHA256 de `EXPECTED` e o número do arquivo no itch.io, só depois do envio do Windows e se houver pacote iOS |

Não mudam: `config.save_directory`, `docs/ios-build.md` e os textos de divulgação antigos, que contam o que já foi publicado. Nenhum teste compara o número da versão, e o projeto não usa `script_version`.

Antes de enviar, resolva a lista do começo de [creditos.md](itch/creditos.md) e use os textos de [descricao.html](itch/descricao.html) e [novidades-2.0.0.md](itch/novidades-2.0.0.md).

## Arte de divulgação

Capa: [capa-1.8.0.png](itch/capa-1.8.0.png). Criada com a ferramenta integrada `imagegen`, usando `game/gui/main_menu_cidade_2026.png` como referência, sem substituir os assets do jogo.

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
