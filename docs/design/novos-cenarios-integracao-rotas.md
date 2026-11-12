# Novos cenários: integração nas rotas e quantidades propostas

**Estado: proposta de 11/11/2026, não implementada e não autorizadora de produção.** Base canônica: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`. Somente este documento foi criado. Nenhuma arte, condição, label, tempo, recompensa, CG ou ligação de mapa descrita como nova existe por efeito deste plano.

A proposta acrescenta espaços de convivência e situações curtas ao jogo atual. Praia e biblioteca têm visita sem tarefa; laboratório é uma alternativa da aula, não mais uma obrigação. As três rotas continuam concluíveis sem qualquer nova visita. Nenhum NPC ou CG novo é encomendado neste recorte; não se propõe moeda, sistema de clima ou viagem obrigatória.

## 1. Recorte e números para decisão

**Mínimo: 17 caminhos novos de PNG, 26 arquivos no recorte planejado. Completo: 27 caminhos novos, 36 arquivos no recorte.** Os totais incluem apenas os ambientes/fachadas/transições selecionados aqui, **não todos os cenários do jogo**. Eles não medem o esforço total de geração: as 9 imagens existentes selecionadas também passam por avaliação de desenho e identidade e podem precisar ser refinadas ou reconstruídas, sem acrescentar caminhos ao total. “Completo” é uma proposta fechada, não compromisso de produção aprovado.

| Categoria | Vistas-base existentes selecionadas | Vistas-base novas | PNGs existentes no recorte | Caminhos novos mínimo | Caminhos novos completo | Substituições condicionais de PNGs existentes | Total mínimo | Total completo |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Cinco locais novos | 0 | 5 | 0 | 6 | 11 | 0 | 6 | 11 |
| Quatro endereços com fachada | 2 | 2 | 3 | 4 | 9 | 0–3 | 7 | 12 |
| Seis famílias de viagem | 6 | 0 | 6 | 7 | 7 | 0–6 | 13 | 13 |
| **Soma** | **8** | **7** | **9** | **17** | **27** | **0–9, pendentes de avaliação** | **26** | **36** |

**Produção separada da contagem de arquivos:** os 17 caminhos novos do mínimo correspondem a 7 âncoras de vistas novas e 10 derivações; os 27 do completo, às mesmas 7 âncoras e 20 derivações. As âncoras novas propostas são praia à tarde, biblioteca de dia, laboratório à noite, recepção de dia, atendimento de dia, Torre de manhã e Casarão de manhã. Toda derivação depende da aprovação da sua âncora, seja ela nova ou uma vista existente avaliada/reconstruída.

Há ainda **R substituições condicionais de arquivos existentes, com R entre 0 e 9**. Assim, o mínimo exige 17 + R entregas de PNG produzidas/refeitas e o completo 27 + R, além das tentativas rejeitadas e revisões que forem necessárias. Isso não é uma previsão do número de chamadas de geração. Uma substituição ocupa o caminho já contado e **não aumenta os totais 26/36**; as cópias de histórico ficam fora do recorte de arquivos ativos. Os 7 PNGs novos das viagens são derivações após avaliação da âncora, não uma declaração de que basta mudar o horário das bases atuais.

Uma **vista-base** é um enquadramento/arquitetura; dia e noite da mesma câmera são dois PNGs, não duas vistas. Os dois exteriores existentes reaproveitados são Polo e Instituto; os novos são Torre e Casarão. Biblioteca e laboratório são salas do Polo, praia é extensão da orla: **zero prédios/marcadores novos no mapa nesta onda**. Porta interna e atalho recebem **zero PNGs próprios**. Nenhum sprite ou CG novo é encomendado neste recorte. A necessidade de pose sentada ou recorte de primeiro plano só será decidida após validar a composição, fora da contagem de fundos; não se promete que as poses atuais bastem sem testar. Documentos e ensaios priorizam a UI e as imagens existentes; nenhum artefato raster novo integra esta soma.

O recorte existente conta somente os seis `transicao_*.png`, `empresa_exterior_manha.png`, `empresa_exterior_noite.png` e `fachada_instituto_tarde.png`. O legado preservado, fundos de escritório, consultório de S6, sala do campus e imagens de mapa continuam no jogo, mas não são somados como produção nova deste recorte.

## 2. Cinco locais: chegada → escolha → consequência → retorno

### Praia na areia: “Hoje não preciso registrar nada”

**Função e vínculo real.** Novo sublocal proposto de `orla`, além da mureta. O lugar atual já existe em `game/data/mapa_cidade.rpy:71-74`; `im_startup_descansar_ponto` (`game/story/intermissoes/startup/s01.rpy:62-77`) descreve calçadão/mureta. `im_corporativo_s5_descansar_aterro` (`.../corporativo/s05.rpy:245-253`) observa altinha na areia a partir do Aterro. Esses são antecedentes, **não labels que já levam à praia nova**. Não tratar Aterro e orla como o mesmo endereço.

**Sequência proposta.** Calçadão → descida para areia no mesmo lugar do mapa → escolher ficar 15 ou 30 min, voltar imediatamente, conversar se houver companhia combinada ou ficar em silêncio → regressar ao mesmo acesso da orla. Uma frase de retorno pode lembrar “ficamos até a sombra alcançar a mochila”; não exige foto, coleta ou reflexão técnica. Se quiser registrar, cabe uma nota pessoal sem efeito no estágio. Recompensa principal é o próprio descanso; não há item exclusivo que torne a visita desejável por obrigação.

**Três rotas e pessoas.** A visita pública vale para Saúde/Startup/Corporativo, sozinha por padrão. Companhia usa convite e presença existentes, não teletransporte de equipe. Bia pode comentar o trajeto numa futura conversa Startup; César/Kauã, colegas de campus atuais das outras rotas, podem ter uma fala de retomada. Joice só participa se uma nova saída for combinada com ela. **Não mover** `favor_historia_foto_joice_cena` (09_foto_joice.rpy: 12-43) ou J2_orla para areia, nem `joice_passeio` da praça para praia. O retrato/moldura e a opção de descartar fotos continuam onde estão.

**Tempo/gates novos propostos.** Mínimo: semanas 2–8, período tarde antes 18 h, 15/30 min locais + deslocamento já calculado até orla; energia 0/+1 respectivamente, uma recuperação por bloco, sem acumular com a mesma ação de descanso. São números propostos, não valores atuais. A opção informa se ainda cabe a volta/compromisso; sair cedo não penaliza relação. Revisitar não repete benefício/documento. No completo: manhã 6–12 h nas intermissões que realmente têm essa janela (a Saúde semana 8 é candidata), e noite 18–20 h apenas quando houver bloco disponível, visita curta 15 min e retorno anunciado. Não criar manhã/noite extra no calendário só para usar imagem. A terceira imagem da praia, **noite**, serve exatamente a essa visita nova no completo; não é “reserva por precaução”. Se a cena declarar chuva, manter visita na orla/café ou adiar; não criar praia chuvosa.

### Biblioteca: “Pode só sentar”

**Função e vínculo real.** Nova sala compartilhada do `predio_projeto`, sem reviver um prédio de biblioteca já implementado. `game/data/favores_mundo.rpy:84-85` diz explicitamente que Biblioteca das Palmeiras ficou fora; a sala atual é `campus_sala` (`data/campus_rotina.rpy:10-20`). O nome público proposto é “Biblioteca · consulta”, sem fixar o nome do prédio descartado.

**Sequência proposta.** Entrada do Polo/sala de estudo → biblioteca → escolher leitura livre 15 min, companhia silenciosa 30 min ou consulta curta de 30 min → voltar à sala do campus ou encerrar pela saída já existente. Na leitura livre, nenhum exercício. Na consulta, Helena oferece duas versões de um pequeno resumo: localizar uma afirmação, marcar o que veio da fonte e o que ainda é hipótese. É uma **cena nova** ligada ao estudo já escrito de `favor_historia_prova(etapa="preparar")` (02_prova.rpy: 1-26); a prova, sua nota e a devolutiva não são migradas.

**Conteúdo e retorno.** A opção de consulta gera, se desejado, uma nota “Fonte / interpretação / pergunta”, consultável no notebook. Helena pode retomá-la no `retorno` ou `continuidade` da prova, sem alterar pontuação por ter visitado a biblioteca. Na visita seguinte, comparar ou conservar a primeira versão, sem “completar coleção”. Para quem só descansou, uma resposta breve do colega reconhece o tempo compartilhado, não uma falta de aprendizagem.

**Três rotas e pessoas.** Helena é professora da optativa atual (`data/favores_historias.rpy:3,19`); companhia usa `campus_colega()`: César/`developer_test`, Bia/`st_estudante`, Kauã/`co_dev` (`logic/mundo_rotina.rpy:14-15`). Uma única pergunta de retomada muda com a rota; não inventar acesso a material clínico, código corporativo ou conversa particular de outra equipe.

**Tempo/gates novos propostos.** Abrir desde semana 2 nas três rotas; leitura 15 min/energia 0, companhia silenciosa 30 min/energia 0, consulta 30 min/energia−1. Uma nota inicial; revisita 15 min, sem duplicação. Nas noites, respeitar janela atual de 90 min e reserva existente: grupo 45 min pode escolher a biblioteca como local, mantendo o mesmo custo 45/−1; consulta não pode marcar automaticamente presença num curso de 60 min. Horário 18 h 30–20 h proposto, sem aumentar a janela. Dia e noite são necessários já no mínimo para permitir visita livre de tarde e grupo noturno.

### Laboratório universitário didático: “A mensagem disse uma coisa; a lista fez outra”

**Função e vínculo real.** Sala de informática/demonstração do Polo, **não laboratório clínico**, microscopia ou campanha importada do outro clone. `campus_aula` chama `universidade_aula_aberta` (`scripts/mechanics/mundo_rotina.rpy:1-3`), que já apresenta Daiana como convidada e três folhas fictícias (`universidade.rpy:1-12`). O laboratório oferece ambiente e uma sequência nova para a mesma aula; não adiciona uma quarta disciplina obrigatória.

**Sequência proposta.** Campus sala → escolher “ficar na mesa” ou “ir à bancada demonstrar” → laboratório → Daiana executa o exemplo de cancelamento da lista; jogador escolhe observar os dados antes/depois, ouvir outra explicação ou encerrar → comparar a mesma amostra → voltar à sala original. A discrepância é concreta: mensagem “Cancelado” com um item perdido, já existente no tema `criterio`. Não é preciso acertar de primeira, e escolher apenas ver exemplo continua válido como no modo atual.

**Evidência e efeito.** Reutilizar caderno universitário e apoio de critério, preservando o experimento observado. Levar a ideia à bancada do estágio continua escolha posterior, e a operação realmente realizada aparece no documento/UI conforme seção 4. Nota da aula não altera produto nem aprova teste. Revisita permite comparar com o experimento anterior, sem registrar novo diploma/ponto ou reiniciar a aula concluída.

**Três rotas e pessoas.** Daiana/`developer_quality` já é convidada pública para as três rotas; não pressupor vínculo empregatício novo. O colega pode ser César, Bia ou Kauã se sua presença estiver prevista. As adaptações são retomadas curtas: Saúde compara ficha antes/depois; Startup compara lista e total; Corporativo compara estado público, interno e histórico. Nenhum dado de paciente/chamado real é carregado na aula.

**Tempo/gates novos propostos.** Aula 60 min/−1 já é custo existente (`data/campus_rotina.rpy:4-6`); proposta de laboratório **substitui o local de parte desses 60 min**, não cobra 60+visita. Mínimo abre só no curso noturno das semanas 3/4, em todas as rotas; noite da Saúde semana 2 não existe (`logic/agenda_semanal.rpy:111-115`). Não mudar reserva `aula/grupo` nem autorização de quinta. Completo acrescenta visita diurna 15 min/energia 0 para rever a amostra sem aula/sem presença automática. O acesso e a escolha do local ainda terão de ser integrados; os labels atuais não oferecem esse ramo.

### Recepção clínica: “A fila e o cadastro contam histórias diferentes”

**Função e vínculo real.** Ambiente novo para trechos que já descrevem balcão, cadeiras azuis, TV sem som e bebedouro (`game/story/intermissoes/saude/s02.rpy:73-105`). Hoje o POI `ambulatorio` usa a mesma sala de mesas da apresentação (`data/intermissoes_saude.rpy:29-30`).

**Sequência proposta.** Fachada Instituto → recepção apenas no trecho apropriado → Sônia atende e surge a decisão já escrita de perguntar/observar/anotar → registro correspondente → devolver o fundo do POI ao terminar. Usos concretos: `im_saude_s2_observar_ambulatorio`, `im_saude_s5_observar_ambulatorio` (`s05.rpy:137`) e passagem de `im_saude_mentoria_3` (`mentoria_encontros.rpy:85-124`). Não acrescentar tarefa de triagem nem mudar o resultado das escolhas existentes.

**Público, evidência e tempo.** Conteúdo clínico continua exclusivo de Saúde, com Sônia/Nathalia conforme encontro/agenda atuais; outras rotas mantêm `cidade_visita_cidade_instituto` na área pública, sem fichas, pacientes ou consultórios (`story/interiores/cidade_aberta.rpy:1-5`). Preservar pistas `saude_p_cpf`/`saude_p_papeis` e seus documentos; zero prêmio novo e zero minutos extras por inserir o novo enquadramento. Revisita só retoma o estado real da etapa, sem “resolver” login emprestado por olhar a recepção. Mínimo dia; completo noite para encontros que o relógio permita, sem inventar plantão.

### Atendimento clínico: “Continuar de onde parou”

**Função e vínculo real.** Ambiente novo para consultas observadas, distinto da reunião. Usos: `im_saude_s3_observar_ambulatorio` (: 72), semana 4 (: 136), semana 6 (: 46), semana 8 (: 52) nos respectivos `game/story/intermissoes/saude/s0N.rpy`. A semana 7 de pesquisa permanece na sala das médicas; entrevista inicial `scene_6_entrevista_stakeholders` e apresentação `scene_21_avaliacao_final` mantêm a sala atual.

**Sequência proposta.** Recepção/corredor sugerido por fala, sem novo PNG de corredor → permissão já escrita para observar → atendimento → escolha/anotação existente → saída e retorno ao POI. A memória de revisita passa do formulário perdido/papel de contingência para erro pouco claro e observação do sistema novo; **não presumir sucesso de uma versão que o jogador ainda não demonstrou**. Usar o texto da semana como fonte da tela em camada.

**Público, evidência e tempo.** Saúde somente, Michelle/Nathalia e pacientes já presentes no roteiro; outros projetos podem usar exemplos fictícios na aula, não acompanhar consulta. Mesmos gates, duração de observação e pistas atuais. Prancheta/bloco/garrafa da exploração precisam de encaixe próprio no novo ambiente, ou a inspeção deve voltar à base atual antes de ser aberta; não desenhar os objetos nas coordenadas antigas sobre outro móvel. A nova arte não autoriza mover cliques da sala antiga. Mínimo dia, completo noite se a agenda já admite esse período. **S6 e seus acabamentos aprovados ficam preservados.**

## 3. Fachadas: quatro endereços e encaixes exatos

A fachada é um **plano de estabelecimento do endereço**, não substitui o meio da viagem nem precisa reaparecer em cada clique de sala. Duração proposta: primeira chegada com uma frase e avanço pelo jogador; revisita apenas quando muda endereço/período ou quando o jogador pede orientação. Manter custos e relógio existentes.

| Endereço e arquitetura a conservar | Ponto real de inserção futura | Chegada → ação → retorno / público | PNGs do mínimo / completo |
| --- | --- | --- | --- |
| **Polo de Tecnologia**: prédio baixo do sprite `mapa/lugares/predio_projeto.png`, equipe Saúde 3º andar, salas campus térreo | `scene_2_escritorio` (`story/act1_descoberta/scene_2_escritorio.rpy:3-15`) chega 13 h 30; `agenda_noite` (: 129-156 em scripts/mechanics/agenda_semanal.rpy) já entra no campus | Ônibus/entrada Polo → recepção da equipe/estudo → mesma saída pública. Equipe Saúde reservada; biblioteca/lab compartilhados 3 rotas. Sem novo NPC/recompensa; informação de andar em UI, não placa inventada no PNG | Reusar manhã/noite atuais; acrescentar tarde. Completo continua 3 PNG |
| **Torre Vértice**: casar silhueta alta, entrada controlada, andar 12 e central 3º andar; não copiar fachada baixa | `co_01_chegada` (: 10-35) manhã; `co_18_implantacao_avaliacao` (: 237-238) noite; `cidade_visita_cidade_torre` (: 13-17) café público | Metrô/calçada → fachada Torre → hall/elevador atual → baia; saída reversa. Só Corporativo sobe; outros visitam térreo. Valéria/recepção do roteiro, sem ator novo. Releitura das indicações é opcional, sem abrir área restrita | Novo manhã/noite no mínimo; tarde no completo |
| **Casarão GranaGo**: amarelo, janelas em arco, café público térreo, escada/madeira, coworking 2º andar | `st_01_chegada` (: 7-16) descreve fachada às 9 h antes de U1; `cidade_visita_cidade_casarao` (: 7-11) mesa pública | Ônibus → fachada → escada existente → coworking/U1. Tainá já recebe; visitas públicas 3 rotas ficam no café. Na revisita, mensagem/andar pode ser lembrado em texto, sem crachá colecionável | Manhã no mínimo; tarde/noite no completo |
| **Instituto**: sprite `mapa/lugares/instituto.png`, entrada pública reconhecível e ala clínica separada | `scene_6_entrevista_stakeholders:161` saída; `scene_21_avaliacao_final:43-50` chegada; `cidade_visita_cidade_instituto:1` | Campus/fachada → informação pública ou encontro clínico autorizado → fachada. S6 mantém sala de reunião. Sem portaria/andar inventado além do texto. Público não herda consultas | Tarde atual atende mínimo; manhã/noite no completo |

Os nomes próprios e IDs no código atual são os de `game/data/character_names.rpy`: Emily, Tainá e **Valéria**, além de **Edson** como solicitante corporativo. A documentação futura deve usar IDs/constantes e o estado atual; não recuperar nomes de um clone antigo.

## 4. Aula → projeto: retorno visível sem atalho de aprovação

Essa ligação já tem uma base real, e o plano deve ampliá-la, não criar uma segunda pontuação:

| Etapa | Base atual | Encaixe futuro proposto |
| --- | --- | --- |
| Aula/experimento | `universidade_aula_aberta`; temas hierarquia/critério/capacidade em `data/universidade.rpy:2-24`; `universidade_concluir` em `logic/universidade.rpy:92-107` | Registrar que a comparação aconteceu na bancada didática, sem confundir com caso do estágio |
| Decisão de levar ideia | `universidade_apoiar` (: 109-114), tela `universidade_apoio` (`scripts/mechanics/universidade.rpy:228`) | “Quero conferir isso no meu caso” continua opcional; leitura livre/biblioteca não prepara apoio automaticamente |
| Operação real no projeto | Saúde `logic/oficina_saude.rpy:121-123`; Startup `oficina_trocado.rpy:137-139,175-178`; Corporativo `oficina_farol.rpy:111-114,163-166` | Esperar o jogador executar o ensaio/operação; não marcar aplicação ao abrir notebook ou visitar sala |
| Documento consultável | `universidade_registrar_operacao` (: 116-129) e `universidade_documentos` (: 131-173), incluído em `logic/correspondencia.rpy:116` | Manter “Ideia da aula” versus “Aplicação acompanhada”, caso/revisão/resultado. Se a revisão mudou, primeira aplicação continua histórica, sem certificar produto atual |
| Retorno de personagem | Falas novas seriam encaixadas depois da operação, nos encontros da própria rota | César: “Você comparou as duas fichas?”; Lorena: “A lista e o total também ficaram iguais?”; Ingrid: “A mensagem e o histórico dizem a mesma coisa?”. Formulações propostas, condicionadas ao registro e resultado, sem elogio automático |

Essas falas não existem por este plano. Uma visita à biblioteca pode referenciar a pergunta do caderno, mas não concede o experimento da aula. Se o jogador descansou, a conversa reconhece o descanso; não converte silêncio em falha. Nota da optativa de Helena continua separada da avaliação de estágio.

## 5. Tempo, agenda, navegação e restauração

| Parcela | Tratamento proposto | Exemplo da primeira visita |
| --- | --- | --- |
| Ação | Custo da atividade selecionada uma vez | Laboratório dentro da aula existente: 60 min/−1 no total, jamais 60+60; grupo na biblioteca: 45 min/−1 no total |
| Deslocamento entre bairros | Uma cobrança do motor para cada deslocamento efetivamente realizado | Ir até orla cobra o percurso; voltar depois cobra o retorno se ele for viagem ainda dentro do bloco, com custo informado antes |
| Troca de sala do mesmo endereço | 0 min de transporte; usa tempo já incluído na atividade | Campus sala→lab→campus sala dentro dos 60 min; sair da biblioteca para a sala não gera outra ação de grupo |
| Tempo de mostrar viagem/fachada/porta | 0 min adicionais no relógio, independentemente da duração em segundos | Uma imagem pulável ou sua supressão não muda o preço da visita |
| Primeira aula/visita interrompida | Devolver cena/local e registrar só o que ocorreu; conclusão exige o critério da atividade existente | Entrar no lab e sair antes não marca curso realizado; entrar na biblioteca não conta prova ou grupo; nenhum desses retornos trava a cadeia principal |

Consequências novas precisam de registro consultável, não só de um número: a UI/histórico pessoal pode mostrar “praia ·15 min ·silêncio ·retorno à orla”; biblioteca, “leitura livre” ou versão da nota “fonte/interpretação/pergunta”; laboratório, o experimento e seu antes/depois no caderno universitário. É memória factual das escolhas, sem selo de completude nem obrigação de abrir o documento. Na revisita, uma fala curta usa esse mesmo registro; não inventa foto, presença, amizade ou aplicação ao projeto. São apresentações futuras, não entradas já existentes no notebook.

- Campus atual: `campus_sala` no térreo do Polo, aula 60 min/−1 e grupo 45 min/−1 (`data/campus_rotina.rpy:4-14`). As reservas são só `aula/grupo`, noites terça/quinta, semanas 2–4; Saúde exclui semana 2 (`logic/agenda_semanal.rpy:7-12,44-53,111-115`). As três cadeias já chamam noites em arquivos reais: `game/script.rpy:25-37`, `story/rota_startup/rota_startup.rpy:18-36`, `story/rota_corporativo/rota_corporativo.rpy:17-37`.
- Proposta: biblioteca/lab como sublocais no mesmo `predio_projeto`, usando o marcador existente. Durante curso/grupo, são escolha de local da mesma atividade, não dois lançamentos de presença. É necessário adaptar a elegibilidade noturna, hoje específica de `campus_sala` (`logic/interiores_exploracao.rpy:18`); trocar apenas o BG não faz isso funcionar.
- Proposta: novos labels em um arquivo a criar, por exemplo `game/story/interiores/novos_cenarios.rpy`: `cidade_praia_visita`, `campus_biblioteca_visita`, `campus_laboratorio_demonstracao`. **Esses nomes não existem hoje.** Seguir o despachante atual e as ações já usadas quando compatíveis; não criar novo serviço de viagem/agenda.
- Deslocamento entre bairros continua cobrado pelo mapa uma vez. Dentro de orla ou Polo, 0 min de transporte; os 15/30/45/60 min são a duração da atividade. Para praia, oferecer o custo total previsto antes de aceitar; não cobrar a volta duas vezes nem criar retorno gratuito entre bairros.
- Guardar/restaurar fundo e sprites ao sair, inclusive recusa, adiamento e folha cancelada. Precedente atual: envelopes `favor_historia_campus_avesso` e `favor_historia_foto_joice` (: 4-10) usam `favor_cena_guardar/restaurar` (`logic/favores_mundo.rpy:620-632`). Os novos trechos não devem deixar roupa de praia, quadro do lab ou presença de personagem no POI seguinte.
- As 17 CGs atuais permanecem nos labels declarados em `data/cgs.rpy:16-36`: particularmente J2_orla/café, J5_campus/casa, U1/U2/U5 e S6. Sala nova não significa substituição da cena com CG. Somente revisar uma CG se o seu próprio ambiente/figurino mudar deliberadamente, em trabalho posterior.
- Visita livre, leitura e retorno de convivência não alteram `final_saude`, avaliação de projeto ou nota da optativa. Não exigir visitar todos os lugares para desbloquear a história principal. Repetição não dá energia/amizade infinita.

## 6. Matriz de viagem, exterior e porta interna

**Categorias:** V=viagem de 1–2 s pulável; E=plano exterior que situa endereço; I=passagem interna/retorno ao ambiente, normalmente corte/dissolve curto, sem PNG de porta. Não encadear V→E→I com três fades em toda ação: primeira chegada pode usar E+fala de orientação; revisita usa V e destino, salvo mudança de contexto. Duração visual não cria minutos de relógio além dos já declarados.

“Clima” abaixo é informação declarada pela cena, não meteorologia nova. Nenhuma linha requer geração de chuva nesta onda. Estado do documento/objeto é camada; não produzir um fundo por escolha.

| Categoria / gancho atual ou proposto | Origem → destino / meio | Hora e clima selecionados | Conteúdo / reflexo de estado | Reaproveitamento e integração proposta |
| --- | --- | --- | --- | --- |
| V · `im_deslocar` / ida linear escolhida | República↔Polo/Instituto, Botafogo↔campus / ônibus | Dia, tarde ou noite; seco | Interior, janela e iluminação coerentes; pessoa cansada/mensagens em fala, não PNG distinto | Base atual é tarde dourada; novos dia neutro/noite. `scene_5:25` e `scene_21:35` são candidatos lineares, preservando os seus avanços de hora |
| V · mapa | República↔Centro/Cais / metrô | Qualquer hora; túnel | Vagão iluminado e túnel não mudam com hora externa; rota/nome no texto | PNG atual serve ambos períodos; zero variante nova |
| V · mapa / praia | Entre lugares do mesmo bairro ou orla↔acesso areia / calçada | Dia/tarde compartilhada, noite; seco | Orientação ao endereço, ida/volta e tempo; não pinta resultado do favor | Base de tarde atual + noite nova; areia propriamente dita é novo local, não nova câmera de viagem |
| V · mapa / aula | Polo↔Instituto/praça/bandejão / campus | Dia e noite; seco | Portão, caminho e iluminação coerentes com curso noturno | Base atual dia + noite nova; não vira fachada de biblioteca/lab |
| I/V · Corporativo | Hall↔baia 12º/central 3º / elevador | Dia e noite; vidro exterior visível | Andar/permissão no texto; controles não anunciam acesso concedido antecipadamente | Base atual dia + noite nova. Mudança de sala não precisa repetir fachada da Torre |
| I/V · Startup | Café térreo↔coworking 2º / escada | Manhã/dia, tarde dourada, noite | Escada/veneziana coerentes; sem mudar andar ou porta | Base atual é pôr do sol; novos dia/noite. `st_01_chegada:12-20` permite mostrar primeira subida, U1 permanece no coworking |
| E · Saúde | Trajeto → entrada Polo | 13h30; claro | Fachada baixa reconhecível, destino equipe 3º andar | Tarde nova; manhã/noite existentes mantidas. Corrige imagem de manhã usada na chegada de tarde |
| E · Corporativo | Trajeto → Torre | 8h50 na chegada; 18 h na saída final; seco | Silhueta alta/controle acesso; texto difere visitante/funcionário | Dois novos mínimo; tarde no completo. Manter café público e elevador atual |
| E · Startup | Ônibus → Casarão | 9 h chegada; tarde/noite nas revisitas completas; seco | Amarelo/arcos/entrada térrea combinam com escada e coworking | Manhã mínimo; duas variantes no completo; não desenhar fachada empresarial genérica |
| E · Instituto | Campus → entrada pública/consulta | Tarde atual; manhã/noite completo | Informação pública primeiro, clínica só se encontro permitido | Não substituir reunião/S6; visitantes das três rotas permanece fora das áreas clínicas |
| I · praia (novo) | Mureta/acesso → areia → mesmo acesso | Tarde mínimo; manhã/noite completo; sem chuva | 15/30 min, sozinho/companhia, sem câmera como padrão | Três PNGs previstos completos; escolhas de companhia/silêncio não exigem versões de fundo |
| I · biblioteca (novo) | Campus sala → consulta → campus sala | Dia/noite; interior | Leitura livre/convivência/nota opcional; mesma mesa para ambos | Dois PNGs; fonte, folha e anotação em UI, não objeto fixo obrigatório |
| I · laboratório (novo) | Campus sala → bancada → campus sala | Noite mínimo; dia completo | Mensagem/lista variam na mesma tela; experimento e revisão do caderno consultáveis | Dois PNGs completos, sem “laboratório aprovado” por resultado |
| I · recepção (novo) | Instituto → balcão → sala/saída | Dia mínimo; noite completo; interior | Sônia/agenda/CPF por etapa, sem ficha identificável pintada | Dois PNGs completos, sem duplicar custo/pista |
| I · atendimento (novo) | Recepção → consulta → retorno POI | Dia mínimo; noite completo; interior | Semana 3 perda/4 papel/6 erro/8 novo sistema; estado vem de roteiro/UI | Dois PNGs completos; semana 7 pesquisa e S6 continuam na base atual |
| I · entrevista/apresentação existente | Instituto → sala mesas atual → fachada | Hora da cena | Stakeholders atentos; avaliação vem depois | Nenhum PNG novo; S6 atual preservada |

## 7. Lista fechada de arquivos e função de cada variante

Todos os caminhos “novos” a seguir são **destinos propostos, ainda inexistentes**. Um alias temporal futuro pode apontar para a mesma base quando ela serve aos dois horários; alias não conta como PNG.

### 7.1 Locais novos: mínimo 6 / completo 11

| Vista-base nova | Caminhos propostos | Mínimo | Completo | Uso que justifica cada estado |
| --- | --- | ---: | ---: | --- |
| Praia areia | `game/images/evolucao/cidade/praia_areia_{manha,tarde,noite}.png` | 1(tarde) | 3 | Tarde: pausa principal semanas 2–8; manhã: visita diurna curta em bloco realmente disponível, candidata Saúde 8; noite: visita 15 min 18–20 h com retorno combinado. Os dois últimos gates pertencem ao completo |
| Biblioteca consulta | `game/images/evolucao/campus/biblioteca_{dia,noite}.png` | 2 | 2 | Dia: visita/leitura na intermissão; noite: grupo/consulta na janela universitária já existente |
| Laboratório didático | `game/images/evolucao/campus/laboratorio_{dia,noite}.png` | 1(noite) | 2 | Noite: ramo da aula 60 min; dia: revisita 15 min sem marcar curso |
| Recepção clínica | `game/images/evolucao/interiores/saude_recepcao_{dia,noite}.png` | 1(dia) | 2 | Dia: observações das semanas 2 e 5 e mentoria; noite: variante somente em encontros permitidos pelo relógio/agenda |
| Atendimento clínico | `game/images/evolucao/interiores/saude_atendimento_{dia,noite}.png` | 1(dia) | 2 | Dia: consultas das semanas 3, 4, 6 e 8; noite: acompanhamento se a janela existente permitir. Reunião da CG S6 não migra |

### 7.2 Fachadas: existentes 3 + mínimo 4 / completo 9 novos

| Endereço/vista | Arquivo existente sujeito à avaliação | Novos mínimo | Novos completo | Total mínimo/completo |
| --- | --- | --- | --- | ---: |
| Polo | `game/images/bg/empresa_exterior_manha.png`, `empresa_exterior_noite.png` | `game/images/bg/empresa_exterior_tarde.png` | Mesmo arquivo: tarde | 3/3 |
| Torre | Nenhum BG exterior específico; o sprite do mapa já existe | `game/images/bg/torre_vertice_exterior_manha.png`, `torre_vertice_exterior_noite.png` | Os dois + `torre_vertice_exterior_tarde.png` | 2/3 |
| Casarão | Nenhum BG exterior específico; sprite e escada já existem | `game/images/bg/casarao_exterior_manha.png` | Manhã + `casarao_exterior_tarde.png`, `casarao_exterior_noite.png` | 1/3 |
| Instituto | `game/images/bg/fachada_instituto_tarde.png` | 0 | `game/images/bg/fachada_instituto_manha.png`, `fachada_instituto_noite.png` | 1/3 |
| **Soma** | **3 PNG** | **4 PNG** | **9 PNG** | **7/12** |

Remapeamento futuro: `empresa_exterior_*` passa a servir ao Polo; os usos corporativos explícitos migram para `torre_vertice_exterior_*`. O prédio da equipe e a Torre são lugares distintos hoje, mas compartilham essas imagens no roteiro. Não renomear/remover arquivos ou alterar o mapa para esconder a divergência. Fachada do Casarão deve ser escolhida a partir do sprite e interiores aprovados; fachada do Instituto mantém sua arquitetura. Os quatro endereços terão 3 estados de luz no completo, não 3 câmeras cada.

### 7.3 Viagens: existentes 6 + 7 novos = 13 PNG nas duas fases

| Meio/vista existente | Arquivo atual e papel | Novos arquivos nas duas fases | Total final |
| --- | --- | --- | ---: |
| Ônibus | `game/images/bg/transicao_onibus.png`: interior com janela/tarde dourada | `game/images/bg/transicao_onibus_dia.png`, `transicao_onibus_noite.png` | 3 |
| Metrô | `game/images/bg/transicao_metro.png`: vagão iluminado dentro do túnel, horário externo não visível | 0; base serve dia/noite, não aplicar azul geral | 1 |
| Calçada | `game/images/bg/transicao_calcada.png`: luz de dia/tarde, mesma vista pública | `game/images/bg/transicao_calcada_noite.png` | 2 |
| Campus | `game/images/bg/transicao_campus.png`: entrada/caminho diurno | `game/images/bg/transicao_campus_noite.png` | 2 |
| Elevador | `game/images/bg/transicao_elevador.png`: hall diurno com vidro para exterior | `game/images/bg/transicao_elevador_noite.png` | 2 |
| Escada | `game/images/bg/transicao_escada.png`: casarão ao pôr do sol | `game/images/bg/transicao_escada_dia.png`, `transicao_escada_noite.png` | 3 |
| **Soma** | **6 PNG** | **7 PNG** | **13** |

A vista da calçada pode atender dia/tarde após a avaliação do desenho, sem exigir um terceiro caminho de arquivo pelo catálogo. Se futuramente uma cena pedir luz específica incompatível, é expansão fora desta soma. Metrô não ganha PNG duplicado apenas para carregar sufixo `_noite`, mas a imagem atual também precisa da avaliação de qualidade abaixo. As sete variantes corrigem contradições grandes de horário (sol em deslocamento noturno/escada de manhã) **depois de aprovada a âncora visual**. Não substituem uma revisão necessária de desenho, materiais, luz, reflexos ou detalhe.

**Ônibus: candidato a uma nova âncora, com decisão visual pendente.** Reaproveitar esta vista não significa aprovar o desenho atual nem apenas gerar dia/noite. Avaliar e, se necessário, refinar ou reconstruir o próprio `transicao_onibus.png` para o padrão da direção, preservando câmera e função. Só depois derivar os horários da âncora aprovada. A imagem dourada atual mostra uma orla específica pelas janelas: não presumir que toda viagem à universidade, ao Caju ou entre bairros passe pela praia. Reservar essa paisagem para um trecho litorâneo plausível declarado; na âncora/variantes aprovadas, tratar a vista externa com paisagem urbana discreta ou movimento suficientemente abstrato para o trecho escolhido, sem exigir outro ângulo. O arquivo diurno neutro pode servir à tarde quando a luz for apropriada. Se a cena precisa afirmar uma geografia mais precisa que esses enquadramentos permitem, manter o trecho textual e não usar a orla errada como prova visual. Refazer a base atual acrescenta trabalho de produção, mas ocupa um dos 9 caminhos existentes já contados.

**Cobertura parcial do mínimo:** laboratório novo só à noite e praia nova só à tarde. Esses ramos não abrem em outro período sem a variante correspondente. Recepção/atendimento novos só são remapeados de dia no mínimo; as observações clínicas existentes não são bloqueadas por falta de variante: o trecho noturno mantém sua apresentação legada atual até a fase completa, identificada como tal no plano de integração. Não chamar o PNG diurno de noturno, não azular a base automaticamente e não tratar a permanência provisória da sala atual como produção da nova sala.

### 7.4 Avaliação das 9 imagens existentes antes de produzir variantes

**Não são nove imagens declaradas ruins nem nove imagens automaticamente aprovadas para o novo uso.** Calçada, campus, elevador e escada já são referências aceitas de qualidade/acabamento; esse aceite continua válido. A avaliação confirma a adequação de cada vista ao contexto planejado e separa problemas de desenho de problemas de horário. Ônibus é o candidato explícito a uma nova âncora; sua substituição não está autorizada por este documento.

Em cada vista, conferir **desenho e perspectiva, materiais, luz, reflexos, nível de detalhe e identidade do lugar**. Decidir: **manter** os bytes atuais; **refinar** o desenho/acabamento preservando a vista; ou **reconstruir** a ilustração da mesma câmera/função para o padrão aprovado. Não aplicar uma nova cor para disfarçar desenho insuficiente. Se a identidade exigir alterar arquitetura, acesso, andar ou enquadramento, retornar à seleção e à aprovação explícita, sem apresentar isso como simples acabamento.

| Arquivo existente selecionado | O que avaliar antes das derivações | Situação / decisão ainda necessária | Produção condicional no mesmo caminho |
| --- | --- | --- | ---: |
| `game/images/bg/transicao_onibus.png` | Desenho dos assentos/apoios, materiais, luz e reflexos nas janelas, profundidade/detalhe e paisagem litorânea frente aos trajetos escolhidos | **Candidato explícito a nova âncora**; decidir manter/refinar/reconstruir a base. Só então derivar dia/noite | 0 ou 1 substituição |
| `game/images/bg/transicao_metro.png` | Coerência de desenho/materiais do vagão, reflexos do túnel e detalhe; a luz artificial já justifica compartilhar horários | Sem necessidade de novo sufixo temporal, mas qualidade/identidade também passam por manter/refinar/reconstruir | 0 ou 1 substituição |
| `game/images/bg/transicao_calcada.png` | Conservar o acabamento já apreciado; conferir materiais, sombras e detalhe na luz diurna proposta e continuidade da variante noturna | Referência de qualidade aceita; manter é a primeira opção, condicionada ao contexto. Refinamento/reconstrução só com motivo identificado | 0 ou 1 substituição |
| `game/images/bg/transicao_campus.png` | Concreto, vidro, folhagem, profundidade, luz/reflexos e relação com o campus/Polo; não transformar o caminho em fachada específica | Referência de qualidade aceita; confirmar uso diurno e identidade antes da noite. Não há rejeição do desenho atual | 0 ou 1 substituição |
| `game/images/bg/transicao_elevador.png` | Pedra/metal/vidro, reflexos e escala; compatibilidade do hall com entrada controlada da Torre e com o exterior visível | Referência de qualidade aceita; avaliar manutenção antes de derivar noite, sem presumir que precisa refazer | 0 ou 1 substituição |
| `game/images/bg/transicao_escada.png` | Azulejo, madeira, reboco, detalhe e sombras; continuidade com fachada/café/coworking do Casarão | Referência de qualidade aceita; preservar identidade. Aprovar a âncora para dia/noite, distinguindo horário de desenho | 0 ou 1 substituição |
| `game/images/bg/empresa_exterior_manha.png` | Desenho, materiais, luz/reflexos e detalhe; reconhecer o Polo do mapa, acesso térreo, equipe no terceiro andar e salas públicas | Aprovar como âncora do Polo ou refinar/reconstruir mantendo câmera/função; não é fachada da Torre | 0 ou 1 substituição |
| `game/images/bg/empresa_exterior_noite.png` | Mesma arquitetura/acesso da âncora diurna do Polo; iluminação, reflexos e detalhe noturnos coerentes | Conferir depois da decisão da âncora diurna; pode precisar ser rederivada se ela mudar. Conta aqui, não como caminho novo | 0 ou 1 substituição |
| `game/images/bg/fachada_instituto_tarde.png` | Desenho, materiais, luz/reflexos e detalhe; identidade do Instituto, entrada pública e relação com recepção/ala clínica | Aprovar como âncora do Instituto ou refinar/reconstruir; manhã/noite só saem da âncora aceita | 0 ou 1 substituição |
| **Soma condicional R** | **6 arquivos de viagem + 3 de fachada** | **R será fechado pela avaliação, não está aprovado agora** | **0–9 substituições** |

**Preservação e dependência:** antes de qualquer substituição futura, guardar o original como referência imutável e registrar caminho, SHA-256, decisão visual, prompt/insumos, fonte e hash do resultado. O original não perde seu papel de evidência se for substituído no jogo. Produzir uma candidata, revisar e só então substituir o arquivo ativo. Todas as variantes da família devem derivar da **âncora aprovada mais recente**, com sua referência e hash; não derivar noites da imagem antiga enquanto o desenho diurno ainda está em discussão. Refinar/reconstruir um dos 9 caminhos entra em R uma vez, mesmo que haja várias tentativas rejeitadas; novas derivações já entram nos 17/27 e não somam R outra vez.

O reaproveitamento efetivo sem alteração será **9 − R**. As quantidades finais de arquivos continuam **26/36** e as vistas-base continuam **15**. A decisão manter/refinar/reconstruir organiza o trabalho visual; não autoriza gerar ou editar nenhuma imagem agora.

## 8. Ordem de integração e reserva fora da conta

1. **Revisão de roteiro, desenho e geometria:** confirmar o conjunto acima e as restrições de composição em `docs/design/novos-cenarios-composicao-interacao.md`. Escolher os ramos novos e declarar os gates; avaliar as 9 imagens existentes e fechar manter/refinar/reconstruir antes de derivar variantes. Ainda não gerar.
2. **Lote mínimo proposto 17 PNG:** primeiro separação de fachadas e variantes de viagem, que melhoram percursos existentes; depois recepção/atendimento em trechos já escritos; por fim biblioteca/lab/praia com suas atividades novas. O mínimo deve ser entregue por subconjuntos coerentes, não liberar uma biblioteca sem retorno ou o curso sem agenda.
3. **QA de integração futura:** fonte normal/ampliada; entrada, recusa, volta, revisita e save/rollback; momento certo da luz; custo de deslocamento/ação uma vez; destinos acessíveis por lista e teclado; CGs intactas; aplicação da aula visível no notebook. Não confundir testes de hashes com teste dessas experiências.
4. **O completo acrescenta 10 PNGs sobre o mínimo:** 2 da praia (manhã e noite), 1 do laboratório diurno, 1 da recepção noturna, 1 do atendimento noturno, 1 da Torre à tarde, 2 do Casarão (tarde e noite) e 2 do Instituto (manhã e noite). Total completo: 27 novos, 36 no recorte. Abrir horários correspondentes só junto dos ramos e gates previstos.

**Reserva, sem contagem e sem compromisso de produção:** chuva nas seis viagens, tempestade/praia, biblioteca como prédio independente, corredor/enfermagem novos, laboratório de outra campanha, nova cabine do cinema, fachadas para cada favor, segundo ângulo de cada sala, novas CGs/figurinos e fotografias do novo passeio. Chuva já escrita de Joice mantém café/jardim existentes; não multiplicar 15 vistas×horas×climas.

## 9. Nota para catálogo/HTML

Exibir números como **“proposta mínimo 17 caminhos novos / completo 27; recorte 26/36 PNG, 15 vistas-base; produção adicional R ainda a avaliar”**. Há 9 PNGs existentes selecionados, com reaproveitamento sem alteração de 9 − R; não anunciar todos como aprovados nem tratar 17/27 como esforço total de geração. As 7 vistas novas não existem ainda. Mostrar chegada→escolha→retorno e custo/gate de cada local, com visita livre de praia/biblioteca no mesmo nível das atividades. Estado consultável pertence ao documento/UI, não à ilustração base. Não apresentar o completo como aprovado, nem afirmar que labels propostos já estão no jogo.
