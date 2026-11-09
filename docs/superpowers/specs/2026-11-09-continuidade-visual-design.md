# Continuidade visual, evidências e rotina

Status: proposta de evolução. Este documento descreve o que construir; não anuncia funcionalidades prontas.

Base inspecionada: `eb9a294`, edição `1.3-integrada`, em `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`.

## Intenção

Manter a identidade de visual novel: pessoas reconhecíveis, cenas com ritmo, escolhas com consequências visíveis e um projeto que muda durante a história. A aprendizagem aparece no trabalho e na convivência. O notebook permite voltar aos exemplos; não deve ser necessário memorizar uma aula para seguir a narrativa.

Preservar abertura no quarto, preparação da mochila, escolha das três rotas, mapa com agenda de NPCs, deslocamentos, celular, inventário e acessibilidade. A campanha menor é referência de regras e arte; não é a base do roteiro.

Os oito pontos levantados têm naturezas diferentes: faltam recursos visuais em alguns; outros pedem regras melhores ou evidência de validação. Não resolver ausência de playtest humano com mais testes automáticos, nem apresentar autoavaliação como competência comprovada.

## Escolhas de direção propostas

As decisões abaixo são recomendações desta revisão, abertas a ajuste de escopo. Continuar com Ren’Py 8.5.3, estado existente no `store` e imagens geradas com referências canônicas. Não criar um motor paralelo, dependência de IA para completar a história ou segundo relógio.

### 1. Elenco completo, com atuação

As seis fichas vazias do atlas correspondem a personagens que existem no texto, mas realmente não têm sprites. Criar uma identidade visual própria para cada um, depois derivar expressões e roupa alternativa dessa referência. A identidade precisa conservar rosto, idade, cabelo, proporções e acessórios entre as imagens.

| Pessoa | Direção fundamentada no roteiro | Retorno e segunda roupa |
| --- | --- | --- |
| Sônia | Recepcionista prática e acolhedora; roupa administrativa, telefone/papel quando a cena pedir; sem jaleco clínico. | Já reaparece nas semanas 2 e 5 e na mentoria. Outra blusa de expediente num encontro posterior. |
| Seu Ivo | Setenta e poucos anos, boné na mão, humor de futebol e um relato de luto. Atuação de conversa, seriedade e acolhimento. | Hoje aparece presencialmente uma vez. Acrescentar um retorno opcional após sua mentoria; outra camisa casual. Não representar tratamento ou recuperação que a história não estabeleceu. |
| Dona Célia | 62 anos, óculos, primeiro contato com o tablet. Mostrar atenção, dúvida e satisfação por conseguir navegar. | Hoje aparece uma vez. Acrescentar um retorno de uso após seu primeiro teste; outra blusa ou sobreposição casual. O objetivo é verificar compreensão da interface. |
| Joana | Estudante de Letras, baixa visão, usa leitor de tela e fonte grande; direta e espirituosa. | Já participa de vários encontros. Outra roupa de campus, mantendo a mesma pessoa e o celular. Não inventar cegueira total, bengala ou óculos escuros. |
| Rayane | Educação Física, celular antigo trincado, rotina de entregas e orgulho de encontrar problemas reais. | Já reaparece. Roupa esportiva casual alternativa; equipamento de entrega somente numa cena de entrega. |
| Ítalo | Calouro de Engenharia, primo de Rayane, camisa de time explicitada no texto. | Hoje aparece presencialmente uma vez. Retorno opcional ao grupo após o primeiro teste; outra camisa cotidiana. |

Retornos não podem aparecer antes da apresentação. Devem ocorrer em encontro posterior, com indicação narrativa da passagem de tempo, durar aproximadamente 2–4 minutos como hipótese de ritmo e não bloquear o caminho principal. Se não houver ocasião posterior válida na partida, não antecipar o retorno para cumprir uma contagem de assets.

Meta de atuação: cada uma das 29 identidades visuais terá duas roupas e pelo menos três estados expressivos por roupa, adequados ao personagem. Para os seis novos: 36 sprites como referência de produção (6 × 2 × 3). Nas roupas alternativas existentes, vinte têm uma pose e três têm duas; faltam pelo menos 43 variações expressivas para alcançar três estados nessas roupas. Auditar as roupas originais antes de fechar o total. Recolorações ou aliases da mesma imagem não contam como nova expressão.

Produzir por lotes utilizáveis. Primeiro identidade base e sua cena; depois retorno e alternativa; por fim demais expressões. Não gerar dezenas de imagens antes de conferir uma composição real no motor. Não colocar cinco corpos sobrepostos no Clube das Testers: alternar interlocutores ou usar um retrato de apoio quando a cena já ocupa os dois lados.

### 2. Exploração com propósito

Expandir por ambientes, mantendo a circulação entre salas já existente. Primeiro ambulatório, sala Trocado e central Farol; depois quarto, campus e café. Meta inicial: quatro interações úteis por ambiente, até 24 no conjunto. O número é limite de produção, não obrigação de encher a tela.

Cada ambiente deve ter observação, evidência que muda uma conversa e pelo menos uma ação com consequência. Exemplos: comparar duas versões de uma ficha; encontrar um rótulo que o leitor de tela não explica; confrontar chamado e escala; emprestar uma caneta; oferecer água, quando fizer sentido na cena; consultar um mural de aula.

Objetos são sprites separados sobre o fundo. Hover e foco de teclado destacam o mesmo objeto; nome discreto aparece nesse momento. Em toque, abrir a inspeção diretamente. Manter alternativa textual, Esc por camada e fonte ampliada. Se o objeto já estiver pintado no fundo, editar a base para evitar duplicação antes de inserir o sprite.

Inspecionar não cobra novamente o custo da atividade que abriu a cena. Ajudar alguém pode ter custo explícito; retirar, emprestar e devolver itens usam o inventário existente. Repetir cliques não gera amizade, tempo, energia ou evidências infinitas. Ao voltar, mostrar o objeto ou documento modificado e uma lembrança coerente do NPC.

### 3. Documentos e produto com estado visível

Manter três categorias claras para o jogador: ilustração de exemplo; documento da sua partida; protótipo que pode experimentar. O atlas distingue também proposta, captura do motor e funcionalidade verificada.

Usar papel/editor para requisitos, tabela para rastreabilidade, quadro para prioridades e interface de aplicativo para o produto. Todos os artefatos da partida leem a mesma decisão salva, inclusive ao abrir pelo notebook ou no epílogo. A imagem gerada pode compor a moldura, mas textos editáveis, números, botões e resultados ficam no motor.

Exemplo de continuidade: o jogador escolhe confirmação antes de excluir; testa confirmar/cancelar; o notebook registra a revisão; a demonstração posterior mostra a confirmação; Joana comenta o resultado que de fato experimentou. Arrastar cartões é um gesto opcional sobre a mesma operação disponível por clique e teclado.

### 4. Final em três dimensões

Separar **resultado do projeto**, **evidências de aprendizagem** e **relações com a equipe**. Amizade altera acolhimento e desfechos sociais, sem compensar uma falha técnica. Revisar um erro pode melhorar o produto final, preservando o registro da primeira tentativa e da ajuda recebida.

Proposta de apresentação: um painel de entrega com três colunas, seguido de epílogos pessoais. O projeto indica “Entrega consistente”, “Entrega com pendências” ou “Requer revisão”, com as evidências que sustentam o resultado. A aprendizagem indica observado, tentado, revisado com apoio e demonstrado em atividade; não oferece um certificado de competência.

Critérios do produto devem corresponder a comportamentos implementados e testáveis. Exemplos a mapear nas flags reais: Saúde — continuidade do preenchimento e acesso por perfil; Trocado — confirmar/cancelar exclusão e atualizar total; Farol — permissão, reabertura e trilha. Não pontuar um recurso que só existe numa ilustração ou foi citado num diálogo.

Régua inicial proposta para a **versão demonstrada**, limitada aos comportamentos realmente ensaiados:

| Rota | Conjunto inicial obrigatório | Falhas críticas |
| --- | --- | --- |
| Saúde | Os cinco casos de `SA_CADASTRO_CASOS`: `nome_ausente`, `duplicata`, `valido`, `sem_documento`, `provisorio_incompleto`. Nos dois últimos, conferir também o acordo de cadastro provisório existente. | Gravação indevida após recusa, aceite de duplicata ou violação do acordo de cadastro provisório. |
| Trocado | `cancelar`, `confirmar`, `desfazer`, com linhas e total correspondentes à amostra e à revisão atual. | Perda de lançamento ao cancelar ou alteração de lançamento diferente do escolhido. |
| Farol | `normal`, `vazio`, `outro`, `rotina72`, `solicitante_alheio`, `atendente_setor`, `atendente_trilha`, com resposta e dados posteriores conferidos. | Acesso indevido, alteração de outro chamado ou perda de histórico. |

As oficinas atuais são ensaios, não publicação. Acrescentar uma decisão explícita de incorporar a revisão à demonstração da entrega. Essa decisão salva a configuração e as evidências da mesma revisão, sem apresentar o ensaio como sistema real. O jogador pode manter a entrega anterior ou assumir pendências. Mudar a configuração invalida os testes associados à nova versão, sem apagar o histórico anterior.

Classificação: todos os casos obrigatórios observados e aprovados, com revisão correspondente à entrega, produzem “Entrega consistente”; falha crítica observada produz “Requer revisão”; demais faltas, falhas ou evidência desatualizada produzem “Entrega com pendências”. Sem qualquer entrega demonstrada, exibir “Ainda sem avaliação”, sem nota inventada. Esta régua não avalia módulos não ensaiados, como toda a segurança clínica; o painel informa o escopo.

Aprendizagem “demonstrada” requer completar uma operação de oficina e seu caso de verificação na mesma revisão. Clicar numa ilustração, ler uma nota, receber resposta do chat ou marcar a autoavaliação não atende esse critério. A primeira decisão continua separada: demonstrar após orientação não vira acerto sem apoio.

Um save antigo sem evidência suficiente mostra “Não registrado nesta versão”; não transformar ausência de dados em acerto ou reprovação. Preservar o resultado histórico quando já tiver sido apresentado.

### 5. Celular contextual e serviço remoto verificável

Melhorar primeiro a base de fatos: rota, marco narrativo explícito, fatos descobertos e compromissos conhecidos pelo contato. A semana estimada atual não é suficiente para distinguir spoilers em duas cenas da mesma semana.

O modo remoto depende de um contrato aceito pelo backend. Até isso estar confirmado, manter o POST existente e o modo local funcional. Não enviar `store`, roteiro completo, respostas corretas, conquistas futuras ou fatos de outra rota. A resposta remota permanece texto; não aprova requisito, concede amizade extra, reserva agenda ou altera progresso.

Testar falha, timeout, fechamento, troca de contato e load durante espera. Depois testar o serviço real com conversa sintética e conferir aderência aos fatos, tom dos NPCs e ausência de revelações futuras. O atlas só passa a declarar validação remota após essa etapa; mocks não bastam. Completar o jogo deve continuar possível sem rede.

### 6. Agenda com acordo e consequências

Adaptar do doador: reserva de terça/quinta, conflito que não substitui a escolha anterior, acordo como fotografia da agenda e alteração que deixa o acordo desatualizado. A mentora ou o mentor da rota confirma o acordo; não importar Sabrina como substituta do elenco canônico.

Dividir em duas entregas para não esconder a mudança de estrutura:

1. **Planejamento semanal:** calendário de compromissos no notebook, reservar/liberar, conversar para combinar, aviso de mudança e nova confirmação. A execução continua nos encontros existentes; reserva nunca equivale a presença. Identificar essa etapa como planejamento, sem anunciar duas noites exploráveis.
2. **Duas noites jogáveis:** somente depois de mapear a cronologia das três rotas, estender o bloco semanal para identificar terça, quinta e o bloco original. Preservar o agregado semanal e o histórico por bloco. Um relógio, custos explícitos e tetos semanais impedem duplicar recompensas. Não chamar `im_iniciar()` duas vezes na mesma semana na estrutura atual: isso sobrescreve `im_feitas`.

Na etapa 1, estudo em grupo é terça; quinta pode receber curso ou estudo renegociado. Uma atividade por noite. Na etapa 2, janela inicial proposta de 18h30–20h: curso 60 min, grupo 45 min, duração/custo das demais opções definidos antes de entrar no menu. O conteúdo de cada rota deve estabelecer esses horários; a interface nunca deve mostrar uma noite diferente da que a história está encenando.

Noite concluída não pode ser editada. Mudar uma reserva futura mantém o acordo anterior visível e gera uma demanda de renegociação. Falta ou sobrecarga provoca uma reação e uma oportunidade de recuperação, sem game over. Abandonar um curso não pode impedir concluir a rota principal.

Migração da etapa 2: saves antigos mantêm o fluxo legado até terminar a semana em curso. Terça/quinta jogáveis só começam na próxima semana completa; não inserir noites retroativas, repetir eventos ou voltar o relógio. Saves já na última semana encerram pelo fluxo legado. O registro anterior é migrado como bloco `legado`, preservando seus custos e recompensas. A entrada das novas noites é marcada no save, não inferida a cada load.

### 7. Tradução recuperável

Inventariar e preservar o inglês local ignorado pelo Git antes de regenerar qualquer coisa. Corrigir os dois atributos inválidos pela intenção da cena; não inventar aliases só para calar o lint. Relacionar traduções órfãs ao texto atual, arquivando material sem correspondência fora de `game/`.

Versionar os fontes de tradução mantidos, deixando compilados e caches ignorados. Cobrir UI, três rotas e novos conteúdos. Tradução parcial deve ser declarada como parcial; a revisão técnica não substitui leitura editorial em inglês. Validar fonte ampliada e textos maiores, nomes, interpolação e escolhas em ambos os idiomas.

### 8. Duração e diversão medidas

Preparar playtest com seis pessoas, duas por rota, como primeiro ciclo qualitativo. Registrar manualmente tempo ativo por sessão/capítulo, pausas, releituras, pedidos de ajuda, pontos de abandono e compreensão das consequências. Publicar número de participantes, condições e faixa observada; não extrapolar essa amostra para toda a população.

Primeira sessão: abertura, mapa, primeira interação de cenário e uma atividade documental. Depois medir uma rota completa por participante, em sessões quando necessário. Perguntar o que a pessoa quis fazer, o que a surpreendeu e onde sentiu estar apenas preenchendo exercício. Se duas pessoas travarem no mesmo ponto, revisar esse fluxo antes de ampliar conteúdo. Nova rodada após os ajustes, ampliando a amostra se houver decisões de duração/comercialização.

Tempo do autopiloto e contagem de palavras não serão publicados como duração de uma partida humana. Sem participantes reais, a entrega possível é protocolo, material de teste e campo “duração ainda não medida”.

## Restrições de implementação e qualidade

- Base canônica única: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`.
- Ren’Py 8.5.3; reutilizar `store`, helpers e telas existentes; sem segundo relógio.
- Preservar abertura, três rotas, mapa, mochila, celular, deslocamentos e saves.
- Novos textos usam `NOME_*` e tradução; personagens novos preservam os seis IDs existentes.
- Cada recurso visual precisa de chamada alcançável no roteiro, revisão de identidade e captura no motor.
- Geração/edição de imagens pelo gerador do Codex, com referência e procedência; sem substituir identidades existentes.
- Testar clique, teclado, fonte ampliada e save/load; artefatos lêem o mesmo estado em todos os pontos.
- Não excluir material doador, traduções locais ou alterações do autor para facilitar a integração.
- Atlas diferencia planejado, implementado, testado no motor e observado com jogadores.

## Ordem recomendada

1. Recuperação do inglês em paralelo aos briefs e retornos dos seis NPCs.
2. Um trecho completo por rota: NPC, expressões, objeto, evidência, documento e reação posterior. Validar antes de produzir o restante da arte.
3. Completar elenco/figurinos e ampliar os ambientes priorizados.
4. Separar desfechos e fazer documentos/protótipos refletirem a entrega.
5. Agenda de planejamento e contexto factual do chat em paralelo; noites jogáveis e backend real após seus contratos.
6. Rodadas com jogadores, revisão de ritmo e publicação do atlas com evidências atualizadas.

As decisões de rosto, paleta individual e composição ficam com direção de arte, respeitando as referências e as descrições acima. A validação externa do backend e as sessões humanas são dependências reais; não podem ser encerradas por simulação automática.
