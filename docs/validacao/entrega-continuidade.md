# Entrega demonstrada e resultados separados

Implementação de 09/11/2026 para as parcelas de publicação da tarefa 4 e avaliação da tarefa 5. As oficinas continuam sendo amostras fictícias; os resultados não aprovam toda a produção.

## Contrato de estado

- `projeto_publicar(rota)` incorpora deliberadamente a configuração e os resultados atuais em uma cópia. Publicar com pendências é permitido. Uma operação de exclusão ainda aberta precisa ser encerrada primeiro. Repetir a mesma publicação não altera o histórico nem concede recompensa.
- `projeto_entrega(rota)` retorna uma cópia independente, sem mutação. Editar ou repetir um teste na bancada não altera a demonstração anterior. Uma nova publicação conserva as versões anteriores em `projeto_historico`.
- `projeto_avaliar(rota)` lê exclusivamente a cópia demonstrada. `candidato=True` permite conferir a bancada antes de incorporá-la. Os casos preservam o resultado observado, a origem e a criticidade.
- Os resultados de Saúde conservam revisão, ordem e acordo provisório; Trocado conserva revisão, patch, amostra, linhas e total; Farol conserva revisão, patch, descrição, resposta e chamados antes/depois. Os relatórios antigos que não têm esses dados ficam sem comprovação atual.
- `projeto_documentos(rota)` oferece o documento comum ao notebook e à correspondência. `projeto_painel(rota, em_cena=False, publicar=False)` apresenta a mesma cópia; `publicar=True` oferece a escolha explícita de incorporar a revisão.

Os três finais usam o painel. A prévia da Trocado no demo day lê a ordem e a amostra da cópia demonstrada, inclusive depois de editar a bancada. O epílogo comum permite consultar novamente o painel.

## Régua

Todos os casos obrigatórios aprovados com evidência correspondente geram `consistente`. Uma falha crítica observada na mesma revisão gera `revisao`. Faltas, falhas não críticas, ausência de acordo ou evidência desatualizada geram `pendente`. Sem publicação, o estado é `nao_avaliado`.

Saúde exige os cinco casos, incluindo o acordo provisório. Trocado exige cancelar, confirmar e desfazer, conferindo linhas e total. Farol exige os quatro casos de resolução/RN-07 e os três casos de perfis. Gravação indevida, perda de lançamento ao cancelar, alteração de outro lançamento/chamado, acesso indevido e perda de histórico são críticos quando observados. Um caso ausente permanece “Não observado”.

`route_final_grade()` permanece como entrada de compatibilidade: consistente → `excelente`, pendente → `bom`, revisão → `ok`, ainda sem avaliação → `None`. Os painéis usam os estados explícitos. Amizade e conquistas não alteram essa classificação.

A aprendizagem conserva a primeira decisão em `aprendizagem` e a primeira execução em `projeto_primeiros_ensaios`. A lista de operações demonstradas deriva dos casos aprovados da cópia. Ler, usar chat ou preencher autoavaliação não gera demonstração. Relações alteram a despedida, com textos próprios para equipe próxima/distante e resultado consistente/pendente/crítico.

Saves antigos recebem os novos defaults, sem inventar testes. Uma nota antiga já apresentada pode ser preservada em `projeto_resultados_historicos`, identificada como histórica. Ela não é reutilizada como avaliação da oficina.

## Verificação realizada

`python -B tools/test_entrega_projeto.py`: 11 testes aprovados. Cobrem as três rotas, isolamento e idempotência de publicação, preservação após edição, revisão desatualizada, casos ausentes, falhas críticas, acordo pendente, primeira tentativa, amizade independente, documentos sem mutação e serialização/restauração da cópia.

`git diff --check`: sem problemas nos arquivos inspecionados.

A suíte Ren’Py `avaliacao_projeto` contém cenários de integração, clique, fonte maior, Esc por camada e save/load. A execução do SDK e as capturas são serializadas pelo coordenador; este registro não as declara concluídas.

A execução ampla de `unittest discover` durante produção paralela encontrou assets ainda ausentes na frente de figurinos e divergências do catálogo durante gravações simultâneas; os testes específicos de entrega passaram. O auditor HTML do skill frontend reportou 54 achados em catálogos e galerias existentes. Ele não reconhece screens Ren’Py e não valida o novo painel. A verificação visual no motor continua necessária, principalmente para rolagem com fonte maior e textos traduzidos.
