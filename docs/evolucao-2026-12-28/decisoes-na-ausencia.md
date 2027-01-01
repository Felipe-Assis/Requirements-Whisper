# Decisões tomadas na ausência do dono

Em 29/12/2026 o dono autorizou implementar e pediu que a coordenação decidisse no lugar dele, consultando o Claude Fable 5.2 e o GPT-6.3-Astra. **Em 29/12 ele viu a lista e respondeu "Concordo com tudo"**, trocando só a voz do Joseph pela terceira. O que entrar depois disso volta a não contar como visto. Os pareceres completos estão em [pareceres](achados/implementacao/pareceres/).

Cada linha diz como desfazer. O que já vira texto ou código sai com `git revert` do commit da frente.

## Voz

| Questão | Decisão | Por quê | Como desfazer |
|---|---|---|---|
| Voz do Joseph (superada: ele escolheu a terceira) | A primeira: seca, séria, dá ordens | Os dois pareceres concordam. Ele pediu “mais séria e autoritária”. | Trocar a matriz em `docs/vozes/elenco.json`; as outras duas estão em `vozes/rodada-11/referencias/` |
| Exclamação em cena de madrugada, segredo ou cansaço | Sai baixa, com a marca `[baixo]` | O Fable viu que o programa projetava toda exclamação, até a da TIA NEIDE às 4h15 | Tirar a marca do trecho |
| Fala da Nathalia que ele citou | Volta a divertida do começo ao fim | Foi assim na rodada 9, que ele achou melhor | `roteiro11.py`, fala `s1` |
| Gravar o jogo inteiro sem a escuta dele | Primeiro três cenas piloto com texto fechado; o volume vem depois, atrás de uma opção desligada por padrão | Medida não substitui ouvido. Desligada, a voz não atrapalha quem joga | Não incluir o pacote de vozes |

## Texto

| Questão | Decisão | Por quê |
|---|---|---|
| “Os cara acha a maior graça” | Fica | Os pareceres divergem. Ele pediu mais gíria, e “os cara” já aparece em outras falas do Danilo |
| “Três já dá um bonde” | Volta para “grupo” | Divergem. O sentido fica claro, mas a graça do original é o Bento saber cuidar de grupo |
| “Caraca, mané!” | “Caraca!” | Divergem. Na tela, sem o tom, dá para ler como insulto a quem joga |
| “Geral” repetido e “Partiu” | Três trocas por “o pessoal” e “todo mundo”, e “Bora” | A palavra aparecia nove vezes |
| TIA NEIDE | Texto ajustado em seis falas | Ainda havia frase de efeito |
| Placar da TIA NEIDE | A narração mostra o recorde dela, sem dizer que está em primeiro nem que ninguém sabe quem é | O Astra viu que quem passou de 1760 pontos lidera, e que quem já conversou sabe |
| “Ideias da aula” (J15) | “Material de apoio”, menos onde a aula existe mesmo | Quem joga sozinho não tem turma |
| Termos tocáveis (J10) | Começam por deploy, CI/CD, sprint, homologação e carga tabágica, no máximo dois por fala | São os que mais aparecem sem explicação |

## História e sistema

| Questão | Decisão | Por quê |
|---|---|---|
| Parar no fim de cada onda | Não | Ele disse que revisa depois |
| J05 nas três rotas sem ele jogar o piloto | Sim, depois de o piloto da Startup passar por revisão. Opções com tamanho e plausibilidade parecidos | Aprovado; só faltava a prova |
| M04, lista de chegadas extras | Aprovada em três lotes, depois de M01 a M03 | Ele pediu variedade com coerência, sem cota |
| O que conta como mensagem espontânea (C04) | Cada conversa que alguém começa com quem joga, até três por semana. Grupo, e-mail, ligação, resposta e aviso de sistema não contam. A quarta muda de semana; nunca some | O teto é para não encher o celular |
| Correio e Papo | Uma conversa só nos dois aparelhos; o correio de trabalho continua separado | A conversa única foi aprovada na R5. Separar o correio é escolha nossa |
| Ligações (H12) e Vó (H04) | Onze no catálogo e até cinco por partida. A Vó manda áudio na sexta da semana 2. Na 8, quem joga pode responder ao recado dela. As ligações entram no fim de semana, antes de o jogo salvar e virar a semana | O Astra viu que, no ponto antigo, o jogo já estava na segunda-feira |
| Demonstração de outra rota (C08) | Semana 7, em casa, marcada como demonstração, com recusa sem efeito | Não finge uma escolha que a pessoa não fez |
| Curtas do final (H05) | Só três dados atravessam partidas: rotas concluídas, coração da foto e ordem dos aplicativos. Rota concluída é guardada pela rota, não pelo nome do final | Duas rotas podem ter o mesmo final |
| Aplicativos novos (C09) | Cada um aparece quando a história o apresenta. Um ícone só para os jogos | Aplicativos aprovados na R7 e na R8; os três jogos juntos, na R9 |
| Itens do Xô, Pombo! (C17) | Coisa leve sobe em 1,6 s e pesada em 3 s, com os mesmos pontos. Para voltar, 2,3 s nos quatro itens | Ele perguntou se eram só aparência. Aprovado em 29/12 |
| Quem revisa | Opus revisa Astra e Astra revisa Opus | Ele liberou os dois sem economia; quem escreve não revisa |

## O que continua esperando por ele

- Ouvir as gravações do jogo inteiro quando ficarem prontas. A direção já foi aprovada.
- Testar em celular de verdade. A emulação só prova o toque.
- Publicação e qualquer gasto. O envio dos commits foi autorizado ao fechar cada onda.

## Depois de 29/12, ainda não vistas pelo dono

| Questão | Decisão | Por quê e como desfazer |
|---|---|---|
| Chuva na terça da semana 6 (C16) | Na Startup, essa terça é seca. Na Saúde e no Corporativo, chove à noite | A cena do terraço e a noite com o Rafa são secas. Para voltar, retirar a exceção em `data/tempo.rpy` |
| Jardim da Joice na semana 5 (C16) | Conta como intervalo entre as pancadas | O fundo é nublado e a conversa é ao ar livre. A fala não muda |
| Placas e papéis sobre o cenário | Objeto pintado no estilo do jogo, sem texto, com o texto do jogo por cima. O que só repete a fala sai | Ele disse “Voce decide” em 30/12. As imagens entram na página de revisão |
| Sobras de recorte e móveis repetidos (D13) | Retocar só a área do defeito no fundo, sem perda no resto | O casarão tinha restos da mesa e a Central tinha duas cadeiras no mesmo lugar. Os originais estão no Git |
| Nome do prédio nas legendas do final | “Prédio da equipe”, igual ao mapa | Antes havia dois nomes para o mesmo lugar |
| Perguntas que o roteiro fazia e deixava sem fim | Gasto de mês fechado muda o mês em que a pessoa gastou; os catorze pacientes foram avisados pela Nathalia e pela encarregada | A releitura da história mostrou que ninguém respondia |
| Chegada na segunda visita | Não toca de novo no mesmo lugar e período | O lugar agora continua se mexendo sem ela, e repetir a mesma chegada cansa |
| Notebook no epílogo | Guarda a nota da entrega, a demonstração, o resumo e o álbum, e ganha o botão "Abrir a Mesa" | Não perde a página aprovada e liga o epílogo ao notebook do resto do jogo |
| Leitura em voz dos joguinhos ao voltar da pausa | Não repete a coluna de regras | Quem voltou já ouviu; repetir atrasa a retomada |
| Escolhas de quem joga nas cenas | Cerca de 70 perguntas com jeito de entrevista viram reação de conversa | Mesmo defeito que o dono apontou no Papo |
| Tintas da Joice recusadas na semana 7 | Na Saúde e na Startup não há segunda chance | A semana 8 dessas rotas não tem outra sexta livre, e voltar o relógio no epílogo era o erro corrigido. A resposta da Joice não promete outro convite |
| Encontros ao ar livre com Rafa, Guto e Seu Ivo na praça, Bento e Nara no Aterro e Tomás na orla | acontecem até as 19h | as falas citam sombra, pombo ou pôr do sol; nenhuma muda |
| Sala dos servidores no incidente do Corporativo | luz vermelha de pulso lento, numa sala vazia, sem sirene nem o prédio todo em vermelho | na história o alerta foi para um e-mail que ninguém abriu; piscada rápida também faz mal a quem é sensível a luz |
| Força do pulso vermelho na sala dos servidores | 1,3 (entre a proposta, 1,0, e a forte, 1,6), ciclo de 2,8 s | em 1,0 a luz quase não aparecia atrás da caixa de fala; em 1,6 a sala inteira ficava vermelha |
