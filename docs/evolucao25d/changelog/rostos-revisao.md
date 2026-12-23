# Changelog da revisão dos rostos

- Branch: `rostos-revisao`, criada de `fcbe0cea` (`evolucao25d-final`) em 23/12/2026.
- Um commit não contém o próprio SHA: ele entra no commit seguinte, só de registro.

| Data (-03) | SHA | O quê | Arquivos compartilhados |
|---|---|---|---|
| 2026-12-23 | `0daacd5b` | 179 peças de rosto refeitas (167 bocas e 12 piscadas): os lábios e o batom continuam ao falar | `game/data/rostos.json`, `game/images/rostos/`, `tools/rostos/bocas.py` |

- Conferidas 518 poses e 1.069 peças (a base e as branches que entram na junção). Os sprites não mudaram e nenhuma peça foi removida.
- Os nomes dos arquivos são os mesmos: saves antigos abrem com as peças novas.
- Duas peças de poses que só existem em `jogos-convivencia` (`co_dev/anota` e `co_qualidade/foto`) não entram nesta branch: copiar de `rostos/entrega/para-juncao/` depois da junção e trocar a "boca" das duas em `rostos.json` pelo trecho que está lá.
- Prompts: constantes `BOCAS` e `PROMPT_OLHOS` em `tools/rostos/bocas.py` (tipos `aberta_labios`, `aberta_lisa`, `fechada_labios` e `olhos`). Imagens geradas no Codex com `tools/arte/gerar_codex.py`.

## Sem verificar

- Só a Joice no ateliê, a Valéria séria e o Jorge na chegada foram vistos dentro do jogo. As outras peças foram conferidas ampliadas, compostas sobre o sprite.
- Só a suíte `rostos_vivos` rodou no motor; a suíte completa fica para a junção.

## Aprendizados

- Pedir a boca "só com um traço" ou de "interior escuro" apaga os lábios. O prompt precisa dizer que os dois lábios continuam, com a mesma cor, e que a expressão não muda.
- O gerador exagera o batom de quem quase não tem cor nos lábios. `labio_claro.json` devolve parte dela ao tom da pele.
- A área do recorte não pode chegar ao queixo: a linha sai dobrada. Onde a peça antiga já ia até lá, a caixa da boca está em `ajustes_labios.json`.
