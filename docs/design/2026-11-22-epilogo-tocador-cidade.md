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
| Arte, som e fechamento | Codex na integração, testes e produção local | Montar a moldura com CGs e cenários existentes. Reaproveitar arte do lugar no visor do tocador. Usar os efeitos existentes de papel, notebook, vibração e recompensa. Avaliar um clique de interruptor gerado localmente, com arquivo curto e proveniência. Testar três campanhas, modo pequeno e links do guia. |

O sinal de mapa fica reservado para ações que podem ser feitas agora. O painel continua a explicar impedimentos. O mural guarda, se o jogador pedir, só uma lembrança válida entre partidas. A foto pode ser retirada. Não entram nome, apelido, textos livres ou fatos privados nessa gravação. O efeito visual da luz tem versão estática. A vaga sugerida indica o problema da empresa, preservando o portal de candidaturas e a decisão de qual rota seguir.

### Checagem de integração

- [ ] Conferir 9,5 e 10, com saves antigos, eventos repetidos e HUD, em conjunto com a mensagem final.
- [ ] Rodar as três rotas, os quatro estados técnicos e os retornos de gabinete, além de abrir e fechar a moldura por toque e teclado.
- [ ] Verificar que a escolha musical respeita mudo, carregamento e silêncio explícito, sem alterar a trilha do próximo dia.
- [ ] Conferir mapa/lista, relógio, energia, familiaridade e cabeçalhos de chegada com movimento reduzido.
- [ ] Atualizar o guia HTML e os inventários e registrar o que ainda depende de jogadores e aparelhos reais.

### Som do quarto

O [interruptor](../../game/audio/local/ui/epilogo_interruptor.wav) foi gerado localmente com Stable Audio 3 Small SFX, revisão `05ca3857881c94a2b84026b1111c537d78f5f9f0`, tomada A, seed `221126`, 5 s, 8 passos e CFG 1. O prompt pediu um único clique mecânico de interruptor num quarto silencioso, gravado de perto, sem fala, música, fundo ou segundo clique. As tentativas de 1,2 s retornaram ruído quase contínuo. Nas tomadas de 5 s, o ataque isolado de A foi extraído em mono a partir do pico em 2,007 s, com `extract_ui_cue` e janela de 160 ms. O arquivo final tem 111 ms em PCM16 a 44,1 kHz, pico de −14,9 dBFS e um ataque concentrado em 11 ms. A composição reaproveita as CGs, a música, a vibração e os gestos do jogo.

## Verificações de base

- Em `50a65ce8`, a variante small do SDK passou em `avaliacao_projeto` (11) e `favores_avisos_sala` (10).
- A suíte de base `music_player` passou em oito casos e divergiu de duas capturas fixas de novembro. A comparação visual da nova interface usa diretório isolado, com persistência, foco e reprodução verificados separadamente.
- O Astra examinou as imagens de despedida existentes, conferiu as ferramentas locais de áudio, passou quatro testes CPU do tocador e 53 testes Python de cidade. As auditorias de conteúdo não equivalem a um playtest com pessoas.
