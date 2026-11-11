# O jogo atual

Pasta principal: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`. Consulte o [atlas integral](catalogo/integral.html) para cenários, personagens, figurinos, documentos e capturas; o [plano visual de sidequests](catalogo/sidequests.html) apresenta propostas e demonstrações locais.

## Campanha e rotina

O protagonista universitário começa no quarto, prepara a mochila e escolhe um estágio. As três rotas acompanham oito semanas: ByeByeFumo, aplicativo clínico; GranaGo, aplicativo financeiro estudantil; Compasso, módulo de chamados do Grupo Vértice que convive com o legado SGC.

O mapa mostra destinos, pessoas e atividades disponíveis. O relógio, energia, trajetos e agenda limitam as atividades. Dentro de um prédio, “Outras salas” troca diretamente entre salas abertas sem nova viagem. Sete ambientes têm exploração de objetos configurada; os demais não permitem clicar em todo móvel desenhado.

## Trabalho, aprendizagem e companhia

O notebook reúne registros e documentos. Oficinas simulam cadastro clínico, exclusão/organização de gastos e chamados; artefatos vivos refletem os estados experimentados e distinguem evidência de intenção. As decisões da campanha afetam projeto, relações e desfechos. Aulas e estudo oferecem situações para aplicar conceitos ao estágio.

Joice acompanha as três rotas, com agenda, figurinos, conversas e memória de marcos explicitamente compartilhados. Os novos looks de praia e vestido preto, o gesto de chiclete e os animais ainda pertencem aos estudos visuais; não foram adicionados à seleção de figurinos da campanha.

## Direção de arte e fechamento concluído

A [revisão do elenco](catalogo/estilo-elenco.html) usa Emily, César, Lucas, Daiana, Tainá, Otávio, Bia, Kauã, Ingrid e Joice como referências de desenho. O [plano de fechamento](plans/2026-11-10-fechamento-arte.md) registra a correção concluída dos 18 sprites de Joice e das sete identidades com diferenças de acabamento, incluindo roupas alternativas e expressões. Originais e procedência ficam preservados; Rayane e Ítalo mantêm suas proporções aprovadas.

## Próxima expansão, ainda proposta

Os [14 roteiros completos](roteiros/favores/README.md) já foram escritos e revisados por continuidade. Cada um tem símbolo SVG, cenas dialogadas, escolhas e retornos. A aba **Conquistas** consulta os desbloqueios reais da partida; a aba **Favores** registra aceites efetivos. Ambas ficam em Mochila → notebook. A ajuda a Joice na semana 3 já dispara o aviso “Favor aceito”, com símbolo, nome, animação e som. As outras histórias ainda precisam ser integradas à campanha. O Centro Pontes foi reposicionado no estudo de mapa para a área residencial ao pé do morro, sem alterar ainda a cidade jogável.

A [direção de áudio](design/audio-direcao.md) descreve música, ambiência, efeitos de objetos e feedbacks de HUD/menus. O [inventário por roteiro](design/audio-cenas.csv) lista 94 arquivos atuais e separa comandos existentes de propostas para regeneração futura.

As 14 sidequests cobrem campus, mostra, prova, feira, cinema, fotografia e pequenos projetos de arte, loja, academia, voluntariado e cuidado animal. Helena, Nara, Sérgio, Malu, Aline e Bento têm estudos visuais, ainda sem integração narrativa. Pingo é o cão caramelo de Bento. O gato preto ligado a Joice aparece no jardim do prédio dela; a prévia permite escolher um nome, mas só a futura integração guardará isso no save e nas mensagens do jogo.

Prioridade de implementação: um encontro curto de Joice ou Nara, com aceitar/adiar/recusar, duas visitas, objeto e retorno; depois mapa e agenda; só então ampliar o conjunto. O caderno HTML demonstra interações, não executa a campanha nem grava no save. O [mapa de memórias](design/conquistas-cidade-proposta.md) também é proposta.

## Como avaliar

### Recompensas e mundo que muda — revisão de roteiro

A [matriz de consequências dos favores](design/recompensas-favores.md) reforça itens persistentes, alterações de cenário, acessos opcionais e referências em encontros futuros. Esta é especificação de histórias ainda documentais: no runtime atual o registro `favores_aceitos` guarda o aceite, não conclusão nem recompensa. Abrir o notebook não entrega itens ou concede acessos.

Direção de implementação: cada encerramento precisa de um resultado visível e de um retorno posterior. Um presente é posse do jogador; um empréstimo mantém dono e devolução; um consumível pode acabar; uma fotografia não aparece se foi apagada ou não houve autorização. A conclusão pode abrir atividades de convivência, salas com horário combinado ou oportunidades de feedback para o projeto, sem aprovar automaticamente requisitos ou bloquear a campanha principal para quem não fizer favores.

O final pode mostrar uma montagem do mundo conforme os encontros vividos: mural com a exposição real, sala preparada ou ainda fechada, objetos presentes no quarto e mensagens que usam o nome do gato escolhido. Nenhuma história não jogada aparece como concluída; um favor feito na semana8 tem retorno no mesmo encerramento ou epílogo, sem depender de uma semana9 inexistente.

Compare os sprites em fundo claro/escuro e junto do elenco no motor. Consulte o relatório do pacote mais recente antes de testar: uma mudança apenas documental não atualiza um executável já extraído. Não há medição final de duração com jogadores nem validação externa recente do serviço remoto de chat.
