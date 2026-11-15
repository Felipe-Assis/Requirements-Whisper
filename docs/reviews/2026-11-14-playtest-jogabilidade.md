# Playtest: jogabilidade, interfaces e feedback audiovisual

Data: 14/11/2026. Relato do autor durante uma partida da versão **1.8.0-trilhas**, até a **semana 4 da rota Saúde**. Base de código consultada: `f7246bb`, branch local `main`, com alterações preexistentes no checkout. Não houve nova execução da campanha nem audição dos arquivos nesta revisão.

**Entrega:** preservar o relato e suas 21 imagens, analisar as causas e propor evolução para o jogo inteiro. Este documento não afirma que as correções foram implementadas. As imagens são evidências do playtest do autor; hipóteses técnicas e propostas estão identificadas abaixo.

## Acompanhamento da revisão

- [x] Ler o relato, as imagens e as regras do projeto.
- [x] Conferir os sistemas atuais e relacionar os achados ao código.
- [x] Preservar os 21 anexos originais e seu manifesto de integridade.
- [x] Escrever a direção e o plano de evolução para todas as rotas.
- [x] Conferir links, anexos e cobertura do relato.

## Leitura geral

O problema recorrente é a distância entre a ação narrada e a ação disponível ao jogador. Candidatar-se, ler um arquivo, receber uma mensagem e responder a um exercício ainda podem compartilhar a apresentação de um menu ou de uma fala. Isso reduz a sensação de manipular objetos e dificulta perceber consequências. Nas capturas também aparecem obstrução por caixas, enquadramento de objetos, pouca clareza de calendário e ritmo irregular de deslocamento.

O jogo já dispõe de oficinas de produto, documentos, agenda, favores, HUD e conversas roteirizadas. A proposta é aproveitar essas bases e transformar situações adequadas em pequenas ações com resultado observável. Conversas pessoais continuam podendo ser conversas; não é necessário substituir todo diálogo por um minigame.

Há dois pedidos sonoros diferentes: sons de ações e resultados com mais personalidade; e mais presença dos personagens por interjeições, dúvidas e risos. Ambos precisam ser avaliados em reprodução normal, com música e ambiência.

## Registro dos pontos e conferência técnica

IDs R01–R20 seguem os vinte tópicos numerados do relato, não a numeração das imagens. R21 e R22 preservam os dois pedidos gerais de áudio/feedback; R23 registra o complemento sobre emotes dos personagens e R24 o relato posterior sobre fundos de deslocamento. **Prioridades:** P0 = conteúdo ou controle prejudicado; P1 = orientação e consequência; P2 = acabamento e variedade. São prioridades propostas para execução, não defeitos já reproduzidos em uma nova partida.

| ID | Evidência e pedido | O que foi conferido | Encaminhamento e prioridade |
|---|---|---|---|
| R01 | Imagem 01: vagas em três escolhas de diálogo; usar computador/portal, identidade e informações antes da candidatura. Aplicar a outros documentos e sistemas. | `scene_1_quarto.rpy` usa `menu` e só apresenta vários detalhes após escolher; `routes.rpy` e `images/brands/` já oferecem conteúdo/identidades. | Portal com comparação, detalhes, candidatura e confirmação; revisar todas as situações de software/documento. P1. |
| R02 | Imagem 02: itens atrás da caixa de fala. | A preparação ainda exibe mochila com `show expression ... at left_zoom`; objetos de detalhe já possuem outro transform. Não é necessário deslocar todos os personagens. | Aplicar enquadramento por função: objeto examinado, objeto na mesa e personagem; conferir caixa normal e texto maior. P0 para informação escondida. |
| R03 | Imagem 03: hover da mochila poderia mostrá-la cheia dos itens essenciais. | `inventory_button` usa `mochila_aberta_vazia_idle` no hover. Existem variantes legadas de mochila, mas não foi verificado que componham o kit completo atual. | Criar variante coerente com a arte e o kit; quando incompleto, não mostrar objetos ainda não adquiridos. Mesmo estado ao focar por teclado. P2. |
| R04 | Imagem 04: “mochila na mochila” é incoerente. | `scene_1_quarto` chama `add_to_inventory("mochila")`; o ouvinte genérico produz aviso de entrada. | Tratar como acesso liberado/kit preparado, preservando a flag salva. Não conceder outro objeto nem anunciar entrada na própria mochila. P1. |
| R05 | Imagem 05: tutorial precisa de guia visual e abertura real das telas. | A cena explica mochila, celular, contatos e amizade em falas consecutivas. | Guia interativo curto: foco na HUD → mochila real → celular → contato disponível/indisponível → notebook. Permitir pular e rever, sem gastar recursos. P1. |
| R06 | Imagem 06: chat pede borda e aspecto de celular, com header/bateria. | `chat_with_backend` usa painel `nb_painel`, histórico e escolhas; chat padrão atual é roteirizado, backend remoto é opt-in. | Moldura de aparelho, barra de estado, contato, balões e compositor de assuntos; bateria decorativa sem nova mecânica de carga. Preservar ambos os modos. P2. |
| R07 | Imagem 07: quarto → prédio abrupto, sem viagem e pausa. | `scene_1` termina em preto/espera; `scene_2` define 13h30 e chama chegada antes de narrar o ônibus. | Mostrar resposta da candidatura e passagem temporal; preparar saída, viagem e chegada com tempo para leitura. Aplicar às três entradas de rota. P1. |
| R08 | Imagem 08: notebook parece painel genérico; melhorar navegação, cores e ícones. | `notebook_registros` tem seis entradas em duas linhas, estado de leitura e folhas de documento. | Janela de notebook com navegação estável, área de leitura e identidades dos projetos; ícones acompanhados de texto. P2. |
| R09 | Imagem 09: abrir sempre o mapa ao iniciar e ao voltar do interior. | `im_mapa` inicia por `persistent.im_mapa_lista` **ou** `texto_maior_ativo()` e grava a alternância no persistent. | Abrir mapa em cada entrada da cidade, incluindo retorno; lista continua alternativa explícita e acessível. Texto maior não força lista. P1. |
| R10 | Imagem 10: marcador “Você” não situa bem o prédio. | A posição é calculada por `_im_pos_voce`; desenho, rótulo e balões possuem camadas próprias. A posição ideal exige inspeção visual. | Ancorar a ponta à entrada/base do lugar, destacar o prédio atual e evitar balões/rótulos. Validar os 18 lugares, inclusive salas que compartilham lugar. P1. |
| R11 | Imagens 11 e 12: transições muito rápidas; cerca de 2–3 s e som completo. | Tempos atuais: marcador 1 s, transição 1–2 s, cartão 1 s. `im_transicao` permite clique/dismiss imediato; `im_trajeto_telas` para o áudio ao retornar. | Viagem normal com 2,5 s de apresentação e trecho sonoro adequado; impedir clique herdado. Preservar atalho deliberado de pular e preferências de movimento/transição. P1. |
| R12 | Imagem 13: notebook mal assentado na mesa. | Cena de retorno usa `notebook_na_mesa`; objeto genérico não assegura perspectiva com o cenário. | Ajustar posição, escala e sombra; se insuficiente, produzir recorte específico manhã/noite com apoio na mesa. P2. |
| R13 | Imagem 14: antes das mensagens remotas, vibração/toque breve. | `scene_4_retorno_casa` já toca vibração e pausa 0,6 s antes da mensagem. Esse exemplo pede também revisão de audibilidade e consistência; não comprova falta de chamada em todos os pontos. Há mensagens remotas em outras cenas. | Mapear todos os recebimentos; som breve antes do primeiro balão, uma vez por evento, sem tocar em releitura. P1. |
| R14 | Imagem 15: calendário parece igual a cada semana; consequências pouco claras. | Noites jogáveis limitadas a S2–S4, com exceção Saúde S2 e migração de saves. `agenda_editavel` permite semanas sem noites executáveis. Reserva, acordo e presença são estados distintos. | Mostrar semana/dia, oportunidade real, custo e efeito; semanas sem bloco devem informar isso e não oferecer reserva sem execução. Explicar confirmar, mudar, comparecer e faltar. P1. |
| R15 | Imagem 16: ações/narração em itálico para distinguir de falas. | Uso de `{i}` é parcial; existem linhas narrativas sem marcação e falas de personagens/pensamentos. | Padronizar ações e narração, mantendo nomes e falas normais; não transformar automaticamente toda string sem autor, pois há documentos e listas. P2. |
| R16 | Imagem 17: “Resolver comigo” escolhe e avança sem mostrar a escolha. | `choice_resolver` executa `menu_ajudas(items)[0].action`; a resposta contém a marca “solução possível”. | Ajuda revela/destaca uma solução e explica o motivo; aguarda clique/Enter do jogador. Marcar apoio sem gravar acerto autônomo. P1. |
| R17 | Imagem 18: Joice devolve caneta sem feedback de retorno. | O helper de empréstimo da mentoria e `devolver_caneta` mudam posse diretamente, sem `INVENTARIO_EVENTOS`; a cena de Joice deve ser conferida também no sistema de favores, pois são fluxos distintos. | Auditar ambos; aviso “Caneta devolvida” e retorno visual/som após sucesso real, sem ganho extra e sem duplicação. P1. |
| R18 | Imagem 19: fachada da casa aparece antes do ônibus; talvez outro dia, mas incompreensível. | `im_ir_para_casa` mostra chegada; `scene_4_retorno_casa` depois abre `transito_noite` e avança 50 min. Há caminhos capazes de compor duas voltas. A captura não prova sozinha qual caminho ocorreu. | Um dono da viagem por segmento; origem → transporte → fachada → interior. Identificar outro dia explicitamente. Não cobrar minutos duas vezes. P1. |
| R19 | Imagem 20: checklist como arquivo, sem texto exceder a caixa. | `scene_12_especificacao_requisitos.rpy:21` contém o checklist inteiro numa única fala, com cinco perguntas. | Documento rolável/reabrível no notebook e, no exercício, critérios verificáveis associados a evidências. P0 para corte, P1 para interação. |
| R20 | Imagem 21, sem descrição textual adicional: painel de atividades atrás de caixa vazia de diálogo. | `im_noite_escolha` não declara ocultação da janela; usa painel de 850 px e viewport. **Hipótese visual:** janela `say` permanece acima da tela chamada. | Reproduzir a composição e garantir janela oculta/restaurada na entrada/saída. Rodapé e ações precisam ficar acessíveis. Remover “15 min · 15 min” no rótulo quando custo e detalhe duplicam duração. P0. |
| R21 | Pedido geral: poucas pistas de acerto e sons de HUD fracos/sem personalidade; referência de sensação a Zelda. | `decisao` guarda primeira tentativa; `rw_audio_ui` já fornece eventos e priorização. Existir evento/arquivo não comprova que uma escolha dê retorno claro. Não houve audição nesta revisão. | Resposta adequada, revisão, apoio, registro e conclusão devem ter sinais diferentes; retorno no contexto e som curto original. Escolhas pessoais não recebem certo/errado. P1. |
| R22 | **Complemento do autor:** até S4 da Saúde, poucas interjeições, “humns”, risos e longos intervalos sem feedback sonoro. | `rw_audio_character` usa prefixos de texto, cues com correspondência exata e espaçamento mínimo de três linhas por pessoa. Os logs distinguem reprodução/supressão; edição de texto pode deixar um cue sem correspondência. Não foi medida a densidade real. | Revisar cobertura e disparo, escutar S1–S4 e depois todas as rotas; adicionar gestos de voz contextualizados e variantes por personagem. Não resolver só aumentando volume ou tocando voz a cada fala. P1. |
| R23 | **Complemento do autor:** em algumas reações, exibir emotes acima da cabeça, como exclamação, dúvida e pensamento; desenvolver iconografia própria e revisar as interações para introduzi-la. Duas referências visuais adicionais anexadas abaixo. | `reacoes_visuais.rpy` já contém reações de cena e `vn_sinal_releitura`, três pontos desenhados em posição fixa junto de um documento. Isso não constitui um sistema de emotes ancorados à cabeça. Há testes em `game/tests/reacoes_visuais.rpy` que verificam exibição/remoção sem mudar o estado. | Ampliar essa base com família visual própria, âncoras por personagem/pose e inserção editorial nas três rotas e encontros comuns; sincronizar com expressão e vocalização quando fizer sentido. P1 para expressividade, sem sinal obrigatório a cada fala. |
| R24 | **Relato posterior do autor:** algumas transições de localidade aparecem sem fundo; também autorizou variantes de ônibus e metrô. | Com transições ligadas, `cenario_transicao` retornava `None` para alguns trajetos sem arte geograficamente adequada, e a tela mostrava só um cartão; um caminho inválido produzia erro. Com transições desligadas, o cartão estático é intencional. | Manter um fundo contextual quando faltar uma arte apropriada, sem representar outra rua ou hall como se fosse o lugar real. Alternar variantes disponíveis do mesmo meio e período sem repetição imediata, preservando a escolha do segmento em save/load e rollback. P1. |

**Esclarecimento do autor sobre R23:** `?`, `!` e `...` são apenas exemplos. A iconografia deve explorar outras reações, símbolos e gestos gráficos conforme as interações do jogo, sem ficar limitada a esses três sinais ou à pontuação. No complemento seguinte, o autor também admite emojis redesenhados e simplificados na direção de arte do jogo e balões de pensamento com conteúdo. As duas cartelas anexadas abaixo são referências de possibilidades, sem obrigação de usar tudo.

## Respostas às dúvidas do relato

**Calendário:** hoje reservar organiza um compromisso; não cobra minutos, não comprova presença e não garante atividade realizada. A presença só entra quando a ação acontece. Há semanas em que o roteiro não insere noites, mas a tela ainda oferece planejamento. A solução proposta separa “há noite jogável” de “sem novos encontros”, mostra o que foi combinado e o que ocorreu, e informa as consequências antes da reserva. O plano não promete consequências inéditas de aprendizagem/amizade para reservas que atualmente só organizam a agenda.

**Ajuda:** destacar uma solução com explicação e aguardar confirmação é preferível ao avanço automático: conserva a decisão visível e a autoria do clique. Em questões com mais de uma solução defensável, usar “solução possível”, sem declarar uma resposta única correta. Ajuda usada continua distinguida da primeira tentativa independente.

**Transporte:** o relógio ficcional avança pela viagem, não pelo tempo real de leitura. Uma espera de apresentação de 2,5 s não deve consumir minutos extras nem tornar o jogo lento para quem deliberadamente pula a animação. Outro dia da mesma semana precisa de cartão próprio; não pode ser sugerido apenas por trocar o cenário.

**Feedback:** em exercício objetivo, mostrar a consequência local, por exemplo teste passando, critério atendido ou trecho corrigido, acompanhado de som curto e uma frase de motivo. Em situação social, mostrar reação/amizade ou mudança de contexto sem premiar uma preferência como “certa”. Quando houver trade-off, informar o ganho e a limitação.

## Fontes conferidas e limites

- [Abertura e escolha de vaga](../../game/story/act1_descoberta/scene_1_quarto.rpy), [chegada Saúde](../../game/story/act1_descoberta/scene_2_escritorio.rpy), [retorno S1](../../game/story/act1_descoberta/scene_4_retorno_casa.rpy) e [checklist](../../game/story/act3_especificacao/scene_12_especificacao_requisitos.rpy).
- [Mapa](../../game/scripts/mechanics/mapa_screen.rpy), [dados do mapa](../../game/data/mapa_cidade.rpy), [fluxo das viagens](../../game/scripts/mechanics/intermissao_fluxo.rpy), [agenda: regras](../../game/logic/agenda_semanal.rpy) e [agenda: tela e noites](../../game/scripts/mechanics/agenda_semanal.rpy).
- [Escolhas e ajuda](../../game/screens.rpy), [aprendizagem](../../game/logic/learning.rpy), [mochila](../../game/scripts/mechanics/inventory_screen.rpy), [posse de objetos](../../game/logic/objetos_uso.rpy), [HUD](../../game/scripts/mechanics/hud_faixa.rpy), [notebook](../../game/scripts/mechanics/notebook_screen.rpy) e [chat](../../game/scripts/mechanics/chat_screen.rpy).
- [Áudio em runtime](../../game/logic/audio_local.rpy), [guia de áudio](../guia/audio.md), [guia atual de mecânicas](../guia/mecanicas.md), [minigames](../guia/minigames.md) e [alcance das histórias](../roteiros/alcance-e-ramificacoes.md).
- [Reações visuais atuais](../../game/scripts/mechanics/reacoes_visuais.rpy) e [testes de reações](../../game/tests/reacoes_visuais.rpy): base consultada para o complemento R23.

O código atual possui `game/tests/` e testes Python em `tools/`, embora instruções históricas ainda digam que não existe suíte. Também possui chat roteirizado padrão, ao contrário da descrição histórica de chat exclusivamente remoto. O plano segue o código e o guia atual, preservando os contratos de saves. Não confundir essa conferência estática com validação audiovisual das três campanhas.

## Galeria original do relato

Arquivos copiados sem edição de `X:\dev-tmp\_sys` para [anexos persistentes](2026-11-14-playtest-jogabilidade/). O [manifesto](2026-11-14-playtest-jogabilidade/manifesto.json) registra nome original, número da imagem, bytes e SHA-256. Os originais preservam enquadramento e conteúdo completos, inclusive moldura da janela/desktop quando capturados pelo autor.

### Imagem 01 — candidatura
![Três vagas apresentadas como opções de diálogo](2026-11-14-playtest-jogabilidade/01.png)

### Imagem 02 — objeto e caixa de diálogo
![Mochila grande parcialmente escondida pela caixa de diálogo](2026-11-14-playtest-jogabilidade/02.png)

### Imagem 03 — mochila na HUD
![Recorte do botão da mochila](2026-11-14-playtest-jogabilidade/03.png)

### Imagem 04 — entrada da própria mochila
![Aviso Na mochila seguido de Mochila](2026-11-14-playtest-jogabilidade/04.png)

### Imagem 05 — tutorial textual
![Explicação sobre celular e contatos em uma fala](2026-11-14-playtest-jogabilidade/05.png)

### Imagem 06 — conversa com Joice
![Painel de conversa com histórico vazio e assunto disponível](2026-11-14-playtest-jogabilidade/06.png)

### Imagem 07 — chegada à equipe
![Fachada e cartão do prédio da equipe](2026-11-14-playtest-jogabilidade/07.png)

### Imagem 08 — notebook
![Abas e registros do notebook em painel escuro](2026-11-14-playtest-jogabilidade/08.png)

### Imagem 09 — mapa da cidade
![Mapa em perspectiva com lugares e atividades](2026-11-14-playtest-jogabilidade/09.png)

### Imagem 10 — posição do jogador
![Marcador Você afastado da fachada do prédio da equipe](2026-11-14-playtest-jogabilidade/10.png)

### Imagem 11 — ônibus para GranaGo
![Cartão de transporte entre equipe e casarão](2026-11-14-playtest-jogabilidade/11.png)

### Imagem 12 — ônibus para República
![Cartão de transporte entre casarão e República](2026-11-14-playtest-jogabilidade/12.png)

### Imagem 13 — notebook sobre a mesa
![Notebook e resumo do dia no quarto à noite](2026-11-14-playtest-jogabilidade/13.png)

### Imagem 14 — mensagem remota
![Mensagem de Emily sobre revisão do questionário clínico](2026-11-14-playtest-jogabilidade/14.png)

### Imagem 15 — calendário
![Agenda da semana 2 com reservas e acordo](2026-11-14-playtest-jogabilidade/15.png)

### Imagem 16 — narração de ação
![Narração da travessia do campus até o Instituto](2026-11-14-playtest-jogabilidade/16.png)

### Imagem 17 — ajuda no desafio
![Classificação de requisito com botão Resolver comigo](2026-11-14-playtest-jogabilidade/17.png)

### Imagem 18 — caneta devolvida
![Joice anuncia a devolução da caneta no café](2026-11-14-playtest-jogabilidade/18.png)

### Imagem 19 — fachada antes da viagem
![Cartão da República com cabeçalho anterior do Instituto ainda visível](2026-11-14-playtest-jogabilidade/19.png)

### Imagem 20 — checklist cortado
![Checklist de inspeção excede a caixa de diálogo](2026-11-14-playtest-jogabilidade/20.png)

### Imagem 21 — atividades encobertas
![Painel da noite no campus sob uma caixa de diálogo vazia](2026-11-14-playtest-jogabilidade/21.png)

## Próxima referência

[Direção de evolução](../design/2026-11-14-evolucao-jogabilidade.md) · [Plano de execução](../superpowers/plans/2026-11-14-evolucao-jogabilidade.md).

## Referências adicionais de emotes

**Complemento cumulativo:** as novas referências não substituem exclamações, interrogações ou reticências. `!`, `?`, `...`, outros símbolos, emojis estilizados e balões podem coexistir no repertório e, quando fizer sentido, na mesma composição de reação. São múltiplas ideias para selecionar e combinar conforme cada cena.

Estas duas imagens complementam R23 e não são capturas do jogo nem novos defeitos. Originais preservados sem edição; a seção `referencias_emotes` do [manifesto](2026-11-14-playtest-jogabilidade/manifesto.json) registra arquivos, origem, tamanhos e hashes. Os 21 anexos do playtest mantêm a numeração original.

![Referência do autor: gatos ilustrados com afeto, tristeza, raiva, riso, cumprimento e encantamento](2026-11-14-playtest-jogabilidade/referencia-emotes-01.png)

![Referência do autor: variedade de rostos e emoções em uma cartela de emojis](2026-11-14-playtest-jogabilidade/referencia-emotes-02.png)

A proposta usa dessas referências a clareza e a variedade das reações. Formas, cores e simplificação serão próprias do jogo. Emojis estilizados, sinais abstratos e balões de pensamento são alternativas a selecionar conforme cada interação; a inclusão das cartelas não significa copiar seus desenhos ou aplicar todos os exemplos.

## Verificação desta entrega documental

### Complementos durante a implementação

- **R30 — controle de objetos sobre janela modal:** na main integrada, “Objetos desta sala” cobre o cabeçalho dos detalhes da vaga corporativa. Ocultar controles de cenário/portas enquanto uma interface modal está aberta e restaurar ao fechar, sem deslocar apenas o botão ou permitir clique atravessando a janela. Conferir portal/currículo/convite/guia e outros painéis com texto normal/maior; preservar sala e estado.

![Botão Objetos desta sala sobre o título da vaga no portal](2026-11-14-playtest-jogabilidade/complemento-objetos-sobre-portal.png)

- **R29 — cartões de viagem sobre preto:** o autor ainda observa transições com apenas local e tempo gasto e pede imagens de cidade/transporte e efeitos. Confirmado no código integrado: `im_transicao(cartao=True)` desenha fundo escuro sólido. O critério evolui: toda apresentação de deslocamento deve usar cenário contextual válido; com efeitos desligados, manter a imagem estática e legível. No modo normal, efeitos suaves respeitam as preferências. Auditar as três rotas e meios, sem confundir cartões de calendário ou fade breve com apresentação do percurso. Não reativar animação contra preferência nem alterar custos; testar save/load/rollback, alternativa de imagem e cabeçalho.

- **R28 — distinguir Joseph, Otávio e Edson:** o autor percebe semelhança de calvície, barba e tonalidade. Joseph está aprovado e deve permanecer como está. Diferenciar Otávio com maior atenção, por ter mais falas: cabelo curto/quase raspado e desenho próprio; para Edson, o autor sugeriu crespo/afro bem curto e delegou a decisão. Direção proposta pela coordenação: Otávio com topo curtíssimo grisalho e laterais baixas, barba mais estreita mantendo óculos e postura; Edson com crespo baixo e barba mais discreta, preservando porte/EPI. Manter identidades e tons de pele; distinção deve funcionar também pela silhueta e nos retratos pequenos. Atualizar poses/retratos/retornos coerentemente e auditar aparições em CG, sem alterar Joseph ou apenas trocar cores.

  Complemento explícito do autor: preservar a identidade visual simplificada dos NPCs atuais, evitando realismo e excesso de detalhe. Cabelo/barba em massas simples, mesmo traço, olhos, proporções e sombreamento do elenco; sem fios/poros ou acabamento fotorrealista. Depois revisar cada aparição em CG e atualizar somente as que conservarem um rosto antigo incompatível, preservando composição e os demais personagens. Uma referência textual ou arquivo de prompt não prova, por si só, que o rosto aparece na CG: inspecionar a imagem.

- **R27 — orientação com alternativa destacada:** o autor aprovou a orientação e pediu que, ao revelá-la, a alternativa recomendada também fique destacada, por exemplo com texto no accent vigente (amarelo em Trabalho) e/ou negrito. O destaque deve continuar visível quando o hover/foco muda, sem depender só de cor. Não selecionar nem avançar automaticamente; o jogador confirma com clique. Quando houver mais de uma solução defensável declarada, preservar essa pluralidade. Conferir contraste, teclado, texto maior e limpeza do destaque no menu seguinte.

![Complemento do autor: alternativa recomendada em um menu da Compasso, com destaque azul atual e categoria Trabalho amarela](2026-11-14-playtest-jogabilidade/complemento-orientacao-destaque.png)

O PNG original foi preservado separadamente no manifesto, sem renumerar as 21 capturas iniciais.

- **R24 — transições sem fundo:** o autor relata telas sem imagem entre localidades. Investigar o caminho real, horário, preferência e carregamento antes de atribuir causa. Com transições habilitadas, todo percurso deve ter fundo válido e alternativa visual compatível com o meio e o período.
- **R25 — ações no notebook:** o autor aprovou a direção atual do chat como referência de interação. O notebook ainda precisa evoluir nas ações: mensagem, anexo, documento, evidência e próximo passo devem formar fluxos compreensíveis, com retorno ao contexto e consequência real. Consultar um arquivo não concede conclusão ou acerto.
- **R26 — variedade de transporte:** criar mais imagens de ônibus e metrô, variando ângulo, veículo, cor e cenário, além de dia/noite. Selecionar conforme o trajeto, evitando repetição imediata sem trocar o meio de transporte ou mudar a imagem de uma mesma viagem durante load/rollback. São novos pedidos textuais, sem novos anexos de playtest.

Os resultados abaixo registram a entrega documental inicial; a implementação e suas revisões são acompanhadas no [registro de execução](../validacao/evolucao-jogabilidade-execucao.md).

- 21 PNGs originais, total de 81.288.753 bytes; hashes SHA-256 e tamanhos conferidos contra os anexos de origem. O manifesto fica junto das imagens.
- Duas referências adicionais de emotes preservadas e verificadas separadamente no mesmo manifesto, sem alterar os 21 números das capturas originais.
- Links locais dos três documentos conferidos e `git diff --check` sem erros. R01–R23 cobertos no registro e nas entregas do plano, incluindo o complemento de emotes.
- Runtime, assets do jogo e seus testes não foram alterados; lint, campanha e audição não foram executados nesta entrega documental. As verificações de jogo descritas no plano são trabalho futuro.
- Nenhum worktree, branch de trabalho, ambiente de teste ou temporário descartável criado. Os anexos são documentação permanente solicitada pelo autor; os originais do relato no TEMP compartilhado foram preservados. Alterações preexistentes de outras atividades foram preservadas.
- `docker ps -a` e `docker image ls` não puderam consultar o daemon: pipe `dockerDesktopLinuxEngine` indisponível. Nenhum recurso Docker foi criado, usado ou removido por este trabalho; nenhum serviço foi iniciado ou parado.
- Espaço livre conferido ao fechar: C: 100,68 GiB; D: 568,72 GiB; E: 241,85 GiB; X: 323,44 GiB. Valores são a leitura daquele momento, não ganho de limpeza.
