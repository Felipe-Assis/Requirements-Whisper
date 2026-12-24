# Changelog da revisão dos rostos

- Branch: `rostos-revisao`, criada de `fcbe0cea` (`evolucao25d-final`) em 23/12/2026.
- Um commit não contém o próprio SHA: ele entra no commit seguinte, só de registro.

| Data (-03) | SHA | O quê | Arquivos compartilhados |
|---|---|---|---|
| 2026-12-23 | `0daacd5b` | 179 peças de rosto refeitas (167 bocas e 12 piscadas): os lábios e o batom continuam ao falar | `game/data/rostos.json`, `game/images/rostos/`, `tools/rostos/bocas.py` |
| 2026-12-23 | `cfd6556d` | 21 bocas refeitas na segunda conferência, de 33 poses pedidas pela junção | `game/data/rostos.json`, `game/images/rostos/` |
| 2026-12-23 | (commit seguinte ao `cfd6556d`) | Revisão ampliada das bocas: 124 refeitas, 4 retocadas e 116 aparadas na linha do queixo | `game/data/rostos.json`, `game/images/rostos/`, `tools/rostos/bocas.py`, `tools/rostos/labio_claro.json` |

- Conferidas 518 poses e 1.069 peças (a base e as branches que entram na junção). Os sprites não mudaram e nenhuma peça foi removida.
- Os nomes dos arquivos são os mesmos: saves antigos abrem com as peças novas.
- Duas peças de poses que só existem em `jogos-convivencia` (`co_dev/anota` e `co_qualidade/foto`) não entram nesta branch: copiar de `rostos/entrega/para-juncao/` depois da junção e trocar a "boca" das duas em `rostos.json` pelo trecho que está lá.
- Prompts: constantes `BOCAS` e `PROMPT_OLHOS` em `tools/rostos/bocas.py` (tipos `aberta_labios`, `aberta_lisa`, `fechada_labios` e `olhos`). Imagens geradas no Codex com `tools/arte/gerar_codex.py`.

- Segunda conferência, sobre `b994f1ae`: as 33 poses já tinham sido vistas na primeira, mas 21 passaram com defeito. Em 19 a boca aberta era um buraco escuro, em `joice/quadro_positive` o batom afinava e em `joaos/goleiro_vinho` sobrava o verde da outra camisa na gola (agora tem peça própria).

- Revisão ampliada, pedida pela coordenação: as 484 poses restantes com boca (537 peças), entre elas as 178 da busca, foram olhadas uma a uma sobre o desenho original. Com as 33 da segunda conferência, são as 517 poses que mexem a boca; `figurantes_corp/paulo` só pisca.
- As 128 peças refeitas ou retocadas são de 127 poses, 70 delas entre as 178 da busca. As 116 aparadas são de 107 poses e a boca delas não mudou.

## Sem verificar

- As piscadas não entraram nesta revisão ampliada; foram conferidas só na primeira.
- Só a Joice no ateliê, a Valéria séria e o Jorge na chegada foram vistos dentro do jogo. As outras peças foram conferidas ampliadas, compostas sobre o sprite.
- Só a suíte `rostos_vivos` rodou no motor; a suíte completa fica para a junção.

## Aprendizados

- Pedir a boca "só com um traço" ou de "interior escuro" apaga os lábios. O prompt precisa dizer que os dois lábios continuam, com a mesma cor, e que a expressão não muda.
- O gerador exagera o batom de quem quase não tem cor nos lábios. `labio_claro.json` devolve parte dela ao tom da pele.
- A área do recorte não pode chegar ao queixo: a linha sai dobrada. Onde a peça antiga já ia até lá, a caixa da boca está em `ajustes_labios.json`.
- Miniatura não serve para conferir boca: a primeira revisão deixou passar 21 de 33 poses, e a ampliada achou mais 128 peças. Conferir com a boca ocupando boa parte do quadro, ao lado do original.
- Boca aberta sem dentes nem língua vira um buraco escuro. O prompt pede vinho médio, ponta dos dentes de cima e um pouco da língua.
- Pose séria ou assustada precisa do tipo `fechada_seria`: o `fechada` vira sorriso.
