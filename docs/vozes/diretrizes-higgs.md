# Como dirigir o Higgs

**Leia antes de gerar ou de mexer no programa.** Junta as regras oficiais do modelo com o que os votos do dono ensinaram. O `gera.py` já aplica quase tudo.

Fontes, conferidas em 29/12/2026: [PROMPTING.md](https://huggingface.co/bosonai/higgs-tts-3-4b/blob/main/PROMPTING.md) e [AGENTS.md](https://huggingface.co/bosonai/higgs-tts-3-4b/blob/main/AGENTS.md), do modelo que roda aqui, e a página de [tags](https://docs.boson.ai/models/higgs-tts/tags), na aba “Higgs TTS 3”. A 3.1 tem regras diferentes e não é a nossa.

## As regras que não podem se perder

1. **Toda frase com `!` ou `?` leva emoção.** Sem ela, a voz lê a frase e não exclama. O `gera.py` recusa a fala.
2. **Uma tag de emoção por frase, no começo da frase.** Não vale uma só no começo da fala inteira.
3. **A tag vale só para a frase dela.** Se a segunda frase também é divertida, repita a emoção.
4. **Frase comum vai sem tag nenhuma.** Não use `<|reset|>`: ela é da versão 3.1. Aqui o modelo a leu em voz alta, “Pronto! Reset. Agora roda de novo”.
5. **Só as tags do catálogo.** O motor confere cada uma no vocabulário do modelo e para se não conhecer.
6. **Nem toda exclamação é alta.** Num segredo, num cansaço ou de madrugada, comece o trecho com `[baixo]`: a emoção fica, a projeção e a cobrança de volume saem. Decida pela cena, não pelo ponto.
7. **A tela não muda.** Tags e pontuação de fala só existem no texto enviado.

A rodada 10 quebrou a regra 1: tirou todas as emoções, porque uma medida dizia que a melodia abria mais sem elas. O dono ouviu exclamações e perguntas monótonas. **Se uma medida contrariar o ouvido dele, a medida está errada.**

## Catálogo oficial

| Grupo | Onde vai | Tags |
|---|---|---|
| Emoção, 21 | começo da frase | `affection`, `amusement`, `anger`, `arousal`, `awe`, `bitterness`, `confusion`, `contemplation`, `contentment`, `determination`, `disgust`, `elation`, `enthusiasm`, `fear`, `helplessness`, `longing`, `pride`, `relief`, `sadness`, `shame`, `surprise` |
| Prosódia de frase | começo da frase | `speed_very_slow`, `speed_slow`, `speed_fast`, `speed_very_fast`, `pitch_low`, `pitch_high`, `expressive_high`, `expressive_low` |
| Pausa | no ponto exato | `pause` (0,4 a 0,7 s), `long_pause` (0,7 a 1,5 s) |
| Estilo | começo da frase | `singing`, `shouting` (voz projetada), `whispering` |
| Efeito | no ponto exato, antes do som | `cough`, `laughter`, `crying`, `screaming`, `burping`, `humming`, `sigh`, `sniff`, `sneeze` |

Forma: `<|emotion:surprise|>`, `<|prosody:pause|>`, `<|style:shouting|>`, `<|sfx:laughter|>`.

**Efeito leva o som escrito, colado na tag:** `<|sfx:laughter|>Haha, que queda linda!`. Sem o “Haha”, esta versão do modelo costuma ignorar.

Ajustes recomendados para imitar uma gravação: temperatura 0,8, `top_k` 50. São os nossos. Mandar junto o texto da gravação de referência melhora a semelhança, e o programa já manda.

## Que emoção escolher

Escolha pelo que a pessoa sente na cena, não pelo sinal. Estas são as mais usadas no elenco:

| Na cena | Emoção |
|---|---|
| Brinca, provoca, acha graça | `amusement` |
| Chega animada, chama para algo | `enthusiasm` |
| Leva um susto, descobre algo | `surprise` |
| Não entendeu, estranhou | `confusion` |
| Cobra, decide, pergunta com firmeza | `determination` |
| Reclama | `anger` |
| Perdeu trabalho, não sabe o que fazer | `helplessness` |
| Sem graça, admite um erro | `shame` |
| Carinho, cuidado | `affection` |
| Encantada com algo bem feito | `awe` |

Evite `arousal` (o catálogo a usa para excitação) e use `elation` com cuidado: em frase curta ela afasta a voz da pessoa. `emocoes_evitar`, no `elenco.json`, guarda as que já deram errado com cada um.

## O que testamos aqui

Em 29/12/2026, dez falas foram gravadas de sete jeitos, seis tomadas de cada (420 no total). Nota de 0 a 1, média de todas as tomadas; a última coluna diz quantas continuaram parecidas com a pessoa.

| Jeito | Exclamação | Pergunta que sobe | Mesma voz |
|---|---|---|---|
| Sem tag (rodada 10) | 0,43 | 0,32 | 60 de 60 |
| Só pontuação dobrada, `!!!` e `???` | 0,43 | 0,28 | 60 de 60 |
| Só emoção | 0,42 | 0,36 | 52 de 60 |
| **Emoção, `expressive_high` e `shouting` na exclamação (vale)** | **0,46** | **0,40** | **53 de 60** |
| O mesmo, com `pitch_high` | 0,50 | 0,45 | 43 de 60 |

- **`pitch_high` fica de fora.** Dá mais nota porque sobe a voz inteira, e a pessoa vira outra.
- **Pontuação repetida não ajuda.** Não use `!!!` nem `???`.
- **A emoção errada atrapalha mais do que a falta dela.** Com `surprise`, a Joice subiu de 206 para 350 Hz e deixou de ser a Joice.
- **A tag ajuda, mas não basta.** Na média, o ganho é pequeno. O resto vem da escolha: o programa grava seis tomadas, até três vezes, e fica com a mais viva entre as que soam como a pessoa.
- Nesse teste, os jeitos com emoção ainda levavam `<|reset|>` nas frases comuns. A comparação vale para as frases com `!` e `?`.

## Pedido e resultado

Na tela: “Eu avisei! Mas foi uma queda linda.”

```json
"trechos": [["amusement", "Eu avisei!"], ["amusement", "[riso] Mas foi uma queda linda."]]
```
