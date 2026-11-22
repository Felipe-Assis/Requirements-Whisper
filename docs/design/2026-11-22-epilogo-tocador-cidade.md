# O fim do estágio e o que fica pelo caminho

O encerramento deve dar ao jogador um momento que valha guardar. O aparelho de som, os favores e os encontros pela cidade precisam dar a mesma sensação de fazer parte da história, com um gesto e uma resposta reconhecíveis. O plano cobre Ren’Py 8.5.3, as três campanhas e a partida em andamento, incluindo saves anteriores à mudança.

## Ponto de partida

| Frente | O que o jogo já faz | O que falta |
| --- | --- | --- |
| Encerramento | As rotas têm cenas próprias de entrega. A revisão técnica distingue quatro estados e a despedida considera a proximidade da equipe. No epílogo comum, vêm a capa, o painel, o resumo, as lembranças dos favores e a volta ao quarto. | Uma lembrança do percurso, apresentação final com espaço para captura voluntária e um convite concreto para jogar outra rota. A capa de conquistas e a de créditos usam a mesma imagem. [Epílogo](../../game/story/epilogue/scene_epilogo_conquistas_final.rpy) · [Avaliação](../../game/logic/avaliacao_projeto.rpy) |
| Pessoas | A Startup tem despedidas por afinidade individual. Saudação, convites e frases de equipe também variam nas três rotas. A Copa, a galeria e outros favores guardam escolhas e retornos. | O 10/10 individual não tem uma batida própria. A lista arredonda 9,5 para 10. Relações de Joice e dos favores têm critérios distintos dos pontos da equipe. [Amizade](../../game/logic/friendship.rpy) · [Contatos](../../game/scripts/mechanics/contacts_screen.rpy) |
| Aparelho de som | Um favor concluído pode render o aparelho. Ele reúne as faixas que já começaram durante a partida, guarda a seleção até o fim do dia e respeita as pausas da história. O Astra conferiu os 55 temas colecionáveis. | A interface tem lista de botões e instruções de teclado. Faltam uma apresentação visual da faixa, uma maneira curta de aprender no primeiro uso e uma indicação clara da diferença entre escolher, tocar e o silêncio da cena. [Tocador](../../game/scripts/mechanics/music_player.rpy) · [Regras de áudio](../../game/logic/music_player.rpy) |
| Cidade | Há rotinas de rota e passeios opcionais de NPCs conhecidos, inclusive sem favor ativo. Joice muda de lugar ao longo das semanas. A ação de um favor pode estar no painel de um prédio sem nenhum sprite. | Uma pista pública antes de abrir o painel. Há espaço para um passeio específico do Compasso, que tem menos reencontros públicos próprios que as outras rotas. [Convivência](../../game/data/convivencia.rpy) · [Mapa](../../game/scripts/mechanics/mapa_screen.rpy) |
| Passagens | O jogo já tem cartões de lugar e hora, transporte e fachadas por período. | A chegada direta ao Centro Pontes pula o exterior existente. Na última semana do Compasso, o corte do plantão para segunda-feira pode situar o dia junto da primeira imagem. [Chegadas](../../game/logic/cenarios_novos.rpy) · [Implantação](../../game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy) |

A rodada anterior fechou as 17 tarefas de produção e revisão registradas nas [levas de interações](demonstracoes-visuais/execucao-demais-levas.md). O caderno ainda registra propostas opcionais, como desenhar a mesa recolhida no reencontro do Jantar. Para esta revisão, a pista mais barata de consequência duradoura é mostrar, na placa do corredor de Nara, a legenda que foi combinada na partida.

## O que os pareceres encontraram

### Astra · Desfechos e relações

- A Saúde enquadra a avaliação com a CG `s6`. A Startup mostra a apresentação com `u5` e o Corporativo usa `c3` na janela de implantação. Essas artes situam cenas, enquanto o estado da cópia entregue determina a avaliação. As conquistas, os registros e o histórico já ficam no resumo e no notebook. O antigo bloco de troféus e depoimentos no epílogo está comentado. [Saúde](../../game/story/act5_implementacao/scene_21_avaliacao_final.rpy) · [Startup](../../game/story/rota_startup/st_18_lancamento.rpy) · [Corporativo](../../game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy)
- A soma da amizade da equipe influencia a despedida, com limiar de 30 na Saúde e 15 nas demais. Há outros ramos próprios, como o convite de férias da Startup e a caneca de Jorge no Corporativo. Joice entra pelos fatos da convivência e dos favores. Pelos dois ganhos auditados de chat e intermissão, seu teto teórico a partir de zero é 9. Isso não é uma prova de que toda combinação possível ficou abaixo de 10. [Avaliação](../../game/logic/avaliacao_projeto.rpy) · [Intermissão](../../game/logic/intermissao.rpy) · [Chat roteirizado](../../game/logic/chat_roteiro.rpy)
- O favor da foto de Joice distingue imagem escolhida, cópia, impressão privada, bilhete, recusa e descarte. A posse de uma cópia não autoriza mostrar qualquer versão. A lembrança comum usa somente as CGs vistas da rota ou a manhã do quarto. [Foto de Joice](../../game/story/favores/09_foto_joice.rpy)

### Astra · Sons e cidade

- O tocador desbloqueia uma faixa após reprodução real, inclusive com o mixer mudo. A seleção dura até a virada de dia e a cena pode suspendê-la. A auditoria identificou uma lacuna no visor: o caminho enfileirado pode aparecer antes de o decodificador começar. Uma imagem associada ao tema ajuda a lembrar a atmosfera sem afirmar onde a faixa foi ouvida. [Tocador e áudio](../../game/logic/music_player.rpy)
- Depois de conhecê-los, é possível encontrar Guto na praça, Nara no Aterro e pessoas da Copa em outros locais. Joice alterna campus, café, casa e praça conforme semana e convite. A oferta de Portfólio pode existir com a galeria vazia antes do aceite. Uma pista no mapa precisa vir da etapa que cabe agora, considerando tempo, energia, trajeto e acesso. Um encontro casual ou uma sala fechada não basta para acendê-la. [Convites e presença](../../game/logic/favores_mundo.rpy) · [Passeios](../../game/data/convivencia.rpy)
- A chegada ao Centro Pontes pode saltar direto à sala por uma opção de favor. A transição precisa apresentar o endereço, preservar o destino e cobrar uma vez. Em outro caso, a saída do plantão às 4h15 e a central às 15h de segunda já têm uma explicação na fala. O cartão situa o salto antes da explicação. Um exterior novo para a casa de Joice fica como escolha editorial posterior. [Chegadas](../../game/logic/cenarios_novos.rpy)

### Fable · Por que guardar alguma coisa

O Fable comparou fechar o quarto, ler três notificações numa tela de bloqueio e ter uma segunda-feira extra com tempo para uma última atividade. O quarto recupera um gesto da abertura e dá um fim definido. A tela de bloqueio faria a despedida parecer outro menu. O dia extra criaria uma oportunidade de convívio, mas amarraria a lembrança, a avaliação e a curiosidade pelo replay à mesma escolha de tempo.

O parecer recomenda tratar as três dimensões em sequência. O documento do notebook dá a devolutiva mesmo se a entrega falhou. A pessoa no celular fala de vínculo e convivência. O mural guarda uma cena, se o jogador quiser. A outra vaga fica para depois de apagar a luz. A pergunta de revisão é se alguém com uma falha crítica consegue explicar o que ainda precisa ser corrigido e lembrar de uma pessoa ou de um gesto ao descrever o fim. Isso precisa de um teste com jogadores.

## Alternativas

O GPT-6.2 Astra (`high`) comparou a mesa de lembranças, a despedida por telefone e a pergunta que fica no caderno. Também comparou pista no endereço, recado na agenda e descoberta por reencontro. O parecer único do Claude Fable 5.2 (`high`) retomou o quarto como espelho da abertura. Nele, o notebook conta o que se demonstrou, o celular traz a dimensão humana e a moldura guarda um momento. O convite de outra vaga vem depois. Um placar perderia a despedida. Uma CG por nota amarraria a beleza à aprovação técnica.

O recorte de execução precisa preservar o painel técnico, as conquistas, o resumo, os retornos dos favores, o autosave da semana 8 e a possibilidade de reiniciar. Nota técnica, amizade e material disponível para lembrar têm fontes próprias. Uma cena nova só pode afirmar uma visita, autorização ou desfecho que esteja salvo. A captura é iniciativa do jogador, com saída por toque e teclado. A cidade não revela salas privadas, personagens desconhecidos nem etapas secretas.

## Plano de implementação

O Claude Opus 5.5 (`high`) revisou os quatro pareceres. A coordenação adotou a ideia de fechar o quarto, a indicação junto ao endereço e o tocador com uma faixa de cada vez. O plano usa brainstorming e crítica de design em cada frente. O Orca registra dependências, modelos e resultados em `run_971e44a32e7d`. Trabalhos em paralelo têm worktrees e diretórios de teste próprios.

| Entrega | Modelo e esforço | Arquivos e critério de saída |
| --- | --- | --- |
| Quarto final | Claude Opus 5.5 `high` | `story/epilogue`, `scripts/mechanics/epilogo_vivo.rpy` e o quarto inicial se houver lembrança. A pessoa pode consultar notebook, celular ou mural e apagar a luz direto. Painel e resumo continuam consultáveis. A moldura mostra apenas arte elegível e sai mesmo em touch. Créditos e candidatura continuam alcançáveis. |
| Amizade | Claude Opus 5.5 `medium` | `logic/friendship.rpy`, contatos e HUD. Mostrar a fração correta e reconhecer o máximo real, com texto visível. O recado da despedida usa pessoas conhecidas e a leitura do valor atual. |
| Tocador | Claude Opus 5.5 `high` | `music_player.rpy` de tela, dados e lógica. Ficha ilustrada, ajuda curta, seleção e escuta. Testar uma faixa, coleção longa ou vazia, entrada inválida, salvar, mudar de dia, mudo e pausa da história. |
| Pista de favor | Claude Opus 5.5 `high` | `mapa_screen.rpy` e a consulta que já monta ações executáveis. Exibir um sinal no endereço em mapa e lista. Cobrir oferta sem sprite, etapas aceitas, retorno público, recusa, falta de energia e acesso privado. |
| Cidade e passagens | GPT-6.2 Astra `high` | Dados de convivência, placa do Portfólio, resolvedor de fachadas e implantação do Compasso. Acrescentar passeios fora do posto, a legenda escolhida, chegada ao Centro Pontes e indicação da segunda-feira. Preservar agenda, cobrança e posição da personagem. |
| Guia do jogo | GPT-6.2 Sol `low` | Descrever o primeiro uso do tocador, as etiquetas públicas de favor e o laço máximo. Conferir links e revisar o texto do encerramento após a integração. |
| Arte, som e fechamento | Codex na integração, testes e produção local | Montar a moldura com CGs e cenários existentes. Reaproveitar arte do lugar no visor do tocador. Usar os efeitos existentes de papel, notebook, vibração e recompensa. Avaliar um clique de interruptor gerado localmente, com arquivo curto e proveniência. Testar três campanhas, modo pequeno e links do guia. |

O sinal de mapa fica reservado para ações que podem ser feitas agora. O painel continua a explicar impedimentos. O mural guarda, se o jogador pedir, só uma lembrança válida entre partidas. A foto pode ser retirada. Não entram nome, apelido, textos livres ou fatos privados nessa gravação. O efeito visual da luz tem versão estática. A vaga sugerida indica o problema da empresa, preservando o portal de candidaturas e a decisão de qual rota seguir.

### Checagem de integração

- [x] Conferir 9,5 e 10, com saves antigos, eventos repetidos e HUD, em conjunto com a mensagem final.
- [x] Rodar as três rotas e os quatro estados técnicos, além de abrir e fechar a moldura por toque e teclado.
- [x] Verificar que a escolha musical respeita mudo, carregamento e silêncio explícito, sem alterar a trilha do próximo dia.
- [x] Conferir mapa/lista, relógio, energia, familiaridade e cabeçalhos de chegada com movimento reduzido.
- [x] Atualizar o guia HTML e os inventários e registrar o que ainda depende de jogadores e aparelhos reais.

### Som do quarto

O [interruptor](../../game/audio/local/ui/epilogo_interruptor.wav) foi gerado localmente com Stable Audio 3 Small SFX, revisão `05ca3857881c94a2b84026b1111c537d78f5f9f0`, tomada A, seed `221126`, 5 s, 8 passos e CFG 1. O prompt pediu um único clique mecânico de interruptor num quarto silencioso, gravado de perto, sem fala, música, fundo ou segundo clique. As tentativas de 1,2 s retornaram ruído quase contínuo. Nas tomadas de 5 s, o ataque isolado de A foi extraído em mono a partir do pico em 2,007 s, com `extract_ui_cue` e janela de 160 ms. O arquivo final tem 111 ms em PCM16 a 44,1 kHz, pico de −14,9 dBFS e um ataque concentrado em 11 ms. A composição reaproveita as CGs, a música, a vibração e os gestos do jogo.

## Decisões na implementação

- **Quarto.** O cartão de abertura recebe o estado da cópia entregue. O quarto oferece notebook, celular, mural e tocador se o jogador o recebeu. A nota curta, o relatório da oficina e o resumo podem ser consultados pelo notebook. A foto usa até três CGs próprias por rota, selecionadas entre as já vistas, e a manhã da abertura. A moldura toma a tela e recua com um toque, Enter ou Esc. A foto no próximo quarto inicial é optativa. Depois da luz apagada, uma vaga diferente fica como convite e o portal reapresenta todas as vagas no recomeço.
- **Vínculos e favores.** O primeiro 10/10 recebe o texto “Laço firme” no aviso e no contato. Os recados no quarto usam os contatos conhecidos com valor máximo ou o mais próximo. A avaliação técnica continua vindo dos ensaios. No mapa e na lista, as etiquetas descrevem o gesto possível agora: convite, combinado ou voltar para conversar.
- O tocador usa arte existente em 16 famílias de lugares. A imagem e o texto dão contexto para a faixa. A lista começa a tocar ao selecionar, e os botões do visor deixam folhear sem mudar a música. A faixa pode ficar suspensa durante o silêncio do roteiro. O `get_pos` do motor confirma quando a reprodução realmente começou. No WebAudio, a seleção explícita agora libera o buffer anterior antes de iniciar outro, após reprodução do problema e contraprova em Chromium com toque.
- A cidade ganhou uma visita de Rosângela à feira da praça na semana 8. Jorge e os outros profissionais cotados continuam nos compromissos que já ocupavam sua agenda. Na galeria, a placa relembra a legenda aprovada. No Centro Pontes, a entrada aparece uma vez antes da sala. A segunda-feira da implantação aparece já na chegada à Central, às 15h. A arte existente atende às duas passagens.
- A verificação de áudio recuperou duas deixas de cenas que haviam mudado de texto: a caneta no vidro no Startup e o sinal de chegada à noite do campus. A suíte CPU de áudio passou nos 81 casos depois do ajuste.

## Verificações de base

- Em `50a65ce8`, a variante small do SDK passou em `avaliacao_projeto` (11) e `favores_avisos_sala` (10).
- A suíte de base `music_player` passou em oito casos e divergiu de duas capturas fixas de novembro. A comparação visual da nova interface usa diretório isolado, com persistência, foco e reprodução verificados separadamente.
- O Astra examinou as imagens de despedida existentes, conferiu as ferramentas locais de áudio, passou quatro testes CPU do tocador e 53 testes Python de cidade. As auditorias de conteúdo não equivalem a um playtest com pessoas.

## Verificação integrada

- Ren’Py 8.5.3, variante de tela pequena: Saúde, Startup e Corporativo chegaram ao menu final com a nota da própria rota e o resumo lido pelo notebook. Foram 37 asserções nas três campanhas. Os dez casos do epílogo passaram com 60 asserções. Edição anterior: um save sintético feito no painel de `50a65ce8` retomou o novo quarto e abriu o resumo.
- Passaram 8 casos de cidade e Compasso, 13 de avisos no mapa, 11 de rolagem por toque, 6 de amizade e 81 testes CPU de áudio. A suíte de preferências oscilou em execuções intermediárias e passou de novo. O lint do checkout ainda informa a prioridade antiga em `game/tests/playtest_campus.rpy`. O pacote HTML5 de produção, sem esse teste, passou no lint e na verificação de tamanho e conteúdo.
- O Chromium emulado a 844 × 390 confirmou a reprodução real de uma faixa selecionada por toque e os gestos no mural, incluindo fechar a moldura, guardar a lembrança e removê-la. A inspeção revelou que “Jogo salvo” cobria parte do botão “Apagar a luz”. A posição do botão foi corrigida, a captura confirmou os dois rótulos legíveis e o toque com o aviso ativo abriu o convite. No guia HTML, as três linhas de oito semanas e as cinco ligações da revisão funcionaram em desktop e em largura móvel.
- A validação humana deve medir se quem acabou a rota consegue dizer o que ensaiou, o que faria diferente e de quem lembra sem depender da nota. Safari no iPhone e celulares reais ainda precisam de teste, assim como a escuta do interruptor e dos volumes em alto-falante e fones.
