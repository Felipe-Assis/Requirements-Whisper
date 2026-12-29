# Parecer do Claude Fable 5.2

Só leitura, 29/12/2026. Texto original, sem edição.

Modelo: Claude Fable 5.2 (`claude-fable-5-2`), só leitura. Não ouvi nada: tudo abaixo vem de texto, roteiro e código. **(V)** = conferi no arquivo; **(O)** = opinião minha.

## Antes de tudo: a projeção não desliga (V)

- Em `elenco.json`, toda frase com `!` e emoção recebe `shouting`; com até 6 palavras, ganha mais 2 dB.
- A nota de `gera.py` escolhe, entre as tomadas, a de mais energia, pico e volume.
- Não existe exceção por frase. A cena da TIA NEIDE pede "voz baixa, de fim de madrugada" e vai sair projetada.
- **Fazer:** criar uma marca por trecho que tire o `shouting`, o ganho e a exigência de energia. Usar em tn3, tn9, tn10, s4, jo3, no "Ah!" da Dona Célia e no "Égua!" da Bia.

## 1. Emoções a trocar

| id | Frase | Atual | Melhor | Motivo |
|---|---|---|---|---|
| s1 | os três trechos | amusement / neutral / anger | amusement nos três | (V) Na R9 era amusement inteira e ele votou "Boa". É a frase que ele citou. |
| s2 | "Perdi tudo!" | helplessness | anger | (V) Mesma emoção da R9, votada "Entonação ruim". (O) Desamparo projetado se contradiz. |
| s3 | frase longa | determination inteira | determination até "diretoria," e bitterness no resto | (V) Não tem `!` nem `?`, então a receita nova não muda nada nela. Foi "Entonação ruim" na R9. |
| s4 | "Dois dias!" | anger | bitterness, sem projeção | (V) Ficha da Michelle: evitar aspereza irritada. |
| t3 | "Égua! Eu achei que tinha perdido dinheiro!" | surprise | amusement | (V) Na R9 era surprise e o voto foi "Timbre diferente". Ficha da Bia: interjeição não vira grito. |
| jp1 | "Todo dia!" | anger | determination | (O) Bravo não é autoritário. Ele pediu sério e com comando. |
| fc1 | três exclamações | enthusiasm nas três | enthusiasm / pride / amusement | (O) Três projetadas seguidas; a última é piada. |
| fc2 | "Qual dos dois sábados você reservou?" | confusion | amusement | (V) Renato já sabe a resposta, está implicando. |
| fc3 | "Ih, vacilei!" | shame | amusement | (O) Ele ri de si mesmo. (V) Shame já afastou a Ingrid. |
| fc9 | "O gramado pede demissão!" | enthusiasm | amusement | (V) Era assim na R9. |
| fc10 | "Só não narra quando eu isolar a bola." | enthusiasm | amusement | (O) Piada sobre ele mesmo. |
| fd1 | "Qual foi, Renato? Isso aí tem nome." | confusion | amusement | (V) No jogo é provocação ("Eu chamaria de teste"). |
| bt2 | "Arrebentou na terça… sumiu." | fear | neutral | (V) O Pingo já voltou e dorme ao lado. (O) Fear seguido de sadness vira drama. |
| jo3 | "Mas olha isso!" | amusement | awe se mantiver a voz, senão amusement sem projeção | (V) Ela afasta o celular e admira a pilha. |
| tn3 | "Olha a hora disso!" | surprise | amusement, sem projeção | (V) O próprio `tia-neide.md` diz que ele "não acusa, se diverte". |
| tn5 | "Tá." / "Sou eu." / "Eu jogo lá embaixo…" | shame nas três | neutral / shame / neutral | (V) Shame já levou a Ingrid a 0,74. (O) Uma vergonha basta. |
| tn7 | "Ia deixar sem registro?" | confusion | determination | (V) O doc diz "pergunta a sério"; é o lema dela em `co_18:206`. |
| tn9 | "Depois de março…" | longing | affection | (V) Ficha do Jorge: afeto seco, sem exibir. |
| tn9 | "E me ensina, vai!" | enthusiasm | amusement, sem projeção | (O) 61 anos, voz baixa, 4h15. |
| tn10 | "Agora?" / "São quatro da manhã!" | surprise / amusement | confusion / amusement sem projeção | (V) O doc diz que a cena acaba em cansaço. |
| e_joana | "Eu vou apagar qual gasto? O almoço?…" | anger | determination | (V) Ficha: insistência calma, pergunta irônica. |
| e_kaua | "Como é que eu ia desconfiar?" | confusion | helplessness | (V) É desabafo depois de "Ia, o texto é convincente". |
| e_vo | "Uma só." | elation | contentment, elation só na frase seguinte | (V) Diretriz: elation em frase curta afasta a voz. |
| e_heitor | "Gosto desse espírito inovador!" | enthusiasm | trocar a fala | (V) Ficha: grave e contido. Sugestão: "Pergunta. Se a médica corrige o peso do paciente, o que o sistema faz com o peso antigo?" (`comum.rpy:460`), com determination. |
| e_dora | "Veio ver a mostra?" | surprise | amusement | (O) É humor seco, tirando etiqueta molhada. |
| e_otavio | "Por onde você começa esse cartão?" | enthusiasm | determination | (V) Ficha: paciência analítica. |

(V) No conjunto, 57 dos 108 trechos com emoção são amusement ou enthusiasm.

## 2. Texto que ainda soa escrito (tudo opinião)

**TIA NEIDE**
- **tn8** é a frase de maior risco: "Eu achava que a máquina passava a noite sozinha." ainda é frase de efeito. Troca: **"Não troca, não. Deixa a Tia Neide em primeiro."** A fala da foto da dona Neide encaixa logo depois.
- **tn7:** "Eu conferi." fica solto e a virada para a vergonha é brusca. Troca: **"A cópia tinha terminado. Eu ia deixar sem registro? [pausa] Mas eu troco esse nome hoje."**
- **tn5:** vírgula com gerúndio no meio. Troca: **"Tá. Sou eu. Eu jogo lá embaixo enquanto espero a cópia."**
- **tn9:** "achar esse nome aí" → **"ver esse nome lá em cima"**.
- **tn3:** "Olha a hora disso!" → **"Olha a hora aqui!"**
- O resto da cena está natural, inclusive as quatro respostas do menu.

**Gírias**
- `16_campeonato:220`, "Partiu resolver junto?" soa datado. Volta para **"Bora resolver junto?"**
- `20_plaquinha:187` e `19_camisas:185`: ver item 3.
- "geral" aparece 9 vezes nas 301 falas (V). Eu cortaria duas ou três do Danilo.
- O restante do Danilo e do Bento me parece natural ("sem neurose", "satisfação!", "dá o papo", "olha o mole que eu ia dar", "tamo junto enorme").
- Xô, Pombo!: no `jogos11.js`, "Pesa, ele sobe devagar" → **"É pesada, ele sobe devagar"**, para casar com "É leve, ele sobe rápido".

## 3. As três dúvidas de gíria

1. **"Os cara acha a maior graça": fica.** (V) "Os cara" já existe em `16:84` e `16:269`, e o Bento diz "Foi vinte minutos, pô" desde a R10, antes do "Pode mais". O `girias.md` erra ao dizer que é "a única assim". (O) "Eles acham" devolve o Danilo ao tom formal. Não multiplicar.
2. **"Três já dá um bonde": volta para "grupo".** (V) O original é "Três já é um grupo. Um grupo eu sei administrar." (O) "De bonde eu entendo" perde essa graça e ainda lembra bonde armado.
3. **"Caraca, mané!": tira o "mané".** Fica "Caraca! A minha própria letra me dedurou!". (O) Na tela, sem o tom, quem joga lê como xingamento. O "mané" do fc4, entre amigos, já basta.

## 4. A página

- **Título promete demais.** "Agora elas exclamam e perguntam" afirma um resultado que ninguém ouviu. (V) No teste das diretrizes o ganho foi de 0,43 para 0,46 na exclamação e de 0,32 para 0,40 na pergunta, e a voz se manteve em 53 de 60 tomadas, contra 60 sem tag. A nota em `medidas11.json` ainda está "(provisório)" e o `voz.md` tem "RESULTADO" vazio. Sugestão: "As tags de emoção voltaram: ouça se resolveu".
- **Efeitos quase ausentes.** (V) Ele pediu as tags de efeito; nas 84 falas há 2 risos, 1 pausa e nenhum suspiro, e a página diz que os três entram. Sugestão: riso em e_ivo (a narração diz "Ele ri") e em rf2; suspiro em e_colega ou em rf1 depois de "Então...", nunca junto de shame.
- **Falta a Neusa.** (V) "O elenco todo" cobre 49 das 50 vozes com gravação.
- **Diretrizes se contradizem.** (V) O exemplo final de `diretrizes-higgs.md` usa surprise com a Joice, que o programa recusa. A página dá "Égua!" como modelo de projeção, contra a ficha da Bia.
- **Joseph.** (V) A página dá a idade como causa, mas ele nunca disse isso; na R9 pediu "mais séria e autoritária, passivo nas gerações". Escrever como palpite. Duas das três falas de cena (jp2, jp3) quase não recebem a receita nova.
- **Copa.** (V) O áudio só tem gíria leve (vacilei, mané, fortalece, isolar, qual foi). As pesadas ("pega a visão", "papo reto", "os cara acha", "caô", "bagulho") ficam só no texto, e o voto "na medida / pode mais" sai sobre a amostra errada. Gravar três ou quatro do `19_camisas` (114, 159, 274) e o `16:394`.
- **Legenda da TIA NEIDE.** (V) Às 4h15 o fundo é o escritório, não a sala dos servidores; só assim "lá embaixo" faz sentido.
- **Dúvida do bonde.** "Lembra outra coisa" não explica nada; diga qual.
- **Pombo.** (V) A tabela do `itens-do-pombo.md` mostra que, com o robô médio, os óculos passam de 22 para 40 levados em 100 e o açúcar de 28 para 49. A página só diz que pontos e recordes não mudaram; vale uma linha honesta de que as coisas leves ficaram mais difíceis.
- **Detalhes.** (V) A e_kaua diz "Duzentas linhas" e o jogo diz "213", embora a seção prometa "uma fala do jogo". Em "Como foi feita", falta citar este parecer do Fable 5.2.

## 5. Onde ele votaria "Quase" de novo

1. **Exclamações: de monótonas para exageradas ou com outro timbre.** A s1 que ele citou muda de direção, a t3 repete a emoção do "Timbre diferente" e a s3 não muda nada. Antes: aplicar s1, s2, s3, s4 e t3 da tabela e criar a marca sem projeção.
2. **TIA NEIDE.** O texto melhorou, mas a cena sai projetada às 4h15, com três vergonhas seguidas e a frase da máquina sozinha. Antes: trocar tn8, tn7 e tn5, gravar a cena sem projeção e deixar um só pico, no tn6.
3. **Joseph.** A aposta é só na idade. Se o incômodo era a passividade, a voz nova com jp2 e jp3 quase sem direção soa passiva de novo. Antes: jp1 com determination e uma fala de comando com `!` na cena. A do teste de matriz serve: "Cuidado com o relógio, que o prazo não perdoa!"
