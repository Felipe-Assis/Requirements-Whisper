# Auditoria independente · cenas, movimento, luz, arte e telas

Só leitura, em X:/dev-tmp/requirements-whisper/trabalho/evo-rev-4b. Saídas em X:/dev-tmp/requirements-whisper/evolucao/auditoria-final/visual. Vaga: `VAGAS="aud-visual" bash X:/dev-tmp/requirements-whisper/evolucao/vez.sh <comando>`.

Sua parte: tudo que se vê. Abra cada página (`rodada-2` a `rodada-12`, `abertura-e-mar`, `conversa-e-sinais`, `sinais-em-movimento`, `so-o-texto`, `letra-do-jogo`, `letra-dos-aparelhos`, `rua-da-ladeira*`, `gente-da-cidade`, `para-aprovar*`) e liste cada coisa mostrada que recebeu sim: cenas vivas, chegadas, câmera, transições, sinais, poses, roupas, luz no personagem, sombra, objetos, letreiros, mapa, telas, ícones, letra, caixa só com texto, efeitos dos joguinhos.

Faça também `planos.tsv`: cada lugar com todos os seus planos (aberto, mesa, janela, quadro, pessoa; dia, tarde, noite) e quais efeitos cada um tem. Lugar em que um plano tem e outro não é achado.

## O pedido do dono
"Fazer uma auditoria independente e verificar se todas as ideias foram de fato implementadas (embora possam ter sido melhoradas e evoluídas em outros ciclos). Notei que as luzes na sala do servidor não estavam piscando. Muito cuidado para não ter perdido ou regredido coisas que já estavam decididas, aprovadas ou implementadas na hora de unificar os códigos." "Deve revisar os changelogs, aprendizados, HTMLs aprovados, etc. e procurar referência se algo de repente sumiu."

O caso dele: o pisca-pisca existe no plano aberto (`bg sala_servidores`), mas a cena passa quase toda em `sala_servidores_neide`, que não tem. Um documento dizia "feito", e no código estava mesmo. Por isso **"feito" só vale com o que quem joga vê**, em toda cena e em todo plano onde deveria aparecer.

## Como auditar
- Você não implementou nada disto. Não confie em caixa marcada, relatório de frente nem na conferência de 31/12: leia-os só para achar o que procurar.
- Fontes na raiz principal (C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper): `docs/evolucao-2026-12-28/` (páginas HTML, `votos.md`, `decisoes.md`, `andamento.md`, `achados/implementacao/encaixes.md` e `entregas/`), `docs/plans/2026-12-29-evolucao-implementacao.md`, `CHANGELOG.md`, `docs/APRENDIZADOS.md`. O voto mais novo vence o antigo. Uma ideia que evoluiu conta como feita se o pedido original ainda estiver atendido.
- Código: a sua pasta, em `evo/junta` (6d78b0a5). Antes de chamar algo de ausente, veja se já está em `evo/costura-cena`, `evo/3e`, `evo/relogio`, `evo/pendencias`, `evo/perguntas`, `evo/ar-ladeira` ou `evo/acabamento`.
- Para cada item: onde foi aprovado; arquivo e linha; **quem chama** e em que cena; a prova vista (foto ou quadros em sequência, com "Movimento na tela" e transições LIGADOS; os testes comuns os desligam); situação: `certo`, `evoluiu`, `parcial` (diga onde falta), `sumiu` (diga em que commit), `nunca entrou`, `trocado por voto`.
- Rode o jogo só para o que a leitura não resolve: cópia própria em X:, um jogo por vez, pela vaga indicada. Não altere o produto nem faça commit.

## Entrega
`auditoria.tsv` com todos os itens e `relatorio.md` de até duas páginas: primeiro o que sumiu ou está parcial, do que mais aparece para o que menos aparece, com a correção sugerida e o arquivo. Avise a coordenação por mensagem assim que achar algo que sumiu, sem esperar o fim.

## Para não parar esperando permissão
- Não use `rm` com caminho em variável (`rm "$f"`, `rm "$P/$d/..."`), nem dentro de `for` ou de `bash -c`. O comando trava num pedido que ninguém vai aprovar. Prefira escrever em nome novo e deixar a sobra para a coordenação, listada no relatório. Se precisar mesmo apagar algo seu, use caminho literal completo.
- Um pedido recusado não se repete por outro caminho: siga sem ele e conte no relatório.
- Antes de qualquer suíte visual, aponte `RW_INSPECAO_DIR` para a sua pasta em `X:/dev-tmp/requirements-whisper/evolucao/`.
- Só afirme que apagou, passou ou mediu depois de conferir.
