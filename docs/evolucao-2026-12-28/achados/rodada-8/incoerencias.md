# Contradições de história achadas na leitura do roteiro inteiro

29/12/2026. Onze agentes leram todas as cenas para reescrever as falas e anotaram o que não fecha. Conferi no roteiro as linhas marcadas com ✓; as outras vêm do relato delas e devem ser relidas antes de mexer. **Nada foi corrigido em `game/`.** A coluna "Proposta" é o que entra na implementação, se o dono não disser o contrário.

## Startup

| O que não fecha | Onde | Proposta |
|---|---|---|
| ✓ Calouros testam o app na semana 6, mas só chegam na 8 | `st_07:93`, `st_16:262`, `st_16b:19` contra `st_01:137`, `st_18:30` | Nos testes, passam a ser "estudantes do primeiro ano" |
| ✓ Vinícius sabe os 22% desde a semana 1 e, na 8, diz que ainda precisa separar quem entrou há um mês | `st_01:127`, `st_05:194`, `s07:231`, `s08:203` | Ele separa os dois: "Os 22 eram de todo mundo. De quem entrou depois do conserto eu ainda não sei." |
| ✓ Vinícius pergunta "Se recebesse bolsa, ia usar?", e o estágio tem bolsa | `st_16b:49` | "E você, com a sua bolsa do estágio, ia usar?" |
| ✓ São 37 mensagens e os montinhos somam 32 | `st_04:27-28` | Lorena completa: "e cinco são elogio, que eu guardei" |
| ✓ Sete copos no brinde para seis pessoas | `st_14:99` | Seis copos |
| ✓ A lista do app é de outubro e o semestre começa em oito semanas | `st_01:98`, `st_09:125` | Trocar o mês na tela para um que caiba no calendário das oito semanas |
| ✓ Lorena é de Campina Grande, e nossos guias diziam que o jogo não contava | `st_07:56`, `s03:175` | Registrar na ficha e na direção de voz |
| São duas ou três regras da noite de 2009 | `s06:101`, `s07:33` | Três nas duas |
| Três mil é o uso de hoje ou o total de cadastros | `s08:28`, `s08:191` | Total de cadastros |
| Os slides são cortados na semana 6 e de novo na 8 | `s06:258`, `s08:238` | Na 8, "de doze a gente já tinha ido para oito" |

## Corporativo

| O que não fecha | Onde | Proposta |
|---|---|---|
| ✓ A central fecha na madrugada ou atende sempre | `co_01:104` contra `co_07:84`, `co_16b:263` | Atende sempre. Em `co_01`, "de madrugada, com a central mais vazia" |
| ✓ Neusa tem doze anos de casa e já aprovava testes por volta de 2008 | `co_04:91`, `co_07:47` | "Atendente há quase vinte anos" |
| Valéria usava o SGC em 2004, e ele é de 2008 | `co_04:104` | "Eu fazia exatamente isso no sistema velho" |
| ✓ Jorge promete um passo sete e a janela segue com seis | `co_ensaio:325`, `co_18:27-33` | O sétimo passo aparece só para quem pausou a rotina |
| ✓ A queda de 18% para 11% vale até quando só o piloto usa | `co_18:230` | Nesse caminho, Rosângela diz que o número é só de quem já usa |
| Belém é risco conhecido na semana 5 e surpresa na 8 | `co_ensaio:280`, `co_18:76` | Quem registrou o risco ouve "é o que você anotou" |
| O fuso do Norte: a equipe entendeu em 2015 ou só desconfiava | `mentoria:118`, `s06:212`, `co_16:94` | Só desconfiava |
| Manaus reclamou por telefone ou mandou o relatório por malote | `mentoria:117`, `s06:211` | Ligou e depois mandou o papel |
| Cinquenta chamados escritos "ontem", um domingo | `co_15:128` | "Na sexta" |
| Ingrid fala da janela de sexta como se fosse amanhã, uma semana antes | `co_17:310` | "Na sexta que vem" |

## Saúde

| O que não fecha | Onde | Proposta |
|---|---|---|
| ✓ A cobertura é 82% e na cena seguinte é "acima de 85%" | `scene_19:102`, `scene_20:55` | Daiana diz que fechou as telas de relatório de manhã |
| ✓ O "grupo de quarta" e um grupo às cinco, numa segunda | `scene_17b:32`, `:143` | São dois grupos: "Eu tenho o grupo de segunda, às cinco" |
| ✓ Citam o plano de testes na primeira reunião, antes de ele existir | `scene_3:64` e vizinhas | "Como vai ficar no nosso plano de testes" |
| Quem ajudou Mateus na semana 6 arruma o mesmo armário na 7 | `s06:106`, `s07:77` | Na 7, é outro armário |
| Robert fala em "sistema pronto logo" e a conversa pode cair na semana 8 | `comum:344` | Condição por semana |
| "Não fazer nada sozinho" marca o gênero de quem joga | `s08:37` | "Pedir ajuda antes de travar" |

## Favores e cidade

| O que não fecha | Onde | Proposta |
|---|---|---|
| ✓ O reflexo da Iara está nas três fotos ou só na da noite | `07_varal:75`, `:112` | Só na da noite |
| Celina chama Seu Ademar de "você" e de "o Ademar" | `06_cineclube:56`, `:171` | "O senhor" e "Seu Ademar" |
| Danilo comenta o ombro sem ninguém ter falado dele | `19_camisas:351` | A fala nova serve aos três caminhos |
| "Nós três" no mural que cita duas pessoas | `13_voluntariado:94` | "Nós duas" |
| Joice acabou de chegar e diz que quem joga chegou antes | `joice:335` | Ela diz que as duas pessoas escaparam da chuva pior |

## Falas que ficaram fora dos lotes

- 46 falas de figurantes sem personagem próprio no código (Visitante, Neusa, Colega, Supervisor da noite, Aluna e outros).
- Falas montadas por variável ou guardadas em dados: `game/data/namoro.rpy`, `epilogue/desfecho.rpy:85-89`, `co_ensaio.rpy:82-87, 138, 221-236`, `scene_18_codificacao:50-87`, `CAMPUS_REACAO`.
- Opções de menu e mensagens de celular. São texto na tela, não voz.

Elas passam pelo mesmo cuidado na etapa das falas.

## Ao aplicar as falas

- `game/data/audio_voice_cues.json` e `emotes_cenas.json` procuram a frase exata. Se a fala muda e eles não, a reação ou o som some. O teste precisa comparar os dois com o roteiro.
- `game/tests/compatibilidade_continuidade.rpy:106, 113` espera o texto antigo de `s03.rpy:62`.
- Cada fala traduzida mantém o ID antigo, com `id`.
- `16_campeonato.rpy` repete cinco falas em `_()`; `encontros_semana7.rpy:278, 284` e `co_ensaio.rpy:138, 420` também andam em par.
