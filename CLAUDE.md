# CLAUDE.md

Orientações para Claude Code neste repositório.

## O jogo

The Requirements Whisperer é uma visual novel educativa criada na disciplina de Game Design da UFRJ. O jogador vive oito semanas de estágio e percorre o ciclo de desenvolvimento de software. Escolhas afetam amizades, aprendizagem, conquistas e finais. O original está em português brasileiro, com tradução completa para o inglês nas falas e nas telas. As vozes são só em português. A versão declarada em `game/options.rpy` é 2.0.0. Use o Ren’Py 8.5.3 com Python 3.12, em `C:\Program Files (x86)\renpy-8.5.3-sdk`. O SDK 8.3.7 é a referência histórica para rollback.

As vagas definem três rotas. Saúde (`saude`) é o ByeByeFumo do Instituto de Saúde Respiratória da Universidade da Guanabara (ISR-UG). Startup (`startup`) é o aplicativo de despesas GranaGo. Corporativo (`corporativo`) é o Projeto Compasso do Grupo Vértice, que usa o SGC legado como sistema de registro. Consulte o [guia](docs/README.md) e as [bíblias de Startup e Corporativo](docs/rotas/).

## Roteiro e estado salvo

- Leia [personagens](docs/personagens.md) e a documentação da rota antes de editar uma cena. Confira o que cada personagem sabe naquele ponto. Leve ao dono fatos de história que o roteiro e as fichas deixarem em aberto.
- Uma refatoração preserva o que o jogador vê, lê e ouve. Mudanças em falas e nomes de imagem usados pela história devem fazer parte do escopo pedido. Preserve os nomes de variáveis salvas, labels e retornos `from` ao mover o roteiro. Consulte as [restrições e decisões](docs/restricoes-e-decisoes.md) para os contratos de saves e init. O estado atual de chat e testes está neste guia.
- Declare estado salvo com `default` uma vez por nome e constantes com `define`. O estado é plano no `store`. Use `game/logic/` para o estado comum e `estado_<rota>.rpy` para os estados próprios `st_` e `co_`. Se mudar o formato salvo, confira saves de teste da versão anterior. Leia os casos `game/tests/compatibilidade_*.rpy` e as [lições sobre saves](docs/APRENDIZADOS.md).
- Preserve o ID de uma fala reescrita se já houver tradução correspondente. Use `id <identificador antigo>` e revise a tradução e qualquer áudio associado. Preserve `NOME_*` nas referências ao elenco. Envolva strings de UI, Python e `define` traduzíveis com `_()` conforme o padrão local. Ren’Py extrai diálogo e menus. `game/tl/english/` está versionado; gere ou atualize o esqueleto com `& $python $renpy $projeto translate english` e revise o diff. O seletor está em Preferências.

## Fluxo e pastas

- `game/script.rpy` abre `scene_1_quarto`. A cena salta para `scene_2_escritorio`, que encena a chegada da Saúde e só retorna nas outras rotas. `start` chama `rota_startup`, `rota_corporativo` ou segue a sequência da Saúde. As três passam pelo epílogo compartilhado, que oferece replay com `renpy.full_restart()`.
- Saúde tem 21 cenas próprias na sequência, contando a chegada, `scene_3` a `scene_21` e `scene_17b`. Startup e Corporativo têm 18 chamadas principais cada, além de cenas internas como `st_16b` e `co_16b`. A abertura e o epílogo são compartilhados. Agendas, intermissões, favores e atividades também entram no fluxo. Use os `call` em `game/script.rpy` e em `game/story/rota_*/rota_*.rpy` para localizar o ponto de entrada de cada rota.
- `game/story/` guarda cenas e arcos. `game/data/` guarda elenco, nomes, rotas, itens, fundos e catálogos. `game/logic/` guarda estado e regras. `game/ui/styles/` guarda estilos e transforms. As telas de inventário, contatos, chat, relógio, caderno e atividades ficam em `game/scripts/mechanics/`. Os pontos de entrada `script.rpy`, `screens.rpy`, `options.rpy` e `gui.rpy` ficam em `game/`.
- O registro `ROUTES` em `game/data/routes.rpy` reúne empresa, produto, equipe, clientes e ordem dos contatos. As rotas ligam registros, conquistas e regra de final ao registro. Use `current_route()`, `route_data()`, `route_team()`, `route_contact_ids()` e `route_contacts_order()`.

## Mecânicas

- **Contatos.** `contato_*` libera a pessoa e `disponivel_*` controla quando a conversa pode ocorrer. Ao editar uma cena que troca a disponibilidade, chame `set_available(...)` no início com quem pode receber mensagens. `'all'` libera todos os IDs geridos pela função na rota. Na Saúde, as doutoras têm controle manual e `scene_5` e `scene_7` conservam ajustes parciais. A grade pode deixar reler um histórico mesmo com o envio bloqueado.
- **Elenco.** Use as chaves de `data/routes.rpy` e `data/friends_data.rpy`. Para um contato novo, inclua `Character` e imagem em `data/characters.rpy`, `NOME_*`/`COR_*` em `data/character_names.rpy`, estado em `logic/state_flags.rpy` e `logic/friendship.rpy`, dados em `AMIGOS_DATA` e a entrada da rota ou da cidade. As conversas ficam em `data/chat_roteiros.rpy`.
- **Celular.** `contacts_screen.rpy` monta a grade com `chat_contatos_ordem()`, que combina a ordem da rota e contatos adicionais. O botão usa `Call("chat_amigo")` para voltar à cena. Apesar dos nomes históricos, `chat_with_backend` e `game/python/chat_backend.rpy` fazem parte do chat roteirizado local no desktop e na web. `game/logic/chat_roteiro.rpy` escolhe assuntos e respostas. Quando o roteiro concede amizade, aplica pontos uma vez por contato entre chamadas de `set_available()`. O callback `__reset_chat_transient` fecha a sessão aberta e restaura o histórico ao carregar. Preserve nomes antigos usados em saves.
- **Mochila e relógio.** `add_to_inventory()` liga a flag do item; o telefone abre os Contatos e o notebook abre `notebook_registros`. Use `add_contact()` para liberar pessoas, `add_friendship_point()` para alterar amizade e `get_friendship_point()` para ler. `game/logic/state_time.rpy` mantém o relógio com `set_time()` e `advance_minutes()`.
- **Aprendizagem.** `registrar()` descobre um registro da rota. `decisao()` guarda a primeira tentativa. Nas escolhas didáticas, explique a consequência de alternativas plausíveis e conduza a revisão. `exercicio_escrita()` guarda texto e revisão guiada; a pessoa avalia o sentido do que escreveu. `atividade_planejamento()` guarda a cobertura e devolve o resultado em `_return`. O resumo do final distingue decisões autônomas e com orientação e indica que completar o jogo não certifica domínio. Veja `game/logic/learning.rpy`, `game/scripts/mechanics/learning_activities.rpy` e `notebook_screen.rpy`.

## Interface, arte e áudio

- Para telas alteradas, confira foco, rótulos e leitura com teclado, contraste e texto longo. Use nome ou símbolo junto da cor quando comunicar estado. Preserve o Texto maior opcional e desligado por padrão e respeite as preferências de movimento e transições em `game/screens.rpy`.
- A arte segue o estilo C e usa Emily (`developer_requirements`) como referência de estilo. Preserve o enquadramento da pose âncora, sprites RGBA 1024×1536, retratos 520×430 e fundos 1536×1024. Consulte [direção e regeneração de arte](docs/arte/README.md) e `tools/arte/estilo_padrao.py`.
- A biblioteca legada está em `game/data/audio_library.rpy`. Áudio local, reações e catálogos seguem o [fluxo de produção](tools/audio/README.md). Preserve as referências aprovadas e registre origem e licença de novos recursos. Referência humana para clonagem exige autorização por escrito.
- Preserve `config.zoom_zaxis = False` e `config.old_show_expression = True` para os enquadramentos e os usos existentes de `show expression`. Fundos usam `Transform(..., xysize=...)`. Após mover ou excluir fonte, confira se o caminho antigo deixou um `.rpyc` órfão e remova apenas o órfão confirmado.

## Comandos e verificação

No launcher Windows, selecione a raiz do repositório, que contém `game/`. Use Launch Project, Check script (lint) ou Force recompile conforme a tarefa. Para receber o relatório no console, rode o Python do SDK a partir da raiz do repositório.

```powershell
$sdk = 'C:\Program Files (x86)\renpy-8.5.3-sdk'
$python = Join-Path $sdk 'lib/py3-windows-x86_64/python.exe'
$renpy = Join-Path $sdk 'renpy.py'
$projeto = (Get-Location).Path
& $python $renpy $projeto lint
& $python $renpy $projeto compile
```

- Rode lint nas mudanças em roteiro e confira o relatório inteiro. O resultado esperado é limpo. Use `log.txt`, `errors.txt` e `traceback.txt` da execução relevante para diagnosticar. Há cópias históricas que podem descrever código anterior.
- Rode a suíte Ren’Py pertinente em uma cópia exclusiva do projeto sem `game/saves` do jogador. Com `$copia` e `$savesTeste` apontando para os caminhos isolados, use `& $python $renpy $copia test rotas --savedir $savesTeste`; o nome da suíte é opcional. Há testes de rotas, compatibilidade, chat, aprendizagem, áudio e UI em `game/tests/`, excluídos do build. Confira destinos explícitos de capturas e `RW_INSPECAO_DIR` antes de rodar uma suíte visual. `--savedir` sozinho não isola `game/saves`.
- O autopiloto em `game/tests/autopiloto.rpy` e `game/tests/autopiloto.ps1` percorre as rotas com escolhas primeira, última ou aleatória com seed e produz JSON. Execute `powershell -File game/tests/autopiloto.ps1` na cópia quando a mudança afetar o percurso. Há testes Python nas ferramentas e uma suíte separada em `tools/audio/`. Veja [aprendizados de validação](docs/APRENDIZADOS.md) para capturas, perfis e Python do áudio.
- Windows: `powershell -File tools/build-windows.ps1 -SdkPath $sdk` roda lint e gera ZIP com SHA-256. Web: `py -3 tools/build-itch-web.py --sdk $sdk --output $destino`, com Pillow. O empacotamento desktop do SDK usa o launcher (`& $python $renpy (Join-Path $sdk 'launcher') distribute $projeto`). O `project.json` lista os pacotes desktop. Há workflow de build iOS em `.github/workflows/ios.yml`.

As convenções dos agentes ficam em [`.claude/CONVENTIONS.md`](.claude/CONVENTIONS.md), espelhadas em `.codex/`. Os planos históricos de refatoração e migração estão em [docs/plans/](docs/plans/).
