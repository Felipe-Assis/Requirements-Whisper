# Evolução da jogabilidade: agir, perceber e continuar

**Estado:** proposta para revisão do autor; nenhuma alteração de runtime executada nesta entrega. **Origem:** [playtest de 14/11/2026 e 21 imagens](../reviews/2026-11-14-playtest-jogabilidade.md), incluindo os complementos sobre poucas vocalizações até S4 da Saúde e emotes acima dos personagens. **Abrangência:** abertura, Saúde, GranaGo, Compasso, cidade, campus, Joice, favores e encerramentos.

## Direção e alternativas

Recomenda-se evolução incremental sobre os sistemas atuais. Primeiro corrigir leitura, navegação, ajuda e cronologia; depois introduzir interfaces contextualizadas; por último ampliar desafios e concluir a direção audiovisual. Cada etapa deve produzir um trecho jogável e verificável.

Um retoque apenas visual custa menos, mas conserva decisões sem consequência perceptível e documentos tratados como falas. Uma simulação completa de desktop, celular e calendário custa mais, adiciona cliques de rotina e não atende a um requisito concreto. A proposta intermediária usa janelas ficcionais com poucas ações significativas e os mesmos estados já usados pela história.

O objetivo é que a pessoa entenda **o que está usando, o que pode fazer e o que mudou**. Não aumentar a quantidade de botões por si só. As oficinas existentes são a base das interações profissionais; a cidade e os favores continuam sustentando escolhas pessoais.

## Contratos comuns

- Preservar identificadores de labels, `default`, rotas, contatos, documentos e decisões existentes; manter `NOME_*`, `_()` e os padrões de init do projeto. Mudanças de apresentação não reescrevem conquistas ou primeiras tentativas.
- Usar Ren'Py 8.5.3/Python 3.12 e telas/estilos existentes. Sem novo framework de UI, banco, servidor ou motor de áudio. Assets locais; nenhuma geração durante a partida.
- O texto continua texto selecionado/renderizado pelo motor: não embutir vagas, nomes ou instruções essenciais em PNGs. Ícone, cor e som reforçam rótulos; não são a única informação.
- Teclado, mouse, texto maior, mute, movimento reduzido, transições desligadas, save/load e rollback fazem parte do aceite. Acessibilidade não força o usuário à lista no lugar do mapa.
- Uma ação semântica tem um único dono de estado, tempo e feedback. Reabrir telas, passar o mouse e reler mensagens não concedem nem consomem recursos.
- Ao abrir atividade modal, ocultar a janela de fala e restaurar o comportamento anterior na saída. Calcular o espaço da HUD, texto e rodapé; não corrigir cortes apenas reduzindo a fonte.

## Abertura como primeiro ciclo completo

Fluxo proposto:

```text
preparar kit → currículo → portal com três vagas
→ abrir detalhes → comparar → candidatar-se → confirmação
→ resposta/convite com dia e horário → preparar saída
→ transporte → fachada correta → recepção
```

O portal tem três cartões com marcas existentes: Saúde/ByeByeFumo, GranaGo e Grupo Vértice/Compasso. Cada detalhe mostra produto, propósito, tipo de equipe/ambiente, exemplos de atividades e temas de aprendizagem, sem revelar soluções ou finais. Comparar não muda `chosen_job`; somente “Candidatar-me” seguido de confirmação o faz. Voltar aos detalhes antes de confirmar não avança minutos nem gera candidatura duplicada. As características devem vir dos roteiros/bíblias, sem inventar benefícios ou emprego garantido.

O formulário de currículo torna nome e gênero campos legíveis na janela; conserva os padrões e sanitização existentes. Após a candidatura, explicitar se a resposta é no mesmo dia ou em outro, antes de alterar o relógio. A escolha é de rota e experiência, sem vaga tratada como resposta certa.

## Guia de uso e objetos

O tutorial abre a UI verdadeira: destacar mochila, mostrar o kit, entrar no celular, explicar presença/disponibilidade, voltar e abrir notebook. Uma etapa tem uma frase, um alvo e uma saída clara. Contatos ainda não conhecidos são explicados por uma prévia ilustrativa identificada, sem desbloqueá-los ou simular um ganho real. Pular fica sempre visível; rever nas Preferências retoma uma visita sem efeitos na partida. Fechar ou carregar no meio não deixa bloqueios de input.

A mochila passa de “adicionada” a “acesso liberado”. Hover/foco mostra versão aberta com kit coerente com a posse atual; bastam estados vazio, parcial e essencial completo, sem gerar uma imagem para cada combinação. Se a variante parcial não representar com fidelidade os itens, mostrar abertura neutra e o resumo textual do conteúdo. Empréstimos exibem saída/retorno distintos de aquisição; um item devolvido não é uma nova recompensa.

Objetos examinados ficam inteiros na área acima da fala. Notebook de cenário usa apoio, perspectiva, escala e sombra compatíveis com a mesa; considerar novo recorte somente se ajuste não resolver. A mochila grande não deve usar posição de personagem. Auditar quarto manhã/noite, interiores de outras rotas e objetos de favores.

## Interfaces de dispositivo e de documento

**Celular:** moldura discreta, barra superior com hora ficcional, bateria ilustrativa, botão de voltar/fechar estável e contato com retrato/status. Histórico em balões; assuntos e respostas em área própria, visível também sem histórico. A bateria não descarrega nem bloqueia conversas. Celular usa os dados atuais, sem acrescentar outra agenda de contatos. O modo remoto preserva dreno na thread principal, normalização, fallback local e limpeza ao carregar.

**Notebook:** moldura de janela/aparelho e navegação estável para Registros, Documentos, Mensagens, Conquistas, Favores e Agenda. Rótulos e ícones pequenos, indicador de aba e não lidas, lista e leitura com rolagem independente. Registros pendentes ficam compactos e não dominam a primeira tela; documentos liberados têm origem, estado e retorno ao contexto. Fechar sempre permanece acessível.

**Arquivos e sistemas profissionais:** usar as telas de documentos, artefatos vivos e oficinas já existentes. O checklist vira arquivo disponível para consulta e ferramenta de inspeção: selecionar critério e apontar trecho/problema, confrontar a evidência e revisar. Leitura não valida automaticamente um requisito. Listas longas saem da caixa `say`. E-mails, anexos, plano de testes, chamados e publicação usam a mesma navegação, com ações específicas do produto.

## Mais ações lúdicas ao longo das campanhas

Cada ciclo deve ter uma manipulação e uma consequência perceptível. Ampliar os dados e interações das oficinas atuais; evitar um segundo sistema de avaliação paralelo.

| Momento | Saúde | GranaGo | Compasso | Consequência observável |
|---|---|---|---|---|
| Conhecer o problema | Preparar perguntas e relacionar respostas ao fluxo clínico fictício | Relacionar relato de gasto ao problema do universitário | Investigar chamado e regra do sistema legado | Evidência anexada ao requisito, lacuna ainda visível |
| Especificar | Inspecionar cadastro e critério de validação | Revisar história e confirmação de exclusão | Revisar RN-07/72h e permissões | Trecho corrigido e critério verificável |
| Projetar | Comparar ordem de validação/gravação | Organizar módulos e retorno após exclusão | Escolher onde aplicar bloqueio/publicação | Prévia da experiência antes/depois |
| Implementar e ensaiar | Rodar os casos fictícios da oficina Saúde | Criar/excluir/desfazer lançamento | Ensaiar perfis e publicação atômica | Caso passou/falhou, causa e nova tentativa |
| Publicar e avaliar | Selecionar a revisão e comprovar os casos | Publicar a amostra que foi ensaiada | Conferir entrega e trilha de auditoria | Diferenciar ensaio, entrega e evidência atual |

Na cidade, o elemento lúdico é perceber custo, oportunidade e consequência: prévia de duração/energia, item com dono/destino e devolução visível, etapa de favor com resultado no mundo. Reutilizar presentes, lembranças e mudanças de cenário já implementados. Não exigir completar todas as histórias numa partida: o orçamento existente torna isso impossível. Não criar recompensas universais para toda conversa nem transformar vínculo em nota técnica.

## Ajuda e retorno das decisões

“Resolver comigo” passa a oferecer **“Ver uma orientação”**. Ao acionar, permanecer na questão, destacar a alternativa marcada com “Solução possível”, mostrar uma explicação curta e manter as demais opções acessíveis. Nenhum `action` de resposta é chamado pelo botão de ajuda. Clique/Enter na alternativa confirma de fato; apenas então registrar escolha com apoio. Não deslocar o foco de modo que a tecla usada para pedir ajuda também confirme a resposta.

Para respostas objetivas: som breve + estado local escrito + motivo (“Critério atendido: a condição pode ser testada”). Para revisão: sinal suave e uma pista concreta, sem buzzer punitivo. Após nova tentativa, mostrar progresso, preservando a primeira tentativa no resumo. Para escolhas com trade-offs, mostrar efeito e custo. Para preferências sociais, reação da pessoa ou do ambiente, sem selo de acerto.

Um acerto não deve produzir simultaneamente quatro alertas, uma fanfarra, amizade e conquista sem hierarquia. Prioridade: resultado da ação atual; novos registros e ganhos secundários entram depois na fila já existente.

## Cidade, tempo e agenda compreensíveis

Cada entrada na cidade mostra o mapa, incluindo saída de interiores. Lista permanece alternativa voluntária naquele acesso. Marcador “Você” ancora na entrada/base do lugar e recebe destaque discreto no prédio; balões não o cobrem. O texto do local serve de confirmação para quem não identifica a posição pela arte.

Transporte segue **origem → saída → percurso → chegada → interior**. Se o tempo livre já levou para casa, a cena seguinte não repete a mesma volta. Caso se passe outro dia, mostrar “Quinta-feira · Semana 3”, contexto e destino antes de embarcar. Relógio, lugar, som e fundo mudam na mesma ordem; cabeçalho do Instituto não fica sobre a República.

Duração inicial para protótipo: 2,5 s de percurso em reprodução normal, com 0,35 s de proteção contra clique herdado. “Pular deslocamento” é ação deliberada após essa proteção; em skip, animação e som oportunista são suprimidos conforme o comportamento do projeto. Respeitar transições desligadas com imagem contextual estática e cartão legível sobre ela; desativar animação não deve remover o cenário da viagem (complemento R29). Não impor espera rígida de 3 s em toda visita. O trecho sonoro escolhido cabe na apresentação; saída usa cauda curta em vez de cortar um efeito no meio. A duração será confirmada por playtest, não tomada como evidência de ritmo resolvido.

**R29 — atualização do cartão estático:** o cartão de deslocamento mantém fundo contextual do meio e período, com mapa como alternativa quando a arte não carrega. Transições desligadas ou movimento reduzido suprimem movimento e relógio animado; a variante pertence ao segmento e permanece a mesma em save/load e rollback. Cartões de calendário e cortes narrativos intencionais continuam distintos do trajeto.

Agenda mostra oportunidade real daquela rota/semana, dia, horário, reserva, acordo e presença. Sem noite executável, exibir roteiro/consulta, motivo e próxima oportunidade; não oferecer uma reserva fictícia. Semanas diferentes devem exibir atividades/contextos que realmente mudam, sem variar texto apenas para parecer conteúdo novo. Reservar não custa tempo; executar cobra a regra existente. Mudança depende da conversa quando exigida; ausência fica registrada e não impede finalizar o estágio. Horários são legíveis antes da rolagem; fechar permanece fixo.

## Direção sonora

Criar uma família original de sinais claros e memoráveis, tomando da referência de Zelda a legibilidade, os pequenos motivos e a progressão de resolução. Usar timbres e melodias próprios do jogo. Não copiar samples ou melodias da referência. Não aumentar tudo indiscriminadamente.

| Evento | Caráter proposto | Duração inicial de trabalho |
|---|---|---|
| Foco e confirmação | Toque discreto; confirmação mais definida que foco | 0,05–0,25 s |
| Resposta adequada | Motivo curto de resolução | 0,4–0,8 s |
| Revisar resposta | Gesto neutro/incompleto, sem punição | 0,3–0,6 s |
| Item adquirido/devolvido | Textura material + assinatura curta, diferentes entre si | 0,3–0,7 s |
| Registro ou documento | Pequeno gesto de escrita/arquivo | 0,3–0,7 s |
| Favor concluído | Motivo com resolução mais ampla | 0,8–1,5 s |
| Fim do dia | Fecho calmo e reconhecível | 1–2 s |
| Mensagem recebida | Vibração e toque breve antes do texto | 0,4–0,8 s |

Tempos são propostas para produção. Reutilizar canais, prioridade, mix e ferramentas `tools/audio/`. Medir picos/clipping e comparar a escuta com música/ambiência; aprovação de qualidade exige escuta humana. Testar fone e alto-falante comum. Mute e mixers existentes continuam respeitados. Não chamar sons de sucesso ao apenas abrir um painel ou mover o foco.

### Presença dos personagens — complemento do playtest

Auditar Saúde S1–S4 primeiro: identificar fala elegível, cue correspondente, supressão, arquivo reproduzido e audibilidade. A seleção atual depende parcialmente de prefixos e texto exato; baixar o intervalo entre vozes sem corrigir cobertura não resolve linhas sem gatilho. Usar logs locais de diagnóstico sem incluir texto livre ou histórico privado em relatórios.

Curar concordância, hesitação, dúvida, percepção, riso curto e surpresa para cada personagem que participa do trecho. Começar com 2–3 variantes nas reações mais recorrentes; produzir só onde o inventário e a escuta indicarem lacuna. Evitar risos em notícia séria, voz de interlocutor errado, corte pelo avanço normal de texto e repetição da mesma gravação. Variações não devem quebrar identidade, emoção ou registro de voz.

Hipótese de densidade para ensaio: uma reação a cada 4–8 falas elegíveis num diálogo expressivo, com silêncio deliberado em leitura, tensão, documento e concentração. Isso não é quota global nem timer que toca sozinho durante leitura lenta. Comparar amostras de 5–10 minutos por rota, em ritmo normal e rápido; registrar maior intervalo entre reações, oportunidades perdidas e repetição. Ajustar após ouvir. Backend de texto remoto não implica nova síntese de voz durante o jogo.

### Emotes de personagem — iconografia própria

**As ideias são cumulativas e podem coexistir:** exclamações (`!`), interrogações (`?`), reticências (`...`), outros símbolos, rostos/emoji estilizados e balões de pensamento continuam disponíveis. As referências novas ampliam a proposta anterior, sem substituí-la. Também podem compor a mesma reação, por exemplo um rosto de dúvida acompanhado de `?` ou um balão com objeto e reticências, quando a combinação for clara e fizer sentido na cena.

Criar uma família desenhada para o jogo, com traço, espessura, contorno e proporções consistentes com a arte e legibilidade sobre fundos claros/escuros. **`!`, `?` e `...` são apenas exemplos, não uma lista fechada, limite ou conjunto obrigatório.** Explorar outros símbolos e gestos gráficos conforme as reações das cenas: descoberta, constrangimento, frustração, alegria, afeto ou alívio, por exemplo. A seleção final nasce da revisão das interações e da identidade visual própria; não precisa se restringir a sinais de pontuação. A distinção vem da forma e do contexto, não apenas da cor. Não depender de emoji do sistema ou de fonte colorida. Ícones simples podem ser vetoriais ou formas desenhadas pelo motor; não exigem geração de imagem raster.

O emote pertence à pessoa que reage, que pode ser diferente de quem fala. Fica acima e ligeiramente ao lado da cabeça, ancorado à pose/posição real; acompanha entrada, mudança de posição, zoom e câmera. Respeitar margens da tela e desviar da HUD, do rosto e de outros balões. Metadados de cabeça só onde os limites do sprite, inclusive margens transparentes e penteados, não bastarem. Personagem ausente não recebe emote solto no cenário. No celular, usar o retrato ou o próprio balão como contexto, se necessário, em vez de procurar uma cabeça inexistente.

**Referências adicionais do autor:** [expressões ilustradas de gatos e variedade de emojis](../reviews/2026-11-14-playtest-jogabilidade.md#referências-adicionais-de-emotes). Emojis são uma possibilidade válida quando redesenhados, simplificados e integrados à direção de arte do jogo. Também considerar balões de pensamento com pequenos objetos, símbolos ou imagens dentro. As referências indicam variedade de emoção e leitura imediata; não determinam usar gatos, rostos amarelos, todos os exemplos ou o desenho original das cartelas.

Na curadoria, comparar três recursos: sinal gráfico para uma reação rápida; rosto/emote simplificado quando acrescenta uma nuance que a expressão do sprite não comunica bem; balão de pensamento com conteúdo reconhecível quando ajuda a entender o que a pessoa imagina. Por exemplo, uma pequena caneta pode apoiar a lembrança de um empréstimo, sem revelar pensamento que o protagonista não poderia conhecer. Selecionar só o que melhora a cena; se o rosto, a fala ou a vocalização já bastarem, dispensar o emote. Testar silhueta, contorno, paleta e leitura no tamanho real sobre os cenários. A família deve parecer parte do jogo, sem colar uma coleção genérica de stickers sobre os personagens.

Exibir em momentos escritos de reação, sem atribuir pontuação ou sinalizar automaticamente a resposta correta. Curadoria inicial: percepção de um problema, pergunta inesperada, pausa antes de uma decisão e compreensão após explicação. Revisar as interações da Saúde, GranaGo, Compasso, Joice e favores; não disparar por toda ocorrência de `!`, `?` ou reticências no texto. O silêncio e a expressão do rosto continuam recursos válidos. Priorizar uma composição legível por reação, que pode combinar mais de um desses recursos; evitar sobreposição e excesso, sem impor exclusividade entre as ideias.

Proposta para ensaio: entrada suave e permanência de 0,8–1,4 s, sincronizada com o início do gesto/fala, sem exigir espera. Com movimento reduzido, sinal estático; disponibilizar opção para desativar emotes. Informação essencial permanece em fala, descrição ou estado da atividade. Ao avançar a reação, trocar a cena, abrir uma tela modal, pular ou carregar, remover o sinal transitório; rollback não pode deixá-lo preso ou reproduzir uma fila antiga.

Reutilizar `game/scripts/mechanics/reacoes_visuais.rpy`, preservando o sinal de releitura de documento e os labels existentes. Validar primeiro uma cena de dois personagens e uma de três, em posições distintas, com expressão, emote e vocalização combinados. Depois distribuir os sinais com uma lista de momentos por cena, evitando excesso ou uma mesma animação repetida. O aceite exige reconhecer surpresa/dúvida/reflexão, identificar quem reagiu e manter leitura/foco intactos, inclusive em texto maior e com som desligado.

## Produção de recursos

| Recurso | Reutilização | Produção condicionada ao protótipo |
|---|---|---|
| Portal | Marcas, produtos e retratos atuais | Ilustração de equipe/ambiente apenas onde o catálogo não atende |
| Celular/notebook | Componentes de tela, ícones e textos reais | Molduras leves em código; bitmap só para material/perspectiva útil |
| Mochila | Arte e variantes já presentes | Aberta com kit completo; versão parcial se necessária |
| Notebook na mesa | Fundo e objeto existente | Recortes com luz/perspectiva manhã/noite se ajuste não bastar |
| Transporte | Fundos e meios cadastrados | Completar lacunas reais; conferir os cartões vazios das capturas |
| Feedback | Eventos e canais locais | Nova família de sinais e variantes de reações selecionadas |
| Emotes | Reações visuais e testes existentes | Família própria definida pelas reações das cenas, além dos exemplos `!`, `?` e `...`; âncoras e animações leves |

Para cada novo asset, registrar origem, licença/consentimento aplicável, dimensões/duração, uso e revisão; aproveitar `docs/arte/` e os manifests existentes. Nunca substituir um original por um teste sem preservar a fonte. Assets de dispositivo não precisam de texto rasterizado.

## Critério para aceitar a evolução

O jogador consegue escolher a vaga sabendo seu contexto, usar o tutorial sem adivinhar, ler o checklist inteiro, identificar seu prédio e acompanhar a volta para casa. Entende a diferença entre reserva e presença; consegue explicar por que uma resposta foi adequada e qual foi confirmada após ajuda. Percebe a devolução da caneta e a chegada de mensagens. Ouve reações variadas nos trechos expressivos, com intervalos apropriados e sem fadiga. Reconhece os emotes e quem reagiu, sem perder a leitura da fala ou do rosto. Essas condições devem ser verificadas nas três campanhas, em texto normal/maior, movimento reduzido, emotes desativados e com os sons desligados também.

[Plano por entregas e verificações](../superpowers/plans/2026-11-14-evolucao-jogabilidade.md).
# Complementos aprovados durante a execução

O chat atual foi apontado pelo autor como uma boa direção. Aplicar ao notebook a mesma clareza de contexto e ação: abrir mensagem ou documento, examinar anexo/evidência e escolher o próximo passo, preservando as consequências dos sistemas existentes. A moldura do dispositivo sozinha não encerra essa evolução.

As viagens precisam de fundo válido em todos os caminhos com transições habilitadas. Ampliar a biblioteca com ônibus diurno azul, ônibus noturno vermelho, plataforma de metrô diurna e interior de vagão noturno, com composições diferentes e arte consistente. A seleção respeita meio, período, continuidade da mesma viagem e alternativa de carregamento. Investigar separadamente os fundos ausentes relatados pelo autor; novas imagens não comprovam a correção do defeito.
