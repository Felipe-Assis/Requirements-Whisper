# Simulação: Denise

Simulação feita por IA (Claude Sonnet 5.6); não é pesquisa com jogadores e não aprova entregas.

**Objetivo:** entender por que um chamado fechou sozinho, comparar 71, 72 e 73 horas, ler o histórico e saber quem reabre. Rota Corporativo, semana 6, primeira vez na bancada.

**Visto:** capturas da versão 1.8.2 (co_05, co_11, co_16, co_17, oficina_farol e catálogo). Não há folhas de co_18; essa parte foi lida só no código. Captura parada não prova toque nem rolagem.

## Conseguiu?

Em parte. O motivo do fechamento aparece bem na história. **A comparação de 71, 72 e 73 h não é possível:** a amostra tem um só chamado de senha, fixo em 72 h. Hesitou no fechamento antigo, em "divergente" e no histórico.

## Diário

1. `capturas/corporativo/00600.png`: regra nova contra rotina antiga. "Boa. Exceção com dono. Agora quero furar."
2. `capturas/corporativo/01055.png`: 73 h no Norte, por causa do fuso. "Então o número do relatório mente. Vou testar isso." A bancada deixa o fuso de fora.
3. `capturas/corporativo/01067.png`: "Três chamados, nenhum com 71. E o 'Histórico' que o Jorge pediu, cadê?"
4. `telas/catalogo_interacoes_capturas/atual/catalogo_corporativo_resultado.png`: "'Legado: Resolver com descrição — divergente.' Com descrição? A solução está vazia. Divergente de quê?"
5. `capturas/corporativo/01069.png` e `01070.png`: "Diz que não há caso. Logo depois o Kauã fala em eventos da amostra."
6. `capturas/corporativo/01337.png`: "Autor 'sistema', regra, texto. Isso eu mostro a um auditor. Mas quando foi?"
7. `telas/catalogo_interacoes_capturas/atual/catalogo_corporativo_ajuda.png`: "'Confira prazo.' Que prazo? Ninguém me disse."

## Achados

| Achado | Evidência | Efeito na pessoa (hipótese) | Gravidade | Como conferir em partida |
|---|---|---|---|---|
| Nenhuma idade além de 72 h pode ser testada. O código recusa abaixo de 72, sem caso que mostre isso. 73 h só é narrado. | `game/logic/oficina_farol.rpy:30,45`; `co_16_codificacao.rpy:92` | Conclui que o limite nunca foi provado | alta | Tentar criar um caso de 71 h |
| "Executar o fechamento antigo" roda só o 48213 (VPN), nunca a rotina das 72 h. O "fechou sozinho sem explicação" não se reproduz na bancada. | `scripts/mechanics/oficina_farol.rpy:110-114`; `logic/oficina_farol.rpy:141` | Compara a coisa errada | alta | Rodar o antigo e olhar o 48215 |
| Histórico sem data nem hora: não dá para contar 72 h nem saber quando houve a reabertura. | `logic/oficina_farol.rpy:28-30,58,97` | Não confia na trilha | alta | Rodar RN-07 e ler o 48215 |
| Só se reabre o 48213, como Edson. O chamado fechado pela rotina não tem reabertura; a tela não diz quem mais pode (atendente e supervisor do setor, admin). A orientação manda conferir um prazo que não existe. | `scripts/mechanics/oficina_farol.rpy:154-158`; `logic/oficina_farol.rpy:73`; `learning_activities.rpy:27`; `co_11_inspecao.rpy:43` | A pergunta aberta na inspeção fica sem resposta | alta | Fechar o 48215 e procurar "Reabrir" |
| Histórico fica abaixo da dobra, numa janela de 250 a 300 px; o caso RN-07 também exige rolar a coluna de operações. O 48215 precisa ser escolhido à mão. | `01067.png`, `01307.png`; `scripts/mechanics/oficina_farol.rpy:88,212` | Acha que não existe histórico | alta | Cumprir a fala do Jorge sem ajuda |
| Linguagem de sistema: "atômico", "divergente", "publicado", "RN-07", "rastros". "Falhou" não diz o que faltou, e a opção já marcada é a errada ("só na tela"). | `logic/oficina_farol.rpy:22,59,163`; catálogo `resultado.png` | Aperta botões sem saber por quê | média | Rodar RN-07 sem trocar a opção e explicar o resultado |
| Duas contagens: "72 horas depois de abertos" e "sem retorno em 72 h". | `co_04_preparacao.rpy:130,138` | Pergunta se resposta do solicitante zera o relógio; não há caso disso | média | Comparar falas e amostra |
| Na revisão do código, a fala promete atendente e solução; o cartão, com a bancada não usada, mostra "ninguém ainda" e "Vazia". | `capturas/corporativo/01079.png` | Suspeita de defeito | média | Sair da bancada sem rodar nada |
| O objetivo vem numa fala. Os casos mostram "pendente" e há uma frase do que falta, ambos abaixo da dobra; não há aviso claro de fim. | `01066.png`, `01067.png`; `logic/oficina_farol.rpy:239` | Sai antes da hora (o piloto saiu, `01068.png`) | média | Perguntar "já acabou?" durante o ensaio |
| Na bancada, a pressão da fila é só contada (300 por semana, TMA 6:40). A fila de sábado é outro momento, em `co_ensaio.rpy:433`. | `00287`-`00290`, `00601` | Não sente o custo de manter a rotina | baixa | Ver se o ensaio muda algo na fila |

## O que Denise adorou

- A inspeção: a rotina antiga não é apagada; vai à Rosângela, que exige texto na solução e autor "sistema" (`00600`, `00608`-`00609`).
- Três espaços passando na validação desde 2011 (`01093`): exceção de quem viveu o sistema.

## Três oportunidades que Denise pediria

1. **Relógio da rotina.** No 48215, escolher 71, 72 ou 73 h, e Rio ou Manaus, prever "fecha ou não fecha" e rodar. O histórico mostra abertura, último retorno e fechamento com hora. Exemplo: Manaus exibe 73 no relatório e Jorge lembra a reclamação de 2015.
2. **O telefone toca (ousada).** Jogo na central: Neusa atende Edson, que pergunta "por que fecharam o meu?". O jogador monta a resposta escolhendo linhas do histórico, em fala de gente, e decide reabrir ou orientar, com a fila visível crescendo e sem punição. Rosângela reage a cada resposta.
3. **E se...?** O jogador propõe uma exceção à regra: "Edson respondeu 'vou ver' na hora 70", "resposta automática de férias", "chamado reaberto conta de novo?". A equipe discute, o jogador escolhe o que levar à Rosângela, e a decisão vira caso novo na bancada, com data e responsável.
