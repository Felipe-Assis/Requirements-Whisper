# Fala natural: leitura do roteiro inteiro

O dono ouviu as vozes em 31/12 e disse que algumas falas "ainda soam forçadas e nao naturais (n conheço uma pessoa q fale assim)". Leia o roteiro da sua parte como quem ouve, não como quem revisa texto, e reescreva só o que ninguém diria.

## A régua, com os três exemplos dele

| Estava | Por que soa falso | Fica |
|---|---|---|
| "Fechado, falamos quinta! ... Pronto, desculpa. Fundo de investimento não dorme." | telegrama e depois uma frase de efeito que ninguém solta ao entrar numa sala | "Fechado! Quinta a gente se fala. Valeu, tchau, tchau! ... Gente, desculpa, era o pessoal do fundo. Eles não param de ligar!" |
| "Lembra: a gente pergunta mais e fala menos. Se ela parar pra pensar, segura a ansiedade e espera." | par simétrico de manual e conselho abstrato | "Lembra que hoje a gente mais pergunta do que fala, tá? E, se ela ficar quieta pensando, espera. Dá uma vontade de completar a frase, eu sei!" |
| "Tu é o robô, tu faz!" | ordem seca; criança convida, não despacha | "E tu vai ser o robô, tá?" |

## Sinais de fala falsa

- Frase de efeito, provérbio inventado ou moral no fim. Coisa que não fala nem dorme ganhando vida.
- Telegrama: frases curtas em fila, sem "que", "aí", "porque", "né", "tá", sem ligação entre uma e outra.
- Par simétrico: "mais isto e menos aquilo", "não é isto, é aquilo", três itens em ritmo de anúncio.
- Substantivo abstrato onde a pessoa diria o que faz: "segura a ansiedade", "traz clareza".
- Resposta perfeita demais, que resume a lição ou cita de volta a palavra do outro com graça.
- Todo mundo espirituoso do mesmo jeito. Tire o nome: dá para saber quem fala?
- Gíria encaixada para parecer jovem, ou regionalismo em toda linha.

**Teste:** diga em voz alta no lugar da pessoa, naquela situação, com aquele cansaço e aquela pressa. Se você hesitaria em dizer a um colega, reescreva.

## Como reescrever

- Leia antes a ficha de cada pessoa em `docs/personagens.md`, `docs/vozes/fichas.md`, e "Trocado: não volta atrás" em `decisoes.md`. As falas citadas pelo dono como aprovadas em `votos.md` não mudam.
- Diga a mesma coisa. Fato, número, nome, hora, pista, piada que funciona e o que se aprende continuam lá.
- **Não encurte.** O total de falas e de palavras da cena não pode cair. Frase natural costuma ficar um pouco maior.
- Não padronize. "Tá" e "né" em toda fala viram outro vício. Cada pessoa tem o jeito dela, e gente séria também fala natural.
- `!` e `?` ficam onde há reação ou pergunta. Quem joga nunca tem gênero definido.
- Cabe na caixa de fala: até umas 230 letras por fala.
- Narração e textos de tela entram só quando soam como slogan. Alternativas do menu seguem a mesma régua, sem entregar a resposta certa pelo tamanho.
- **Seja seletivo.** Fala que já soa bem fica como está; não troque por gosto. Mas leia tudo: diga no fim quantas falas leu e quantas mudou, por arquivo.

## Entrega

Não edite o roteiro. Escreva `X:/dev-tmp/requirements-whisper/evolucao/fala-natural/<parte>.json`, em UTF-8: lista de `{"arquivo", "linha", "quem", "antes", "depois", "motivo"}`. `antes` é o texto exato entre aspas, para a troca ser automática. E `<parte>.md`, curto: contagem por arquivo, os dez casos que mais mudaram, dúvidas sobre história e testes em `game/tests/` ou `tools/` que citam falas trocadas. Não rode o jogo.
