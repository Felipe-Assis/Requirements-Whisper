# Vozes do elenco

Tudo o que é preciso para gerar uma fala nova de qualquer pessoa do elenco com a mesma voz de sempre, ou para recriar a voz do zero.

**Antes de gerar, leia [Como dirigir o Higgs](diretrizes-higgs.md).** Lá estão as tags oficiais e a regra que mais custou caro: exclamação e pergunta sempre levam emoção.

**A regra que resolve a troca de timbre:** cada pessoa tem uma gravação de referência só, a matriz. Toda fala dela parte dessa matriz, nunca de outra fala.

## O que manda em quê

| Assunto | Onde fica | Exemplo |
|---|---|---|
| Fatos da pessoa | [`docs/personagens.md`](../personagens.md) | Vinícius nasceu em Campinas |
| Como a voz deve soar | [Fichas de voz](fichas.md) | médio-agudo, seco, brinca pouco |
| Qual gravação usar e com que ajuste | `elenco.json`, nesta pasta | `matrizes/copa_renato.flac` |

Quando dois discordarem, vale o de cima. A idade de uma descrição de voz é um parâmetro de som. Ela não entra na história.

## O que tem aqui

| Arquivo | Para quê |
|---|---|
| `elenco.json` | Uma entrada por pessoa, mais as versões dos modelos e os limites |
| `matrizes/` | A matriz de cada pessoa em FLAC, sem perda |
| `fichas.json`, `fichas.md` | Como cada pessoa soa e o que evitar. O `monta_fichas.py` escreve o `.md` |
| `diretrizes-higgs.md` | As regras oficiais das tags e o que os votos ensinaram |
| `fala.py` | Troca a pontuação da tela pela de quem fala e põe as tags em cada frase |
| `gera.py` | Gera um lote de falas, escolhe a melhor tomada e monta o áudio final |
| `confere.py` | Confere elenco e matrizes, e compara as falas prontas com a matriz |
| `publica.py` | Leva as gravações para `game/audio/voz` em OGG. Recusa a que foi feita com outro texto ou outra matriz |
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
      ["determination", "Eu conferi os dados duas vezes."],
      ["determination", "Quem mexeu no registro?"]
    ],
    "telefone": false
  }
]
```

Cada trecho é `[emoção, texto da tela]`. Troque de trecho quando a emoção mudar.

- **Frase com ponto final:** também leva a emoção da cena. `neutral` só para quem lê um texto em voz alta, com `"leitura": true` na fala. Sem isso, o programa para. Regras 4 e 8 a 13 em [diretrizes-higgs.md](diretrizes-higgs.md).
- **Frase com `!` ou `?`:** uma das 21 emoções do catálogo. Repita o sinal (`!!`, `??`) onde a pessoa dá mais ênfase; o programa mantém.
- **Grito:** o programa usa `shouting` no máximo uma vez por fala, em exclamação de até três palavras.
- **Som abafado:** tomada com mais de 6 dB a menos de agudos que a gravação de referência é recusada.
- **Riso, suspiro e pausa:** escreva `[riso]`, `[suspiro]` ou `[pausa]` no texto. Só onde a pessoa faria isso.
- **Exclamação dita baixo:** comece o trecho com `[baixo]`. Sem ela, toda exclamação sai projetada, mesmo de madrugada ou num segredo.

Você não escreve tags. O `fala.py` monta o grupo certo para cada frase, e o recibo guarda o texto enviado, em `enviado`.

## Entonação

**A pontuação da tela não é a da voz.** O `fala.py` prepara o texto antes de gerar, sem trocar palavra. A tela e o recibo guardam o original.

| Na tela | Para a voz | Por quê |
|---|---|---|
| Ih, semana passada mesmo! | Ih semana passada mesmo! | Ninguém para depois de “ih”, “pô”, “olha” |
| O campo, infelizmente, não veio. | O campo infelizmente não veio. | Termo curto entre vírgulas vira soluço |
| Você vem, né? | Você vem né? | O apoio do fim sai colado |
| Frase comprida, e outra ideia. | Frase comprida. E outra ideia. | A primeira ideia precisa fechar |
| Paciente, consulta, exame e retorno. | Igual | Enumeração |
| Não, não troquei. Espera, não. | Igual | Sem a vírgula, o sentido muda |

**O programa cobra ânimo, frase por frase.** Cada uma recebe uma nota de 0 a 1:

| Frase | O que conta |
|---|---|
| Exclamação | Energia da voz, pico do tom e volume |
| Pergunta de sim ou não: “Você vem?” | Subir no fim |
| Pergunta com quem, quando, por que: “Quem mexeu?” | Começar alta |
| Ponto final | Descer no fim |

Exclamação e pergunta valem o dobro na média (`entonacao_min`). A mais fraca delas também tem mínimo próprio (`animo_min`), para uma frase chapada não se esconder no meio da fala. Abaixo de um dos dois, a fala volta para a fila, até `rodadas` vezes. Se nenhuma passar, sai a melhor, marcada como `ouvir`.

A energia vem de um modelo treinado com fala real. Ele foi adotado porque concorda com os votos: dá nota maior às falas que o dono preferiu.

**Como escrever o texto**

- Números e siglas por extenso: "vinte e três chamados", "vê pê ene". HAD e AUDIT são exceção: ditas como palavra. "Daiana" vai como "Daiâna": escrita como na tela, saiu "Diana" nas 18 tentativas. A conferência compara com o que o Whisper ouviu. Se ele devolver algarismo e reprovar uma fala certa, acrescente a troca em `EQUIVALENCIAS`, no `mede.py`.
- Reticência só onde a pessoa para mesmo. Ela vira pausa longa.
- O nome de quem joga não é falado.

**O que sai.** Um WAV e um recibo JSON por fala. O recibo guarda matriz, semente, tomada escolhida, medidas e versões. Rodar de novo pula o que já está pronto e refaz só o que mudou.

- `pronta`: passou em tudo.
- `ouvir`: menos de 1,5 s, curta demais para medir, ou com exclamação, pergunta ou final fraco. Alguém precisa ouvir.
- `revisar`: nenhuma tomada passou. Não sai áudio, e o lote termina com código 1. Tente outra emoção próxima ou outra pontuação. Não tire a emoção. Euforia (`elation`) e surpresa em frase curta podem levar a voz para longe da pessoa. Se a fala estava certa e o erro era do transcritor, ajuste `EQUIVALENCIAS`, apague o recibo dela e rode de novo.

**Pôr no jogo.** `py -3 -B publica.py <pasta>` mostra a conta do que falta gravar. Com `--grava`, escreve os OGG e lista os que não têm uso no jogo. Precisa do Python que tem `soundfile` (`python_medidor`, no `elenco.json`).

Se mudar a regra de escolha, a medição ou a montagem, aumente `RECEITA` no `gera.py`.

## Recriar uma voz do zero

A matriz em FLAC já basta para gerar falas. Isto é para refazer a própria matriz.

1. **Voz desenhada nas rodadas 8 a 11.** `origem.descricao`, `origem.semente` e `origem.registro` dizem o texto, a semente e o script do VoxCPM2 (CFG 2.0, 10 passos). O áudio que saiu dele está em `docs/evolucao-2026-12-28/vozes/`, na pasta `referencias/` de cada rodada.
2. **Voz do casting de novembro.** `origem.gravacao_casting` aponta a gravação que você escolheu. O casting está em `docs/design/audio-casting-escolhas.json`.
3. **Matriz.** `origem.matriz` diz a gravação de partida, o texto dela, a semente e a tomada. O Higgs lê o `texto_matriz` da pessoa seis vezes, e fica a tomada mais fiel, viva e parecida.

Com a mesma placa e as mesmas versões, a mesma semente devolve o mesmo áudio. Em outra placa o som pode mudar um pouco. Por isso o FLAC fica guardado.

## Trocar ou criar uma voz

1. Leia a pessoa em `docs/personagens.md` e a ficha. Escreva a descrição a partir das duas. Não invente profissão, história nem temperamento.
2. Gere cinco sementes, meça e compare com quem divide cena com ela. Acima de 0,85 de semelhança, as duas se confundem.
3. Gere a matriz com um texto vivo da própria pessoa que tenha **ponto, pergunta e exclamação**. Toda fala vai copiar o jeito dessa gravação: matriz monótona dá elenco monótono. Atualize `matriz`, `sha256`, `texto_matriz` e `origem`.
4. Rode `monta_fichas.py` e `confere.py`. As falas antigas dessa pessoa passam a ser refeitas.

## Referência expressiva

Desde 31/12/2026 a matriz é uma fala animada da própria pessoa, com a voz que o dono aprovou. A anterior era calma, e o elenco inteiro copiava essa calma.

1. **Texto.** Duas frases que a pessoa diria mesmo, com uma emoção em cada uma. Leia em voz alta antes.
2. **Emoção.** Use a do temperamento dela. `surprise`, `elation` e `!!` empurram o tom para cima: em gente calma, viram susto. Prefira `relief`, `pride`, `contentment` ou `amusement`.
3. **Tom.** Aceite só até 3,5 semitons acima ou abaixo do centro do `tom_hz` da pessoa. A faixa do elenco é mais larga porque serve para as falas da cena, não para a matriz.
4. **Partida.** Gere a partir da matriz antiga e guarde em `origem.expressiva` o commit dela, a semente e a tomada.
5. **Ouvido.** As medidas não percebem voz robotizada. Na dúvida, o voto é do dono.

Criança não usa `shouting`. Yasmin e Samuel são vozes criadas por texto, sem gravação de criança real.

## Limites

As medidas comparam som, texto e ritmo. Elas não dizem se a fala emociona nem se o sotaque convence. O filtro de telefone e as falas curtas derrubam a semelhança medida, então compare ligação com ligação.

O Higgs Audio v3 é para pesquisa e uso sem fim comercial, com crédito visível à Boson AI.
