# The Requirements Whisperer

[![Joice e Emily conversam numa varanda com vista para a cidade](docs/catalogo/guia/capa.webp)](docs/catalogo/guia.html)

**[Abrir o guia visual](docs/catalogo/guia.html)**: a história em imagens, com cenas, cidade, elenco, objetos e favores. Abra o arquivo no navegador a partir da cópia do projeto.

**[Abrir o atlas integral do jogo](docs/catalogo/integral.html)** — apresentação offline das três rotas, mapa, NPCs, roupas, artes e mecânicas, com fontes e capturas verificadas. [Como revisar e manter](docs/catalogo/INTEGRAL-LEIA-ME.md).

Visual novel educacional (Ren'Py, PT-BR) desenvolvida na disciplina de Projeto de Jogos (UFRJ).
Você é estagiário e passa 8 semanas vivendo o ciclo de vida de um software: requisitos, especificação,
arquitetura, codificação, testes e implantação. As escolhas mexem nas amizades, nos registros do
notebook, nas conquistas e no final.

A versão declarada no código é **1.8.2**. Joice acompanha as três histórias,
com residência, agenda, figurinos e encontros opcionais. O campus oferece aulas
interativas. Suas anotações podem acompanhar decisões reais no projeto. Cidade,
favores, oficinas dos produtos e notebook fazem parte da jornada. No epílogo,
você pode rever o estágio no quarto e escolher entre encerrar o dia e tentar outra vaga.

## Guia do jogo e blueprint

- [Guia de leitura](docs/guia/README.md): mecânicas, mundo, direção de arte, áudio e expansão.
- [Roteiros](docs/roteiros/README.md): campanhas, Joice e favores, com escolhas e consequências.
- [Atlas HTML](docs/catalogo/integral.html): apresentação do jogo e consulta visual por localidade.
- [Linha do tempo com ramificações](docs/catalogo/integral.html#linha-do-tempo): cenas, janelas, escolhas e eventos das oito semanas.
- [Personagens e falas](docs/guia/personagens.md), [minigames](docs/guia/minigames.md) e [energia](docs/guia/energia.md): consultas para expansão e balanceamento.
- A [revisão de dezembro](docs/validacao/revisao-2026-12-12.md) detalha os percursos, as correções e os limites dos testes.
- [Índice documental](docs/README.md): fontes atuais e referências de produção.

## Três rotas

A vaga escolhida no início define a empresa, a equipe e a história:

- **Saúde**: sistema web clínico ByeByeFumo, em parceria com uma universidade (22 cenas).
- **Startup**: GranaGo, app de controle de gastos para universitários, até o demo day (18 cenas da rota).
- **Corporativo**: Grupo Vértice, manutenção do sistema legado de chamados SGC e o novo módulo Compasso (18 cenas da rota).

Nas três rotas você planeja a entrega, negocia mudanças de escopo, escreve requisitos e critérios de aceitação e avalia o próprio trabalho. O notebook registra o que você aprendeu. O resumo final distingue os acertos de primeira das decisões revistas com orientação. Algumas conquistas exigem acerto na primeira tentativa. O resumo não certifica domínio do conteúdo.

## Como jogar

Testado com Ren'Py 8.5.3. Nesta máquina, abra **Jogar.cmd** na
[pasta canônica descrita aqui](BASE-DO-PROJETO.md). Para outro computador:

1. Clone este repositório.
2. Abra o **Ren'Py Launcher** e adicione a pasta do projeto (a raiz que contém `game/`).
3. Clique em **Launch Project**.

No navegador de um celular, gire a tela para a horizontal. Assim o teclado e os formulários ocupam melhor a tela.

O celular do personagem oferece conversas roteirizadas com assuntos e escolhas nas três rotas, sem depender
de rede. Todas as respostas e escolhas fazem parte do roteiro do jogo.
O [guia de convivência](docs/roteiros/convivencia.md) apresenta os reencontros e as trocas de contato.

## Desenvolvimento

- Para verificar os scripts, execute `& "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" lint` e leia o relatório completo.
- Para testar no motor, use uma cópia do projeto sem `game/saves` e `game/cache`. Rode `& "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<cópia>" test --savedir "<temporário>\saves"` e aponte `RENPY_PATH_TO_SAVES` para a pasta temporária antes de iniciar o SDK. No desktop, o motor também grava em `game/saves`.
- Partidas automáticas das três rotas: `powershell -File game/tests/autopiloto.ps1`. O script informa a pasta de relatórios em `X:/dev-tmp/requirements-whisper`. Em outra máquina, use `-Saida` para escolher uma pasta. O script cria uma cópia temporária do jogo, isola os saves de cada partida e separa os relatórios por execução. Um erro, recurso ausente ou encerramento antes do epílogo faz a execução falhar.
- Pacotes desktop: `python tools/build-itch.py --output X:/Releases/Requirements-Whisper/1.8.1-epilogo` (Windows, Linux, macOS e SHA256, em cópia isolada dos saves).
- Versão web: `python tools/build-itch-web.py --output X:/Releases/Requirements-Whisper/1.8.1-epilogo` (requer Pillow).
- Publicação: [procedimento e checklist do itch.io](docs/itch-release.md). [Jogar no navegador](https://felipe-assis.itch.io/requirement-whisper).

- Testes das ferramentas e dos dados: `python -B -m unittest discover -s tools -p "test_*.py"`
- Conferência dos roteiros e do guia: `python tools/build_story_docs.py --check`, `python tools/build_game_guide.py --check` e `python tools/check_game_guide.py`.

Consulte o [guia técnico](docs/guia/README.md) e as [regras para preservar saves](docs/validacao/compatibilidade-saves.md) antes de alterar cenas. Para revisar a experiência do jogador, use os [perfis de simulação](docs/PERSONAS.md) e registre quais percursos e telas foram observados.
