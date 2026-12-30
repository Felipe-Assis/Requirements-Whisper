# Voz, rodada 11: exclamações e perguntas

O dono votou “Quase” na entonação da rodada 10: “as frases que tem pontos de exclamação e interrogação estão monótonas demais”. Pediu as tags do Higgs, uma revisão geral e um documento para não regredir. **Quem escreve isto não ouve áudio: o que segue é medida.**

## O que deu errado na rodada 10

- Tirei todas as tags de emoção. A nota que eu usava premiava melodia aberta e queda no fim, e não ânimo.
- Medi de novo as falas das rodadas 9 e 10 com uma nota que olha energia, pico e volume na exclamação e subida na pergunta. Ela concorda com o dono: a rodada 9 ganha.

## O que mudou

1. **Emoção em toda frase com `!` ou `?`**, no começo dela, como manda o guia do modelo. A frase comum vai sem tag.
2. **Trava.** O programa recusa a fala que chega sem emoção, e o motor recusa tag que o modelo não conhece.
3. **Nota por frase.** A mais fraca também tem mínimo próprio. Abaixo dele, a fala volta para a fila, até três vezes.
4. **Riso, suspiro e pausa**, com as marcas `[riso]`, `[suspiro]` e `[pausa]`.
5. **Voz nova do Joseph**, que soa como 55 anos, a idade do desenho.

As regras ficam em [Como dirigir o Higgs](../../../vozes/diretrizes-higgs.md). Lá está também o teste das tags, com 420 tomadas.

## O tropeço no caminho

A tag `<|reset|>` aparece na página oficial, mas só existe na versão 3.1. O modelo daqui a falou em voz alta. As falas gravadas com ela foram apagadas e refeitas.

RESULTADO

## O Joseph

Foram 24 vozes por descrição no VoxCPM2 e, das seis melhores, 36 leituras no Higgs. A idade é a estimada por programa, com erro de alguns anos.

| Opção | Descrição | Idade estimada | Tom | Mais parecido com |
|---|---|---|---|---|
| Primeira | seca, séria, dá ordens | 57 | 157 Hz | Heitor, 0,72 |
| Segunda | encorpada, enérgica | 50 | 166 Hz | César, 0,71 |
| Terceira, escolhida pelo dono, no elenco | rouca, impaciente | 53 | 146 Hz | César, 0,68 |

Acima de 0,85, duas vozes se confundem. Nenhuma chega perto. O script é o `ferramentas/desenha11.py`; as gravações estão em `vozes/rodada-11/referencias/`.

## Limites

- A nota não diz se a fala emociona. Quem decide é o ouvido do dono.
- Exclamação de menos de um segundo às vezes não dá para medir. Essas saem marcadas como `ouvir`.
- O Higgs Audio v3 é para pesquisa e uso sem fim comercial, com crédito visível à Boson AI. O medidor de energia (audEERING) também é só para pesquisa e não vai no jogo.
