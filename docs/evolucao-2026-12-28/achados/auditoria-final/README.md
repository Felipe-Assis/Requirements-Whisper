# Auditoria final e retomada

Esta pasta guarda no Git o que as frentes acharam. O disco `X:/dev-tmp` é temporário; aqui fica o que precisa ser conferido depois. Para atualizar: `bash docs/evolucao-2026-12-28/achados/implementacao/ferramentas/guarda.sh`, a cada junção e no fim de cada sessão.

## Para retomar
1. Pedidos e votos do dono, na ordem: [votos.md](../../votos.md), do fim para o começo.
2. O que falta: caixas abertas em [encaixes.md](../implementacao/encaixes.md).
3. Onde parou: o fim de [andamento.md](../../andamento.md).
4. Versão reunida: branch `evo/junta`. Só vai para a `main` depois da prova completa.

## O que há aqui
| Pasta | Conteúdo | Quem fez |
|---|---|---|
| `visual/` | Auditoria independente do que se vê: cada ideia aprovada contra o jogo, e cada fundo com os seus efeitos | Opus |
| `sistemas/` | Auditoria independente de história, sistemas, sons e perdas nas junções | Astra |
| `juncoes/` | `voltas.txt`: arquivos que voltaram a uma versão antiga ou deixaram de existir. `resolucoes.diff`: o que foi decidido à mão em cada conflito. `voltas.py`: como refazer | coordenação |
| `acabamento/` | Mapa das cenas por tempo de tela e provas de cada lote de luz e movimento | Astra |
| `ar-ladeira/` | Movimento da Rua da Ladeira e as peças comuns | Opus |
| `costura-cena/` | Cortes, fusões e fim de semana iguais em todas as rotas | Opus |
| `perguntas/` | As falas de quem joga no Papo, antes e depois | Opus |
| `pendencias/` | O que estava planejado e ainda não tinha entrado | Opus |
| `3e/`, `relogio/` | Ligações, e hora e dia de cada cena | Opus |
| `pedidos/` | O que foi pedido a cada frente | coordenação |

Uma pasta que ainda não existe é de uma frente que não entregou relatório.

## Achados já confirmados
| Quando | Achado | Situação |
|---|---|---|
| 31/12, 21h55 | Sala dos servidores: o pisca-pisca foi ligado ao plano aberto, e a cena passa quase toda no plano da Neide, que só tem o efeito da batida no rack. Não se perdeu em junção: nunca entrou nesse plano | com `evo/acabamento` |
| 31/12, 22h | Os cenários mais vistos (bandejão ocupado e chegada do coworking) estavam marcados para ficar parados | devolvido |
| 31/12, 22h05 | O primeiro lote de luz quase não se percebia | devolvido |
