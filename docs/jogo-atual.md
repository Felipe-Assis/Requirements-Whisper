# O jogo atual

Pasta principal: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`. Versão desta entrega: **1.6.0-cidade**. Consulte o [atlas integral](catalogo/integral.html) e o [catálogo dos favores](catalogo/sidequests.html): ambos distinguem implementação, evidência no motor e propostas futuras.

## Campanha e rotina

O protagonista universitário começa no quarto, prepara a mochila e escolhe um estágio. As três rotas acompanham oito semanas: ByeByeFumo, aplicativo clínico; GranaGo, aplicativo financeiro estudantil; Compasso, módulo de chamados do Grupo Vértice que convive com o legado SGC.

O mapa mostra destinos, pessoas e atividades disponíveis. O relógio, energia, trajetos e agenda limitam as atividades. Dentro de um prédio, “Outras salas” troca diretamente entre salas abertas sem nova viagem. Sete ambientes têm exploração de objetos configurada; os demais não permitem clicar em todo móvel desenhado.

## Trabalho, aprendizagem e companhia

O notebook reúne registros e documentos. Oficinas simulam cadastro clínico, exclusão/organização de gastos e chamados; artefatos vivos refletem os estados experimentados e distinguem evidência de intenção. As decisões da campanha afetam projeto, relações e desfechos. Aulas e estudo oferecem situações para aplicar conceitos ao estágio.

Joice acompanha as três rotas, com agenda, figurinos, conversas e memória de marcos explicitamente compartilhados. Os novos looks de praia e vestido preto, o gesto de chiclete e os animais ainda pertencem aos estudos visuais; não foram adicionados à seleção de figurinos da campanha.

## Direção de arte e fechamento concluído

A [revisão do elenco](catalogo/estilo-elenco.html) usa Emily, César, Lucas, Daiana, Tainá, Otávio, Bia, Kauã, Ingrid e Joice como referências de desenho. O [plano de fechamento](plans/2026-11-10-fechamento-arte.md) registra a correção concluída dos 18 sprites de Joice e das sete identidades com diferenças de acabamento, incluindo roupas alternativas e expressões. Originais e procedência ficam preservados; Rayane e Ítalo mantêm suas proporções aprovadas.

## Favores integrados

Os [14 roteiros completos](roteiros/favores/README.md) foram integrados ao mapa, à agenda, à mochila e ao notebook. Há aceite, recusa, adiamento, etapas, escolhas persistentes, posse e devolução de empréstimos, recompensas e retornos. Cinco lugares e 17 salas principais dos favores foram acrescentados, com acessos reservados adicionais. A aba **Conquistas** consulta desbloqueios reais; **Favores** mostra as histórias aceitas. Ambas ficam em Mochila → notebook. O aceite não equivale a conclusão.

A [direção de áudio](design/audio-direcao.md) descreve música, ambiência, efeitos de objetos e feedbacks de HUD/menus. O [inventário por roteiro](design/audio-cenas.csv) lista 94 arquivos atuais e separa comandos existentes de propostas para regeneração futura.

As histórias cobrem campus, mostra, prova, feira, cinema, fotografia, arte, loja, academia, voluntariado e cuidado animal. Helena, Nara, Sérgio, Malu, Aline e Bento participam das cenas e dos balões do mapa nas condições da agenda. Pingo é o cão caramelo de Bento. O jardim ligado a Joice tem três visitas e nome do gato persistente; a auditoria visual ainda aponta recursos de jardim e animais gerados que não aparecem nas cenas. Isso permanece uma lacuna de apresentação, não falta do estado narrativo.

A [matriz de validação](validacao/favores-matriz.md) registra todas as etapas dos 14 favores e do jardim nas três rotas em campanhas automatizadas, com save/load, rollback e limites explícitos. Não houve uma partida humana completa. As demonstrações do HTML são simulações locais e não alteram o save. O [mapa de memórias proposto](design/conquistas-cidade-proposta.md) não deve ser confundido com a biblioteca de conquistas que já existe no motor.

## Como avaliar

### Recompensas e mundo que muda — revisão de roteiro

A [matriz de consequências](design/recompensas-favores.md) descreve a intenção narrativa; a [matriz de validação](validacao/favores-matriz.md) registra o que foi comprovado. O núcleo mantém aceite, etapas, conclusão, itens e escolhas. Abrir o notebook não entrega objetos nem concede acessos.

Direção de implementação: cada encerramento precisa de um resultado visível e de um retorno posterior. Um presente é posse do jogador; um empréstimo mantém dono e devolução; um consumível pode acabar; uma fotografia não aparece se foi apagada ou não houve autorização. A conclusão pode abrir atividades de convivência, salas com horário combinado ou oportunidades de feedback para o projeto, sem aprovar automaticamente requisitos ou bloquear a campanha principal para quem não fizer favores.

O final pode mostrar uma montagem do mundo conforme os encontros vividos: mural com a exposição real, sala preparada ou ainda fechada, objetos presentes no quarto e mensagens que usam o nome do gato escolhido. Nenhuma história não jogada aparece como concluída; um favor feito na semana8 tem retorno no mesmo encerramento ou epílogo, sem depender de uma semana9 inexistente.

Compare os sprites em fundo claro/escuro e junto do elenco no motor. Consulte o relatório do pacote mais recente antes de testar: uma mudança apenas documental não atualiza um executável já extraído. Não há medição final de duração com jogadores nem validação externa recente do serviço remoto de chat.

## HUD, capa e direção de CGs

A HUD fixa contém mochila com hover, local quando declarado, conjunto notebook/celular com selo vermelho, energia compacta e relógio. Itens, amizade, favores e conquistas usam fila de avisos temporários; o coração é verde. No mapa, a fila usa o rodapé e mostra um aviso por vez. Avisos aguardam durante escolhas e consulta do notebook, sem conceder recompensas por serem exibidos.

A capa atual é conceitual, sem personagens; as duas versões anteriores continuam preservadas. O título tem base escura para contraste. O [plano ampliado de CGs](design/cgs-cenas-importantes.md) reúne 47 candidatos auditados, com primeira onda de 14 bases: três por rota, quatro de Joice e uma transversal. As CGs ainda são planejamento, sem inserção no roteiro ou galeria implementada.
