# Notebook antes da escolha de vaga

Data: 2026-11-09. Correção do estado inicial observado no pacote `8625fd8`.

`chosen_job` é o marcador existente da escolha: começa vazio e recebe `saude`, `startup` ou `corporativo` no menu de vagas de `scene_1_quarto`. O notebook usava diretamente `current_route()`, cujo fallback Saúde também atende aos saves antigos. Por isso, antes da escolha, exibia Instituto XX e oito registros pendentes.

O helper `notebook_projeto_escolhido()` agora distingue a escolha real. Enquanto ela não existe, o notebook mostra **Projeto ainda não escolhido** e uma orientação para escolher uma vaga, sem listar os registros futuros de Saúde. A Agenda fica desativada nesse estado: antes, era possível reservar uma atividade que seria gravada em Saúde pelo fallback e gerar uma mensagem indevida da mentoria. Documentos, mensagens, itens e convivência com Joice continuam acessíveis. A correção não altera `chosen_job`, o percurso nem `current_route()`.

Compatibilidade: saves antigos da campanha Saúde podem receber `chosen_job` vazio pelo default. O notebook mantém a identificação Saúde quando já existe um contato da equipe/stakeholders de Saúde ou um registro obrigatório do projeto. Joice, contatos comuns e extras da faculdade não são usados como prova de projeto escolhido. O helper só lê esses fatos; não migra nem regrava a flag.

Verificação Python: `python -m unittest tools.test_notebook_inicial`, **5 testes aprovados**, cobrindo antes da escolha, três rotas explícitas, legado sem flag com contato do projeto, legado com registro obrigatório e ausência de projeto com apenas Joice/faculdade.

SDK final, ciclo 17: suíte `notebook`, **9 casos, 44 asserções e 19 hooks aprovados**. Inclui abertura pela Mochila antes da vaga, botão Agenda realmente desativado, tentativa de clique sem abrir a tela nem alterar `agenda_semanas`, título e Agenda ativa nas três rotas, identificação de Saúde legada e os quatro casos anteriores do notebook. A fixture desativa e restaura as transições para não capturar o fade inicial. Os testes consultam o Button com `get_widget(..., base=True)`, pois o acesso padrão de um textbutton retorna seu Text. A primeira tentativa do ciclo 17 errou essa consulta; foi corrigida na fixture, sem mudar a condição de disponibilidade do runtime.

O ciclo 16 anterior passou em 9 casos/38 asserções, mas suas três capturas de rota ocorreram durante o fade e foram substituídas como evidência visual. Log final: `X:/dev-tmp/requirements-whisper/continuidade-qa/notebook-ciclo17.stdout.txt`. O log da consulta incorreta foi preservado como `notebook-ciclo17-fixture.stdout.txt`. A rodada final usou savedir e perfil de backup isolados no X:. O SDK foi liberado ao coordenador após a conclusão.

As quatro imagens abaixo, em `X:/dev-tmp/requirements-whisper/continuidade-qa/capturas/ciclo17/`, foram abertas individualmente e estão nítidas. São fixtures; não representam uma campanha completa. A combinação dos testes Python de notebook, Joice e prévia passou em **28 testes**.

| Captura | SHA-256 |
| --- | --- |
| `notebook_antes_da_vaga.png` | `53e8785429977cb23e19bdb2349e473f5923a0d9cdf6c02f063be60b255489f5` |
| `notebook_rota_saude.png` | `f7551faeedccd6f5b0346a413f3a3ec026706e042d44b9eb5382a27bd63f9662` |
| `notebook_rota_startup.png` | `fccd6fa0b16d9dc0cbe406751b1dd4baa09bef59aeaefcd755f16a6972c0890a` |
| `notebook_rota_corporativo.png` | `c332b10f83536b4f4a206e13143188a30547412cb889f33b25af2e6eaabb0f1e` |

Cobertura do nome, somente leitura nesta tarefa: `interface.nome_vazio_vira_alex` envia `K_RETURN` no input real e verifica a escolha seguinte com Alex; `interface.nome_sem_tags` digita um nome, envia `K_RETURN` e verifica o nome filtrado. Ambos percorrem a coleta inicial de objetos. `quarto_interativo` chega ao input sem confirmar o nome; `abertura_joice` pula para a apresentação e não cobre esse input. Esses testes não comprovam a injeção de Enter por Orca/WScript no executável. Nenhum input ou diálogo de confirmação de saída foi alterado aqui.

O coordenador também observou a confirmação de saída em inglês no pacote manual. Esse texto legado fica registrado como limite de localização; não foi alterado nem incluído na validação desta correção de notebook.
