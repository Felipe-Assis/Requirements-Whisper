# Registro de decisões da evolução

Atualizado em 29/12/2026, depois dos votos da rodada 5. Junta as cinco rodadas num lugar só. **Leia este arquivo antes das páginas:** cada página mostra só a rodada dela. As palavras originais do dono estão em [votos.md](votos.md).

Situação de cada item: **aprovado**, **ajustar** (aprovado com mudanças que ainda faltam mostrar), **guardado** (boa ideia, sem aprovação) ou **fora**. Os códigos são estáveis: não renumere. "R3" quer dizer rodada 3. Quando duas rodadas divergem, a regra final está em "Vale hoje", e o que ela substituiu fica anotado.

**A implementação só começa depois da rodada 6 e do plano de orquestração**, com o ok do dono (R5: "Quero mais uma rodada antes"). O plano fica em [docs/plans](../plans/2026-12-29-evolucao-implementacao.md).

Nada disto está no jogo ainda. Só `CLAUDE.md` e `AGENTS.md` mudaram, no commit `e6694f3d`.

## Regras que valem para tudo

| Código | Vale hoje | Origem |
|---|---|---|
| G01 | O jogo é para uma pessoa sozinha. Nada que dependa de turma ou professor. | R2 |
| G02 | Texto maior é opcional e vem desligado. | R2, R3 |
| G03 | Sem personagens novos. A avó da ligação é só uma voz ao telefone. Quem recebe o bastão não aparece. | R4, R5 |
| G04 | Desenhar é da Joice, não de quem joga. | R4 |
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

## Jogar e aprender

| Código | Item | Situação | Vale hoje | Protótipo |
|---|---|---|---|---|
| J01 | Plantão da GranaGo | aprovado, R2 e R3 | A versão publicada na semana 6 chega à Bia na quarta da semana 8. A liberação fica em 1 a cada 10 até o plantão. Versão A e versão B têm problemas diferentes. | `plantao.js` |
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

## Celular, notebook e aplicativos

| Código | Item | Situação | Vale hoje | Protótipo |
|---|---|---|---|---|
| C01 | Celular com ícones nas três rotas | aprovado, R3 e R4 | Tela inicial, Papo, Fotos, Mapa, Agenda, Contatos, Notas e o aplicativo da empresa. No Corporativo, Ligações entra no lugar de Contatos. | `aparelhos4.js` (`celular4`) |
| C02 | Mensagens familiares, com grupo da equipe | aprovado, R3 e R4 | Lista, resposta citada, áudio, hora e tiques, sem copiar marca nem cor. | `aparelhos4.js` |
| C03 | Uma conversa só nos dois aparelhos | aprovado, R5 | O que chega na cena fica guardado nos dois. Ler em um marca como lido no outro. No notebook, "Mensagens" passa a se chamar Papo. O correio com anexos e relatórios fica à parte (sugestão do levantamento, a confirmar). | `aparelhos5.js` (`papo5`) |
| C04 | Mensagens que chegam sozinhas | aprovado, R4 e R5 | Até três pessoais por semana. Nada vence. Quem está na sala não manda. A semana 8 da Startup e a do Corporativo ganham uma cada. Nunca avisar ponto, conquista ou cobrança. | `papo5` |
| C05 | Mapa em tela cheia | aprovado, R4 e R5 | Um toque abre o mapa do jogo. Viaja só no tempo livre; no trabalho, consulta. | `mapa5` |
| C06 | O GranaGo no seu celular, com o Rafa | aprovado, R2 e R3 | Terça da semana 6, à noite. Lança, exclui, cancela. O defeito depende da versão escolhida. Quem conserta em casa atende o plantão com a versão B. | `celular.js` |
| C07 | Aplicativo que evolui | **ajustar**, R5 | Quatro momentos por empresa. O começo precisa bater com o roteiro. Pode mudar função e organização, não só acabamento. | `fases5`, `fases6` (R6, aguarda voto) |
| C08 | O aplicativo da outra rota | aprovado, R4 e R5 | Cena curta e opcional. Na Saúde e no Corporativo, o Rafa mostra o GranaGo. Na Startup, a página pública do ByeByeFumo ou uma notícia do Compasso, que é interno e não tem demonstração. Uma linha no notebook, sem prêmio e sem convite a trocar de rota. | `vizinho5` |
| C09 | Outros aplicativos da história | **ajustar**, R5 | Portal do Aluno, vagas, tocador, Copa, planilha, página da Joice. Aparecem quando a história os apresenta. Precisam do mesmo cuidado dos aplicativos das empresas, que **continuam**. | `apps5`, `apps6` (R6, aguarda voto) |
| C10 | Notebook como mesa | aprovado, R4 | Pastas, foto, bilhete, "Para continuar" e quem ensinou cada registro. Reabre onde a pessoa estava. | `aparelhos4.js` (`notebook4`) |
| C11 | O que vive em cada aparelho | proposta em resposta à pergunta da R4, sem voto próprio | SGC e wiki só no notebook. Conversas, planilha e páginas nos dois. Mapa, contatos e agenda no celular. | texto da R5 |
| C12 | No lugar de uma rede social | aprovado, R5 | Uma linha embaixo do nome nos contatos, papel novo no mural do campus, fotos no grupo da equipe. | texto da R5 |
| C13 | Aonde eu vou agora? | aprovado, R3 | O favor diz lugar, pessoas e prazo, e abre o mapa ali. Convite surpresa não ganha dica. | `aonde.js` |

## Telas e identidade

| Código | Item | Situação | Vale hoje | Protótipo |
|---|---|---|---|---|
| T01 | Uma cara por empresa | aprovado, R3 e R4 | Ver G09. A faixa do topo usa a cor da empresa. Marcado tem ✓; foco no teclado tem borda grossa e ▶. | `aparelhos4.js` (`marca4`) |
| T02 | Telas do sistema com a cara do jogo | aprovado, R3 | Preferências em quatro páginas, Carregar, Salvar e bancadas com o painel do notebook. Meio do caminho entre o novo e o atual, com ícones e o verde. | `cara.js` |
| T03 | Desligar voz e movimento | aprovado, R4 | Voz das cenas (desligada), Reações curtas (ligadas), Movimento na tela (no lugar de "Movimento dos personagens"). Botão de teste em cada um (está no texto da R4; o protótipo não mostra). | `aparelhos4.js` (`prefs4`) |
| T04 | Carregar que explica | aprovado, R2 e R3 | Semana, assunto e o que ficou em aberto. Automáticos em aba própria. | `volta.js` |
| T05 | Onde eu parei | aprovado, R5 | Tela curta ao retomar: o que você acabou de fazer, o que ficou no meio, o que vem agora. Pode ser desligada. **Decisão da coordenação, a confirmar:** juntar com a fala do colega que ele aprovou na R3 (depois de três dias ou mais), sem perder a fala. | `ideias5.js` (`volta5`) |

## Movimento

| Código | Item | Situação | Vale hoje |
|---|---|---|---|
| M01 | Oito cenas vivas | aprovado, R4 | Ônibus na chuva, casarão, terraço, república, servidores, quarto, escritório da Saúde e comemoração. |
| M02 | Seis chegadas | aprovado, R5; **ajustar** as discretas | Torre, fachada da Saúde, Mercado, Cineclube, Café da esquina e Copa da Torre. Algumas podem ser mais dinâmicas. Versão nova em `vivo6.js` (R6, aguarda voto). |
| M03 | Doze momentos da história | aprovado, R4 | Varal de chuva, reunião do incidente, ônibus parado, última mesa acesa, quem está filmando, ônibus da tarde, conversa no terraço, mural do campus, jardim da Joice, etiqueta no servidor, chegada na Saúde e a foto da blusa (era a terceira manga). Tempos no [parecer](achados/rodada-4/parecer-movimento.md). |
| M04 | Próximos lugares | direção pedida na R4; a lista não foi votada | Sala dos servidores, Galeria Estação, Academia Passo Livre, Centro Pontes, auditório, janela do Compasso, Café da Saúde e praça da despedida. |
| M05 | Sinais que ele quer ver | **ajustar**, R5 | Vapor do café, brilho de telas cujo conteúdo muda (como as luzes do servidor), nuvens, folhas caindo e árvores. Versão nova em `vivo6.js` (R6, aguarda voto). |
| M06 | Quando para | aprovado, R4 | Escolha, mensagem, atividade e número para comparar param o fundo com suavidade. Avançar corta qualquer movimento. A hora muda com a história. |
| M07 | O que não fazer | aprovado, R4 | Fundo que segue o mouse, vento na pintura inteira, uma pose virando outra com a câmera andando. |

## Voz

| Código | Item | Situação | Vale hoje |
|---|---|---|---|
| V01 | Voz em cenas importantes das três rotas | aprovado, R2 a R4 | Primeiro lote de até duas cenas por rota. Cena inteira ou nada. Fala com o nome da pessoa fica só em texto. Botão Repetir fala. |
| V02 | Programa de voz | **ajustar**, R5 | A B (VoxCPM2) foi melhor que a anterior e que a A, mas **nenhuma serve ainda**. Metas dele: menos robótica, pausas, entonação e inflexão no diálogo, coerência com as interjeições atuais, aceitar instruções, qualidade perto do ElevenLabs. Pergunta aberta: qual é o melhor modelo? Qwen3-TTS fora: puxa para Portugal. Na R6 ele autorizou testar Higgs Audio v3 e MOSS, e disse que o projeto é pesquisa. Quatro versões novas (C a F) aguardam a escuta dele; ver [voz.md](achados/rodada-6/voz.md). ElevenLabs é só referência de qualidade: não há recursos lá. |
| V03 | A ligação inteira | aprovado, R4 | Incidente do Corporativo, com Kauã e Jorge. É uma das três primeiras. |
| V04 | Ordem de gravação | decidido por mim a pedido dele, R4 | Entrevista na Saúde, entrevista da Bia e incidente. **Só depois dos textos fechados.** |

## História e texto

| Código | Item | Situação | Vale hoje | Protótipo |
|---|---|---|---|---|
| H01 | A blusa no lugar da terceira manga | aprovado, R5 | Semana 1, com a foto, as mensagens, o sonho da Joice e os testes. O nome interno fica. | `blusa5` |
| H02 | Onze falas com IA | aprovado, R5 | Tabela completa na [rodada 5](propostas-rodada-5.md#outras-cenas-com-ia). O fato de cada cena fica. | texto da R5 |
| H03 | Pausas | aprovado, R4 e R5 | "Caiu?", aposentadoria do Jorge, entrevista da Bia (silêncio como escolha) e incidente. Saúde ainda sem pausa escolhida. | `silencio5` |
| H04 | Ligação para casa | **ajustar**, R4 e R5 | Boa ideia, mas precisa parecer menos forçada e ir mais fundo. | `casa5`, `casa6` (R6, aguarda voto) |
| H05 | Curta do estágio | **ajustar**, R2 a R5 | Três lembranças, doze segundos, sem vídeo de IA. Uma imagem fica na parede, outra pode ser salva ou mandada a alguém. O coração aparece na foto depois. Trocar "A foto fica". Quem terminou duas rotas vê os dois curtas. | `curta4`, `curta5`, `curta6` (R6, aguarda voto) |
| H06 | Livro do estágio | aprovado, R4 e R5 | Marca no Histórico, com nota opcional no notebook. | `frases5` |
| H07 | Tem exceção? | aprovado, R5 | A exceção aparece junto do registro. | `volta5` |
| H08 | Tocar nas coisas do quarto | aprovado, R5 | No fim do dia, caneca ou bilhete respondem com uma frase. Sem contador. | texto da R5 |
| H09 | Print com o dedo | aprovado, R5 | Riscar uma captura para mostrar um problema à equipe. | texto da R5 |
| H10 | Revisão de chavões e localização | aprovado, R5 | Roteiro e propostas, com diretriz escrita ou um "humanizer". O [guia](achados/rodada-6/guia-de-texto.md) e a [lista de antes e depois](achados/rodada-6/textos-antes-e-depois.md) aguardam voto. Na R6: "pode ter um pouco mais de liberdade, desde que seja natural e humano". | texto da R6 |

## Defeitos e entrega

| Código | Item | Situação | Vale hoje |
|---|---|---|---|
| D00 | Doze defeitos, D1 a D12 | aprovado, R2 e R3 | Lista em [propostas.md](propostas.md#defeitos-encontrados-não-são-propostas). D3 precisa ser visto numa partida antes. D7 está resolvido em parte. D4 anda com T04. D12 refaz o desenho com o verde e os ícones do GranaGo. |
| E01 | Versão leve e versão completa | aprovado, R4 ("Depois" na R3) | As duas saem dos mesmos originais. Leve no navegador, completa para baixar. |
| E02 | Créditos com a origem de arte e voz | aprovado, R4 | Ver G11. O mesmo texto serve para a loja. |
| E03 | Guias dos agentes | **feito**, R4 | `e6694f3d`. |
| E04 | Voz em inglês | guardado, R4 | Pode virar pacote à parte. |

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

- Da R1, nunca votados: a bancada da Saúde separar "perguntar à clínica" de "aplicar exemplo"; a chegada da Saúde começar com o telefone da recepção; marca de rota concluída no portal; carta de alguém do estágio anterior; dizer onde está cada pessoa indisponível (C12 cobre em parte).
- Da R1, guardados: defender a mudança no comitê com o ensaio, custo da semana do Otávio, negociar a exceção da RN-07, grampear falas (virou H06), ler em página única, item extra na mochila, dias até o semestre, "E se...?" vira caso, semana em episódios.
- Da R4: Janelas acesas.
- Da R5: "Da outra vez, você...", não marcada pelo dono. J11 já compara com a melhor partida.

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
| Aplicativo de IA que responde de verdade | Prometeria mais do que o jogo cumpre. |
