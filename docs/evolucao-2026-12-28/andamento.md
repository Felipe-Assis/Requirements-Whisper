# Andamento das propostas

Todas as propostas aprovadas desde a primeira página, com o estado conferido no código em 30/12/2026. O que cada código quer dizer está nas [decisões](decisoes.md). O que uma frente deve à outra está nos [encaixes](achados/implementacao/encaixes.md). Atualizar a cada junção.

**Estados.** *No jogo*: dá para ver jogando. *Base pronta*: o código entrou, mas ainda falta a tela ou a cena. *Em revisão*: feito numa cópia, outro agente confere. *Sendo feito*. *Espera o dono*. *Pendente*: aprovado e sem começar.

## Telas e identidade

| Código | Item | Estado | Falta |
|---|---|---|---|
| T01 | Uma cara por empresa | No jogo, em parte | Salvar, Carregar e Preferências; aparelhos na 2A e 2B |
| T02 | Preferências, Salvar, Carregar e bancadas com a cara do jogo | No jogo | desde `e7e9045f` |
| T03 | Desligar voz e movimento, com botão de teste | No jogo | a voz das cenas ainda não tem gravação |
| T04 | Carregar que explica | No jogo | desde `e7e9045f` |
| T05 | Onde eu parei | No jogo | desde `e7e9045f` |
| T06 | Marca de rota concluída no portal | Sendo feito | 2E |
| T07 | Só o texto na tela, opção nas Preferências | No jogo | desde `66b6fa64`; faltam os corpos cortados que a caixa escondia |
| J10 | Toque na palavra difícil | Base pronta | peça na main; falta marcar as palavras nas falas (1C) |
| P06 | Placas, cartazes e papéis | No jogo | folhas da prova na 1C |
| P09 | Oito respostas na tela | Sendo feito | 1D, 2A e 3D; vibração e foto na 1G |

## Celular, notebook e aplicativos

| Código | Item | Estado | Falta |
|---|---|---|---|
| C01 | Celular com ícones | Sendo feito | 2A |
| C02 | Mensagens com lista, citação, áudio e tiques | Sendo feito | 2A |
| C03 | Uma conversa só nos dois aparelhos | Base pronta | assunto no cabeçalho já aparece; telas na 2A e 2C |
| C04 | Mensagens que chegam sozinhas | Pronto | na main desde 31/12 (2C) |
| C05 | Mapa em tela cheia no celular | Sendo feito | 2A |
| C06 | GranaGo no seu celular, com o Rafa | Pendente | 3A |
| C07 | Aplicativo da empresa que evolui | Na main, em `df8573a6` | a história já publica os três; falta conferir com o celular e o notebook novos |
| C08 | O aplicativo da outra rota | Pendente | 3E |
| C09 | Outros aplicativos da história | Sendo feito | tabela de quando aparecem; telas na 2E |
| C10 | Notebook como mesa | Sendo feito | 2B |
| C11 | O que vive em cada aparelho | Sendo feito | telas na 2A e 2B |
| C12 | Linha embaixo do nome, mural e fotos do grupo | Pronto | na main desde 31/12 (2A e 2C); largura das fotos a conferir com a 2B |
| C13 | Aonde eu vou agora? | Sendo feito | 2A |
| C14 | Câmera em Fotos, filtros e álbum | Na main, em `e7d325a2` | 24 fotos no álbum; mostrar a mais gente e câmera na foto da Joice, votadas em 30/12, a fazer na 2F |
| C15 | Cabe Mais Um | Base pronta | ícone na 2A, convites após a 2C |
| C16 | Tempo do jogo numa tabela | Sendo feito | celular e mapa na 2A |
| C17 | Frescobol e Xô, Pombo! | Base pronta | ícone na 2A, convites após a 2C |

## Movimento, luz e transições

| Código | Item | Estado | Falta |
|---|---|---|---|
| M01 | Oito cenas vivas | No jogo | desde `eee91a8b` |
| M02 | Seis chegadas | No jogo | desde `eee91a8b` |
| M03 | Doze momentos da história | No jogo | desde `eee91a8b`; a chegada na Saúde ficou com a versão que já estava na main |
| M04 | Próximos lugares | No jogo | desde `eee91a8b` |
| M05 | Vapor, telas, nuvens, folhas e árvores | No jogo | desde `eee91a8b` |
| M06, M07 | Quando para e o que não fazer | Sendo feito | regras conferidas em cada cena |
| M08 | Chegadas em mais lugares, com pular | No jogo | desde `eee91a8b` |
| M09 | Letreiro com o nome do lugar | No jogo | desde `eee91a8b`, sozinho na tela na primeira visita |
| M10 | Água viva | No jogo | desde `94c635af` |
| M11 | A onda vira o mês | No jogo | desde `94c635af` |
| P01 | Luz do lugar no personagem | Parcial | só nas seis primeiras cenas; `evo/luz-gente` leva às demais; falta conferir na web e no celular |
| P02 | Sombra projetada | No jogo | junção `ed7f800f`; falta ver na web e em celular |
| P03 | Objetos pequenos na aproximação | No jogo | onze cenas, junção `db9db138` |
| P05 | Emotes sem rosto | Na main, em `f68c5800`; falta o celular | 21 sinais com gesto e lugar próprios (`c85fcfd5`), inteiros nas 89 falas; aplicar depois das falas e do encaixe |
| D13 | Personagens que não encaixam | No jogo | junções `1fbb231e` e `4c5d7f8c`, com a sombra dos bancos; faltam os corpos cortados que a caixa de fala escondia |
| D14 | Fonte padrão do jogo e dos aparelhos | Aprovado pelo dono, falta fazer | opção 1 (Source Sans 3 ajustada) dentro do celular e do notebook, DejaVu no SGC, opção A no resto, inclusive nas bancadas; troca depois de 2A, 2B, 2D e 2E |

## História e falas

| Código | Item | Estado | Falta |
|---|---|---|---|
| H01 | A blusa no lugar da terceira manga | Sendo feito | pronta na cópia; revisão |
| H02 | Onze falas com IA | Sendo feito | idem |
| H03 | Pausas dramáticas | Sendo feito | idem |
| H04 | Ligação para casa | Pendente | 3E |
| H05 | Curta do estágio | Pendente | 3D |
| H06 | Livro do estágio | Sendo feito | 2B |
| H07 | Tem exceção? | Sendo feito | 2B |
| H08 | Tocar nas coisas do quarto | Pendente | 3D |
| H09 | Print com o dedo | Pendente | 3E |
| H10 | Falas naturais no jogo inteiro | Sendo feito | onze lotes aplicados na cópia; revisão e tradução |
| H11 | A ficha que volta | Pendente | 3B |
| H12 | Ligações de outras pessoas | Pendente | 3E |
| H13 | 31 contradições | Sendo feito | pronta na cópia; revisão |
| H14 | Fatos pequenos | Base pronta, em parte | Joice, Bento e TIA NEIDE estão nos joguinhos; idades e visto da Ingrid não tinham frente e passam à 2C e à 3C |
| H15 | Telefone da recepção na Saúde | Pendente | 3B |
| H16 | Abertura com o papel na geladeira | Sendo feito | 3F |
| H17 | Rafa na cozinha, semana 2 | Sendo feito | 3F |
| H18 | Nome na areia com a Joice, opcional | No jogo | desde `94c635af`; falta traduzir |
| P10, P16 | Última imagem da semana e cortes | Sendo feito | textos na 1C; tela na 2A; lição no caderno na 2B |
| P11 | O combinado na hora do aperto | Pendente | 3B |
| P12 | O túnel, de novo na sua mão | Pendente | 3A |
| P13 | A brincadeira que virou objeto | Sendo feito | Corporativo na main (3C); Startup na 3A |
| P14 | A sua frase no aviso | Em revisão | 3A; texto comparado com a ANPD em 31/12, em prova |
| P15 | A vaga que você quase escolheu | Pendente | 3E e 3D |

## O que se joga

| Código | Item | Estado | Falta |
|---|---|---|---|
| J01 | Plantão da GranaGo | Pendente | regra das versões pronta; 3A |
| J02 | Uma tarde no balcão da clínica | Pendente | 3B |
| J03 | A semana acontece sem você | Pendente | 3A |
| J04 | Três empresas, um problema só | Pendente | 3D |
| J05 | Acertar precisa exigir leitura | Pendente | 3A, 3B e 3C |
| J06 | A Bia responde ao que você escreveu | Pendente | 3A |
| J07, J08 | Números de perto e desafio do Kauã | No jogo | junção `95f8aa4c` |
| J09 | Comece fazendo | Pendente | 3A |
| J11 | Por que terminou assim? | Pendente | 3D |
| J12 | Ao pé da letra | Pendente | 3A |
| J13 | Por que isso está aqui? | Pronto | na main desde 31/12 (3C) |
| J14 | Passagem de bastão | Pendente | dados prontos; cenas na onda 3 |
| J15 | Bancada sem "Ideias da aula" | No jogo | junção `95f8aa4c` |
| J16 | Defender a mudança no comitê | Pronto | na main desde 31/12 (3C) |
| J17 | O robô sou eu, na Rua da Ladeira | No jogo | faltam as falas novas e as quatro voltas ao largo, aprovadas em 31/12 (frente `evo/criancas`) |
| J18 | "Feche a saída" com o jogo no centro da tela | Sendo feito | pedido do dono em 31/12 |
| J19 | A gente da cidade | Sendo feito | aprovada pelo dono em 31/12; frentes de arte e de história abertas; equipe da Saúde e Rafael depois da 3B e da 2C |

## Som, voz e entrega

| Código | Item | Estado | Falta |
|---|---|---|---|
| P07, P08 | Sons e suspiros | No jogo | papel, foto, cordão, suspiros, vibração, candidatura e reunião; junções `cfa8dc11` e `820dd8b6` |
| V01 | Voz nas três cenas, nas apresentações e 3 falas por pessoa | Sendo feito | escolha das falas e tocador; gravar quando a placa de vídeo estiver livre |
| V02, V05 | Programa e voz de cada pessoa | Base pronta | direção aprovada; regravar as monótonas; gravação autorizada de novo em 31/12; 50 vozes prontas, faltam Yasmin e Samuel |
| V03, V04 | Ligação do incidente e ordem | Pendente | 4C |
| E01 | Versão leve e versão completa | Leve na main, em `5c324a1b` | 703 arquivos e 442 MB na medição, sem as mudanças seguintes; falta medir de novo, conferir em celular real e decidir as vozes |
| E02 | Créditos de arte e voz | Pendente | 4D |
| E03 | Guias dos agentes | Feito | |
| E04 | Voz em inglês | Guardado | |

## Defeitos encontrados

| Código | Item | Estado |
|---|---|---|
| D1, D2, D3, D4, D5, D6, D8, D9, D11 | Joseph e os "0 casos", contagem de decisões, botão cortado, salvamentos, energia, favor sem nome, prédio trocado, prazo inexistente, cabeçalho do celular | No jogo |
| D7, D12 | Aviso do que falta na bancada do GranaGo e total que não soma | Sendo feito, 1D |
| D10 | Aba do notebook na leitura em voz | Sendo feito, 2B |

## Fora

P04, ferramentas 3D: não instalar. As outras ideias descartadas estão em [decisões](decisoes.md#fora).

**30/12, noite.** Pedido novo do dono: cena bonita do mar, pessoas que reagem às fotos e uma abertura com lugar, curso e motivo. Quatro propostas independentes, três personas e a crítica do Astra viraram a página [abertura-e-mar.html](abertura-e-mar.html), com as duas cenas jogáveis. **Espera o voto dele; nada entrou no jogo.** Correção sem voto, já feita: o refeitório da Torre falava em baía na janela, e a imagem mostra árvores e prédios.

**30/12, 21h45.** O dono votou na página da abertura e do mar: gostou de tudo, com três trocas de lugar. A conversa do Rafa vai para a cozinha, o nome na areia fica com a Joice, mais tarde e opcional, e a onda que apaga o escrito vira a passagem de janeiro para fevereiro. Itens H16, H17, H18, M10 e M11, e C14 ampliada, nas [decisões](decisoes.md). Frentes 3F e 3G.

**30/12, 23h.** A segunda passada da Rua da Ladeira está fechada em [final-2.md](achados/implementacao/comunidade/final-2.md): Samuel faz dupla com a Yasmin, a vista é da laje dele, quatro pessoas do elenco passam por lá e a piada do Pingo usa a ideia dos jogos do celular. O dono vê o menino, a vista e os planos antes de entrar no jogo.

**30/12, 23h35.** Estado das frentes:

- **Ladeira:** aprovada pelo dono, com o Samuel de tranças e a vista "A curva". Direção plano a plano em [direcao.md](achados/implementacao/comunidade/direcao.md).
- **Só o texto (T07):** mancha da mesa clara resolvida em `dd6a15c0`. Página `so-o-texto.html` aprovada pelo dono às 23h40. Revisada pelo Astra e na main em `66b6fa64`.
- **Mar (3G):** `6ce07e4f`, com 60 quadros por segundo também na inscrição. Último retoque na espuma. Revisão do Opus em curso sobre `414c5afd`.
- **Movimento (1A):** `30f23624`, pausa nas leituras e letreiro na primeira visita. Astra relê. O mapa passa a dizer "Casa da Joice".

**31/12, 11h20.** O lote 3 está na main local (`fdd4f60b`): Saúde das semanas 1 a 8 e os sons novos. O dono aprovou a [divisão das falas da Saúde](quem-fala-na-saude.html) e a troca do Corporativo, e as duas estão sendo aplicadas. A Saúde passa de 724 para 741 falas de história: nenhuma cena encurta para bater porcentagem. Yasmin e Samuel seguem fora do jogo até o dono ouvir as vozes e ler as falas novas; a crítica do Opus já voltou e as trocas estão sendo aplicadas em `criancas.md`.

**31/12, 11:37.** Lote 4 na main local (`9ee38387`): textos finais e a sombra da Iara. Com o Astra: luz do dia nas três rotas e as revisitas da Yasmin e do Samuel.

**31/12, 11:49.** Aberto para o dono: [o que falta aprovar](para-aprovar-3.html). As falas da Yasmin e do Samuel foram gravadas em duas vozes de prova cada. As revisitas passaram pela [crítica do Opus](achados/implementacao/entregas/criancas-revisitas-critica.md), aceita inteira, e o Astra fechou o [roteiro completo](achados/implementacao/entregas/criancas-revisitas.md), com 151 linhas. Nada das crianças entra no jogo antes da resposta. A gravação dos adultos voltou.

**31/12, 13h40.** Entraram na junção (`7c555217`) 389 falas reescritas das três rotas, da cidade e dos favores: lidas pelo Astra, revisadas pelo Opus, com piada e jeito de cada pessoa preservados. Nenhuma cena encolheu (109.354 para 110.684 palavras). Pedido novo do dono: mensagem de celular um pouco mais informal, do jeito de cada um, e curtir mensagem no Papo ([pedido](achados/implementacao/pedidos/papo-informal.md), [curtir](achados/implementacao/pedidos/curtir.md)). As gravações de referência das 49 vozes estão na conferência.

**31/12, 13h50.** Na junção (`14bdff01`): 1.001 mensagens do celular mais informais, cada pessoa do seu jeito, com médicas e grupos de trabalho escrevendo certo; tempo livre da Startup completo (14.360 para 15.545 palavras, 8% a mais); áudio da Claire; direção de 508 falas com voz, incluindo os nove áudios da Joice. Das 49 gravações de referência com emoção, 35 entraram no elenco com a da Bia, a da Yasmin e a do Samuel; 14 estão sendo refeitas porque a voz subiu demais. Em seguida, as três cenas inteiras. O cabelo preso da Nina foi conferido e aprovado. O "Feche a saída" voltou para um último conserto: a partida continuava andando enquanto se lia a fala do fim da sala.

**31/12, 18h20.** A pedido do dono, a prioridade é juntar, terminar o planejado e dar unidade. Coisa nova só para preencher lacuna ou ligar duas partes. Três correções em curso (`evo/fotos`, `evo/3e`, `evo/relogio`). Abre a costura: uma regra só para transição, entrada, câmera, luz, telas e som, com a lista do que foge dela, e o conserto depois que as três voltarem. As músicas antigas ficam.

**31/12, 22h10.** A pedido do dono: auditoria independente em duas metades (o que se vê, com o Opus; história, sistemas e junções, com o Astra), piso de acabamento em todas as cenas e achados guardados em [achados/auditoria-final](achados/auditoria-final/README.md). As ligações entraram na junção (`7828f361`). Em curso: acabamento, ladeira, falas de quem joga no Papo, pendências, relógio e costura das cenas.

**01/01, 3h43.** A conferência dos planos de história, mecânicas e telas terminou: 1.506 itens, nenhum perdido, 93 parciais quase todos por voz que ainda está na fila. A conferência de cena e som continua e já achou três faltas (foto final da Saúde parada, copa imóvel em janelas, saguão do elevador sem som), entregues à frente `evo/janelas`. Lugares abertos e luz nas pessoas voltaram aos autores com quatro correções cada. A ladeira regrava os filmes da página de antes e depois.

**01/01, 17h20.** A 2.0.1 está no ar nos quatro canais do itch.io e a `main` está no GitHub. A 2.0.2 se junta em `evo/junta`: correções do celular, capa nova, telas antigas fora do jogo e folhas que não puxam mais o caixilho. A tela de título viva está na frente `evo/tela-titulo`, com o primeiro desenho pronto e três ajustes pedidos (luz do caderno, escurecimento e contraste do subtítulo). O guia visual com as fotos da 2.0.1 espera a foto dessa tela.

**01/01, 19h30.** A 2.0.2 está na `main` local (`da7aea2e8`), com a prova fechada: 95 itens no computador, 20 no modo celular, três rotas por toque e a Saúde em modo seguro. O navegador foi enviado às 19h28 e os três pacotes de computador estão subindo. Para a 2.0.3 ficam a Ladeira à noite (`evo/conferir-encaixes`), o “Voltar (Esc)” no celular e o botão da página em telas baixas. O guia visual espera a foto da nova tela de título.

**01/01, 21h30.** A 2.0.3 foi enviada aos quatro canais do itch.io, com o macOS ainda em processamento. Guia visual e catálogo atualizados. Falta ver o jogo rodando na página pública e ouvir o dono sobre as ideias em espera e a limpeza do C:.
