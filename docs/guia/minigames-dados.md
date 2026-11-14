# Gabaritos das atividades em dados

Gerado das declarações atuais. Estes são os gabaritos do jogo, não uma certificação externa do conteúdo. As escolhas dos menus de trabalho e seus feedbacks ficam em [perguntas-e-respostas.csv](perguntas-e-respostas.csv); decisões de trade-off sem booleano não são rotuladas automaticamente como certas ou erradas.

## saude

### Caça à ambiguidade · `saude_amb_historico`

Rascunho de requisito montado a partir das anotações da entrevista com as médicas.

| Termo | Problema | Reescrita oferecida | Gabarito | Feedback |
| --- | --- | --- | --- | --- |
| rapida | Rápida para quem? Num plantão cheio, 'rápido' muda de sentido. Sem número, o teste não passa nem falha. | com a tela abrindo em até 2 s e um retorno sem mudanças registrado em até 3 minutos | Adequada | Reescrita aceita; avançar para o próximo termo. |
| rapida | Rápida para quem? Num plantão cheio, 'rápido' muda de sentido. Sem número, o teste não passa nem falha. | o mais rápido possível | Rever | Continua sem número. Cada pessoa da equipe para num ponto diferente, e o teste não tem como passar ou falhar. |
| rapida | Rápida para quem? Num plantão cheio, 'rápido' muda de sentido. Sem número, o teste não passa nem falha. | mais rápido que no sistema atual | Rever | Ninguém mediu o sistema atual. Sem a medida de antes, a comparação vira opinião na hora da entrega. |
| simples | 'Simples' é opinião. A Dra. Nathalia já disse o que atrapalha; é isso que precisa estar escrito. | com os campos obrigatórios marcados antes de salvar e os dados da visita anterior já preenchidos | Adequada | Reescrita aceita; avançar para o próximo termo. |
| simples | 'Simples' é opinião. A Dra. Nathalia já disse o que atrapalha; é isso que precisa estar escrito. | com uma interface intuitiva e amigável | Rever | Troca uma palavra vaga por duas. Ainda não dá para conferir nada. |
| simples | 'Simples' é opinião. A Dra. Nathalia já disse o que atrapalha; é isso que precisa estar escrito. | com no máximo uma tela e poucos campos | Rever | Isso já é solução, e pode cortar campos que o atendimento exige, como as escalas. O problema dela não era o número de telas. |
| necessario | Necessário segundo quem? Sem dizer o evento e quem recebe, o sistema avisa de tudo ou de nada. | para a profissional que acompanha o caso, no mesmo dia em que o paciente faltar à consulta de retorno | Adequada | Reescrita aceita; avançar para o próximo termo. |
| necessario | Necessário segundo quem? Sem dizer o evento e quem recebe, o sistema avisa de tudo ou de nada. | a cada alteração no prontuário | Rever | Seriam dezenas de avisos por plantão. Aviso demais vira ruído, e a médica passa a ignorar até o importante. |
| necessario | Necessário segundo quem? Sem dizer o evento e quem recebe, o sistema avisa de tudo ou de nada. | quando a médica achar importante | Rever | Devolve a decisão para a médica em cada caso. O sistema continua sem saber quando avisar. |

**Iscas:** **historico:** 'Histórico de saúde' está definido no UC2: tratamentos em andamento, medicamentos, gravidez, comorbidades. A equipe sabe o que entra.; **alertas:** 'Alerta' já tem forma combinada com as médicas: um aviso na tela inicial de quem acompanha o caso. O vago aqui é quando ele aparece, não o que ele é.

### Rastreabilidade · `saude_rast_acesso`

| Requisito | Texto |
| --- | --- |
| R1 | RF02: O sistema salva o histórico de saúde durante o preenchimento e recupera o rascunho se a conexão cair. |
| R2 | RF05A: O sistema calcula os escores da escala HAD e, quando falta resposta, avisa e salva o preenchimento parcial. |
| R3 | SEG01: Cada perfil vê só o que precisa: a recepção cuida de agenda e cadastro; o histórico de saúde é da equipe clínica. Toda alteração no histórico registra quem, quando e o valor anterior. |

| Critério | Texto | Requisito correto | Teste correto |
| --- | --- | --- | --- |
| C1 | Dado um histórico com três campos preenchidos, quando a conexão cai e volta, então os três campos continuam lá. | R1 | T1 |
| C2 | Dadas as 14 respostas da HAD, quando a médica conclui, então o sistema mostra os escores de ansiedade e de depressão, de 0 a 21 cada. | R2 | T2 |
| C3 | Dado o perfil recepção, quando abre o histórico de saúde de um paciente, então o acesso é negado. | R3 | Nenhum teste |
| C4 | Dadas 12 das 14 respostas, quando a médica tenta concluir, então o sistema mostra quais faltam e salva como parcial. | R2 | T3 |
| C5 | Dada uma médica que altera a carga tabágica, então a trilha registra quem alterou, a hora e o valor anterior. | R3 | T4 |

| Teste | Texto |
| --- | --- |
| T1 | teste_autosave_queda_conexao |
| T2 | teste_had_escore_completo |
| T3 | teste_had_resposta_faltando |
| T4 | teste_trilha_alteracao_historico |

**Lacuna:** C3. Nenhum teste confere que a recepção não abre o histórico de saúde. O teste da trilha registra quem alterou; não impede quem não devia ver.

## startup

### Caça à ambiguidade · `st_amb_total`

Pedido do Vinícius, copiado do quadro de ideias.

| Termo | Problema | Reescrita oferecida | Gabarito | Feedback |
| --- | --- | --- | --- | --- |
| rapido | Cada pessoa imagina um tempo diferente, e o celular do Davi não é o da Bia. Sem número, o teste não passa nem falha. | em até 2 segundos depois de salvar, em 95% das vezes, num celular de entrada com 4G | Adequada | Reescrita aceita; avançar para o próximo termo. |
| rapido | Cada pessoa imagina um tempo diferente, e o celular do Davi não é o da Bia. Sem número, o teste não passa nem falha. | o mais rápido possível | Rever | Continua sem número. O Davi diz que já está o mais rápido possível, e o teste não tem como discordar. |
| rapido | Cada pessoa imagina um tempo diferente, e o celular do Davi não é o da Bia. Sem número, o teste não passa nem falha. | instantaneamente | Rever | Promessa impossível de medir e de cumprir no 4G do ônibus. Na primeira demora de meio segundo, o requisito já falhou. |
| facil | "Fácil" para quem e para fazer o quê? A Bia mostrou que "fácil" escondia uma tarefa e um medo: apagar o gasto certo sem querer. | a partir do próprio gasto na lista, com uma confirmação que mostra o nome e o valor antes de apagar | Adequada | Reescrita aceita; avançar para o próximo termo. |
| facil | "Fácil" para quem e para fazer o quê? A Bia mostrou que "fácil" escondia uma tarefa e um medo: apagar o gasto certo sem querer. | de forma intuitiva | Rever | Trocou um adjetivo por outro. "Intuitivo" também não diz o que a pessoa consegue fazer nem como alguém confere. |
| facil | "Fácil" para quem e para fazer o quê? A Bia mostrou que "fácil" escondia uma tarefa e um medo: apagar o gasto certo sem querer. | com um botão grande e colorido | Rever | Diz como o botão é, não o que a pessoa consegue fazer. E cor sozinha não ajuda quem usa leitor de tela: a Lorena devolveria o cartão. |
| sem_perder | Perder quais dados, em que situação? No túnel, o problema nem foi perder: foi gravar duas vezes. Sem a situação, ninguém sabe o que testar. | um gasto salvo sem internet fica guardado no celular, é enviado quando o sinal volta e aparece uma única vez na lista e no total | Adequada | Reescrita aceita; avançar para o próximo termo. |
| sem_perder | Perder quais dados, em que situação? No túnel, o problema nem foi perder: foi gravar duas vezes. Sem a situação, ninguém sabe o que testar. | com segurança total | Rever | Segurança contra o quê? Senha, roubo, sinal caindo? Cada pessoa testaria uma coisa diferente, e nenhuma delas é o túnel. |
| sem_perder | Perder quais dados, em que situação? No túnel, o problema nem foi perder: foi gravar duas vezes. Sem a situação, ninguém sabe o que testar. | com backup diário no servidor | Rever | O backup da madrugada não salva o bandejão lançado no túnel há cinco minutos. Resolve outro problema e deixa este igual. |

**Iscas:** **total:** "Total do mês" está definido no glossário da GranaGo: a soma dos gastos do mês corrente. Dá para conferir com uma conta.; **gastos:** "Gasto" é termo do domínio, com campos definidos: valor, data e categoria. Todo mundo na equipe entende a mesma coisa.

### Rastreabilidade · `st_rast_exclusao`

| Requisito | Texto |
| --- | --- |
| R1 | A pessoa exclui um gasto lançado por engano, com confirmação. |
| R2 | O total do mês reflete todos os gastos sincronizados. |
| R3 | Um gasto reenviado não é gravado duas vezes. |

| Critério | Texto | Requisito correto | Teste correto |
| --- | --- | --- | --- |
| C1 | Dado um total de R$ 100 com um almoço de R$ 20, quando a pessoa confirma a exclusão, então o almoço sai da lista e o total passa a R$ 80. | R1 | T1 |
| C2 | Dado o mesmo total, quando a pessoa toca em Excluir e depois em Cancelar, então o almoço continua na lista e o total continua R$ 100. | R1 | T2 |
| C3 | Dado um café de R$ 5 com o id A1, quando o mesmo pedido chega duas vezes ao servidor, então só um café é gravado. | R3 | T3 |
| C4 | Dado um bandejão de R$ 4,50 lançado sem internet, quando a sincronização termina, então o total mostra o novo valor sem reabrir a tela. | R2 | Nenhum teste |
| C5 | Dado R$ 100 no mês, quando a pessoa lança R$ 5 com internet, então o total vai para R$ 105. | R2 | T4 |

| Teste | Texto |
| --- | --- |
| T1 | teste_excluir_confirmado |
| T2 | teste_excluir_cancelado |
| T3 | teste_sync_idempotente |
| T4 | teste_total_online |

**Lacuna:** C4. Nenhum teste cobre o total depois da sincronização offline.

## corporativo

### Caça à ambiguidade · `co_amb_termo`

Termo de abertura do Projeto Compasso, escrito pela diretoria em janeiro.

| Termo | Problema | Reescrita oferecida | Gabarito | Feedback |
| --- | --- | --- | --- | --- |
| rapida | Cada pessoa imagina um tempo diferente. No pico das 9h, 'rápida' para a diretoria pode ser lenta para a central. | responder em até 3 s para 95% das consultas, com 1.500 usuários simultâneos no pico das 9h | Adequada | Reescrita aceita; avançar para o próximo termo. |
| rapida | Cada pessoa imagina um tempo diferente. No pico das 9h, 'rápida' para a diretoria pode ser lenta para a central. | ser o mais rápida possível | Rever | Continua sem número. Nenhum teste consegue reprovar 'o mais rápida possível'. |
| rapida | Cada pessoa imagina um tempo diferente. No pico das 9h, 'rápida' para a diretoria pode ser lenta para a central. | ser mais rápida que o SGC | Rever | O SGC leva de 2 a 40 s, conforme a hora. Mais rápida que qual medida? Com 39 s ela já cumpriria. |
| completas | 'Completas' não diz quais campos. Cada pessoa completa a lista do seu jeito. | mostrar o estado, o atendente responsável, a data da última mudança e a solução registrada | Adequada | Reescrita aceita; avançar para o próximo termo. |
| completas | 'Completas' não diz quais campos. Cada pessoa completa a lista do seu jeito. | mostrar todas as informações | Rever | 'Todas' inclui telefone, endereço de subestação e notas internas. O UC01 acabou de dizer que isso precisa de proteção. |
| completas | 'Completas' não diz quais campos. Cada pessoa completa a lista do seu jeito. | mostrar as informações que o solicitante precisar | Rever | Cada solicitante precisa de uma coisa. A lista continua aberta e ninguém sabe quando a tela está pronta. |
| adequadamente | Ninguém consegue conferir se uma descrição foi 'adequada'. Dois atendentes caprichosos escrevem coisas opostas. | em texto curto que diga o que foi feito, usando um modelo pronto quando houver, antes de mudar o chamado para Resolvido | Adequada | Reescrita aceita; avançar para o próximo termo. |
| adequadamente | Ninguém consegue conferir se uma descrição foi 'adequada'. Dois atendentes caprichosos escrevem coisas opostas. | com capricho e atenção | Rever | Capricho não se testa. O chamado 48213 também foi fechado por alguém caprichoso. |
| adequadamente | Ninguém consegue conferir se uma descrição foi 'adequada'. Dois atendentes caprichosos escrevem coisas opostas. | com pelo menos 200 caracteres | Rever | Agora tem número, mas ele mede tamanho, não conteúdo. A Rosângela aceitou descrição curta; 200 caracteres estoura o TMA e vira texto de enchimento. |

**Iscas:** **chamado:** 'Chamado' é termo do domínio: um pedido registrado no SGC, com número, como o 48213.; **solucao:** 'Solução' é o nome de um campo do SGC. Todo atendente sabe onde ele fica.

### Rastreabilidade · `co_rast_farol`

| Requisito | Texto |
| --- | --- |
| RF-01 | O solicitante consulta o próprio chamado pelo número e vê estado, atendente e solução. |
| RF-03 | O chamado só vai para Resolvido com a solução descrita. |
| RN-07 | Chamados de Reset de senha sem retorno em 72 h são resolvidos pela rotina com a descrição padrão, e a trilha registra 'sistema'. |
| RF-05 | O solicitante reabre um chamado resolvido informando o motivo; a solução anterior fica no histórico. |
| RF-06 | Cada perfil só faz o que a matriz de permissões permite; toda tentativa negada vai para a trilha. |

| Critério | Texto | Requisito correto | Teste correto |
| --- | --- | --- | --- |
| C1 | Dado o chamado 48213 Resolvido com solução registrada, quando o solicitante o consulta pelo número, então vê Resolvido, o nome do atendente e o texto da solução. | RF-01 | T1 |
| C2 | Dado um chamado Em atendimento, quando o atendente tenta resolver com a descrição só com espaços, então o chamado continua Em atendimento e a tela orienta o preenchimento. | RF-03 | T2 |
| C3 | Dado um chamado de Reset de senha sem retorno há 72 h, quando a rotina roda, então ele vai para Resolvido com a descrição padrão e a trilha registra o autor 'sistema'. | RN-07 | T3 |
| C4 | Dado um chamado Resolvido, quando o solicitante reabre informando o motivo, então o chamado volta a Em atendimento e a solução anterior fica no histórico. | RF-05 | T4 |
| C5 | Dado um solicitante, quando tenta consultar o chamado de outra pessoa, então recebe acesso negado e a tentativa vai para a trilha. | RF-06 | T5 |
| C6 | Dado um atendente, quando abre pela URL a reabertura de chamado de outro setor, então recebe acesso negado e a tentativa vai para a trilha. | RF-06 | Nenhum teste |

| Teste | Texto |
| --- | --- |
| T1 | teste_consulta_mostra_estado_atendente_e_solucao |
| T2 | teste_resolver_so_com_espacos_mantem_em_atendimento |
| T3 | teste_rotina_72h_grava_descricao_padrao_e_autor_sistema |
| T4 | teste_reabrir_com_motivo_preserva_solucao_anterior |
| T5 | teste_solicitante_chamado_de_outro_acesso_negado |
| T6 | teste_atendente_nao_ve_botao_reabrir_de_outro_setor |

**Lacuna:** C6. Nenhum teste tenta a reabertura pela URL com o perfil atendente. O T6 só confere que o botão some da tela.
