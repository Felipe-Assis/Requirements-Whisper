# The Requirements Whisperer

**[Abrir o atlas integral do jogo](docs/catalogo/integral.html)** — apresentação offline das três rotas, mapa, NPCs, roupas, artes e mecânicas, com fontes e capturas verificadas. [Como revisar e manter](docs/catalogo/INTEGRAL-LEIA-ME.md).

Visual novel educacional (Ren'Py, PT-BR) desenvolvida na disciplina de Projeto de Jogos (UFRJ).
Você é estagiário e passa 8 semanas vivendo o ciclo de vida de um software: requisitos, especificação,
arquitetura, codificação, testes e implantação. As escolhas mexem nas amizades, nos registros do
notebook, nas conquistas e no final.

A edição **1.4-campus** acrescenta Joice, amiga do protagonista nas três histórias,
com cinco figurinos, residência e encontros opcionais. A faculdade oferece três aulas
interativas; suas anotações podem acompanhar decisões reais no projeto. O jogador pode
mostrar uma cópia da interface a Joice e retomar essa conversa depois. Abertura no quarto,
mochila, viagens e exploração pelo mapa continuam sendo parte da jornada.

## Três rotas

A vaga escolhida no início define a empresa, a equipe e a história:

- **Saúde**: sistema web clínico ByeByeFumo, em parceria com uma universidade (22 cenas).
- **Startup**: Trocado, app de controle de gastos para universitários, até o demo day (18 cenas).
- **Corporativo**: Grupo Vértice, manutenção do sistema legado de chamados SGC e o novo módulo Farol (18 cenas).

Em todas as rotas há decisões com feedback e revisão orientada (errar não é punido), planejamento
de entrega, negociação de mudança de escopo, escrita livre de requisito e critério de aceitação com
autoavaliação e um notebook com o que você aprendeu. O resumo final não certifica domínio do conteúdo.

## Como jogar

Testado com Ren'Py 8.5.3. Nesta máquina, abra **Jogar.cmd** na
[pasta canônica descrita aqui](BASE-DO-PROJETO.md). Para outro computador:

1. Clone este repositório.
2. Abra o **Ren'Py Launcher** e adicione a pasta do projeto (a raiz que contém `game/`).
3. Clique em **Launch Project**.

O chat tem respostas locais contextuais. A integração remota dos colegas da Saúde permanece
disponível no cliente, mas seu deployment não foi validado externamente nesta edição.
Joice, Startup e Corporativo usam respostas roteirizadas, sem rede.

## Desenvolvimento

- Lint: `& "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" lint`
- Testes no motor: `... "<projeto>" test --savedir "X:\dev-tmp\requirements-whisper\testes\saves"`. Defina também `RENPY_PATH_TO_SAVES` para essa pasta temporária: o SDK usa essa variável para direcionar seus backups.
- Partidas automáticas das três rotas: `powershell -File game/tests/autopiloto.ps1`
- Pacote Windows: `./tools/build-windows.ps1 -SdkPath '<sdk>' -OutputDirectory 'X:\dev-tmp\requirements-whisper\entregas\1.4-campus'` (ZIP e SHA256).

Detalhes de arquitetura em `CLAUDE.md`; planos e bíblias das rotas em `docs/`.
