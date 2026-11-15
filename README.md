# The Requirements Whisperer

**[Abrir o atlas integral do jogo](docs/catalogo/integral.html)** — apresentação offline das três rotas, mapa, NPCs, roupas, artes e mecânicas, com fontes e capturas verificadas. [Como revisar e manter](docs/catalogo/INTEGRAL-LEIA-ME.md).

Visual novel educacional (Ren'Py, PT-BR) desenvolvida na disciplina de Projeto de Jogos (UFRJ).
Você é estagiário e passa 8 semanas vivendo o ciclo de vida de um software: requisitos, especificação,
arquitetura, codificação, testes e implantação. As escolhas mexem nas amizades, nos registros do
notebook, nas conquistas e no final.

A versão declarada no código é **1.8.0-trilhas**. Joice acompanha as três histórias,
com residência, agenda, figurinos e encontros opcionais. O campus oferece aulas
interativas; suas anotações podem acompanhar decisões reais no projeto. Cidade,
favores, oficinas dos produtos e notebook fazem parte da jornada.

## Guia do jogo e blueprint

- [Guia de leitura](docs/guia/README.md): mecânicas, mundo, direção de arte, áudio e expansão.
- [Roteiros](docs/roteiros/README.md): campanhas, Joice e favores, com escolhas e consequências.
- [Atlas HTML](docs/catalogo/integral.html): apresentação do jogo e consulta visual por localidade.
- [Linha do tempo com ramificações](docs/catalogo/integral.html#linha-do-tempo): cenas, janelas, escolhas e eventos das oito semanas.
- [Personagens e falas](docs/guia/personagens.md), [minigames](docs/guia/minigames.md) e [energia](docs/guia/energia.md): consultas para expansão e balanceamento.
- [Validação e consistência](docs/validacao/revisao-integral-2026-11-14.md): testes executados, cobertura e limites.
- [Índice documental](docs/README.md): fontes atuais e referências de produção.

## Três rotas

A vaga escolhida no início define a empresa, a equipe e a história:

- **Saúde**: sistema web clínico ByeByeFumo, em parceria com uma universidade (22 cenas).
- **Startup**: GranaGo, app de controle de gastos para universitários, até o demo day (18 cenas da rota).
- **Corporativo**: Grupo Vértice, manutenção do sistema legado de chamados SGC e o novo módulo Compasso (18 cenas da rota).

Em todas as rotas há decisões com feedback e revisão orientada (errar não é punido), planejamento
de entrega, negociação de mudança de escopo, escrita livre de requisito e critério de aceitação com
autoavaliação e um notebook com o que você aprendeu. O resumo final não certifica domínio do conteúdo.

## Como jogar

Testado com Ren'Py 8.5.3. Nesta máquina, abra **Jogar.cmd** na
[pasta canônica descrita aqui](BASE-DO-PROJETO.md). Para outro computador:

1. Clone este repositório.
2. Abra o **Ren'Py Launcher** e adicione a pasta do projeto (a raiz que contém `game/`).
3. Clique em **Launch Project**.

O celular oferece conversas roteirizadas com assuntos e escolhas nas três rotas, sem depender
de rede. Todas as respostas e escolhas fazem parte do roteiro do jogo.
O [guia de convivência](docs/roteiros/convivencia.md) apresenta os reencontros e as trocas de contato.

## Desenvolvimento

- Lint: `& "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" lint`
- Testes no motor: `... "<projeto>" test --savedir "X:\dev-tmp\requirements-whisper\testes\saves"`. Defina também `RENPY_PATH_TO_SAVES` para essa pasta temporária: o SDK usa essa variável para direcionar seus backups.
- Partidas automáticas das três rotas: `powershell -File game/tests/autopiloto.ps1`
- Pacotes desktop: `python tools/build-itch.py --output X:/Releases/Requirements-Whisper/1.8.0-trilhas` (Windows, Linux, macOS e SHA256, em cópia isolada dos saves).
- Versão web: `python tools/build-itch-web.py --output X:/Releases/Requirements-Whisper/1.8.0-trilhas` (requer Pillow).
- Publicação: [procedimento e checklist do itch.io](docs/itch-release.md). [Jogar no navegador](https://felipe-assis.itch.io/requirement-whisper).

O [guia técnico](docs/guia/README.md) descreve o estado atual. As convenções de manutenção estão em
`CLAUDE.md` e `docs/restricoes-e-decisoes.md`; os planos concluídos registram a produção histórica.
