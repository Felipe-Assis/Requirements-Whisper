# A direção nova das falas

Em 31/12 o dono ouviu a entrevista da Bia gravada em lote e achou a expressão pior que a das amostras aprovadas. As falas dos lotes abaixo foram dirigidas de novo, lendo a cena de cada uma. Nada foi gravado. O lote do robô ficou como estava, porque a coordenação dirige a Yasmin e o Samuel.

## Antes e depois

Trecho é o pedaço da fala que leva uma emoção. "Sem emoção" é o que ia como `neutral`.

| Lote | Falas | Trechos antes | Sem emoção antes | Trechos agora | Sem emoção agora |
|---|---|---|---|---|---|
| `entrevista-bia` | 52 | 72 | 49 (68%) | 109 | 0 (0%) |
| `entrevista-doutoras` | 40 | 59 | 39 (66%) | 91 | 0 (0%) |
| `entrevista-doutoras-espera` | 15 | 23 | 14 (61%) | 28 | 0 (0%) |
| `ligacao-incidente` | 50 | 62 | 47 (76%) | 103 | 0 (0%) |
| `ligacao-incidente-espera` | 7 | 9 | 7 (78%) | 13 | 0 (0%) |
| `apresentacao-saude` | 40 | 61 | 29 (48%) | 71 | 0 (0%) |
| `apresentacao-startup` | 39 | 64 | 36 (56%) | 81 | 0 (0%) |
| `apresentacao-corporativo` | 31 | 43 | 26 (60%) | 57 | 0 (0%) |
| `apresentacao-todas` | 9 | 14 | 8 (57%) | 14 | 0 (0%) |
| `presenca-favores` | 98 | 163 | 92 (56%) | 198 | 0 (0%) |
| `presenca-cidade` | 54 | 71 | 55 (77%) | 107 | 0 (0%) |
| `presenca-trabalho` | 51 | 74 | 48 (65%) | 93 | 1 (1,1%) |
| `retomada` | 25 | 31 | 25 (81%) | 51 | 0 (0%) |
| `papo` | 3 | 3 | 3 (100%) | 6 | 0 (0%) |
| `papo-vo-espera` | 13 | 22 | 14 (64%) | 40 | 0 (0%) |
| **Total** | 527 | 771 | 492 (64%) | 1062 | 1 (0,1%) |

O único trecho sem emoção é a Dona Célia lendo em voz alta a pergunta do questionário. A fala leva `"leitura": true`. Sem isso, o `gera.py` e o `tools/voz_cena.py` recusam o lote.

Em 105 falas escrevi `!!` ou `??` na frase em que a pessoa carrega mais. O grito fica por conta do `fala.py`, no máximo um por fala.

As doze falas que a coordenação dirigiu para a cena de prova entraram iguais ao modelo. Por isso há um trecho da entrevista da Bia com animação em cinco falas seguidas, que não mudei.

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

**Nara**, `favor_historia_portfolio_36186680`

- Antes: (sem emoção) Eu também faço essas historinhas aqui. Só que, quando mostro, eu falo baixinho. Até na página. / (carinho) Me ajuda uns quarenta e cinco minutos? / (sem emoção) Depois eu fecho a banca.
- Agora: (carinho) [baixo] Eu também faço essas historinhas aqui. / (vergonha) [baixo] Só que quando mostro eu falo baixinho. Até na página! / (medo) Me ajuda uns quarenta e cinco minutos? / (satisfação) Depois eu fecho a banca.

**Sérgio**, `favor_historia_catalogo_c001376d`

- Antes: (sem emoção) Ih, isso fui eu. Escrevi com saudade da propaganda.
- Agora: (vergonha) Ih! Isso fui eu! / (saudade) Escrevi com saudade da propaganda.

**Rosângela**, `convivencia_rosangela_praca_3dfead6c`

- Antes: (sem emoção) Minha irmã gravou uma fita pra mim com esse disco. Bem no meio da minha música preferida, entrou a voz dela pedindo pra virar o lado.
- Agora: (saudade) Minha irmã gravou uma fita pra mim com esse disco. / (graça) Bem no meio da minha música preferida entrou a voz dela pedindo pra virar o lado!!

**Rayane**, `ladeira_encontro_st_npc_rayane_49382e26`

- Antes: (sem emoção) Subi sem parar até aqui. Agora eu paro o quanto eu quiser.
- Agora: (orgulho) Subi sem parar até aqui!! / (alívio) Agora eu paro o quanto eu quiser!

## Falas em que a tela esconde a intenção

A do "Égua!", já aprovada, entrou no roteiro. As outras ficaram como estão. A gravação já usa a pontuação da voz, então a troca só muda o que se lê. Quem aceitar deve manter o identificador da fala com `id`.

| Onde, dentro de `game/` | Hoje | Sugestão |
|---|---|---|
| `story/rota_startup/st_05_entrevista.rpy:84` | Quando o sinal voltou, o almoço tava lá duas vezes. E o total, com R$ 20 a mais. | Quando o sinal voltou, o almoço tava lá duas vezes! E o total, com R$ 20 a mais! |
| `story/rota_startup/st_05_entrevista.rpy:165` | E medalha não paga almoço. | E medalha não paga almoço! |
| `story/rota_startup/st_05_entrevista.rpy:207` | Ué, então vocês dois querem a mesma coisa: estudante que confia no total e volta a usar. | Ué! Então vocês dois querem a mesma coisa: estudante que confia no total e volta a usar! |
| `story/rota_startup/st_05_entrevista.rpy:213` | Ah, então não fui só eu que larguei. | Ah! Então não fui só eu que larguei! |
| `story/act2_levantamento/scene_6_entrevista_stakeholders.rpy:62` | Perdi tudo. Aí tive que perguntar tudo de novo pra ele, coitado, com a sala de espera cheia. | Perdi tudo! Aí tive que perguntar tudo de novo pra ele, coitado, com a sala de espera cheia! |
| `story/act2_levantamento/scene_6_entrevista_stakeholders.rpy:84` | Passei dois dias conferindo ficha de papel para acertar os números. Dois dias. | Passei dois dias conferindo ficha de papel para acertar os números. Dois dias! |
| `story/rota_corporativo/co_16b_incidente.rpy:55` | Eu tô com o dedo no botão de desligar o servidor. Fala alguma coisa antes que eu aperte. | Eu tô com o dedo no botão de desligar o servidor! Fala alguma coisa antes que eu aperte! |
| `story/rota_corporativo/co_16b_incidente.rpy:122` | Ó, o Edson mandou uma foto. É o sanduíche, com a legenda: "esse sou eu mesmo". | Ó! O Edson mandou uma foto! É o sanduíche, com a legenda: "esse sou eu mesmo". |
| `story/rota_corporativo/co_16b_incidente.rpy:143` | Ah. Quem já entrou não precisa da senha de novo. Tem que encerrar a sessão também. | Ah! Quem já entrou não precisa da senha de novo. Tem que encerrar a sessão também! |
| `story/rota_startup/st_14_comemoracao.rpy:172` | Tirei quarenta fotos da festa. Só essa prestou, porque ninguém piscou. | Tirei quarenta fotos da festa! Só essa prestou, porque ninguém piscou. |
| `story/interiores/ladeira.rpy:115` | Ih. Me pegaram. | Ih! Me pegaram! |
| `story/favores/11_catalogo.rpy:97` | Ih, isso fui eu. Escrevi com saudade da propaganda. | Ih! Isso fui eu. Escrevi com saudade da propaganda. |
| `story/favores/11_catalogo.rpy:27` | Ela passou vinte anos numa sala, ganhou fio novo, e agora querem uma irmã gêmea. Também, olha a página... Até parece que eu tenho duas. | Ela passou vinte anos numa sala, ganhou fio novo, e agora querem uma irmã gêmea! Também, olha a página... Até parece que eu tenho duas! |
| `story/intermissoes/convivencia.rpy:446` | Hoje não tem relato nem foto pra grupo nenhum. Tô tentando olhar uma imagem sem pensar na legenda. Tá osso. | Hoje não tem relato nem foto pra grupo nenhum. Tô tentando olhar uma imagem sem pensar na legenda. Tá osso! |
| `story/intermissoes/startup/mentoria.rpy:28` | Já aviso: o leitor de tela não tem paciência. Nem eu. | Já aviso: o leitor de tela não tem paciência. Nem eu! |

## Falas que soam escritas

Achadas ao dirigir, com a régua de `pedidos/fala-natural.md`. Não mexi em nenhuma. Quem lê o roteiro inteiro decide.

| Onde, dentro de `game/` | Fala | Por que soa falsa |
|---|---|---|
| `story/act4_arquitetura/scene_16_reuniao_gerenciamento.rpy:22` | Bom dia, gente. Hoje a gente revisa o cronograma e olha os riscos do projeto. Decidir o que vem primeiro conta tanto quanto codar. | moral no fim |
| `story/rota_startup/st_01_chegada.rpy:143` | O app é Go. O celular é que ainda tá no loading. | piada em par; o celular carregando é frase de efeito |
| `story/rota_startup/st_02_reuniao_ciclo.rpy:18` | Notícia quente: o fundo da Maré quer ver tração no demo day. Tração! Gente usando, gente voltando, gráfico subindo. | três itens em ritmo de anúncio, mas pode ser o jeito do Vinícius |
| `story/rota_startup/st_02_reuniao_ciclo.rpy:76` | MVP não é desculpa pra pular etapa. A gente faz todas, só que menores. | slogan, logo depois da comparação da panela |
| `story/rota_startup/st_14_comemoracao.rpy:37` | E alguém pega os copos, que copo não nasce sozinho na mesa. | provérbio inventado |
| `story/rota_startup/st_05_entrevista.rpy:161` | A gente puxa os gastos direto do banco, pelo Open Finance, e põe umas medalhas pra engajar. Investidor ama engajamento! | "Investidor ama engajamento" é slogan |
| `story/rota_startup/st_05_entrevista.rpy:165` | E medalha não paga almoço. | frase de efeito que responde com graça perfeita |
| `story/rota_startup/st_05_entrevista.rpy:207` | Ué, então vocês dois querem a mesma coisa: estudante que confia no total e volta a usar. | resume a lição com "estudante que confia no total" |
| `story/rota_corporativo/co_16b_incidente.rpy:325` | E esse tempo aparece separado no relatório. Aí a meta não castiga quem confere, e ninguém esconde chamado parado ali. | explica a regra em par: a meta não castiga, ninguém esconde |
| `story/intermissoes/convivencia.rpy:71` | Hoje eu escolho pelo filme. Se alguém perguntar da roupa, vou dizer que o figurino da plateia já tá resolvido. | graça escrita: "o figurino da plateia já tá resolvido" |
| `story/intermissoes/convivencia.rpy:309` | Tô procurando uma sessão que termine antes do último ônibus que me serve. Meu gosto pra filme já aprendeu a ler tabela de horário. | gosto que aprende a ler tabela |
| `story/intermissoes/convivencia.rpy:400` | Hoje eu saí sem a prancheta. Minha mão levou um quarteirão pra entender que não faltava nada. | mão que leva um quarteirão para entender |
| `story/favores/05_jantar.rpy:92` | Eu combinei macarrão pra três. Pra sete, vai ser macarrão com uma lembrança de molho! | "uma lembrança de molho" é graça de texto |
| `story/favores/16_campeonato.rpy:394` | Então pega a visão: antes de prometer, vê quem vai contar com isso. | moral no fim |
| `story/intermissoes/startup/mentoria.rpy:181` | E quinto: testa com quem usa. Simulador não pega ônibus lotado. | "Simulador não pega ônibus lotado" é slogan |
| `logic/agenda_semanal.rpy:30` | Semana de plano: o que cabe no prazo, o que é risco e o que fica pra depois. Nada de prometer no escuro. | telegrama de três itens |
| `logic/agenda_semanal.rpy:39` | Semana de código! PR pequeno, teste junto e revisão sem drama. | telegrama de três itens |
| `logic/agenda_semanal.rpy:48` | Semana de testes: perfis, permissões e regressão. O legado não perdoa pressa. | "O legado não perdoa pressa" é provérbio |
| `logic/agenda_semanal.rpy:49` | Chegou a janela de implantação. Plano de volta pronto, e o resto a gente faz com calma. | telegrama; ninguém diz "Plano de volta pronto" solto |
