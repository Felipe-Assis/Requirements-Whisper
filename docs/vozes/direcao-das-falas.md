# A direção nova das falas

Em 31/12 o dono ouviu a entrevista da Bia gravada em lote e achou a expressão pior que a das amostras aprovadas. As falas dos lotes abaixo foram dirigidas de novo, lendo a cena de cada uma. Nada tinha sido gravado naquele momento. O lote do robô ficou como estava, porque a coordenação dirige a Yasmin e o Samuel.

## Antes e depois

Trecho é o pedaço da fala que leva uma emoção. "Sem emoção" é o que ia como `neutral`.

| Lote | Falas | Trechos antes | Sem emoção antes | Trechos agora | Sem emoção agora |
|---|---|---|---|---|---|
| `entrevista-bia` | 52 | 72 | 49 (68%) | 109 | 0 (0%) |
| `entrevista-doutoras` | 40 | 59 | 39 (66%) | 91 | 0 (0%) |
| `entrevista-doutoras-espera` | 15 | 23 | 14 (61%) | 28 | 0 (0%) |
| `ligacao-incidente` | 57 | 71 | 54 (76%) | 117 | 0 (0%) |
| `apresentacao-saude` | 40 | 61 | 29 (48%) | 74 | 0 (0%) |
| `apresentacao-startup` | 39 | 64 | 36 (56%) | 83 | 0 (0%) |
| `apresentacao-corporativo` | 31 | 43 | 26 (60%) | 58 | 0 (0%) |
| `apresentacao-todas` | 9 | 14 | 8 (57%) | 14 | 0 (0%) |
| `presenca-favores` | 98 | 163 | 92 (56%) | 202 | 0 (0%) |
| `presenca-cidade` | 54 | 71 | 55 (77%) | 108 | 0 (0%) |
| `presenca-trabalho` | 51 | 74 | 48 (65%) | 94 | 1 (1,1%) |
| `retomada` | 25 | 31 | 25 (81%) | 52 | 0 (0%) |
| `papo` | 3 | 3 | 3 (100%) | 6 | 0 (0%) |
| `papo-vo-espera` | 13 | 22 | 14 (64%) | 40 | 0 (0%) |
| **Total** | 527 | 771 | 492 (64%) | 1076 | 1 (0,1%) |

A tabela é do dia da direção, antes da gravação. Depois dela, `entrevista-doutoras-espera` entrou em `entrevista-doutoras` (55 falas) e `papo-vo-espera` entrou em `papo` (16 falas). O que foi gravado está em [quem fala](quem-fala.md).

A tabela não conta os áudios da Joice, que entraram depois em `presenca-celular` e já nasceram com emoção em tudo.

O único trecho sem emoção é a Dona Célia lendo em voz alta a pergunta do questionário. A fala leva `"leitura": true`. Sem isso, o `gera.py` e o `tools/voz_cena.py` recusam o lote.

Em 109 falas escrevi `!!` ou `??` na frase em que a pessoa carrega mais. O grito fica por conta do `fala.py`, no máximo um por fala.

As falas que a coordenação dirigiu para a cena de prova entraram iguais ao modelo, menos as que a leitura do roteiro trocou depois. Por isso há um trecho da entrevista da Bia com animação em cinco falas seguidas, que não mudei.

## Dez exemplos

**Bia**, `st_05_entrevista_301d5066`

- Antes: (surpresa) Égua, eu achei que tinha perdido dinheiro! / (sem emoção) Fui procurar onde apagava e não achei. Aí desinstalei e fiquei três dias sem usar.
- Agora: (surpresa) Égua! / (surpresa) Eu achei que tinha perdido dinheiro! / (impotência) Fui procurar onde apagava e não achei. / (vergonha) Aí desinstalei e fiquei três dias sem usar!

**Dra. Nathalia**, `scene_6_entrevista_stakeholders_bc900623`

- Antes: (sem emoção) Perdi tudo. Aí tive que perguntar tudo de novo pra ele, coitado, com a sala de espera cheia.
- Agora: (impotência) Perdi tudo!! / (vergonha) Aí tive que perguntar tudo de novo pra ele. Coitado! Com a sala de espera cheia.

**Kauã**, `co_16b_contencao_3eddb9dc`

- Antes: (sem emoção) Ah. Quem já entrou não precisa da senha de novo. Tem que encerrar a sessão também.
- Agora: (surpresa) Ah! Quem já entrou não precisa da senha de novo! / (firmeza) Tem que encerrar a sessão também.

**Seu Ivo**, `im_saude_mentoria_2_ad3a0f25`

- Antes: (sem emoção) Voltei pros vinte, doutora. Meu irmão faleceu mês passado. No velório tava todo mundo fumando lá fora... e eu fui junto.
- Agora: (vergonha) Voltei pros vinte doutora. / (tristeza) [baixo] Meu irmão faleceu mês passado. / (tristeza) [baixo] No velório tava todo mundo fumando lá fora... E eu fui junto.

**Dona Célia**, `im_saude_mentoria_5_a16fcc23`

- Antes: (sem emoção) Bom, vamos ver. Pergunta um... / (pensando) 'Eu me sinto tensa ou contraída.' Ah, às vezes, né? / (sem emoção) É esse aqui.
- Agora: (satisfação) Bom, vamos ver. Pergunta um... / (sem emoção) "Eu me sinto tensa ou contraída." / (dúvida) Ah! Às vezes né? / (satisfação) É esse aqui.

**Neusa**, `im_corporativo_s7_observar_central_0f2782fb`

- Antes: (sem emoção) Senha, vê pê ene, notebook... / (surpresa) E a impressora? / (firmeza) É metade da minha fila de sexta!
- Agora: (pensando) Senha, vê pê ene, notebook... / (raiva) E a impressora? É metade da minha fila de sexta!!

**Sérgio**, `favor_historia_catalogo_2f9672b9`

- Antes: (sem emoção) Ela passou vinte anos numa sala, ganhou fio novo, e agora querem uma irmã gêmea. Também, olha a página... Até parece que eu tenho duas.
- Agora: (orgulho) Ela passou vinte anos numa sala, ganhou fio novo. / (raiva) E agora querem uma irmã gêmea!! / (graça) Também, olha a página... Até parece que eu tenho duas!

**Rafa**, `favor_historia_jantar_cena_4a700327`

- Antes: (carinho) Uma hora, lembra? / (sem emoção) Você já fez a sua parte, pode ir.
- Agora: (firmeza) Uma hora, lembra? / (carinho) Você já fez a sua parte! Pode ir.

**Rosângela**, `convivencia_rosangela_praca_3dfead6c`

- Antes: (sem emoção) Minha irmã gravou uma fita pra mim com esse disco. Bem no meio da minha música preferida, entrou a voz dela pedindo pra virar o lado.
- Agora: (saudade) Minha irmã gravou uma fita pra mim com esse disco. / (graça) Bem no meio da minha música preferida entrou a voz dela pedindo pra virar o lado!!

**Rayane**, `ladeira_encontro_st_npc_rayane_49382e26`

- Antes: (sem emoção) Subi sem parar até aqui. Agora eu paro o quanto eu quiser.
- Agora: (orgulho) Subi sem parar até aqui!! / (alívio) Agora eu paro o quanto eu quiser!

## Falas da tela

Ao dirigir, listei 14 falas em que faltava `!` ou `?` e 15 que soavam escritas. A coordenação decidiu as duas listas em 31/12. As 14 ganharam a pontuação e oito mudaram de texto, todas com o mesmo identificador. Três ficaram como estavam, porque são o jeito da pessoa: a "tração" do Vinícius, a "lembrança de molho" da Lia e "medalha não paga almoço", da Bia. Três das quatro da agenda semanal mudaram depois, na revisão do Papo.
