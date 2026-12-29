# Blueprint das vozes

Tudo o que é preciso para gerar uma fala nova de qualquer pessoa do elenco com a mesma voz de sempre, ou para recriar a voz do zero.

**A regra que resolve a troca de timbre:** cada pessoa tem uma gravação de referência só, a matriz. Toda fala dela parte dessa matriz, nunca de outra fala.

## O que manda em quê

| Assunto | Onde fica | Exemplo |
|---|---|---|
| Fatos da pessoa | [`docs/personagens.md`](../../../personagens.md) | Vinícius nasceu em Campinas |
| Como a voz deve soar | [Fichas de voz](../../achados/rodada-9/fichas-de-voz.md) | médio-agudo, seco, brinca pouco |
| Qual gravação usar e com que ajuste | `elenco.json`, nesta pasta | `matrizes/copa_renato.flac` |

Quando dois discordarem, vale o de cima. A idade de uma descrição de voz é um parâmetro de som. Ela não entra na história.

## O que tem aqui

| Arquivo | Para quê |
|---|---|
| `elenco.json` | Uma entrada por pessoa, mais as versões dos modelos e os limites |
| `matrizes/` | A matriz de cada pessoa em FLAC, sem perda |
| `gera.py` | Gera um lote de falas, escolhe a melhor tomada e monta o áudio final |
| `confere.py` | Confere elenco e matrizes, e compara as falas prontas com a matriz |
| `hig.py`, `mede.py` | O motor de voz e a medição. O `gera.py` chama os dois |
| `testes.py` | Testa o caminho todo com áudio falso, sem GPU |

Cada pessoa no `elenco.json` tem: a matriz e o hash dela, o texto que a matriz diz, de onde a voz veio, os limites de tom e semelhança, o jeito de falar e o que evitar.

## Gerar falas

Rode a partir desta pasta. Precisa de uma placa com 16 GB e nada mais usando a GPU.

```powershell
py -3 -B confere.py
py -3 -B gera.py falas.json saida
py -3 -B confere.py --consistencia saida
```

`falas.json`:

```json
[
  {
    "id": "entrevista_michelle_01",
    "quem": "doutora_1",
    "trechos": [
      ["f", "contemplation", "Eu conferi os dados duas vezes."],
      ["p", "confusion", "Quem mexeu no registro?"]
    ],
    "telefone": false
  }
]
```

| Tipo | Quando usar |
|---|---|
| `f` | Fala comum |
| `r` | Fala rápida |
| `g` | Impacto. Só a palavra, num trecho separado: `["g", "surprise", "Égua!"]` |
| `p` | Pergunta, "né?", "viu?" |
| `b` | Grave |

**Como escrever o texto**

- Números e siglas por extenso: "vinte e três chamados", "vê pê ene". A conferência compara com o que o Whisper ouviu. Se ele devolver algarismo e reprovar uma fala certa, acrescente a troca em `EQUIVALENCIAS`, no `mede.py`.
- Reticência só onde a pessoa para mesmo. Ela vira pausa longa.
- O nome de quem joga não é falado.

**O que sai.** Um WAV e um recibo JSON por fala. O recibo guarda matriz, semente, tomada escolhida, medidas e versões. Rodar de novo pula o que já está pronto e refaz só o que mudou.

- `pronta`: passou em tudo.
- `ouvir`: menos de 1,5 s. É curta demais para medir, alguém precisa ouvir.
- `revisar`: nenhuma das seis tomadas passou. Não sai áudio, e o lote termina com código 1. Mude o texto ou a emoção. Surpresa em pergunta curta costuma levar a voz aguda para longe da pessoa; dúvida (`confusion`) ou graça (`amusement`) seguram melhor. Euforia (`elation`) faz o mesmo em palavra de impacto. Se a fala estava certa e o erro era do transcritor, ajuste `EQUIVALENCIAS`, apague o recibo dela e rode de novo.

Se mudar a regra de escolha, a medição ou a montagem, aumente `RECEITA` no `gera.py`.

## Recriar uma voz do zero

A matriz em FLAC já basta para gerar falas. Isto é para refazer a própria matriz.

1. **Voz desenhada nas rodadas 8 e 9.** `origem.descricao`, `origem.semente` e `origem.registro` dizem o texto, a semente e o script do VoxCPM2 (CFG 2.0, 10 passos). O áudio que saiu dele está em `vozes/rodada-8/referencias/` e `vozes/rodada-9/referencias/`.
2. **Voz do casting de novembro.** `origem.gravacao_casting` aponta a gravação que você escolheu. O casting está em `docs/design/audio-casting-escolhas.json`.
3. **Matriz.** `origem.matriz` diz a gravação de partida, o texto dela, a semente e a tomada. O Higgs lê o `texto_matriz` da pessoa seis vezes, e fica a tomada mais fiel, viva e parecida.

Com a mesma placa e as mesmas versões, a mesma semente devolve o mesmo áudio. Em outra placa o som pode mudar um pouco. Por isso o FLAC fica guardado.

## Trocar ou criar uma voz

1. Leia a pessoa em `docs/personagens.md` e a ficha. Escreva a descrição a partir das duas. Não invente profissão, história nem temperamento.
2. Gere cinco sementes, meça e compare com quem divide cena com ela. Acima de 0,85 de semelhança, as duas se confundem.
3. Gere a matriz e atualize `matriz`, `sha256`, `texto_matriz` e `origem`.
4. Rode `confere.py`. As falas antigas dessa pessoa passam a ser refeitas.

## Limites

As medidas comparam som, texto e ritmo. Elas não dizem se a fala emociona nem se o sotaque convence. O filtro de telefone e as falas curtas derrubam a semelhança medida, então compare ligação com ligação.

O Higgs Audio v3 é para pesquisa e uso sem fim comercial, com crédito visível à Boson AI.
