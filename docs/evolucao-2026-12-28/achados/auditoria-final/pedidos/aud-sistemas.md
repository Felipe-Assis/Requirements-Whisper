# Auditoria independente · história, sistemas, sons e junções

Só leitura, em X:/dev-tmp/requirements-whisper/trabalho/evo-rev-hoje. Saídas em X:/dev-tmp/requirements-whisper/evolucao/auditoria-final/sistemas. Vaga: `VAGAS="aud-sistemas" bash X:/dev-tmp/requirements-whisper/evolucao/vez.sh <comando>`.

Sua parte, em duas metades:
1. **Ideias aprovadas que não são só imagem:** cenas e falas novas, escolhas com resposta, favores, joguinhos e fases, aulas das crianças, Copa, notebook, Papo, fotos, ligações, mapa, mochila, namoro, finais, sons, músicas e vozes, acessibilidade, preferências, versão leve.
2. **Perda na hora de juntar.** Em X:/dev-tmp/requirements-whisper/evolucao/auditoria-final: `resolucoes.diff` traz as 358 junções desde a onda 0 e o que foi decidido à mão em cada conflito (74 conflitos); `voltas.txt` traz 24 vezes em que um arquivo voltou a uma versão velha e os 96 que deixaram de existir. Leia cada um e diga se a volta ou a saída foi de propósito. Procure também linha acrescentada por um commit que não existe mais hoje e que nenhum commit comum retirou, e peça pronta que ninguém chama (label, tela, transform, imagem, som ou efeito sem uso). O jogo final não pode ter função aprovada sem chamada.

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
