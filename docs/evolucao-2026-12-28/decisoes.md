# Registro de decisões da evolução

Atualizado em 31/12/2026, 9h40, com os votos até as roupas da Nina. Junta todas as rodadas num lugar só. **Leia este arquivo antes das páginas:** cada página mostra só a rodada dela. As palavras originais do dono estão em [votos.md](votos.md).

Situação de cada item: **aprovado**, **ajustar** (aprovado com mudanças que ainda faltam mostrar), **guardado** (boa ideia, sem aprovação) ou **fora**. Os códigos são estáveis: não renumere. "R3" quer dizer rodada 3. Quando duas rodadas divergem, a regra final está em "Vale hoje", e o que ela substituiu fica anotado.

**O dono autorizou implementar em 29/12/2026, durante a R11, e vai revisar depois.** Usar Astra 6.3 e Opus 5.6, sem parar entre ondas. O que ele deixou para a coordenação decidir está em [decisoes-na-ausencia.md](decisoes-na-ausencia.md), e ele concordou com tudo na [página de 29/12](votos.md#página-do-que-faltava-aprovar-29122026), trocando só a voz do Joseph. **Push autorizado ao fechar cada onda.** Publicação e gasto continuam pedindo a palavra dele. O andamento está no fim do [plano](../plans/2026-12-29-evolucao-implementacao.md#acompanhamento).

## Regras que valem para tudo

| Código | Vale hoje | Origem |
|---|---|---|
| G01 | O jogo é para uma pessoa sozinha. Nada que dependa de turma ou professor. | R2 |
| G02 | Texto maior é opcional e vem desligado. | R2, R3 |
| G03 | Sem personagens novos. A avó da ligação é voz e foto no celular, sem aparecer em cena. Quem recebe o bastão não aparece. | R4, R5 |
| G04 | Desenhar é da Joice, não de quem joga. Veio de uma dúvida dele sobre o caderno de visitas ("desenhar é mais a praia da joice"), que a coordenação trata como regra. | R4 |
| G05 | Erro de IA na história é o que passaria despercebido. Nada grotesco. | R4 |
| G06 | Toda atividade opcional tem propósito, retorno ou consequência visível. | R4 |
| G07 | Movimento coerente com o lugar. Uns lugares pedem mais, outros menos. Sem exagero e sem distorcer, mas **sem limite fixo de quantidade**. | R4, corrigido na R5 |
| G08 | As telas animadas que já existem no jogo estão boas. Não reduzir. | R5 |
| G09 | Cada empresa tem identidade própria sobre a mesma organização: GranaGo roxo, verde-limão e etiqueta; ByeByeFumo azul e aba de ficha; Compasso vinho, cobre e linha do tempo. | R3, R4 |
| G10 | Voz em português do Brasil, com jeito do Rio. Desligada por padrão. Muda com o jogo em inglês. | R4 |
| G11 | A origem da arte e da voz por IA aparece nos créditos. | R4 |
| G12 | Falas em português natural, sem frase de efeito para preencher espaço. | R5 |
| G13 | Os arquivos originais nunca são trocados pelos comprimidos. | R3 |
| G14 | O jogo não dá nota a texto livre. Quem compara é a pessoa. | R2, R3 |
| G15 | Nenhuma escolha encerra o jogo nem tira amizade como castigo. | R2, R3 |
| G16 | Recursos gratuitos e as assinaturas que já existem. Sem API paga nem assinatura nova sem autorização. O ElevenLabs é só referência de qualidade: ele não tem recursos lá. | kit do dono, R3, R6 |
| G17 | O que já foi aceito pode crescer e melhorar, mas não é trocado nem descartado. | R3 |
| G18 | Movimento e mensagens podem ir para outras cenas e telas além das listadas. | R3, R4 |
| G19 | Aplicativos e ideias de história passam sempre por brainstorming antes. | R5 |
| G20 | Toda proposta explica quem, onde, por quê e mostra a tela. Ele não aprova o que não entende. | R1 |
| G21 | As pessoas falam como brasileiros de verdade, com naturalidade. Podem ter sotaque de outro estado. Fala que fica estranha dita em voz alta é reescrita. | R6 |
| G22 | Nada caricato. Mais gíria é bem-vinda na copa e no Bento ("Pode mais"). | R4, R10 |

## Jogar e aprender

| Código | Item | Situação | Vale hoje | Protótipo |
|---|---|---|---|---|
| J01 | Plantão da GranaGo | aprovado, R2 e R3 | A versão escolhida na bancada da semana 6 é a candidata. A loja aprova na semana 8, e é ela que chega à Bia na quarta. Se a pessoa consertar em casa, chega a versão consertada. A liberação fica em 1 a cada 10 até o plantão (confirmado na R6). Versão A e versão B têm problemas diferentes. | `plantao.js` |
| J02 | Uma tarde no balcão da clínica | aprovado, R2 e R3 | Sexta da semana 2, às 16h, com Sônia e Seu Ivo. Era manhã na R2. Sem relógio. Quem só quer observar fica com a cena de hoje. A conversa da semana 3 sobre a ficha perdida muda. | `balcao.js` |
| J03 | A semana acontece mesmo sem você | aprovado, R2 a R4 | Sábado da semana 4, 15h, Danilo ou Guto. Continua o corte "Enquanto isso" e a conversa de domingo. A R4 **acrescentou** a foto torta e o áudio curto pelo celular. Começa pela Startup. | `sabado.js` |
| J04 | Três empresas, um problema só | aprovado, R2 e R3 | Depois de duas rotas concluídas. Um caso, na versão curta da R3. A cena não finge lembrar amizades de outra partida. | `empresas.js` |
| J05 | Acertar precisa exigir leitura | aprovado, R2 e R3 | Respostas de tamanho parecido, posição variada à mão, segunda pergunta com caso concreto para quem erra. Começa pela Startup e segue para as três rotas. Nada de sorteio por código. | `leitura.js` |
| J06 | A Bia responde ao que você escreveu | aprovado, R2 a R4 | Escreve na semana 3, volta na segunda da semana 5. Aceita "não sei ainda", e aí ela conta mais um detalhe. O acréscimo fica junto do texto antigo. | `bia.js` |
| J07 | Testar os números de perto | aprovado, R2 a R4 | Corporativo, semana 6. Escolher horas, palpite, régua. Incluir 71h59, 72h00, 72h01 e a troca de fuso entre Rio e Manaus. O controle entra no lugar do botão fixo. | `limite.js` |
| J08 | Desafio do Kauã | aprovado, R3 | Três cópias: uma fecha cedo, uma na hora certa e uma tarde. Substitui "Crie um caso para alguém resolver". | `limite.js` |
| J09 | Comece fazendo, não ouvindo | aprovado, R2 a R4 | Primeiro dia da Startup. A pessoa mexe no celular **antes de qualquer pergunta**, e a Tainá comenta o que foi tocado primeiro. O celular mostra um rascunho interno. As apresentações ficam mais curtas. | `comece.js` |
| J10 | Toque na palavra difícil | aprovado, R3 | Cinco termos na semana 1 da Saúde para começar. No máximo dois por fala. Dá para desligar. | `toque.js` |
| J11 | Por que terminou assim? | aprovado, R3 e R4 | Só o que o jogo guardou. Compara com a melhor partida daquela rota. A nota não muda. | `porque.js` |
| J12 | Ao pé da letra | aprovado, R4 | Última semana da Startup, com a Bia. Serve depois para Sônia e Edson. | `ideias4.js` (`letra4`) |
| J13 | Por que isso está aqui? | aprovado, R4 | Sala do arquivo, Corporativo. Três fontes, tempo para duas. A regra de sábado do protótipo é exemplo. | `ideias4.js` (`porque4`) |
| J14 | Passagem de bastão | aprovado, R4 e R5 | Dois avisos na última semana. Dias depois, alguém conhecido conta o que eles fizeram. Quem conta: Tainá, Emily ou Kauã. Eram três avisos e um "Téo" na R4; os dois saíram. | `ideias5.js` (`bastao5`) |
| J15 | Bancada do GranaGo sem "Ideias da aula" | aprovado, R4 | Trocar o rótulo, porque não há aula. | texto da R4 |
| J16 | Defender a mudança no comitê | aprovado em 29/12 | Corporativo, antes da reunião do comitê (`co_15_gestao.rpy`). A Ingrid pergunta se o ensaio do Edson consultando o 48214 basta. Quem joga anexa só essa consulta, junta a tentativa de reabertura do Kauã fora do setor ou pede revisão. Ela aponta o que ficou descoberto. No sábado, a equipe retoma o anexo. Mudar a solução depois tira a validade do anexo. Dois testes não aprovam a mudança inteira. | [parecer, item 5](achados/parecer-design-e-aprendizagem.md) |
| J17 | O robô sou eu, na Rua da Ladeira | pedido em 30/12 ("faltou representatividade de algum local mais humilde"); ideia feita por Fable e Astra, fechada pela coordenação | Missão opcional de duas visitas e um fecho, igual nas três histórias. Yasmin, dez anos, escreve as ordens, e quem joga é o robô. O que você adivinha funciona com você e trava com o Bento. O largo no alto da ladeira abre para todo mundo, com ou sem a missão. Sem ponto, sem pena, sem salvador. Espelho da J12: lá você escreve e a Bia obedece. **Yasmin e o largo passam pelo dono antes de entrar.** | [final.md](achados/implementacao/comunidade/final.md) |
| J18 | "Feche a saída" com o jogo no centro da tela | pedido do dono em 31/12: a instrução cobre o jogo e ele ocupa pouco da tela | Arena com 80% da tela ou mais, uma instrução por vez, nada por cima dos objetos, registro recolhido. Regras e falas iguais. | [pedido](achados/implementacao/pedidos/j18.md) |
| J19 | A gente da cidade | aprovada em 31/12; página [gente-da-cidade.html](gente-da-cidade.html), com as mudanças do voto | Pessoas secundárias voltam e se lembram, sem protagonismo. Campeonato: quem joga pode entrar e chamar até três (Nina, Antônio, Rafa, Joice; Ítalo com Rayane; César; Kauã), com uniforme; Joice joga ou assiste; Sérgio conserta o placar antes e não vai ao campo; Joana vai para o cineclube. Padaria e campo com vários planos e movimento. Encontros no caminho, no máximo um por semana. **Roupas da Nina:** vestido estampado no concurso, sem mudança; camisa verde de andorinhas com short-saia coral no dia a dia (ateliê, cidade e convites), no lugar da regata com short; blusa de folhagem com calça azul no cineclube; uniforme no campeonato. **Uniforme do Trilhos:** o segundo, polo verde-escura com filetes de ouro e short branco. Janelas da Nara. Cenas de Heitor e Lucas. Emily passa 11 falas e guarda os desenhos. Apelido do Rafael na primeira noite. Escolhas de resposta no tempo livre da Startup e do Corporativo | [arte](achados/implementacao/pedidos/gente-arte.md), [história](achados/implementacao/pedidos/gente-historia.md), [Saúde e Rafael](achados/implementacao/pedidos/gente-saude.md) |

## Celular, notebook e aplicativos

| Código | Item | Situação | Vale hoje | Protótipo |
|---|---|---|---|---|
| C01 | Celular com ícones nas três rotas | aprovado, R3 e R4 | Tela inicial, Papo, Fotos, Mapa, Agenda, Contatos, Notas e o aplicativo da empresa. No Corporativo, Ligações entra no lugar de Contatos. | `aparelhos4.js` (`celular4`) |
| C02 | Mensagens familiares, com grupo da equipe | aprovado, R3 e R4 | Lista, resposta citada, áudio, hora e tiques, sem copiar marca nem cor. | `aparelhos4.js` |
| C03 | Uma conversa só nos dois aparelhos | aprovado, R5 | O que chega na cena fica guardado nos dois. Ler em um marca como lido no outro. No notebook, "Mensagens" passa a se chamar Papo. O correio com anexos e relatórios fica à parte (decidido pela coordenação na ausência dele). | `aparelhos5.js` (`papo5`) |
| C04 | Mensagens que chegam sozinhas | aprovado, R4 e R5 | Até três pessoais por semana. Nada vence. Quem está na sala não manda. A semana 8 da Startup e a do Corporativo ganham uma cada. Nunca avisar ponto, conquista ou cobrança. | `papo5` |
| C05 | Mapa em tela cheia | aprovado, R4 e R5 | Um toque abre o mapa do jogo. Viaja só no tempo livre; no trabalho, consulta. | `mapa5` |
| C06 | O GranaGo no seu celular, com o Rafa | aprovado, R2 e R3 | Terça da semana 6, à noite. Lança, exclui, cancela. O defeito depende da versão escolhida. Quem conserta em casa atende o plantão com a versão B. | `celular.js` |
| C07 | Aplicativo que evolui | aprovado, R6 e R7 | Quatro momentos por empresa. O começo bate com o roteiro. Pode mudar função e organização, não só acabamento. O que ele mais gostou foi o **teste animado**, e ele quer que entre no jogo, além de a pessoa mexer sozinha. Dois testes animados por rota, com palpite antes e a pessoa fazendo depois. | `fases6`; entrada no jogo em `teste7` (R7) |
| C08 | O aplicativo da outra rota | aprovado, R4 e R5 | Cena curta e opcional. Na Saúde e no Corporativo, o Rafa mostra o GranaGo. Na Startup, a página pública do ByeByeFumo ou uma notícia do Compasso, que é interno e não tem demonstração. Uma linha no notebook, sem prêmio e sem convite a trocar de rota. | `vizinho5` |
| C09 | Outros aplicativos da história | aprovado, R7 e R8 | Portal do Aluno, Vagas, tocador, Copa, Contas, página da Joice e wiki. Aparecem quando a história os apresenta. Os aplicativos das empresas **continuam**. **Vagas mantém o ícone o jogo todo**, para relembrar a decisão e lembrar o que uma nova partida poderia viver. **Contas no celular lança um valor; a fórmula só no notebook.** **Estes aplicativos têm o mesmo capricho dos aplicativos das empresas**, que servem de inspiração: na R5 ele achou os outros "muito mais simples". Ele quer poder mudar a ordem e o que aparece no celular. **R7:** ele aprovou arrumar a tela (mudar de lugar, escolher os quatro da barra), guardar na pasta Guardados e trocar o papel de parede. As regras estão em [celular.md](achados/rodada-7/celular.md#regras-da-arrumação). Pediu: o quadro de novidades **some depois de visto**; **chamadas recentes** em Contatos, **tempo de hoje** embaixo da hora e **câmera** em Fotos, que registre a cena sem as caixas de diálogo, com filtros; **um joguinho** com nível de habilidade e alguém que goste dele e tenha falas a mais; e uma nova busca de aplicativos que a história justifique, **feita na R8 e aprovada com o celular**: receitas e compras em Notas; lembrete, cineclube e feira na Agenda; quanto demora o ônibus no Mapa; leitor de código dentro da câmera. Nenhum vira ícone. ByeByeFumo no celular desde a semana 1, como página do projeto. | `apps6`; tela que se arruma em `celular7` (R7) |
| C10 | Notebook como mesa | aprovado, R4 | Pastas, foto, bilhete, "Para continuar" e quem ensinou cada registro. Reabre onde a pessoa estava. | `aparelhos4.js` (`notebook4`) |
| C11 | O que vive em cada aparelho | decidido, R6 | SGC só no notebook. **A wiki da central também abre no celular, só para ler.** Conversas, planilha e páginas nos dois; no celular a planilha só lança valor. Mapa, contatos e agenda no celular. | texto da R5, votos da R6 |
| C12 | No lugar de uma rede social | aprovado, R5 | Uma linha embaixo do nome nos contatos, papel novo no mural do campus, fotos no grupo da equipe. | texto da R5 |
| C13 | Aonde eu vou agora? | aprovado, R3 | O favor diz lugar, pessoas e prazo, e abre o mapa ali. Convite surpresa não ganha dica. | `aonde.js` |
| C14 | Câmera em Fotos | aprovada, R7 e R8 | Foto da cena sem interface, seis filtros, legenda, até 24 no álbum, **que valem só na partida em que foram tiradas**, mostrar a quem aparece **e, desde 30/12, a quem não estava na cena, com cada pessoa reparando numa coisa; câmera de verdade em "Uma foto só minha", da Joice**, lugares em que não abre. O leitor de código fica nela e mostra o endereço antes de abrir. Guarda imagem reduzida, não a receita da cena; depende de teste de JPEG em memória. | `camera8` (R8), [celular.md](achados/rodada-8/celular.md) |
| C15 | Joguinho Cabe Mais Um | aprovado, R8 ("Gostei muito mesmo") | Empilhar a louça da república em 75 s ou sem pressa. Cinco níveis e conversas do Rafa por nível, inclusive para quem não joga. Nada da história depende do nível. O gosto do Rafa e o recorde do Léo foram aprovados. **A dificuldade fica como está:** ele fez 1275. No trabalho, uma rodada gasta a pausa. | `joguinho8` (R8) |
| C16 | Tempo do jogo em uma tabela | aprovado, R7 e R8 | Celular, mapa e falas leem a mesma tabela por semana e dia. Nada tranca por causa do tempo. | `celular8` (R8) |
| C17 | Joguinhos: Frescobol, Xô, Pombo! e recordes dos outros | aprovados, R9 e R10. No Xô, Pombo!, ele aprovou o jogo e perguntou se os itens eram só aparência. Eram. Leve e pesado, na R11, foi a resposta, **aprovada em 29/12** junto com o diálogo da TIA NEIDE | Um ícone só, com os três. Convites nas semanas 3, 4 e 5. A tabela mostra gente do elenco, muda por semana e rota, e um apelido por rota esconde quem é. Nada tranca por habilidade. **R9:** os dez fatos novos foram aprovados; o primo Léo pode ser assim; **o Jorge descobre na semana 8 que TIA NEIDE é a Ingrid**; entram conversas opcionais com a **Joice** sobre os jogos, aprovadas na R10. **R10:** Frescobol aprovado como está; todo mundo do Corporativo vê a cena da TIA NEIDE, com o diálogo refeito na R11. | `frescobol10`, `pombo10`, `jogos10` em `jogos11.js` (R11), [itens do pombo](achados/rodada-11/itens-do-pombo.md), [tia-neide.md](achados/rodada-11/tia-neide.md), [jogos.md](achados/rodada-10/jogos.md), [joice-e-jogos.md](achados/rodada-10/joice-e-jogos.md), [jogos-na-historia.md](achados/rodada-9/jogos-na-historia.md) |

## Telas e identidade

| Código | Item | Situação | Vale hoje | Protótipo |
|---|---|---|---|---|
| T01 | Uma cara por empresa | aprovado, R3 e R4 | Ver G09. A faixa do topo usa a cor da empresa. Marcado tem ✓; foco no teclado tem borda grossa e ▶. | `aparelhos4.js` (`marca4`) |
| T02 | Telas do sistema com a cara do jogo | aprovado, R3 | Preferências em quatro páginas, Carregar, Salvar e bancadas com o painel do notebook. Na bancada, os mesmos botões aparecem em três passos. Meio do caminho entre o novo e o atual, com ícones e o verde. | `cara.js` |
| T03 | Desligar voz e movimento | aprovado, R4 | Voz das cenas (desligada), Reações curtas (ligadas), Movimento na tela (no lugar de "Movimento dos personagens"). Botão de teste em cada um (está no texto da R4; o protótipo não mostra). | `aparelhos4.js` (`prefs4`) |
| T04 | Carregar que explica | aprovado, R2 e R3 | Semana, assunto e o que ficou em aberto. Automáticos em aba própria. | `volta.js` |
| T05 | Onde eu parei | aprovado, R5, R6 e R7 | **Uma tela só, com a fala do colega dentro.** Tela curta ao retomar: o que você acabou de fazer, o que ficou no meio, o que vem agora. A fala aparece para quem volta depois de três dias ou mais. Pode ser desligada. | `volta5`; versão com a fala em `parei7` (R7) |
| T06 | Marca de rota concluída no portal | aprovado em 29/12 | A vaga que a pessoa já viveu aparece marcada, com nome ou símbolo junto da cor. Usa a rota concluída que já atravessa partidas. Sem contador nem cobrança. | texto da R1 |
| T07 | Só o texto na tela | aprovado em 30/12 ("Eu gostei da parte do texto, pode seguir"), na main desde `66b6fa64` | Escolha nas Preferências: "Com caixa" (padrão) ou "Só o texto", sem fundo nem moldura, com contorno e sombra que leiam em qualquer cenário. O dono vê as imagens antes de entrar. |

## Movimento

| Código | Item | Situação | Vale hoje |
|---|---|---|---|
| M01 | Oito cenas vivas | aprovado, R4 | Ônibus na chuva, casarão, terraço, república, servidores, quarto, escritório da Saúde e comemoração. |
| M02 | Seis chegadas | aprovado, R5 e R6 | Torre, fachada da Saúde, Mercado, Cineclube, Café da esquina e Copa da Torre. As quatro primeiras no ritmo da R6; as duas últimas como na R5. O interior do café, com vapor nas xícaras, é outra cena da R6 e também entra. "Eu gostei de todos." Protótipo: `vivo6.js`. |
| M03 | Doze momentos da história | aprovado, R4 | Varal de chuva, reunião do incidente, ônibus parado, última mesa acesa, quem está filmando, ônibus da tarde, conversa no terraço, mural do campus, jardim da Joice, etiqueta no servidor, chegada na Saúde e a foto da blusa (era a terceira manga). Tempos no [parecer](achados/rodada-4/parecer-movimento.md). |
| M04 | Próximos lugares | direção pedida na R4 ("brainstorming para enxergar outras oportunidades"); a lista foi escolhida pela coordenação na ausência dele | Sala dos servidores, Galeria Estação, Academia Passo Livre, Centro Pontes, auditório, janela do Compasso, Café da Saúde e praça da despedida. |
| M05 | Sinais que ele quer ver | aprovado, R6 e R7 | Vapor do café, telas cujo conteúdo muda, nuvens, folhas caindo e árvores. Para as telas: **não redesenhar os fundos**, pôr conteúdo sobre os aparelhos que já existem; mais variedade, coerente com o lugar e o momento; luz para a frente da tela, não para todo lado. **R7:** luz para a frente aprovada, com **força de 150%**. Lugares da equipe na sala da Saúde aprovados. Protótipos: `vivo6.js` e `vivo7.js`. |
| M06 | Quando para | aprovado, R4 | Escolha, mensagem, atividade e número para comparar param o fundo com suavidade. Avançar corta qualquer movimento. A hora muda com a história. |
| M07 | O que não fazer | aprovado, R4 | Fundo que segue o mouse, vento na pintura inteira, uma pose virando outra com a câmera andando. |
| M08 | Chegadas em mais lugares | aprovado em 30/12 | Depois das seis de M02, as outras fachadas do jogo, cada uma com um jeito próprio de entrar. Na primeira vez toca inteira; depois, dá para pular desde o começo. Movimento desligado vai direto ao quadro final. Nas chegadas, isto vale no lugar do “avançar corta” de M06. |
| M09 | Letreiro com o nome do lugar | aprovado em 30/12 | Na primeira visita de cada partida, o nome do lugar surge no alto do cenário, com letra própria do jogo, e some sozinho. Entra com a chegada de M08. A letra vai dentro do jogo e tem licença livre. |
| M10 | Água viva | aprovado em 30/12 | A água da página, na força em que está: onda sobe, volta, e a areia molhada brilha antes de secar. Entra na abertura, na visita livre à areia, no passeio com a Joice e no Aterro, onde passa a barca. Movimento desligado mostra a ilustração parada. |
| M11 | A onda vira o mês | pedido em 30/12 ("em alguma transicao mas com outro contexto"); contexto escolhido pela coordenação | Na passagem de janeiro para fevereiro, nas três rotas: JANEIRO escrito na areia, a onda apaga, a areia fica lisa. Sem pessoa, sem fala, curta, com clique para seguir. Ninguém escreveu à vista. |

## Voz

| Código | Item | Situação | Vale hoje |
|---|---|---|---|
| V01 | Voz no jogo inteiro, começando pelas cenas importantes | aprovado, R2 a R8 | **Voz em tudo** é a intenção dele desde a R7. Os favores com voz foram aprovados na R9, com a turma da Copa mais solta. A revisão do texto do jogo inteiro é da R8. **31/12: gravação em português autorizada.** Três cenas inteiras (V04), a primeira fala dos principais e **pelo menos 3 falas com voz para cada personagem**, inclusive os secundários dos favores. "Cena inteira ou nada" vale só para as cenas importantes. Narração sem voz por enquanto. Fala com o nome da pessoa fica só em texto. Botão Repetir fala. |
| V02 | Programa de voz | **aprovado em 29/12**: "Sim, pode gravar o jogo assim". Na R10 as exclamações e perguntas estavam monótonas; a R11 resolveu | **R10 e R11: o que mudou.** O dono ouviu frases com `!` e `?` "monótonas demais" e pediu as tags do Higgs: "reveja globalmente e use as diretrizes, documente para não esquecer e não regredir". Agora toda frase com `!` ou `?` leva emoção, no começo da frase, e o programa recusa a que vier sem. **A regra "sem marca de emoção", da R10, está recusada.** A regra única: [Como dirigir o Higgs](../vozes/diretrizes-higgs.md). Medidas em [voz.md da R11](achados/rodada-11/voz.md). **R9 e R10: o que mudou.** O dono ouviu frases que acabam no mesmo tom do meio, vírgula demais e finais fracos em pergunta e exclamação. Agora a tela guarda a vírgula e o programa recebe a pontuação de quem fala; a frase comum, com ponto, vai neutra; e a escolha da tomada confere como cada frase termina. Medidas em [voz.md da R10](achados/rodada-10/voz.md). **R8, "Quase", com a K preferida em 16 das 17 falas** (no Edson c5, a J): **Vale a versão K, no Higgs Audio v3.** "Acredito que o K ficou bom." Falta: **timbre igual entre falas da mesma pessoa** (Edson, ligação do Vinícius) e a **Michelle mais calma e profissional**. Recusadas: Rafa r1 e Vinícius v2. Continuam valendo da R7: força nas frases de impacto ("Égua"), nas interrogações, nas exclamações e nos conectivos ("né", "hum"); vozes da Michelle e da Nathalia bem separadas; HAD e AUDIT ditas como palavra. Como chegou aqui: na R6 o Higgs (F) venceu em 9 das 11 falas, com o VoxCPM2 (C) na Michelle 03 e no Edson 10; na R7 venceu a referência viva da própria pessoa (H). Pedidos da R6: **menos pausa e menos lentidão** (Michelle e Nathalia), **frases ligadas**, sem parar a cada ponto final, e **mais entonação, como a da Bia** no "Égua". Metas que continuam: menos robótica, inflexão no diálogo, coerente com as interjeições atuais, aceitar instruções, qualidade perto do ElevenLabs. Fora: Qwen3-TTS, que puxa para Portugal. ElevenLabs é só referência: não há recursos lá. O projeto é pesquisa; o Higgs pede crédito visível e nova conferência da licença antes de qualquer venda. Amostras em `vozes/rodada-6/`, `rodada-7/` e `rodada-8/`; ver [voz.md](achados/rodada-6/voz.md), [a rodada 7](achados/rodada-7/voz.md) e [a rodada 8](achados/rodada-8/voz.md). |
| V03 | A ligação inteira | aprovado, R4 | Incidente do Corporativo, com Kauã e Jorge. É uma das três primeiras. |
| V04 | Ordem de gravação | decidido por mim a pedido dele, R4 | Entrevista na Saúde, entrevista da Bia e incidente. **Só depois dos textos fechados.** A gravação em português está aprovada desde 29/12. A tarefa foi interrompida em 30/12, sem pedido escrito dele. Religada em 31/12 pelo dono, com as três cenas, as apresentações e o mínimo de 3 falas por pessoa. |
| V05 | Uma gravação matriz por pessoa e o jeito de recriar as vozes | aprovado, R9 ("eu gostei da direção, apenas documente para poder reproduzir") | Toda fala parte da matriz da pessoa, nunca de outra fala. O programa recusa a que destoa e guarda um recibo. **Vozes mais velhas para todos os que são mais velhos na história**, aprovado na R8. **Michelle: a segunda voz, de médica**, escolhida na R9. Vozes trocadas depois da R9: Renato, Danilo, Bento, Rafa, Robert e Davi, aprovadas na R10. **Joseph:** "Não gostei da voz do Joseph, o resto está ok". Das três opções da R11, **ele escolheu a terceira, rouca e impaciente** (29/12). **Só os outros têm voz:** a narração não tem. Ver [docs/vozes](../vozes/README.md), com o elenco, as gravações, as [fichas](../vozes/fichas.md) e o programa |

## História e texto

| Código | Item | Situação | Vale hoje | Protótipo |
|---|---|---|---|---|
| H01 | A blusa no lugar da terceira manga | aprovado, R5 | Semana 1, com a foto, as mensagens, o sonho da Joice e os testes. O nome interno fica. | `blusa5` |
| H02 | Onze falas com IA | aprovado, R5 | Tabela completa na [rodada 5](propostas-rodada-5.md#outras-cenas-com-ia). O fato de cada cena fica. | texto da R5 |
| H03 | Pausas | aprovado, R4 a R7 | "Caiu?", aposentadoria do Jorge, entrevista da Bia (silêncio como escolha), incidente e **uma na entrevista das doutoras**: quem espera ouve a Nathalia contar que completou três respostas de cabeça; com a Michelle, o silêncio não rende nada. | `silencio5`; Saúde em `pausa7` (R7) |
| H04 | Ligação para casa | aprovado, R7 e R8; a voz com mais afeto foi mostrada na R9 e ficou sem comentário | A avó tem um problema e quer saber se é "o seu sistema". **A foto do contato não é o mamão.** Entram os dois extras: **áudio dela na semana 2 sobre o mamoeiro** e **poder responder ao recado da semana 8**. **R7:** foto escolhida: **o autorretrato torto**. **R8:** vale a **primeira voz**, idosa, com mais afeto e a pergunta mais viva. As três da R7 foram recusadas por não soarem idosas. O **estágio é pago, com bolsa**. Ele quer **ligações com outras personagens** ao longo da história, para não ser caso único. | `casa6`; foto, áudio e resposta em `vo7` (R7) |
| H05 | Curta do estágio | aprovado, R6 | Três lembranças, doze segundos, sem vídeo de IA. Uma imagem fica na parede, outra pode ser salva ou mandada a alguém. Quem recebe responde sobre a imagem recebida. O coração aparece na foto depois, quando o quarto volta, sem aviso. Quem terminou duas rotas vê os dois curtas. | `curta6` |
| H06 | Livro do estágio | aprovado, R4 e R5 | Marca no Histórico, com nota opcional no notebook. | `frases5` |
| H07 | Tem exceção? | aprovado, R5 | A exceção aparece junto do registro. | `volta5` |
| H08 | Tocar nas coisas do quarto | aprovado, R5 | No fim do dia, caneca ou bilhete respondem com uma frase. Sem contador. | texto da R5 |
| H09 | Print com o dedo | aprovado, R5 | Riscar uma captura para mostrar um problema à equipe. | texto da R5 |
| H10 | Revisão de chavões e localização | aprovado, R5 a R8, **com as falas do jogo inteiro**; a quantidade de exclamações está boa | Roteiro e propostas, seguindo o [guia](achados/rodada-6/guia-de-texto.md) e a [lista de antes e depois](achados/rodada-6/textos-antes-e-depois.md). R6: "Gostei da direção das falas, acho q de modo geral melhorou." Liberdade para reescrever, desde que soe natural e humano. Depois ele pediu falas que soem bem **ditas em voz alta**, como brasileiros de verdade, com sotaque só onde a história dá motivo (Lorena é de Campina Grande, Vinícius de Campinas, Dona Nair de Feira de Santana): [falas para falar](achados/rodada-7/falas-para-falar.md). **R7:** falas ditas em voz alta aprovadas e **estendidas a todo o jogo**, porque ele pretende ter voz em tudo. "Tá" e "pra" na tela para **quem fala solto**; Jorge, Valéria, Ingrid e Michelle ficam com "está" e "para". | texto da R6 e da R7 |
| H11 | A ficha que volta | aprovado, R7 | Uma cena curta na Saúde, na sequência principal da semana 7. O teste da manhã passa. À tarde, com a Nathalia digitando, o rascunho devolve **quase tudo, e a última resposta volta cortada**. Só ela é perguntada de novo. Ficha sempre fictícia ou de teste. | `ficha7` (R7) |
| H12 | Ligações de outras pessoas | aprovadas, R8; as vozes refeitas foram mostradas na R9 e ficaram sem comentário | Onze no catálogo, até cinco por partida contando a da Vó (na Saúde, a da Sônia depende do convite da Joice). Só existem quando mensagem não serviria. **Cinco é a medida certa.** O telefone **vibra**, e dá para ligar o toque em Preferências. Escutar o Jorge sem ele saber pode. Agora não sempre pode, sem pontos nem efeito no final. A do Jorge não guarda transcrição. | `ligacoes8` (R8), [ligacoes.md](achados/rodada-8/ligacoes.md) |
| H13 | O que não fechava na história | aprovado, R8 ("Pode usar todos") | 31 contradições pequenas, cada uma com conserto escrito. | [incoerencias.md](achados/rodada-8/incoerencias.md) |
| H14 | Fatos pequenos aprovados | aprovado, R9 e R10 | Neusa, Dora e Celina têm perto de 60 anos. O visto da Ingrid é às 23h12, dois minutos depois do recorde. A Joice baixa o Frescobol e vira uma das duplas possíveis. O Bento da R10 e as gírias da R11 valem. | [R9](propostas-rodada-9.md#a-idade-de-três-pessoas), [R10](propostas-rodada-10.md#detalhes-novos-na-história) |
| H15 | Telefone da recepção na chegada da Saúde | aprovado em 29/12 | O telefone toca: "Perdi tudo de novo". Quem joga escolhe o que perguntar e aponta na tela onde o cadastro sumiu. Na reunião, Emily pergunta onde aquilo teria sido evitado. Curto, sem adiantar a solução técnica da semana 6. | [propostas, item 5](propostas.md) |
| H16 | Abertura com o papel na geladeira | aprovado em 30/12 | Rio, república, papel da escala da louça que virou lista de compras, contas da casa e medo de não ter o que mostrar. Fatos novos: Ciência da Computação, quinto período terminado, R$ 780 por mês de casa, avó oferecendo dinheiro que não tem. Seis motivos no formulário, sem ponto e sem resposta certa. Volta na semana 1, na semana 2, na despedida e no epílogo. Da segunda partida em diante, dá para pular. | [abertura-e-mar](abertura-e-mar.html) |
| H17 | Rafa na cozinha, semana 2 | aprovado em 30/12, com a mudança do dono | Domingo, em casa, nas três rotas. Rafa lava a louça. Quem joga pergunta quando foi a última vez que ele abriu a escala, e ele conta por que não usou. Ele pergunta do estágio. O nome de quem lava hoje é escrito **à caneta, no papel da geladeira**, e é o que volta no epílogo. **Nada de praia nem de areia.** | textos da [página](abertura-e-mar.html), sem o cenário |
| H18 | Nome na areia com a Joice | direção do dono em 30/12, opcional | Em momento posterior, num passeio na orla que já existe. Ela desenha, quem joga escolhe o que escrever, a onda apaga e ela responde. Vale para amizade e para namoro. Sempre dá para não escrever. | água da [página](abertura-e-mar.html) |

## Defeitos e entrega

| Código | Item | Situação | Vale hoje |
|---|---|---|---|
| D00 | Doze defeitos, D1 a D12 | aprovado, R2 e R3 | Lista em [propostas.md](propostas.md#defeitos-encontrados-não-são-propostas). D3 precisa ser visto numa partida antes. D7 está resolvido em parte. D4 anda com T04. D12 refaz o desenho com o verde e os ícones do GranaGo. |
| D13 | Personagens que não encaixam na cena | pedido em 29/12, jogando | Na conta da sopa, o Guto aparece com o braço e a camisa cortados e a cadeira por cima da mesa. Consertar e procurar os outros casos nas três rotas. |
| D14 | Fonte padrão do jogo e dos aparelhos | aprovado em 30/12 | Atkinson Hyperlegible Next (A) em falas, narração, menus e bancadas. Source Sans 3 ajustada (opção 1) dentro do celular e do notebook. DejaVu Sans, a de hoje, no SGC, com cara de programa antigo. Votos em [votos.md](votos.md). |
| E01 | Versão leve e versão completa | aprovado, R4 ("Depois" na R3), e confirmado em 30/12 | As duas saem dos mesmos originais. Leve no navegador, completa para baixar. **As duas têm voz:** a leve baixa cada fala quando precisa, a completa traz todas. |
| E02 | Créditos com a origem de arte e voz | aprovado, R4 | Ver G11. O mesmo texto serve para a loja. |
| E03 | Guias dos agentes | **feito**, R4 | `e6694f3d`. |
| E04 | Voz em inglês | fora do plano, 31/12 | O dono dispensou: "Nao precisa ser as vozes em ingles". O texto em inglês continua. |

## Acabamento e vontade de continuar

Rodada 12. "Ajustar" quer dizer aprovado, mas a versão nova volta para ele ver ou ouvir antes de entrar no jogo.

| Código | Item | Situação | Vale hoje |
|---|---|---|---|
| P01 | Luz do lugar na roupa | aprovado, R12 | A **forte** é a regra. Onde ela escurece a imagem, fica a suave, como no terraço à noite com Vinícius. Começa pelas seis cenas da página. |
| P02 | Sombra no chão | aprovado em 30/12: “Eu gostei bastante” | Silhueta da própria pessoa projetada no chão, na direção oposta à luz, mais fraca e desfocada com a distância, com contato escuro sob cada sapato. **Forte** na Saúde, na Startup e no ponto; **suave** no Corporativo e no café. Nas outras cenas, forte onde a luz marca o chão e suave onde ela se espalha. Só onde os pés aparecem. |
| P03 | Detalhes próximos | aprovado em 30/12 | Objetos pequenos e levemente desfocados na frente enquanto a câmera anda: luminária na Startup, ramo na feira, bandeirinhas na festa surpresa e folhagem no café da Torre. Pode ir a outras cenas em que faça sentido. **Nada de móvel grande na frente nem personagem empurrado para o fundo.** |
| P04 | Ferramentas 3D e nitidez | fora, R12 | Não instalar nada. |
| P05 | Emotes sem rosto | aprovado, R12 | Os nove sinais da família A. Todo momento que já existe continua, com o desenho novo, e entram os extras. |
| P06 | Placas e cartazes | aprovado, R12 | A direção serve para o restante que precisar. |
| P07 | Sons | aprovado em 30/12 | Papel do GranaGo. Vibração curta de hoje no volume **C**, o mais alto. Teclado de hoje sem atraso na candidatura, com o som **A**, de mensagem enviada. Ajustes da reunião, da foto e do cordão de luz. Tudo parte dos sons de hoje, sem abafar. |
| P08 | Suspiros | aprovado, R12 e 30/12 | A gravação de hoje, em volume audível. Malu usa a outra. O chiado leve não é problema. |
| P09 | Oito respostas na tela | aprovado, R12 | As oito do [estudo](achados/rodada-12/som-e-visual.md). |
| P10 | A última imagem da semana | aprovado, R12 | Uma imagem e uma pergunta no lugar da lição. A lição vai para o caderno. |
| P11 | O combinado na hora do aperto | aprovado, R12 | Na Saúde, a escolha da semana 5 aparece na crise da 8. |
| P12 | O túnel, de novo na sua mão | aprovado, R12 | Semana 8 da Startup. Ele não comentou as falas da cena. |
| P13 | A brincadeira que virou objeto | aprovado, R12 | Placa do Kauã e papel da Lorena. |
| P14 | A sua frase no aviso | aprovado, R12 | Comparado em 31/12 com o art. 9º da Resolução CD/ANPD nº 15/2024, a pedido do dono. Não é parecer jurídico. |
| P15 | A vaga que você quase escolheu | aprovado, R12 | No epílogo, a vaga que a pessoa explorou com Rafa. |
| P16 | Cortes | aprovado, R12 | Lição e placar no fim da semana, e relatórios. Ficam as pistas, os selos, a maturidade do time e as evidências. |

Valem os limites da [conferência](achados/rodada-12/engajamento-conferencia.md) para P10 a P16.

## Comportamento aprovado, item a item

Vem das partes "Como se comporta" das rodadas 3 a 5. Quem implementa precisa cumprir isto; o protótipo mostra o resto.

- **J01 Plantão.** Quem não fez a bancada atende com a versão A. Se a pessoa mexe em outro gasto, a tela avisa que não foi isso que a Bia fez. As falas da semana 8 que citam o aplicativo combinam com a versão.
- **J02 Balcão.** Dados copiados do cartão com um toque, quase sem digitar. Salvar com campo vazio diz qual falta. Salvar o jogo funciona a qualquer momento. O requisito apontado volta na bancada da semana 6.
- **J03 Sábado.** Ficar em casa também é escolha. Com um convite só, a cena segue como hoje. A tela diz antes o que acontece com quem ficou sem você. Essa pessoa volta com algo bom.
- **J04 Três empresas.** Chama duas de três pessoas. Quem você não conhece se apresenta. A regra tem duas partes, e o celular da Bia mostra o efeito antes de confirmar.
- **J05 Leitura.** A regra em discussão fica na tela. Cada engano tem resposta própria antes do caso. A segunda pergunta também pode ser errada. A primeira tentativa continua registrada como hoje.
- **J06 A Bia responde.** O texto de verdade aparece dividido em frases para marcar. As falas dela servem para qualquer frase. Quem não escreveu pode escrever ali.
- **J07 e J08 Números.** Executar abre depois do palpite. A régua guarda os testes. No desafio, setas mudam a hora de uma em uma. Sem tempo e sem pontos.
- **J09 Comece fazendo.** Nenhuma resposta é errada. Quem prefere conhecer as pessoas primeiro segue pela chegada de hoje. A pergunta que aproxima de um dos três continua.
- **J10 Palavra difícil.** A explicação tem a voz de quem falou, não avança a conversa e vai para o notebook sem valer ponto.
- **J11 Por que terminou assim.** O jogo sabe se foi de primeira ou com ajuda, não qual resposta. A tela respeita isso.
- **J12 Ao pé da letra.** Frase montada com pedaços prontos. O dedo da Bia toca onde a frase mandou. Troca uma palavra e ela tenta de novo. Sem relógio, sem "certo" ou "errado".
- **J13 Por que isso está aqui.** O Jorge lembra metade, e errado; esperar em silêncio às vezes ajuda. Tirar, manter ou manter com data para rever. O resumo diz qual fonte ficou fechada.
- **J14 Bastão.** A ordem dos avisos conta. Um funciona e você vê. Pelo que faltou, a pessoa se vira sempre. O resumo do final ganha uma frase, sem nota. A caneca do Jorge continua onde está.
- **C01 a C04 Celular.** O número some quando você lê. O áudio só toca no toque, com texto embaixo. "Ler agora" ou "Depois". O grupo não conta nas três mensagens da semana. A conversa com a Joice mostra "Vocês pararam em". Começar por Papo, Fotos, Mapa e o aplicativo da empresa se faltar conteúdo.
- **C06 GranaGo com o Rafa.** Valor em centavos; zero ou diferente do recibo não passa, e a tela explica. Os passos são guardados sozinhos. Dá para recusar. Com a versão boa, nada some, e a reclamação do Rafa vira pedido. O conserto pede uma cena nova na quarta de manhã.
- **C07 Evolução.** Cada versão diz o que mudou, quem mexeu e o defeito que resta. A mesma situação de exemplo em todas. A decisão da pessoa aparece em "O que mudou". Simular só as três ou quatro ações de que a história fala: GranaGo lançar, excluir, cancelar, desfazer; ByeByeFumo preencher, parar no meio, salvar com pendência; Compasso consultar, resolver com descrição, reabrir.
- **C10 Notebook.** A coluna da esquerda mostra tudo. Fotos e bilhetes aparecem conforme as cenas. A mesa não pode virar um clique a mais.
- **C13 Aonde vou.** Ver no mapa não viaja nem gasta energia. O cartão avisa falta de energia ou prazo vencido.
- **T02 Telas.** Preferências sem rolagem. Quem liga Texto maior vê estes menus maiores também.
- **T04 Carregar.** Partida antiga mostra data e imagem. Apagar pede confirmação. Só dados da própria partida.
- **M06 Quando mexe.** Chegada, caminho e narração mexem mais. Diálogo comum fica quase parado. No incidente, tudo para: pessoas e som também. Um botão desliga tudo. Se o efeito falhar, fica a ilustração.
- **M07 Onde não.** Tela com números para comparar, o momento antes de decisão difícil, placas e rostos pintados, cenas que já são boas paradas, como a reunião da Torre.
- **V01 Voz.** Avançar ou pular corta a voz. No automático, o jogo espera a fala. Voltar e carregar ficam em silêncio. A reação curta não toca junto. Uma referência por pessoa, volume igual, som da sala contínuo. O texto fica sempre na tela.
- **V03 Ligação inteira.** O fundo e o som param enquanto todos esperam. Com a voz desligada, a cena fica como hoje.
- **H03 Pausas.** O sinal de continuar fica na tela. Na entrevista da Bia, o silêncio às vezes não rende, e a Tainá retoma. Sem pausa em sala vazia ou tela com números.
- **C09 Vagas.** O ícone fica o jogo todo. Depois da semana 1, mostra a decisão tomada e as outras vagas, como lembrete do que outra partida poderia viver.
- **H04 Ligação para casa.** Uma vez por partida, dá para não atender, e há retorno no recado do final. Motivo dele: "descrever a atividade é algo q realmente mt gente tem dificuldade".
- **H05 Curta.** Só ilustrações vistas; com menos de três, fica menor. A pessoa pode pôr uma frase sua embaixo. Movimento desligado mostra imagens paradas. Nunca obrigatório, sem ponto de amizade e sem final novo. Mandar é para uma pessoa só, que você conheceu.
- **H06 Livro.** A nota na margem é opcional: uma pronta ou escrita.

Os nomes `letra4`, `porque4`, `silencio4` e `ligacao4` ficam em `prototipos/ideias4.js`; `blusa5`, `curta5`, `bastao5`, `silencio5`, `casa5`, `frases5` e `volta5`, em `ideias5.js`; `fases5`, `vizinho5`, `papo5`, `mapa5` e `apps5`, em `aparelhos5.js`; `curta4`, em `curta4.js`; `fases6`, em `evolui6.js`; `apps6`, em `apps6.js`; `casa6` e `curta6`, em `ideias6.js`. As cenas animadas ficam em `vivo.js` (R4) e `vivo5.js` (R5).

## Onde uma decisão mexe na outra

1. **As versões do GranaGo.** J01, J09, C06, C07, C08 e D12 mostram o mesmo aplicativo. Uma tabela só diz o que ele tem em cada semana, e a escolha da bancada vale para todos.
2. **O sistema antigo da Saúde.** J02 e C07 mostram a mesma tela que trava.
3. **Uma conversa só.** C02, C03, C04, J03, J14, H04 e H05 usam o mesmo registro de mensagens. Ele vem primeiro.
4. **Voltar ao jogo.** T04, T05 e D4 mexem em Carregar e no salvamento. Mesma frente.
5. **Texto antes de voz.** J01, J05, J09, H01, H02, H03 e H10 mudam falas. V01 grava depois.
6. **Mapa.** C05 e C13 abrem o mesmo mapa.
7. **Histórico.** H06 e V01 (Repetir fala) mexem na mesma tela.

## Guardado, sem aprovação

Não implementar sem perguntar.

- Da R1, sem marca em 29/12: carta de alguém do estágio anterior. Nunca votados: a bancada da Saúde separar "perguntar à clínica" de "aplicar exemplo"; dizer onde está cada pessoa indisponível (C12 cobre em parte).
- Da R1, guardados: custo da semana do Otávio, negociar a exceção da RN-07, grampear falas (virou H06), ler em página única, item extra na mochila, dias até o semestre, "E se...?" vira caso, semana em episódios.
- Da R4: Janelas acesas, sem marca em 29/12.
- Da R5: "Da outra vez, você...", não marcada pelo dono na R5 nem em 29/12. J11 já compara com a melhor partida.

## Trocado: não volta atrás

O que já foi substituído. Se aparecer numa tela, numa captura ou numa cópia de teste, é versão antiga: diga onde está, não crie em cima. As páginas antigas continuam mostrando a proposta da época.

| Antes | Vale hoje | Código |
|---|---|---|
| Carinhas nos emotes | Os 21 sinais sem rosto | P05 |
| Conversa antiga do celular | Papo novo, com lista, citação e fotos | C02, C03 |
| DejaVu no jogo inteiro | A (Atkinson) no jogo, Source Sans 3 nos aparelhos, DejaVu só no SGC | D14 |
| Sombra oval embaixo do sapato | Silhueta da pessoa projetada pela luz | P02 |
| Móvel grande na frente do personagem | Objetos pequenos e desfocados, só com a câmera andando | P03 |
| Sons novos do GranaGo propostos na R12 | O de hoje, com tempo e volume certos; vibração C; confirmação A | P07 |
| Terceira manga da blusa | A blusa | H01 |
| Lição e placar no fim da semana | Uma imagem e uma pergunta | P10, P16 |
| Vozes Qwen3, Chatterbox, VoxCPM2 e MOSS | Higgs Audio v3, direção K, emoção em toda frase com `!` ou `?` | V02 |
| Primeira e segunda vozes do Joseph | A terceira, rouca e impaciente | V05 |
| Vozes em inglês | Fora. O texto em inglês continua | E04 |
| Jogo da rede pequeno, com instrução por cima | Arena com 80% da tela ou mais, uma instrução por vez | J18 |
| Largo da ladeira visto pela vista A | Vista B, "A curva"; Samuel de tranças | J17 |
| Nina de regata coral e short jeans | Camisa de andorinhas e short-saia | J19 |
| Sérgio no time do campeonato | Conserta o placar antes, na Galeria | J19 |
| Compatibilidade com saves da versão anterior | Dispensada; a versão nova começa do zero | — |

## Fora

| Item | Por quê |
|---|---|
| Modo turma e folha para a aula | O jogo é para uma pessoa sozinha. |
| Crie um caso para alguém resolver | Virou J08. |
| Aplicativo de rede social | Repete o que já existe. Ver C12. |
| Vídeo gerado por IA no curta | O movimento é feito em camadas. |
| Gente do caminho | Já há personagens suficientes. |
| Caderno de vistas | Desenhar é da Joice. |
| Trocar originais por comprimidos | Ver G13. |
| Visita obrigatória à recepção, baixar a energia para criar drama, usar a letra como nota | Descartadas na R1. |
| Voz da OpenAI ou do ElevenLabs | Ele perguntou da OpenAI na R9 e seguiu com o plano original: Higgs, neste computador. Não há recursos no ElevenLabs. |
| Falas sem tag de emoção em `!` e `?` | Ele achou monótonas na R10. |
| Móvel grande na frente do personagem | "Ficaram horríveis, honestamente." Ver P03. |
| Aplicativo de IA que responde de verdade | Prometeria mais do que o jogo cumpre. |
