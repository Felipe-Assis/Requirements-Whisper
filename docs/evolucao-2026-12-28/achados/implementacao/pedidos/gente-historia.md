# J19, história: a gente da cidade

Leia o voto do dono em `docs/evolucao-2026-12-28/votos.md` (as três últimas seções sobre a gente da cidade) e a página `docs/evolucao-2026-12-28/gente-da-cidade.html`, com as falas propostas dentro do arquivo. O voto vale mais que a página: onde divergirem, siga o voto e este pedido.

**O objetivo:** a cidade parecer viva e as pessoas parecerem ligadas umas às outras, sem que nenhuma vire protagonista. O sistema de encontros já existe (`game/data/convivencia.rpy`, `game/logic/convivencia.rpy`); aproveite-o. Nada de sistema paralelo, ponto, prêmio ou lista para completar.

## 1. Encontros que voltam e conversas que se ligam

Os três modos da página: só passar, parar e conversar, pedir opinião. Toda conversa tem escolha de resposta. Prioridade: Seu Ivo, Seu Ademar, Ítalo com Rayane (são **primos**), Joana, Sérgio e Nara; depois Nina, Antônio, Dora e Iara. Sônia e Dona Célia não ganham cena. Os cinco fios da página entram, com o peso indicado em cada um. Quem não viveu um favor nunca ouve falar dele. Do trabalho só sai o que pode ser contado fora dele.

- **Joana** sai do campeonato e ganha um lugar dela: o cineclube, numa sessão com audiodescrição. É baixa visão, irônica e decide por si.
- **Nina** aparece em outros horários, com a roupa nova.
- **Nara:** a história das janelas, nas três partes da página, com a Iara.
- **Academia Passo Livre:** Rayane e Guto podem aparecer na turma do Antônio.

## 2. O campeonato: "Falta gente no time"

- Só para quem ajudou na copa. O Trilhos tem quatro pessoas para o jogo da semana 6. O regulamento aceita elenco de cinco a oito: quem joga pode entrar, e pode chamar **até três**. Quatro mais uma mais três são oito.
- Podem ser chamados, ao encontrá-los à toa pela cidade até Danilo conferir os elencos: **Nina, Antônio, Rafa e Joice** em todas as rotas; **Ítalo e Rayane**, juntos e valendo duas vagas, na Startup; **César** na Saúde; **Kauã** no Corporativo. Davi não pode: tem partida online aos sábados. Quem está ocupado com um favor não aparece à toa.
- **Joice** responde se prefere jogar ou assistir, e quem joga escolhe com ela. Se for só assistir, não ocupa vaga.
- **Quem joga** decide se entra em campo ou fica na beira. As duas opções têm cena própria e valem igual.
- **Sérgio não joga nem aparece no campo.** Ele conserta o placar antes, na Galeria, e chama quem joga para ajudar no conserto. Essa é a interação dele.
- **A cena:** sábado da semana 6, 16h, Trilhos contra as Amendoeiras do Danilo. Confira antes, no código da copa, o horário remarcado e os resultados já escritos: o placar não pode contradizer nada. Entrada ampla do campo, beira, um lance visto de perto com uma escolha, reação de quem foi convidado e despedida com o mar no fim da tarde. Uns três minutos. Não é minijogo. Renato narra, Tomás finalmente larga a prancheta.
- Se já houver encontro marcado com Joice naquele fim de semana, resolva sem perder nenhum dos dois.
- Depois, cada pessoa que foi lembra do jogo uma vez. Sem convites, o time se completa sozinho e o campeonato segue como hoje.

## 3. A padaria e o campo no mapa

A padaria da esquina fica em Laranjeiras, perto da república, e vale nas três rotas: Seu Ademar, Dora de passagem, Rafa comprando pão. Ligue às falas que já citam a padaria. O campo só aparece no sábado do jogo. Siga o padrão das outras cenas: letreiro na primeira chegada, planos diferentes, luz pela hora, gente ao fundo, vapor do café e do pão, bola e mar em movimento, som de ambiente no volume certo, transições sem exagero, "Movimento" e "Transições" respeitados.

## 4. Encontros no caminho

No ônibus, no metrô e a pé, em cima de `cidade_trajeto` e `im_trajeto_telas`. Distribuição decidida:

- No máximo **um por semana**, da 2 à 8, nunca em duas viagens seguidas. Uma partida mostra uns cinco, e o resto fica para outra partida.
- Só gente que você já conhece, que não esteja ocupada nem esperando no destino. A escolha sai do estado da partida, não de sorteio, para que carregar o jogo não mude nada.
- Nunca numa viagem obrigatória com pressa ou tensão da história.
- Duas a quatro falas, uma escolha de resposta, e a viagem segue. Pode ser pulado. Com transições desligadas, continua legível.

| Quem | Onde | O quê |
|---|---|---|
| Sérgio | ônibus | um abajur no colo, que ocupa mais lugar que ele |
| Seu Ademar | ônibus | aponta onde ficava um cinema |
| Ítalo | ônibus para a Cidade Universitária | indo estudar, ainda aprende as linhas |
| Nara | metrô | desenha quem dorme no vagão |
| Tomás ou Renato | metrô | narração da plataforma, ou a falta dela |
| Dona Nair | a pé, no Centro ou em Laranjeiras | carrinho de feira e uma roda que puxa para o lado |
| Dora | a pé | atrasada, sem parar de andar |
| Iara | na chuva | divide o guarda-chuva e a foto que queria fazer |

## Como trabalhar

Arquivos novos sempre que der (`game/story/gente/`, `game/data/gente_cidade.rpy`, `game/logic/gente_cidade.rpy`). `convivencia.rpy` está com o Encaixe 2, `favores_mundo.rpy` com a 2B e a 3H, `campeonato.rpy` e `16_campeonato.rpy` com a 2E, `intermissao_fluxo.rpy` com a 2C: deixe os ganchos para o fim, em commits pequenos, depois de juntar a `main`. A arte sai em lotes de outra frente; use os desenhos atuais até cada lote chegar, sem marcar como pronto.

Ordem: encontros e fios; campeonato; padaria; caminho. Entregue cada parte provada, com capturas e com suíte própria `evo_gente`, incluindo salvar no meio, voltar a fala, nenhuma pessoa conhecida antes da hora e limite de encontros. As falas passam por revisão de outro modelo antes da junção.
