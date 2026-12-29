# Voz, rodada 10

29/12/2026. O dono gostou das vozes e ouviu três problemas de entonação: frases que acabam no mesmo tom do meio, falas engessadas quando há muitas vírgulas ou um termo entre vírgulas, e perguntas e exclamações fracas. Pediu também sete vozes trocadas ou ajustadas. Tudo foi gerado neste computador, sem custo. **A coordenação não ouve áudio**: os números comparam versões, e quem aprova é o dono.

## O que as falas ruins tinham em comum

Medi as 19 falas da rodada 9 que tiveram voto. Nas ruins, a melodia abre pouco (6 a 8,6 semitons, contra 9 a 12 nas boas) e a última frase quase não desce, ou sobe. Nenhuma conferência olhava isso.

Havia ainda um erro no corte de silêncio: ele tirava em média um décimo de segundo, e até um quarto, do fim da última sílaba.

## Vírgulas e marcas de emoção

Sete falas, seis tomadas de cada jeito. Queda e melodia em semitons.

| Jeito | Melodia | Queda no fim | Maior pausa | Semelhança |
|---|---|---|---|---|
| Como na rodada 9 | 8,4 | 6,1 | 0,9 s | 0,940 |
| Sem nenhuma vírgula, com marcas | 7,9 | 6,3 | 0,6 s | 0,936 |
| Pontuação de fala, com marcas | 8,1 | 6,6 | 0,6 s | 0,937 |
| Pontuação de fala, uma marca só | 7,4 | 5,7 | 0,7 s | 0,939 |
| **Pontuação de fala, sem marca** | **9,0** | **7,3** | **0,5 s** | **0,948** |

A última venceu em tudo. As páginas do Higgs não falam de vírgula nem de fim de frase; isto é medida nossa. A regra de pontuação está em `docs/vozes/fala.py`. Ela muda 1.057 das 3.612 falas com vírgula, e um teste confere que nenhuma palavra muda.

## Perguntas e exclamações

Quatro perguntas e quatro exclamações, até 24 tomadas de cada jeito.

| Jeito | Subida na pergunta | Pico na exclamação |
|---|---|---|
| Com marca de emoção, como antes | 2,0 | 2,9 |
| Sem marca | 0,9 | 3,0 |
| **Sem marca, sinal repetido** | **3,7** | 3,3 |
| Sem marca, temperatura 1,0 | 1,2 | 3,3 |

- **Pergunta:** o texto enviado leva “???”. A tela continua com um sinal só.
- **Exclamação:** nenhuma marca muda muito. Fica sem marca, e quem decide é a gravação de referência e a escolha da tomada.
- **Agudo pedido (`pitch_high`)** foi descartado: a voz se afasta da pessoa (0,86).

## A escolha da tomada

Cada frase ganha uma nota de 0 a 1: queda no ponto, abertura na exclamação, subida na pergunta. A última vale o dobro. Abaixo de 0,60, a fala volta para a fila, até três rodadas de seis tomadas.

A régua veio dos votos. Das 11 falas “Boa”, nove passam. Das oito com “Entonação ruim”, cinco reprovam. Três ruins passariam (fc1, fc8 e s3), então a nota ajuda, mas não substitui o ouvido.

**A medida enganava às vezes.** O detector de tom pula uma oitava de vez em quando. Nas falas fc6 e tn1, começar a leitura alguns milésimos de segundo depois derrubava uma nota boa. Agora o `mede.py` lê três vezes e fica com a leitura do meio. As 43 falas foram geradas de novo com essa correção.

## As vozes trocadas

Cada pessoa ganhou uma gravação de referência com texto vivo, porque a voz copia também o jeito de falar da referência. Tom em hertz (menor é mais grave). A idade é a estimativa de um programa, só para comparar.

| Pessoa | Pedido | O que mudou | Tom | Idade |
|---|---|---|---|---|
| Renato | Voz não combinava; sem sotaque | Voz nova, leve. Segunda opção mais grave (147 Hz, 34 anos) | 204 | 28 |
| Danilo | Periferia do Rio | Voz nova, mais solta | 185 | 35 |
| Bento | Mais jovem, menos grave, humilde | Voz nova | 162 | 28 (era 41) |
| Rafa | Menos maduro, brincalhão | Voz nova | 167 | 22 (era 26) |
| Joseph | Mais séria e autoritária | Voz nova, mais aguda que a antiga. Segunda opção: a antiga, lendo com firmeza (124 Hz) | 165 | 39 (era 21) |
| Robert | “Quase”, sem motivo | A mesma voz, com mais vida. Segunda opção: voz nova | 145 | 38 |
| Davi | Mais rápido e enérgico | A mesma voz (0,98), 20% mais rápida | 187 | 33 |
| Tomás | Animado e informal | A mesma voz, regravada | 163 | 31 |
| Michelle | Usar a voz nova de médica | `doutora_1_b` virou a oficial, com menos monotonia | 197 | 42 |
| Nathalia | Menos monótona | A mesma voz, regravada | 226 | 26 |

**Joseph.** A voz antiga fica a 0,89 da de César na escala de semelhança, e os dois dividem 18 cenas. A nova fica a 0,70. Por isso ela é a recomendada, mesmo sendo mais aguda.

**Copa.** As três vozes ficam entre 0,75 e 0,80 entre si. Tomás e Bento chegam a 0,84.

**Como a referência nova foi feita.** As vozes novas partem de uma descrição escrita, no VoxCPM2, e depois passam pelo Higgs. Não há voz de pessoa real. As gravações de partida e as segundas opções estão em `vozes/rodada-10/referencias/`. A de Davi é a antiga tocada 1,18 vez mais rápido, com `acelera10.py`.

## Antes e agora

As sete falas em que o texto não mudou, na mesma régua.

| Fala | Antes | Agora |
|---|---|---|
| s1 | 0,80 | 0,77 |
| s2 | 0,42 | 0,83 |
| s3 | 0,84 | 0,83 |
| s4 | 0,20 | 0,88 |
| t1 | 1,00 | 1,00 |
| t2 | 1,00 | 1,00 |
| t3 | 0,48 | 1,00 |
| Média | 0,68 | 0,90 |

A s1, a s3, a t1 e a t2 praticamente não mudaram. O ganho está nas que o dono marcou como ruins: s2, s4 e t3. A s3 também tinha voto ruim e já passava na régua antiga, então precisa do ouvido do dono.

Das 43 falas, 39 passaram e nenhuma foi reprovada. Quatro ficaram marcadas para ouvir: fc11, tn2 e tn5, curtas demais para medir, e tn1, do Jorge, que fez três rodadas e parou em 0,55, abaixo do mínimo de 0,60.

**O que ainda pode soar diferente.** Entre falas da mesma pessoa, as de Tomás chegam a 0,81 e as de Joice a 0,80, abaixo do esperado. As falas animadas se afastam mais das calmas. Vale ouvir a cena inteira e dizer se parece a mesma pessoa.
