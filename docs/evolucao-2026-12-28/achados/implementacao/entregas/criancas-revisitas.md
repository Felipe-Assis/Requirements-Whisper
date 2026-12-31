# Corre, Tampa!

Proposta de quatro reencontros com Yasmin e Samuel no largo. J17, 31/12/2026. Para leitura do dono. O jogo continua como está.

**Hoje dá para conhecer a Yasmin na semana 3 e o Samuel na 4.** A sala pode começar até a 8. O largo vem na semana seguinte ou mais tarde. O mural, a partir da semana seguinte ao largo, pode aparecer já na 5. A semana 8 permite fazer as etapas que faltam no mesmo dia, se ainda houver horário. Hoje, depois do largo, a dupla tem uma conversa de passeio sobre os dez pontos do Pingo. O jogo de chão ainda não muda entre passeios.

**Na proposta, dá pra voltar a partir da semana 5.** Você pula, bate palma e escolhe como contar. Quando uma tampinha para na linha, é você quem decide se foi gol. Se voltar pra ver o Samuel chutar, a mesma regra vale pra ele. No fim de cada brincadeira, um dos dois te desafia. E se você contar que bateu seu recorde, o Samuel lembra até quanto era.

## Quando ir

| Semana da sala | Largo do favor mais cedo | Mural mais cedo | Semana 5 | Semana 6 | Semana 7 | Semana 8 |
|---|---|---|---|---|---|---|
| 3 | 4 | 5 | Volta 1 | Volta 2 | Volta 3 | Volta 4 |
| 4 | 5 | 6 | — | Volta 1 | Volta 2 | Volta 4 |
| 5 | 6 | 7 | — | — | Volta 1 | Volta 4 |
| 6 | 7 | 8 | — | — | — | Volta 1 |
| 7 | 8 | 8 | — | — | — | Volta 1 no mesmo dia |
| 8 | 8 | 8 | — | — | — | Volta 1 no mesmo dia |

A tabela supõe que a pessoa foi sempre que pôde. Vale a semana em que **terminou o largo**, mesmo se tiver interrompido a partida. A primeira volta abre em `min(semana_do_retorno + 1, 8)`. Se o favor chegar ao largo na 8, a despedida da avó continua fechando a missão. Ainda cabe uma brincadeira em outro passeio do mesmo dia, se houver horário. Os dois aproveitam o papel que sobrou.

Até a semana 7, a história segue de onde parou. **Na semana 8, quem já brincou pelo menos uma vez vai direto à volta 4. Quem nunca brincou vê a 1.** Se você fizer a 1 na semana 5, pular a 6 e voltar na 7, verá a 2 e depois a 4. A última começa com o nome do jogo no chão. Sem a volta 3, passa direto ao teste da menina. Nenhuma escolha é feita por você. Dá pra escolher qualquer um dos três desafios mesmo numa visita única.

### O que aparece no mapa

- Ao concluir o largo, informar na ficha do local “Brincadeira no passeio livre a partir da semana [semana]. Uma por semana, até a 8ª, de dia e com Aline.” Se o retorno cair na 8, trocar por “Hoje ainda cabe uma brincadeira se sobrar o passeio do largo antes das 19h.”
- No cartão da ação, mostrar “Brincar no largo · [título da volta]”. Antes de gastar o passeio, avisar “Só dá pra passear aqui uma vez por semana. Na semana 8, quem já brincou vai direto a Corre, Tampa!”. Na 8, mostrar “Último passeio do estágio. Hoje só cabe esta brincadeira.” Se já passou por lá, dizer “O passeio desta semana já foi usado.” Na falta de tempo, manter o motivo e o custo com deslocamento.
- Se ainda faltar a missão ou o convite tiver sido recusado, conservar o passeio comum, inclusive birosca e visitantes. Não mostrar contador, lembrete, contato ou encontro com as crianças.

### Uma ida, sem disputar o lugar do visitante

1. Usar a ação `visita_publica` de `favor_ladeira_largo`, 15 minutos no relógio mais trajeto, sem energia extra. Atravessar a porta ou abrir o mapa não dispara fala. Respeitar `FAVORES_BLOCOS`, o registro semanal do passeio e o horário real depois do deslocamento. Das 6h às 18h59 há luz. A partir das 19h, só o passeio sem crianças. A exceção de horário da missão não se estende às voltas.
2. Manter as duas observações da rua. Se `ladeira_visitante()` retornar alguém, tocar primeiro o encontro inteiro, registrar e limpar o plano. Edson na 4 até 15h30 inclusive, Seu Ademar na 5, Rafa na 6 e Rayane na 7, sempre respeitando agenda e encontros anteriores. Conservar o saco de salgado do Rafa na semana seguinte. Só então oferecer a brincadeira. O atual `elif` excluiria a dupla da mesma ida. O visitante pode continuar custando seus próprios segundos de leitura.
3. Conferir Aline antes de oferecer e de entrar, inclusive para L141. **O mural aberto deixa Aline livre para o largo.** Dá pra brincar antes de ler o bilhete. O mural continua disponível, sem custo de atividade e sem leitura automática. Só para este encontro, desconsiderar a etapa aberta `robo:continuidade` ao reunir as ocupações de Aline em `favor_convivencia_ocupados` (que chega a `ladeira_ocupados`) e em `favor_locais`. Aplicar a mesma regra em `ladeira_pombo_pode()`. Filtrar a origem antes de juntar os compromissos, pois a agenda pode reservar Aline mesmo com o mural aberto. Nesse caso, avisar antes do passeio “Aline está ocupada. Neste passeio não vai ter brincadeira.”
4. Usar `favor_robo_turno` desde a primeira fala com criança, com Aline visível ao pé da escada e presente nos cortes para o chão. `foto_restricao="pedido"` com escopo dinâmico até sair. Não disponibilizar foto, perfil, Papo, tabela, conta, convite digital ou recado por terceiros. Ninguém entrega o telefone a uma criança. Quem joga escolhe em voz alta se quer dizer o próprio recorde.
5. Se a conversa antiga do Pingo estiver disponível, L141 abre o encontro uma vez. D06 conta a história e ocupa o lugar do desafio dessa ida. Depois, se houver volta, E01 oferece brincar. D08 só aparece se houver volta, entra nela diretamente e deixa escolher um desafio no fim. D07 sai como antes. A opção de D06 leva a indicação “em vez de outro desafio hoje”. Preservar `ladeira_pombo_falado` depois de qualquer resposta a L141. Sem o gancho do Pingo, ir direto a E01. Se não houver visitante, gancho nem volta, manter a birosca.
6. E04 ou D07 gasta só o passeio normal. Não avança a sequência. Quem termina uma volta pode dizer D04 ou recusar qualquer desafio sem perder o que fez no chão. Sem novidade naquela semana, sem cobrança na seguinte. Depois da quarta, ficam as visitas normais e a história do Pingo caso ainda esteja disponível.

## Quatro voltas no chão

| Volta | Primeira semana | Leitura estimada | O que muda no chão | Um desenho por escolha | Estado e prova decisiva |
|---|---:|---:|---|---|---|
| 1 · Três de quê? | 5 | 66–80 s | Um pulo e três palmas viram três pares de pulo e palma. | Uma fileira de três casas de contagem. | `conta` = tampas ou bolas. Conferir 1+3 antes, três pares depois e a contagem do Samuel em V222. |
| 2 · Foi gol? | 6 | 73–90 s | A tampa para na linha. Você decide o gol e o que fica no placar quando a bola cai. | Um gol com a tampa na linha e um placar. | `gol` = toca ou inteira, `placar` = pontos ou seguidas. Conferir 3 ou 2 no gol e as quatro combinações de falas na volta 3. |
| 3 · Os dois de uma vez | 7 | 70–90 s | Samuel chuta sob a mesma regra. Duas tampas batem. Você abre passagem e testa a água no pombo. | Uma pista no cruzamento e uma tampa com bico de giz. | `pista` = recuo ou dupla, `pombo` = tirar ou perto. Conferir a passagem e as quatro combinações de lembranças na volta 4. |
| 4 · Corre, Tampa! | 8 | 62–89 s | Uma menina lê TROCA e leva sua tampa. Você decide a regra. Ela testa a emenda sem ajuda. | Uma estrela com TROCA. | `troca` = peças ou lugares. Conferir a entrada com e sem volta 3, o segundo teste e a lembrança no epílogo. |

Tempo de leitura estimado a 165 palavras por minuto, mais 2,5 segundos por escolha. Contam a entrada, a resposta escolhida, a cena e até um desafio. Estimativas arredondadas ao segundo. Os gestos acompanham as caixas e não bloqueiam o avanço. Sem cronômetro. O tempo de quem para pra pensar ou ouvir uma futura gravação pode variar. O cálculo não inclui o visitante nem as duas observações que o passeio já tem.

### Como encenar

Aline fica ao pé da escada. Alternar as poses `giz`, `apontando`, `teimando` e `thinking` da Yasmin com `tampinha`, `locutor`, `discutindo` e `rindo` do Samuel. Nos detalhes, usar `ladeira_rente` sem Pingo. Para a vista de cima, reaproveitar `robo_largo` e as tampas da missão. Preservar `robo_estado`.

**Seis desenhos ao todo, um por escolha no chão.** Cada par de respostas usa o mesmo desenho da tabela. A narração conta o que mudou, inclusive os cartões, as marcas do placar, a gota, a troca e o tênis da menina. Nenhum desses detalhes pede um quadro extra. A menina fica fora do plano.

Reaproveitar o som da tampinha e do giz. “Bate palma”, “Toc!” e o placar permanecem legíveis sem áudio. Com leitura de tela, ler as instruções junto da jogada. Preservar foco, texto maior, preferência de movimento e os planos de dia e de luz dourada.

## Os desafios no largo

**Samuel desafia nas voltas 1 e 3. Yasmin, nas voltas 2 e 4.** A pessoa escolhe o jogo pelo nome ou para ali. As metas usam o segundo corte acima de zero em `NIV` de cada jogo. A dupla escolhe o alvo sem dizer que é seu recorde. Vale um recorde anterior. Quem quiser pode jogar depois por conta própria e contar em outra visita. A conversa toda acontece no largo, com Aline e o telefone guardado.

| Jogo e semana de estreia | O que vale na partida | Número que entra na conversa | Meta |
|---|---|---|---:|
| Cabe Mais Um · 3 | Soltar e empilhar louça. Encaixar centro com centro em sequência rende mais. | `jogos.recorde("louca")`, melhor pontuação. Rodadas também podem subir o nível, mas não substituem pontos. | 450 |
| Frescobol · 4 | A dupla mantém a bola no ar. Bater no meio vale mais. A queda zera a sequência e preserva os pontos. | `jogos.recorde("frescobol")`, máximo dos pontos das duplas. Cada chave `frescobol:<contato>` guarda os máximos de pontos e de seguidas separadamente. | 600 |
| Xô, Pombo! · 5 | Borrifar água para proteger a mesa. Um pombo comum atingido sai. Se levava algo, devolve. | `jogos.recorde("pombo")`, melhor pontuação. O Pingo tem 10 numa linha própria se Bento estiver nos contatos. | 900 |

Só listar jogos de `jogos.lista()`. O menu indica “Vale alcançar ou passar da meta com o seu recorde.” Ao escolher contar, ler o valor uma vez. `None` cobre quem nunca jogou ou saiu antes de terminar a primeira partida. Zero é placar real. Exatamente a meta já vale. Ambos os modos contam. Substituir `[pontos]` pelo inteiro da partida salva. As recusas não usam o placar na resposta. Não usar `jogos_ultima`, nível, altura, sequência ou recorde de outra pessoa. Nenhum desafio altera o recorde, muda amizade, dá prêmio, destrava história ou exige revanche.

**Samuel só comenta a melhora.** Depois que você diz o número, ele compara com o último que ouviu de você **naquele jogo**. Se você contou 310 no Cabe Mais Um, pulou uma semana e voltou com 430, ainda faltam 20 pra meta, mas ele se lembra. “Peraí, da outra vez era 310! Tu treinou escondido!” A fala D11 entra uma vez antes da reação normal ao resultado. Sem número anterior, no empate ou abaixo do anterior, segue só a reação normal.

No Frescobol, V216 conserva o total e V217 acrescenta um contador que pode zerar. No Xô, Pombo!, V320 explica o efeito da água e V321 explica como o jogo decide o acerto. A caixa de giz representa o limite do pombo comum. A gota cai logo dentro da borda. O Síndico com guarda-chuva tem regra própria e fica fora desse exemplo.

### Estado e verificação para uma futura implementação

Guardar uma lista em `favor_escolher("robo", "voltas_largo", histórico)`. Histórico ausente vale lista vazia. Preservar o estado antigo do Pingo. No fim de cada volta concluída, salvar uma cópia nova da lista com uma única entrada a mais, mesmo que a pessoa dispense o desafio.

| Campo | Quando gravar | Como usar |
|---|---|---|
| `semana` e `volta` | Sempre que terminar uma volta. | Ler `favor_estado("robo")["semanas"].get("retorno")`. Sem retorno concluído, sem volta. Respeitar a abertura e uma por semana. Até a 7, avançar uma posição. Na 8, histórico vazio dá 1, histórico com uma ou mais voltas dá 4. Encerrar após a 4. |
| Escolhas da tabela das voltas | Só as da cena jogada. | Buscar pela volta gravada. Um histórico com 1 e 4 tem duas entradas. Não preencher 2 e 3. |
| `jogo` e `pontos` | Juntos, só ao dizer o número em B04, B07, F04, F07, P05 ou P08. Guardar a chave do jogo e o inteiro, inclusive zero. | Antes de gravar, procurar de trás para frente a última entrada com o mesmo jogo e pontos ditos. Usar esse valor em `[antes]` apenas se `[pontos]` for maior. Outro jogo, recusa, D06 e falta de recorde preservam as lembranças anteriores. |

| Teste proposto | Resultado esperado |
|---|---|
| Sala nas semanas 3 a 8, retorno interrompido e semana pulada | Conferir cada linha da tabela pelo término real do largo. Cobrir 1→4, 1→2→4, 1→2→3→4 e primeira volta na 8. Sem retorno ou com favor recusado, passeio comum. |
| Aberturas e escolhas | V222 após qualquer contagem. Cruzar V327/V328 com V329/V330. Na 8 com histórico, abrir sempre com V423. Só com a 3, cruzar V401/V402, V424 e V403/V404. Sem a 3, ir a V405. |
| Mural aberto, lido ou ainda indisponível | Aline pode acompanhar inclusive L141. O bilhete permanece como estava. Acrescentar um compromisso simultâneo ao mural aberto e confirmar que a dupla não aparece. |
| Trajeto, limite de tempo, 18h59 e 19h, passeio usado | Avisar antes de pagar. Só a chegada de dia permite brincar. Conferir a ação livre antes do gasto, sem repetir essa verificação depois de pagar. E04 e D07 consomem o passeio, sem avançar a história. |
| Com e sem visitante, Rafa e o salgado | Cada encontro ocorre uma vez. Visitante primeiro. Preservar o salgado da semana seguinte. |
| Pingo visível, sem Bento, conversa já feita e recordes 9, 10 e 11 | Conferir L141 e as três saídas. D06 substitui o desafio, D07 encerra e D08 aceita a volta. D06 não grava pontos nem dispara D11. |
| Autor do desafio e menu | D09 nas voltas 1 e 3, D10 nas 2 e 4, exceto com D06. Só nomes de jogos disponíveis e D04. Recusar antes ou depois de escolher o jogo preserva a volta. |
| Pontos nos dois modos | Testar `None`, zero e recusa nos três jogos. Comparar 449/450/451, 599/600/601 e 899/900/901. A igualdade já vence. No Frescobol, separar a dupla de mais pontos da que tem mais seguidas. |
| Lembrança de Samuel | Sem D11 na primeira vez, em empate, queda ou jogo diferente sem número anterior. De 0 a 1, de 449 a 450 ou de 600 a 610, uma D11 com o valor anterior. Intercalar outro jogo, uma semana pulada ou uma recusa e conferir o último número dito no mesmo jogo. |
| Salvar no menu e no desafio, carregar, voltar e mudar a escolha | Uma entrada só com a resposta final. A câmera continua fechada. Restaurar a restrição anterior ao sair por qualquer caminho. Nenhuma criança em contatos, Papo, tabela ou agenda. |
| Epílogo e registros | Preservar recordes, amizade e condições de final. Em `favor_historia_recordacao("robo")`, manter a lembrança original até concluir a 4. Depois usar Z01 ou Z02 conforme a troca, inclusive no percurso 1→4. |

**Fontes locais** · Base de leitura `8b0fe67d`. Horários e acesso em `game/data/favores_historias.rpy` 126–129, `game/logic/favores_mundo.rpy` 104–132 e 664–702, `game/logic/state_time.rpy` 29–33 e `game/logic/intermissao.rpy` 316–339. Passeio em `game/data/cidade_aberta.rpy`, `game/data/ladeira.rpy`, `game/logic/ladeira.rpy`, `game/logic/convivencia.rpy`, `game/logic/favores.rpy` e `game/story/interiores/ladeira.rpy`. Jogos em `game/data/joguinhos.rpy` e, dentro de `game/scripts/mechanics/`, `joguinhos.rpy` 101–106 e 606–624, `cabe_mais_um.rpy` 12 e 88–134, `frescobol.rpy` 10–13 e 101–132, `xo_pombo.rpy` 10–11 e 188–222. Testes de partida para ampliar em `game/tests/evo_ladeira.rpy` e `game/tests/evo_robo.rpy`.

## Roteiro completo

As linhas de “Escolha” são alternativas de quem joga. “Você” é a resposta que traz o número salvo ou a falta dele. Cada trecho traz a condição de entrada. As marcas na coluna de voz são opcionais para gravação. Onde aparecer “Hahaha!”, substituir por `[riso]` só na gravação. Sem marcar duas vezes a mesma risada.

### Entrada e história do Pingo

No passeio livre, depois do visitante, se houver. Só se ladeira_pombo_pode(). Aline já está no pé da escada.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| L141 | Samuel | Olha quem tá aí! Hoje o robô não trabalha? |  |
| D06 | Escolha | O Pingo fez dez pontos no jogo do pombo. |  |

Só com volta disponível no menu de L141. Aceita direto, sem outro convite.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| D08 | Escolha | Vim brincar. Cadê as tampinhas? |  |

Outra opção do menu de L141, com ou sem volta.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| D07 | Escolha | Hoje eu só tô de passagem. |  |

D06 · resposta à notícia. Também vale se não houver volta nova.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| L145 | Samuel | Ahn? De pata? Vale jogar de pata? |  |
| L146 | Yasmin | Vale, ué! Ele só tem pata. |  |

D06 · abaixo dos 10 do Pingo

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| L149 | Samuel | E tu fez quanto? Peraí… Hahaha! Tu perdeu pro Pingo? | [riso] no lugar de “Hahaha!”. |

D06 · 10 ou mais, incluindo empate

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| L151 | Samuel | Ih, vou contar pra ele! Ele vai querer revanche. |  |

D07 · passa sem contar. Encerrar.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| L153 | Aline | Passa aí. O xis tá sempre no mesmo lugar. |  |

Com volta disponível, se não houve L141 ou depois de D06. D08 já aceita e vai direto à volta. Aline está no pé da escada.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| E01 | Narração | Aline prende a folha com o pé. |  |
| E02 | Aline | Quer brincar? Eu seguro aqui. |  |
| E03 | Escolha | Vou brincar. |  |
| E04 | Escolha | Hoje eu só vim dar uma volta. |  |

E04. Encerrar sem avançar a sequência. O passeio da semana já conta.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| E05 | Aline | Tá bom. Dá licença só um pouquinho que eu vou trocar de pé. |  |

### 1 · Três de quê?

E03 ou D08. Primeira volta, mesmo na semana 8 se o histórico estiver vazio.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V101 | Yasmin | Acabou o papel. Aline, eu posso escrever atrás da tua lista? |  |
| V102 | Aline | Na lista de presença? Nem pensar. |  |
| V103 | Samuel | Faz igual no robô, põe um três aí. |  |
| V104 | Narração | PULA • BATE PALMA ×3. Você pula uma vez e bate três palmas. |  |
| V105 | Yasmin | Hahaha! Cadê os outros dois pulos? | [riso] no lugar de “Hahaha!”. Ela tenta contar de novo. |
| V106 | Samuel | Um pulo só tá ótimo. Eu já tô cansado. | [baixo] [suspiro] antes de “Eu já tô cansado”. |
| V107 | Yasmin | Peraí, o três é pra isso aqui tudo, ó. |  |
| V108 | Narração | Yasmin cerca PULA e BATE PALMA juntos. Escreve 3 VEZES. |  |
| V109 | Samuel | De novo! Mas conta direito, que eu me perco. |  |

Escolha da contagem. Uma das duas.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V110 | Escolha | A cada palma eu viro uma tampinha. |  |
| V111 | Escolha | Faz três bolinhas. Eu risco uma por vez. |  |

V110 · tampas

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V112 | Narração | A cada pulo e palma, você vira uma das três tampinhas. |  |
| V113 | Samuel | Peraí, essa aqui já tava virada… Mentira, tava não. | Segurar o riso até desmentir. |

V111 · bolas

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V114 | Narração | Você pula, bate palma e risca uma bolinha. Três vezes. |  |
| V115 | Samuel | Acabou! Me dá o giz, me dá, que eu vou fazer mais três. |  |

Depois de V113 ou V115. Samuel pega impulso.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V116 | Yasmin | Agora é tu, Samuca! Pula alto, hein! | Puxa a torcida. |
| V117 | Narração | Três palmas bem altas. O tênis mal sai do chão. |  |

### 2 · Foi gol?

Se V110. Abrir com as três tampas, antes do gol.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V201 | Narração | A cada chute, Samuel vira uma das três tampinhas. |  |

Se V111. Abrir com a fileira de círculos, antes do gol.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V202 | Narração | A cada chute, Samuel risca uma das três bolinhas. |  |

Depois de V201 ou V202, antes do último chute.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V222 | Samuel | Um, dois… falta um! Viu? Agora eu não me perco. |  |

Último chute. A tampa 1 para na linha da frente do gol.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V203 | Samuel | Último chute da Yasmin… é goool! | Estica uma vez. O grito morre quando ele vê a linha. |
| V204 | Yasmin | Espera, não apaga! Deixa eu ver de pertinho. |  |
| V205 | Narração | Samuel já risca o terceiro ponto. Metade da tampa ficou de fora. |  |
| V206 | Samuel | Pô, eu te dei o gol e tu tá reclamando? |  |
| V207 | Yasmin | É que daqui a pouco é tu que vai chutar, né? |  |
| V208 | Samuel | E aí, valeu ou não valeu? | Olha pro pé da pessoa, esperando que chegue perto. |

Escolha do gol. Você confere de cima.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V209 | Escolha | Encostou, é gol. Deixa o risco. |  |
| V210 | Escolha | Só se entrar inteira. Me dá o giz. |  |

V209 · toca

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V211 | Narração | Você engrossa a linha. Yasmin escreve ENCOSTOU, VALE. Fica 3. |  |
| V212 | Yasmin | Tá! Mas tira esse pezão daí que eu vou treinar. Hahaha! | [riso] no lugar de “Hahaha!”. |

V210 · inteira

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V213 | Narração | Você apaga um risco. Yasmin escreve SÓ SE ENTRAR TODA. Fica 2. |  |
| V214 | Samuel | Ih, voltou pra dois… Pô, eu já tinha gritado! |  |

Depois de V212 ou V214. Samuel está com o giz. Você amassa um papel pra fazer a bola.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V215 | Samuel | Se eu fizer um Frescobol, quando a bola cair eu mando apagar tudo? |  |

Escolha do que mostrar. As duas respostas valem no Frescobol.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V216 | Escolha | Os pontos ficam. Guarda esse total. |  |
| V217 | Escolha | Zera só as seguidas. Faz outra conta. |  |

V216 · pontos

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V218 | Samuel | Ainda bem. Imagina perder tudo por causa de uma bolinha. | [baixo] aliviado. |
| V219 | Narração | Você solta a bola de papel. Samuel cobre os pontos com as mãos. |  |

V217 · seguidas

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V220 | Yasmin | Eu escrevo “seguidas”. Sai daí com esse cotovelo, Samuca. |  |
| V221 | Narração | SEGUIDAS mal cabe. Você solta a bola. Só essa linha volta a zero. |  |

### 3 · Os dois de uma vez

Se V209. A linha grossa volta no mesmo lugar.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V301 | Narração | Raspou na linha grossa. Samuel comemora. |  |
| V327 | Samuel | Encostou, vale! Tá escrito! |  |

Se V210. A regra de entrar inteira volta no mesmo lugar.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V302 | Narração | Na risca. Samuel apaga o ponto. |  |
| V328 | Samuel | Pô… tem que entrar toda. Tá escrito, né. |  |

Se V216, depois de V327 ou V328.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V303 | Narração | Duas mãos marcadas em volta do placar. |  |
| V329 | Samuel | Ninguém encosta nos meus pontos! |  |

Se V217, depois de V327 ou V328. A bola de papel cai na sétima troca já contada.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V304 | Narração | A bola cai. SEGUIDAS zera. |  |
| V330 | Samuel | Zerou de novo? Eu tava com sete! |  |

A nova pista. Duas tampas com setas opostas, a uma casa do mesmo quadrado.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V305 | Yasmin | Tu vai com o um? Ele só quer o dois. |  |
| V306 | Samuel | O dois é mais rápido. |  |
| V307 | Yasmin | Ué, era o um até tu trocar os números. |  |
| V308 | Narração | Dois petelecos. Mesma casa. Toc! |  |
| V309 | Samuel | Hahaha! Bateu! De novo, de novo! | [riso] no lugar de “Hahaha!”. |
| V310 | Yasmin | Pera, se for junto vai bater de novo. |  |

Escolha da passagem. Você move a sua tampa primeiro.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V311 | Escolha | Eu encosto aqui. Pode passar. |  |
| V312 | Escolha | Me dá o giz. Vou abrir outra pista. |  |

V311 · recuo

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V313 | Narração | O um encosta. O dois passa. |  |
| V314 | Samuel | Licença, licença, tá passando o expresso número dois! | Imita o motorista pela janela. |
| V315 | Yasmin | Vou marcar a vaga com uma seta. |  |

V312 · dupla

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V316 | Narração | Em duas faixas, passam raspando. |  |
| V317 | Yasmin | Hummm… cabe meu dedo aí? Faz mais larguinha. |  |
| V318 | Samuel | Pronto. Agora passa até a mão da Aline. |  |

Depois da passagem. Yasmin vira uma tampa de cabeça pra baixo e faz o bico com o giz.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V319 | Yasmin | No jogo do pão, quem ensina o pombo a fugir da água? |  |

Escolha do que demonstrar em Xô, Pombo! As duas falas tratam do pombo comum.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V320 | Escolha | Ninguém. Quem fez o jogo escreveu: molhou, some. |  |
| V321 | Escolha | Tem uma caixa em volta dele. A gota entrou, valeu. |  |

V320 · tirar

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V322 | Yasmin | Então deixa eu ser a água. Xô! | Começa concentrada, o “Xô” escapa alto. |
| V323 | Narração | Yasmin encosta o giz no pombo. Samuel tira a tampa. |  |

V321 · perto

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V324 | Samuel | Passou raspando no bico. Valeu? |  |
| V325 | Narração | Gota dentro do retângulo. Samuel tira a tampa. |  |
| V326 | Yasmin | Aaah, pega até aqui do ladinho! | [baixo] em “aqui do ladinho”. |

### 4 · Corre, Tampa!

Semana 8, com pelo menos uma volta anterior. Sem volta 3, seguir direto a V405.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V423 | Narração | CORRE, TAMPA! O nome ocupa metade do chão. |  |

Só se houve V311 na volta 3.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V401 | Narração | Na pista, a vaga com a seta da Yasmin. |  |

Só se houve V312 na volta 3.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V402 | Narração | Agora cabe uma mão inteira em cada faixa. |  |

Depois de V401 ou V402.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V424 | Yasmin | Ninguém bate mais. Pode vir os dois! |  |

Só se houve V320 na volta 3.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V403 | Narração | Num canto, um pombo voando e a marca da tampa. |  |

Só se houve V321 na volta 3.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V404 | Narração | O pombo no canto da folha ainda tem a caixinha de giz. |  |

Depois de V403 ou V404, ou direto de V423 se pulou a volta 3. Aline acompanha o teste da menina.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V405 | Aline | Tem mais uma pessoa aqui. Posso dar a folha? |  |
| V406 | Yasmin | Pode, mas não fala como é. Samuca, tu também não. |  |
| V407 | Samuel | Eu nem abri a boca. | [baixo] já quase narrando. |
| V408 | Narração | Na estrela, uma menina lê TROCA. Te dá a tampinha dela e pega a sua. |  |
| V409 | Yasmin | Ué, cadê a tua? |  |
| V410 | Samuel | Hahaha! Ela levou a tua! | [riso] no lugar de “Hahaha!”. Olha primeiro pra Yasmin. |
| V411 | Yasmin | Nãão, era pra trocar de lugar! Ué… mas ficou bom. | [baixo] em “mas ficou bom”. |

Escolha do que vale na estrela. Você propõe e a menina testa de novo.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V412 | Escolha | Gostei. Vamos trocar as tampinhas. |  |
| V413 | Escolha | A gente troca de lugar. Eu levanto primeiro. |  |

V412 · peças

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V414 | Narração | TROQUEM AS TAMPINHAS. Ela lê e vocês destrocam. |  |
| V415 | Samuel | E lá vai a minha favorita… Pô, me empresta essa depois? | A narração acaba em pedido. |
| V416 | Yasmin | Tu falou que tanto fazia. |  |

V413 · lugares

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V417 | Narração | TROQUEM DE LUGAR. Vocês levantam. As tampas ficam. |  |
| V418 | Yasmin | Senta aqui, ó. Ainda tá quentinho. |  |
| V419 | Samuel | Ih, agora eu vou narrar lá do outro lado. |  |

Nas duas saídas a menina pede outra partida com um gesto.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| V420 | Aline | Posso soltar a folha? |  |
| V421 | Narração | A menina prende a folha com o próprio tênis. |  |
| V422 | Yasmin | Deixa eu ir uma vez? Eu ainda nem joguei! |  |

### Desafio presencial à escolha

Fim das voltas 1 e 3, sem D06. Aline continua junto.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| D09 | Samuel | Ei, tu joga no celular? Fala um aí que eu te desafio! |  |

Fim das voltas 2 e 4, sem D06. Aline continua junto.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| D10 | Yasmin | Agora quem desafia sou eu! Qual vai ser? |  |

Depois de D09 ou D10. Um jogo disponível ou D04. O telefone fica guardado.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| D01 | Escolha | Cabe Mais Um |  |
| D02 | Escolha | Frescobol |  |
| D03 | Escolha | Xô, Pombo! |  |
| D04 | Escolha | Vou parar por aqui. |  |

D04. Fim, sem consulta.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| D05 | Aline | Até mais. Deixa o giz aqui? |  |

D01 · Cabe Mais Um

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| B01 | Yasmin | Aquele da louça? Hummm… quatrocentos e cinquenta. Duvido! |  |
| B02 | Escolha | Vou contar meu recorde. |  |
| B03 | Escolha | Hoje eu guardo segredo. |  |

B02 · 450 ou mais

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| B04 | Você | Fiz [pontos] no Cabe Mais Um. |  |
| B05 | Yasmin | Aaah, conseguiu! Empilha uma aqui pra eu ver? |  |
| B06 | Narração | Você põe uma tampa bem no meio da outra. |  |

B02 · de 0 a 449

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| B07 | Você | Meu melhor foi [pontos]. |  |
| B08 | Yasmin | Hahaha! A minha vó empilha mais que isso! | [riso] no lugar de “Hahaha!”. |

B02 · sem partida terminada

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| B09 | Você | Ainda não tenho recorde. |  |
| B10 | Yasmin | Então segura aqui a de baixo que eu vou tentar botar mais uma. |  |

B03 · sem contar

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| B11 | Yasmin | Tá bom. Samuca, me dá a outra tampa? |  |

D02 · Frescobol

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| F01 | Samuel | Seiscentos, tu e tua dupla. Valendo! |  |
| F02 | Escolha | Vou contar meu recorde de dupla. |  |
| F03 | Escolha | Dessa vez eu passo. |  |

F02 · 600 ou mais

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| F04 | Você | Nossa melhor pontuação foi [pontos]. |  |
| F05 | Samuel | E a torcida vai à loucura! | Começa alto e imita a torcida de longe. |
| F06 | Narração | Aline e Yasmin batem palma. |  |

F02 · de 0 a 599

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| F07 | Você | O máximo que a gente fez foi [pontos]. |  |
| F08 | Samuel | Pô, já tava com a mão pra cima pra comemorar. |  |

F02 · sem partida terminada

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| F09 | Você | Ainda não tenho recorde de dupla. |  |
| F10 | Samuel | Quer ver como eu faço o barulho da raquete? Poc, poc! | [baixo] na segunda batida, do outro lado. |

F03 · sem contar

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| F11 | Samuel | Beleza. Acabou a transmissão. | [baixo] como se desligasse o microfone. |

D03 · Xô, Pombo!

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| P01 | Yasmin | Novecentos! Mas fala a verdade, hein! |  |
| P02 | Samuel | Eu faço o pombo. Pru, pru! | O segundo “pru” quase vira risada. |
| P03 | Escolha | Vou contar meu recorde. |  |
| P04 | Escolha | Vou ficar só com a imitação. |  |

P03 · 900 ou mais

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| P05 | Você | Fiz [pontos]. |  |
| P06 | Samuel | Ih, perdi! | [baixo] “perdi” sai na voz do pombo. |
| P07 | Yasmin | Hahaha! Faz de novo, Samuca! | [riso] no lugar de “Hahaha!”. |

P03 · de 0 a 899

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| P08 | Você | Meu recorde é [pontos]. |  |
| P09 | Samuel | Então esse pedacinho de pão é meu. Pru! | [baixo] reivindica o pão de mentira. |

P03 · sem partida terminada

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| P10 | Você | Ainda não tenho recorde nesse. |  |
| P11 | Yasmin | Quer ser o pombo também? Eu faço o xô. |  |

P04 · sem contar

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| P12 | Samuel | Pru. | [baixo] quase sem abrir a boca. |

Logo após B04, B07, F04, F07, P05 ou P08, só se [pontos] superar o último número dito nesse jogo. Retomar a resposta da dupla.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| D11 | Samuel | Peraí, da outra vez era [antes]! Tu treinou escondido! |  |

### Fecho no epílogo

Epílogo, só se V412. Frase de lembrança do favor.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| Z01 | Narração | No jogo da Yasmin e do Samuel, é só cair na estrela que as tampinhas trocam de mão. |  |

Epílogo, só se V413. Frase de lembrança do favor.

| ID | Quem | Fala ou escolha | Voz |
|---|---|---|---|
| Z02 | Narração | No jogo da Yasmin e do Samuel, quem cai na estrela muda de lugar e deixa a tampinha onde estava. |  |
