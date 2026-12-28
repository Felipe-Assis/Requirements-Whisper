# O que o estagiário consegue provar ao fim de oito semanas?

28/12/2026 · Parecer independente de design e aprendizagem · Orca configurado com gpt-6.3-astra, esforço médio · Referência do brief 1.8.2, 23a2d497.

**Recomendação.** Começaria pelo paciente sem CPF. Quem não observou a recepção pode precisar de uma resposta da clínica e ainda querer resolver a programação sozinho. Hoje a mesma ajuda faz as duas coisas. Separá-las daria ao jogador uma decisão profissional importante por pouco trabalho. Depois testaria se ele consegue formular uma pergunta nova e transformar o que ouviu em um teste.

**Alcance.** Leitura estática dos roteiros de Saúde, Startup e Corporativo, do guia, de trechos das revisões e do código. Em cada rota examinei entrevista, especificação ou inspeção e testes das semanas 2, 3 e 7, além das cenas citadas abaixo, das três oficinas e das regras de aprendizagem, tempo e finais. Não executei o jogo ou suítes, não avaliei capturas, duração, acessibilidade em uso ou aprendizagem de pessoas reais. Usei as sínteses de Dalpiaz e Cooper e do RoboREIT fornecidas pela coordenação como perguntas de análise, sem conferir os artigos. Caminhos de código relativos a `game/`. Exemplos nas propostas são cenas novas. Efeitos sobre jogadores são hipóteses para testar.

## Como uma partida ensina

O jogador ouve uma queixa, escolhe o que perguntar, revê documentos com a equipe, negocia o que cabe, experimenta uma solução numa cópia e decide qual revisão apresentar. Há três alcances diferentes para uma escolha.

- **Só a conversa.** Perguntar sobre histórico e exames ou sobre consumo e alertas produz informações diferentes. Após oito minutos o mesmo narrador faz as perguntas finais, sem guardar qual assunto o jogador investigou (`story/act2_levantamento/scene_6_entrevista_stakeholders.rpy:137–151`). Na pausa com Emily, projetos antigos, motivação e universidade mudam a resposta imediata. Só a quarta alternativa, condicional, registra a pista do CPF (`story/act3_especificacao/scene_10_criacao_casos_uso.rpy:90–108`). A primeira escolha merece memória porque muda a fonte de um requisito. A pausa pode continuar leve.
- **Memória com convergência.** A proposta ao comitê da semana 5 muda as perguntas relatadas por Ingrid na 7. A janela de sábado é aprovada nos dois percursos (`story/rota_corporativo/co_15_gestao.rpy:74–97`, `story/rota_corporativo/co_17_testes_seguranca.rpy:300–305`). No GranaGo, o acordo da semana 4 reaparece no quadro da 5, na conversa sobre segurança da 7 e no discurso de Vinícius na 8. Muda o que ele sabe da parceria. Em ambos os casos a importação fica fora da versão 1.0 (`story/rota_startup/st_13_arquitetura.rpy:242–264`, `story/rota_startup/st_15_gestao.rpy:33–40`, `story/rota_startup/st_17_testes_seguranca.rpy:93–96`, `story/rota_startup/st_18_lancamento.rpy:282–285`).
- **Mudança no que se pode fazer ou demonstrar.** A observação na semana 2 abre o relato a Emily na 3. Usar a pista muda a regra do ensaio, e César pode reencontrar uma gravação indevida ou uma pendência na 7 (`data/intermissoes_saude.rpy:55`, `logic/oficina_saude.rpy:30–31`, `story/act5_implementacao/scene_19_testes_seguranca.rpy:32–43`). No GranaGo, achar a lacuna na semana anterior libera o teste C4 com Lorena. Insistir sozinho custa duas energias, registra uma hora extra e adia a correção até quinta. O envio ainda acontece (`story/rota_startup/st_17_testes_seguranca.rpy:239–258,297–298`). Como a intermissão da semana 7 já ocorreu na linha 196, não contaria aqueles 60 minutos como tempo efetivamente perdido sem outro bloco elegível.

**Onde aperta.** Com 90 minutos livres, observar consome tudo, conversar custa 30, descansar custa 60 e ajudar consome 90 e duas energias. Deslocamento ou indisponibilidade podem estreitar ainda mais a escolha. A energia só reduz o próximo bloco principal abaixo de quatro, em 30 ou 60 minutos, com piso de 60. Noites de 90 escapam do desconto e o fechamento principal devolve três. Quem conversa e encerra cedo pode quase ignorar a barra (`logic/intermissao.rpy:86–103,374–379,401–410,468–485`, `logic/energia.rpy:55–61`). Amizade disputa atenção e tempo, pode mudar o final de vida e, via letra geral, até o convite de carreira. A aprovação técnica lê a cópia da entrega (`logic/finais.rpy:75–82,112–136`, `logic/avaliacao_projeto.rpy:15–28`). Escopo tem limite real de duas vagas, mas pode-se conferir, corrigir e conservar a primeira cobertura (`scripts/mechanics/learning_activities.rpy:136–156`). É um bom treino com custo reversível.

**O que volta a valer outra partida.** Saúde exige ordenar validações antes de gravar. Startup exige preservar identidade e total ao cancelar, confirmar e desfazer. Corporativo exige conciliar estado público, histórico, exceção do legado e perfis. A troca de produto muda a operação mental. Na mesma rota, pistas, companhia, negociação e álbum variam, mas decorar a solução técnica passa a funcionar. O melhor motivo para voltar à mesma bancada seria encontrar uma pequena mudança nos dados e descobrir quando a regra deixa de valer.

## Oito oportunidades em ordem de valor

P indica ajuste local, M envolve mais de uma cena ou estado, G liga roteiro, oficina e avaliação. Cada verificação abaixo é proposta para um piloto.

### 1. Consultar a clínica sem receber a solução · P

**Evidência.** A via antecipada registra o fluxo FA1. Sem ele, a ajuda liga para Michelle, usa a pista e imediatamente ordena e executa os cinco casos (`scripts/mechanics/oficina_saude.rpy:30–43,54–65`, `logic/oficina_saude.rpy:139–159`). A dúvida sobre a regra e a dificuldade de implementar ficam misturadas.

**Proposta jogável.** Na bancada Joseph pede que você descubra se uma ficha sem CPF pode entrar. Escolha perguntar a Michelle quais dados substituem o documento, tratar a ausência como duplicidade ou deixar a questão aberta. Michelle confirma nome, nascimento e nome da mãe na primeira. Emily pede um exemplo de duas fichas iguais na segunda. A terceira conserva a pendência. Após a consulta, Joseph devolve os cartões exatamente na ordem em que estavam. Você decide como testar. César retoma na semana 7 a recusa sem gravação ou a ficha que entrou indevidamente. Manter a solução completa disponível em separado.

**Alteração e risco.** Em `scripts/mechanics/oficina_saude.rpy`, separar consulta e resolução. Reutilizar a verificação de evidência em `logic/oficina_saude.rpy:114–121`. Evitar que a consulta atribua uma visita à recepção.

**Verificação.** Pular o mapa, consultar, conferir que a ordem e o número de ensaios não mudaram, executar o caso sem nome da mãe e explicar por que a ficha deve ficar de fora.

### 2. Tentar outra pergunta depois do erro · M

**Evidência.** Aberturas já oferecem erros plausíveis e uma reação específica. Depois de induzir Bia a escolher modo escuro ou medalhas, só há uma reformulação. O mesmo ocorre com as médicas (`story/rota_startup/st_05_entrevista.rpy:51–88`, `story/act2_levantamento/scene_6_entrevista_stakeholders.rpy:35–58`). A primeira tentativa distingue autonomia e apoio, mas o booleano sozinho não distingue os erros (`logic/learning.rpy:147–167`).

**Proposta jogável.** Guardar qual pergunta desviou a entrevista. No fim, Tainá recupera a resposta sobre modo escuro e pede que você investigue o segundo toque no ônibus. Escolha perguntar o que Bia viu depois do primeiro toque, se quer um botão maior ou se o aplicativo é ruim. Bia descreve a espera, opina sobre tamanho ou dá uma impressão geral. Tainá pede que você identifique em qual resposta dá para reconstruir a sequência. Na semana 3, Lorena recebe sua anotação sobre a espera ou pergunta qual passo ainda falta confirmar. Dar acesso ao caso completo depois da tentativa.

**Alteração e risco.** Alterar a entrevista, `story/rota_startup/st_11_inspecao.rpy` e `logic/learning.rpy`. Limitar a uma retomada opcional para evitar repetição. Preservar a primeira tentativa e separar ajuda de erro.

**Verificação.** Em outro caso, como a perda do histórico no plantão, comparar quantos conseguem perguntar pelo episódio sem orientação e apontar uma informação descoberta. Trocar a posição das respostas.

### 3. Fazer o critério escrito enfrentar um exemplo · M

**Evidência.** Bia digitou R$ 45 em vez de R$ 4,50. O aluno escreve e associa trechos a critérios. A edição existe, mas os três ensaios principais cobrem exclusão (`story/rota_startup/st_11_inspecao.rpy:154–169`, `scripts/mechanics/learning_activities.rpy:64–68`, `logic/oficina_trocado.rpy:68–74,109–127`). Falta confrontar a própria frase com uma correção de valor.

**Proposta jogável.** Ao lado do texto do aluno, Davi mostra uma cópia com R$ 100 já incluindo o lançamento de R$ 45. Você prevê R$ 59,50, R$ 104,50 ou R$ 100 após corrigir para R$ 4,50. Davi destaca a linha substituída, mostra a diferença de R$ 40,50 e pergunta se o seu critério detectaria um total congelado. Você pode revisar o trecho ou mantê-lo com justificativa. Na oficina seguinte Lorena pede uma previsão para valor zero e mostra se lista e total ficaram intactos.

**Alteração e risco.** Nos três arquivos citados, usar uma cópia descartável e a operação de editar. Separar a comparação numérica da análise humana do texto. Evitar invalidar a amostra da entrega.

**Verificação.** Trocar os valores e conferir se o aluno distingue substituição de soma e escreve o que precisa permanecer igual na recusa.

### 4. Negociar a exceção do legado · M

**Evidência.** Rosângela protege o tempo médio de 6 min 40 s e Edson quer evitar ligações. Cobranças de andamento representam 18% das ligações. O jogador identifica o conflito, mas a pergunta pelo dado é narrada. Na inspeção ele escolhe quem decide, Valéria formula a solução e Ingrid registra a exceção (`story/rota_corporativo/co_05_entrevista.rpy:123–170`, `story/rota_corporativo/co_11_inspecao.rpy:95–144`). Reconhecer autoridade deixa pouco espaço para negociar o conteúdo.

**Proposta jogável.** Rosângela pede uma proposta para conciliar RF-03 e RN-07. Você pode suspender a rotina de senha, manter fechamento automático sem descrição ou propor texto padrão após 72 horas sem retorno. Ela lembra o volume semanal, Edson pergunta o que verá ao consultar ou Ingrid pede que você escolha o autor da ação. Se escolher um atendente, Rosângela recusa atribuir a ele algo que o sistema fez. Na bancada, Kauã confronta a primeira minuta com o histórico do chamado 48215 e você aponta o que mudou até a versão aprovada.

**Alteração e risco.** Guardar a minuta na inspeção e recuperá-la em `scripts/mechanics/oficina_farol.rpy`. Preservar o comportamento aprovado em `logic/oficina_farol.rpy:41–59`. Não sugerir que os 18% comprovam o efeito futuro da solução.

**Verificação.** Pedir uma justificativa que contemple fila, informação para Edson e autoria. Conferir se o aluno diferencia um indicador de partida de um resultado medido.

### 5. Defender a mudança no comitê · G

**Evidência.** A RFC aparece como uma resposta pronta. Mesmo com revisão, Ingrid responde às perguntas sobre reversão. Já há ensaios capazes de provar que uma negativa preservou os registros (`story/rota_corporativo/co_15_gestao.rpy:74–97`, `story/rota_corporativo/co_17_testes_seguranca.rpy:300–305`, `logic/oficina_farol.rpy:126–139`). O jogador pratica a escolha do procedimento e poderia praticar a análise de impacto.

**Proposta jogável.** Antes da reunião, Ingrid pergunta se o ensaio de Edson consultando o 48214 basta para liberar a mudança de perfis. Você pode anexar só essa consulta, juntar a tentativa de reabertura por Kauã fora do setor ou pedir revisão por falta de ensaio atual. Ingrid aponta a operação descoberta, confere a negativa e o estado preservado ou devolve o pedido com uma lacuna específica. Se a correção mudar, você decide repetir os casos antes de confirmar. Na janela de sábado a equipe retoma o anexo válido e pergunta em que situação interromper a implantação.

**Alteração e risco.** Ligar as duas cenas, `story/rota_corporativo/co_18_implantacao_avaliacao.rpy` e a oficina. Usar a revisão já invalidada na troca de correção (`logic/oficina_farol.rpy:61–69`). Tratar como anexo de perfis, sem simular que dois testes aprovam toda a RFC. Oferecer revisão guiada antes da reunião para manter a cronologia.

**Verificação.** Alterar a solução após anexar. O registro antigo deve continuar legível e perder validade para a nova versão. Pedir ao aluno que explique a diferença entre consultar e alterar.

### 6. Dar um custo concreto à semana de Otávio · M

**Evidência.** Investigar agora consome uma semana de Otávio e renegocia a data. Em ambos os percursos há duas vagas e já existe um ensaio com Bia para o plano incompleto (`story/rota_startup/estado_startup.rpy:196–197`, `story/rota_startup/st_15_gestao.rpy:35–40,57–92`). A escolha comercial pode mudar também o trabalho que o jogador assume.

**Proposta jogável.** Vinícius precisa saber o que poderá mostrar. Se você reservar Otávio para investigar a parceria, Tainá pede que escolha entre revisar com Davi a fila do duplicado e preparar com Bia o caso de cancelamento. A pessoa escolhida devolve um exemplo. O outro caso fica explicitamente para a revisão com Lorena. Se priorizar a base, Otávio cobre a fila e você precisa delimitar com Vinícius o que o protótipo permite afirmar. Antes do pitch você escolhe a evidência a apresentar e Vinícius corrige uma eventual promessa sem respaldo.

**Alteração e risco.** Em `story/rota_startup/st_13_arquitetura.rpy`, `st_15_gestao.rpy` e `st_18_lancamento.rpy`, trocar uma fala por uma preparação e uma retomada. Não criar terceira vaga, aprovação automática ou importação real. Explicitar qual trabalho cabe em cada caminho antes do acordo.

**Verificação.** Jogar ambos os acordos com o mesmo plano. Deve mudar quem preparou qual caso e o que pode ser sustentado no pitch, mantendo os testes técnicos obrigatórios.

### 7. Uma folha de discussão para a turma · P

**Evidência.** A letra combina entrega, decisões, notebook, escrita, amizades e atividades externas. A escrita confirmada rende pontos e a autoavaliação não examina significado (`logic/finais.rpy:59–82`, `scripts/mechanics/learning_activities.rpy:64–79`). A docente precisa distinguir revisão com apoio de demonstração autônoma. O aluno precisa saber qual evidência levar para a discussão.

**Proposta jogável.** Pilotar em papel, sem alterar o jogo. Antes da aula, pedir que cada dupla chegue à inspeção do Compasso e conserve um save próprio. Um aluno apresenta o conflito RF-03/RN-07. O outro assume a posição de Rosângela e escolhe contestar a fila ou a autoria. O primeiro revisa a proposta ou defende a versão inicial. Depois comparam com a resposta da supervisora e, ao chegar à bancada, transcrevem o evento do 48215. Para quem ainda não chegou lá, fornecer na folha o caso fictício com a regra e o histórico, marcado como exemplo fornecido.

**Alteração e risco.** Uma página proposta em `docs/guia/atividade-compasso.md`, com ponto de pausa em `story/rota_corporativo/co_11_inspecao.rpy:101–124`. Registrar pergunta, decisão inicial, apoio, revisão e prova. A docente marca em cada critério se há evidência independente, com apoio ou ainda ausente. Não recolher saves, mensagens ou finais pessoais. Distinguir exemplo fornecido de ensaio executado.

**Verificação.** Duas docentes leem as mesmas folhas e apontam onde há justificativa de conflito, critério observável e prova. Rever o enunciado se precisarem da letra ou não conseguirem localizar o trecho que sustenta a classificação.

### 8. Voltar ao chamado uma hora antes · P

**Evidência.** A rotina já verifica se passaram 72 horas, mas o caso padronizado começa exatamente em 72 (`logic/oficina_farol.rpy:21–30,45–46,141–143,204`). Quem se lembra do botão pode repetir o sucesso sem testar o limite inferior.

**Proposta jogável.** Após conferir o caso, Ingrid oferece um desafio opcional também disponível numa nova partida. Em uma cópia do 48215 com 71 horas, você escolhe encerrar, manter em atendimento ou registrar uma solução manual em nome do sistema. Kauã executa a rotina na cópia e mostra o estado e o histórico antes e depois. Você prevê o que muda ao completar 72 horas. Na devolutiva, Ingrid pede os dois rastros e pergunta qual deles detectaria fechamento antecipado.

**Alteração e risco.** Usar `logic/oficina_farol.rpy` e `scripts/mechanics/oficina_farol.rpy`. Variar apenas a idade sintética, mantendo título e histórico coerentes. Separar os rastros extras da entrega. Não alterar o relógio da cidade nem incluir o problema de fuso fora do escopo.

**Verificação.** O aluno explica a recusa às 71 e a gravação pelo sistema às 72. Conferir que o caso extra não altera a revisão publicada ou o ranking.

## Relação com o trabalho anterior

- O desenho de novembro já previa reação, revisão e preservação da primeira tentativa (`docs/design/2026-11-14-evolucao-jogabilidade.md:62–71`). Há implementação em `logic/learning.rpy:147–167`. A oportunidade 2 acrescenta uma nova pergunta ligada ao erro específico.
- O retorno do incidente de sábado foi corrigido conforme `docs/validacao/revisao-jogo-2026-11-19/implementacao.md:46` e `story/rota_startup/st_05_entrevista.rpy:93–96`. A repetição de aulas foi discutida em `docs/validacao/revisao-jogo-2026-11-19/universidade.md:15`. A oportunidade 8 trata de uma variante da regra do estágio.
- O plano de 20/11 já pedia ligar aulas e ensaios e anexar evidência à RFC (`docs/superpowers/plans/2026-11-20-evolucao-agenda-campus-e-aprendizagem.md:47–64,96–102`). Há transferência para reserva em `logic/oficina_trocado.rpy:353–376` e validação anterior do percurso em `docs/validacao/revisao-2026-12-12.md:98–100`. A escolha e defesa do anexo pelo jogador continuam abertas nas cenas examinadas. A validação das entregas descrita na linha 58 desse relatório comprova percursos técnicos daquela revisão, sem medir aprendizagem.

## Três ideias descartadas

1. **Exigir a visita à recepção.** Converteria o tempo livre em pré-requisito oculto. A consulta clínica tardia preserva a escolha de descansar.
2. **Reduzir energia para forçar drama.** O custo cairia também sobre quem explora histórias pessoais. A disponibilidade de Otávio cria um dilema diretamente relacionado ao projeto.
3. **Usar a letra como nota da disciplina.** Duas entregas equivalentes podem ter letras distintas pela convivência. A folha de discussão permite avaliar o raciocínio e explicitar o apoio recebido.

## Três coisas a preservar

1. **A voz das pessoas afetadas.** O segundo toque de Bia no ônibus e a fila de Rosângela dão ao aluno motivos concretos para investigar.
2. **A diferença entre experimentar e entregar.** A bancada pode falhar sem apagar o que já foi apresentado. Isso torna possível arriscar uma hipótese e discutir versões.
3. **A liberdade de construir uma vida no Rio.** Companhia, afeto e descanso permitem contar histórias diferentes. Manter esses percursos opcionais e a avaliação técnica ancorada nos casos do produto.
