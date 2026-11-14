# Convivência, chat autoral, ajuda e identidade do elenco

Data: 2026-11-14. **Aprovado pelo usuário, com ajuste de cabelo de Nina e elaboração do roteiro do chat. Implementação em andamento.**

## Intenção

Dar ao elenco vida além das missões, permitir conversar pelo celular sem servidor e deixar o jogador avançar nos desafios sem ficar tentando respostas ao acaso. Diferenciar os personagens indicados pelo usuário, conservando o estilo do jogo e atualizando as imagens que dependem deles.

A revisão foi dividida entre três subagentes: contatos/chat, desafios e presença narrativa. A coordenação inspecionou os sprites atuais e os registros de arte. O desenho considera a versão atual de três rotas, cidade e favores; as descrições antigas do AGENTS não representam todo esse conteúdo.

## Achados verificados

- Há 47 personagens nomeados com `Character`, mas somente 23 cadastrados no chat. A partida oferece o elenco da rota escolhida e Joice, e não os 23 simultaneamente.
- O chat local responde por palavras-chave e último fato compartilhado. Não oferece escolhas na própria janela nem um roteiro por semana. As listas `offline` das rotas alimentam conversas presenciais, não esse chat.
- Lucas, Joseph e César não têm fatos na tabela contextual atual. Uma expansão deve considerar as participações realmente vividas, inclusive as condicionais.
- Os 14 personagens dos favores só falam dentro das próprias histórias. Nina tem 8 falas estáticas, Aline 18, Guto 12, Ademar 10 e Antônio 15. Esses números somam ramos e não equivalem ao texto visto numa partida.
- As roupas alternativas já existem e aparecem nas continuidades dos favores. Falta circulação fora das missões.
- Os 11 personagens indicados para revisão visual têm 74 sprites e retratos no inventário atual. CGs e referências de produção acrescentam dependências; 74 não é o total final da geração.
- Há desafios em telas próprias e em menus de roteiro. Algumas atividades aceitam várias soluções, e escolhas pessoais não têm gabarito.
- Os finais avaliam entregas publicadas pelo fluxo de projeto. Ligar uma flag de conclusão sem produzir evidências e incorporar a revisão não resolve a atividade corretamente.

Fontes: [elenco e falas](../../guia/personagens.md), [inventário](../../guia/elenco.csv), [chat](../../../game/logic/chat_contexto.rpy), [fatos](../../../game/data/chat_fatos.rpy), [favores](../../../game/data/favores_historias.rpy), [presença no mundo](../../../game/logic/favores_mundo.rpy), [avaliação](../../../game/logic/avaliacao_projeto.rpy).

## Abordagens consideradas

1. **Botões para o texto livre atual:** mudança menor, mas conserva a seleção por palavras-chave e a repetição. Não entrega o roteiro pedido.
2. **Conversas autorais no chat existente, reencontros na agenda existente e ajuda específica por atividade:** atende ao pedido e reutiliza histórico, gates, locais e regras. É a recomendação da coordenação.
3. **LLM como requisito ou um novo simulador de rotinas:** dependeria de serviço externo ou de outro sistema de cidade. Acrescenta complexidade sem necessidade para esta entrega.

O usuário delegou a orquestração técnica. A abordagem 2 e as decisões abaixo são propostas da coordenação, sujeitas à aprovação deste documento.

## 1. Celular e conversas

### Cadastro e acesso

Todos os 47 personagens nomeados poderão ser adicionados nos contatos quando encontrados e após uma troca explícita de contato. Pessoas das outras rotas profissionais não aparecem numa campanha que não as apresentou. Figurantes anônimos não recebem identidade ou telefone inventados.

Os 24 cadastros ausentes são Rafa; Sônia, Ivo e Célia; Joana, Rayane e Ítalo; Helena, Nara, Sérgio, Antônio, Aline, Bento, Nina, Nair, Lia, Guto, Celina, Ademar, Dora e Iara; Tomás, Danilo e Renato.

Conservar IDs existentes, inclusive `favor_malu`, cujo nome visível é Antônio. Cadastros comuns não entram em `team` nem alteram o denominador de amizade dos finais. Ter um número não será condição de aceitar um favor.

Para saves anteriores, o primeiro reencontro oferece a troca de contato quando necessária. Não criar retroativamente cenas ou intimidade que não aconteceram. Conservar desbloqueio e disponibilidade como conceitos distintos.

### Comportamento na janela

O padrão será **conversa roteirizada, sem requisição de rede**, também no desktop. A existência de `assistant_id` não poderá ativar o servidor automaticamente. Preservar o cliente LLM para futura ativação explícita; não prometer ou habilitar contexto remoto que o contrato atual ainda não suporta.

Exemplo textual de conversa com Nina, após conhecê-la:

```text
Nina
[histórico das mensagens]

Sobre o que conversar?
[Como ficou a peça?] [O que você anda fazendo?]

Nina: Hoje eu vim escolher um tecido para mim.
[Que tipo de peça você quer fazer?] [Qual cor você escolheria para mim?]
```

As falas do exemplo demonstram a estrutura, não são texto final aprovado. A janela mantém de dois a quatro assuntos elegíveis quando houver conteúdo. Selecionar um assunto acrescenta a fala do jogador e a resposta ao histórico do contato. Conversas podem ter novas escolhas e término explícito. Não exigir digitação para progredir.

Cada integrante recorrente terá conteúdo próprio que avance ao longo das semanas em que já foi apresentado. Cada personagem opcional terá, no mínimo, apresentação, retomada do encontro/favor e dois assuntos pessoais ou reencontros posteriores elegíveis. Não escrever oito semanas fictícias para alguém conhecido na semana 6. No encerramento da campanha, conservar histórico e uma despedida coerente.

Semana organiza o conteúdo; fatos vividos liberam menções a eventos. Uma fala sobre a entrevista depende da entrevista, e não apenas da semana. Os NPCs podem comentar o cotidiano, ter preferências e discordar; nem todo assunto deve ensinar requisitos. Não substituir personalidade por uma resposta genérica comum ao elenco.

Não repetir automaticamente uma conversa concluída nem duplicar consequências ao reabrir, clicar novamente, carregar ou fazer rollback. Reaproveitar os limites de amizade existentes; a expansão não pode permitir ganhar pontos apenas reabrindo a janela. Históricos existentes permanecem legíveis e separados por contato.

Indisponibilidade do **servidor** mantém os assuntos locais dentro da janela. Indisponibilidade da **pessoa** mantém a regra de presença física e não autoriza uma conversa incoerente com quem está na mesma cena. Não confundir os dois estados.

### Estrutura e persistência

Acrescentar dados autorais e pequenos helpers aos registros atuais. Usar IDs estáveis de conversa e gates explícitos. Adicionar somente o estado necessário para assuntos concluídos e nó em andamento, preservando todos os defaults e labels existentes. Não instalar framework de diálogo nem criar outro histórico.

Manter normalização única, separação desktop/web, proteção de respostas tardias e escrita do histórico na thread principal. A integração remota futura permanece isolada do progresso obrigatório.

## 2. Ajuda para avançar

Texto proposto: **“Resolver comigo”**. Descrição acessível: “Mostra uma solução e resolve este desafio para você continuar.” Botão discreto no rodapé/canto da área interativa, visível desde o início, legível e alcançável por teclado. Sem espera, erro obrigatório, confirmação intermediária ou penalidade por pedir ajuda.

A ação mostra a solução aplicada e uma explicação curta. A conclusão usa os mesmos helpers e consequências de uma solução manual. Não apagar erros anteriores nem falsificar a primeira tentativa registrada. Não adicionar perda de pontos ou bloquear conquistas apenas pelo uso de ajuda. “Continuar” permanece explícito na tela de resultado.

| Família | Ação da ajuda |
| --- | --- |
| Ambiguidade | Selecionar termos e reescritas adequados; conferir e concluir pelo fluxo existente. |
| Rastreabilidade | Preencher ligações corretas e reconhecer a lacuna de teste. |
| Planejamento | Aplicar o conjunto válido conforme capacidade e dependências da atividade. |
| Cadastro Saúde | Obter a confirmação clínica pelo diálogo real se faltar; ordenar a implementação e executar os cinco casos. Nunca inventar confirmação por uma flag isolada. |
| GranaGo | Demonstrar o defeito, aplicar correção e executar os ensaios necessários, inclusive após uma interação parcial. |
| Farol | Demonstrar o legado, aplicar operação atômica, conferir perfis e reabertura conforme a etapa atual. |
| Prova da optativa e quizzes objetivos | Executar uma resposta válida pelo próprio ramo do roteiro. |
| Negociações com loop objetivo | Oferecer o encaminhamento válido, preservando a explicação e o resultado normal. |
| Copa | Encaminhar à revisão colaborativa que já existe; respeitar confirmações e versões publicadas. |
| Universidade | Reaproveitar o modo de demonstração existente. |

Marcar explicitamente os menus com gabarito; a categoria `trabalho` sozinha não basta. Executar a ação existente da opção adequada, sem duplicar a regra de acerto.

Escrita livre e organização visual usam **“Ver uma sugestão”**, pois admitem mais de uma solução. Preservar texto próprio e oferecer adoção explícita do exemplo. Escolhas afetivas, éticas ou narrativas sem resposta universal não recebem um botão de “acertar”.

Nas oficinas, conservar evidências reais e o passo de incorporar/publicar onde ele existe. A ajuda conduz ao resultado sem deixar um novo pré-requisito oculto. Conferir também a avaliação final da entrega, não apenas a aparência da bancada.

## 3. Direção dos personagens

Usar a Emily e o traço atual como referências: contorno legível, sombra simples, adultos com proporções preservadas. O pedido de aproximação cartoon/anime não implica trocar o jogo inteiro por outro estilo. Nas mudanças de cor de olhos, preservar o tamanho e o desenho dos olhos.

| Personagem | Alteração proposta e elementos preservados |
| --- | --- |
| Iara | Pele clara; conservar cabelo escuro, identidade, corpo, figurinos e acessórios. |
| Seu Ademar | Rosto mais desenhado, com menos micro-rugas e modelagem realista; conservar velhice, cabelo grisalho, corpo e postura. |
| Dona Nair | Senhora idosa de pele mais clara, olhos azuis e expressão meiga; conservar cabelo grisalho/cacheado e presença de mulher idosa. |
| Rosângela | Olhos verdes; manter fisionomia, cabelo e postura. |
| Rafa | Cabelo preto, mantendo aspecto mais solto/despenteado e estilo doméstico. |
| Vinícius | Olhos cinza; conservar corte ondulado, com leitura mais arrumada que Rafa. |
| Ítalo | Cachos mais curtos e laterais baixas, distinguindo a silhueta; preservar corpo esguio e mochila. |
| Helena Duarte | Olhos cinza; conservar cabelo prateado, óculos, idade e acessórios. |
| Dora | Olhos verdes; conservar maturidade e a mecha grisalha que já a distingue de Lia. |
| Nina | Mulher negra jovem de pele retinta e brincos; preservar faixa etária, corpo e função narrativa. Cabelo crespo preto, grande e muito volumoso, conforme foto enviada pelo usuário em 2026-11-14. A foto é referência de cabelo; Nina deve ter pele mais escura que a referência. Não clarear a pele nas expressões ou CGs. |
| Ingrid | Olhos azuis; conservar cabelo curto claro, corpo, roupas e acessórios. |

Cor de olhos, sozinha, pode ser pouco legível na escala da cena. Rafa/Ítalo/Nina recebem também diferenciação de cabelo. A revisão não comprovou que nenhum outro personagem possui olhos azuis; não afirmar exclusividade dessa cor.

### Produção e continuidade

1. Gerar as 11 bases com Codex e ferramenta embutida `image_gen`, anexando a imagem atual como alvo e a referência de estilo. Revisar o resultado antes de expandir cada família.
2. Produzir todas as expressões, retratos e roupas alternativas ativas a partir da nova base correspondente. Inspecionar alpha, idade, corpo, roupa, acessórios e reconhecimento entre poses.
3. Atualizar referências de produção e CGs afetadas usando as novas identidades. Conservar enquadramento, objetos, horário, ação e espaço da caixa de diálogo.
4. Manter prompts, relação de referências, hashes e procedência no padrão existente. Originais únicos ficam preservados pelo Git e pelos registros do projeto; não duplicar todo o acervo histórico.

Revisão obrigatória das CGs: `t1` para Rafa; `u2` e outras cenas de Startup em que Vinícius/Ítalo estejam efetivamente desenhados; `c2`/`c3` e outras cenas corporativas com Ingrid/Rosângela; `favor_mostra` e `favor_prova` para Helena; feira dia/noite para Nair; `j3` para conferir a eventual presença de Nina; varal dia/noite para Dora/Iara; cineclube se Ademar estiver desenhado. Conferir também jantar e outras cenas coletivas caso alguém do conjunto alterado esteja desenhado. Uma referência no manifesto ou participação no roteiro não prova presença na imagem. Regerar todas as ocorrências confirmadas, inclusive variantes de horário. Não gerar CGs novas para os reencontros casuais.

## 4. Reencontros e presença

Usar a agenda e os lugares atuais. Acrescentar uma ou duas ocasiões de convívio por secundário, após o encontro real, com roupa e motivo adequados. O mesmo personagem não pode aparecer em dois endereços simultaneamente nem durante um compromisso incompatível. Missão e encontro marcado têm precedência; diálogo casual é opcional.

| Prioridade | Ocasiões propostas |
| --- | --- |
| Nina | Café nas semanas 5–6, após observação da peça; foyer do cineclube na 7. Preferências próprias e perguntas ao jogador. Duas conversas de aproximadamente 5–7 falas. |
| Aline | Visita à galeria na 6; café/orla na 8 após retorno do voluntariado. Interesses fora do Centro Pontes. Duas conversas de aproximadamente 4–6 falas. |
| Guto | Praça/campus após o jantar; cineclube na 7. Leitura, comida e preferências próprias, sem depender sempre de Lia. |
| Ademar | Galeria/praça após a sessão, nas semanas 7–8. Interesse presente e opinião própria, sem reduzir sua personalidade à nostalgia. |
| Antônio | Pausa na orla nas semanas 5–6 após conhecê-lo na academia. Conversa fora do papel de instrutor. |
| Sérgio e Bento | Sérgio visita a feira; Bento passeia no Aterro/orla. Não concluir catálogo, adoção ou acesso reservado por conversar. |
| Demais secundários dos favores | Nara visita o varal; Dora a feira; Iara uma sessão; Lia a praça; Helena um café; Nair, Celina e a Copa recebem retorno breve em um segundo local compatível. |

As ocasiões são janelas elegíveis, nunca provas de que um evento aconteceu. Ajustar para a semana seguinte se a pessoa foi conhecida mais tarde e a campanha ainda permitir. Na semana 8, combinar uma despedida no local público plausível com os assuntos de chat, sem antecipar etapas do favor. Conservar os horários reais e gates de acesso.

Usar `favor_estado()` e, quando adequado, `favor_escolher()` para registrar encontros únicos. Não reutilizar etapas de conclusão dos favores como registro de conversa. Recusar conversa não a marca como vista nem pune o jogador. Reutilizar o custo da visita, com informação clara se alguma nova ação consumir tempo; esta expansão não cria cobrança extra surpresa.

## 5. Ordem de execução e revisão

Depois da aprovação, escrever o plano de execução e dividir responsabilidades sem editar os mesmos arquivos em paralelo:

1. Chat/contatos e dados de diálogo; ajuda/desafios; narrativa de reencontros são frentes distintas, com integração coordenada das telas e registros compartilhados.
2. Arte começa pelas bases e só expande famílias que passaram por inspeção; CGs dependem das identidades finais.
3. Revisão conjunta de fluxo, saves, presença no mapa, pontuação e continuidade visual. Atualizar guia/atlas com os geradores existentes.
4. Commits pequenos por responsabilidade, integração na `main` local e limpeza dos recursos do trabalho. Não enviar ao remoto sem pedido.

Usar Codex com esforço alto nas mudanças de estado, persistência e revisão; tarefas mecânicas independentes podem usar esforço médio. Geração de imagem usa a ferramenta de imagem pelo Codex, não um modelo de texto improvisando sprites.

## 6. Critérios de entrega

- Todos os 47 cadastros alcançáveis onde narrativamente cabíveis; saves antigos têm apresentação coerente dos contatos novos.
- Chat funciona sem rede nas três rotas e no modo web, com escolhas na própria janela, falas próprias, gates sem spoilers e histórico preservado.
- Ajuda funciona no início e após erro/estado parcial; cliques repetidos não duplicam recompensas. Entregas finais refletem as operações reais.
- Reencontros só mencionam fatos vividos, usam roupas adequadas e não liberam salas ou etapas indevidamente.
- Nina, Aline e homens de baixa presença ganham conversas próprias fora do favor; elenco da Copa não recebe volume extra apenas para igualar contagens.
- Todos os assets ativos das identidades alteradas e CGs confirmadas ficam coerentes; inspeção em escala de cena e transparência sobre fundos claro/escuro.
- Lint Ren'Py 8.5.3, verificadores existentes pertinentes e testes de motor dos fluxos alterados. Playthrough nas três rotas, teclado, texto maior, salvar/carregar e rollback. O autopiloto atual sozinho não comprova resolução: ele pode encerrar oficinas como pendentes.
- Não renomear labels/defaults; preservar flags, estilos de enquadramento e contrato de threading. Strings novas de interface usam `_()` e nomes usam `NOME_*`.

## Estado desta revisão

Um quarto subagente revisou o documento para identificar decisões sem resposta que impedissem o planejamento; não encontrou pendências importantes. O usuário aprovou o desenho e autorizou implementação, orquestração e produção das imagens, com os ajustes incorporados acima. A referência fotográfica de Nina será preservada com a procedência da produção. O roteiro do celular deve ser elaborado a partir das cenas e dos acontecimentos reais de cada rota, e não apenas de exemplos genéricos.
