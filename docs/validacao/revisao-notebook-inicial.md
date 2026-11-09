# Revisão independente do notebook antes da vaga

Escopo: diff dos quatro fontes abaixo no worktree `continuidade-visual`, após o último teste manual do coordenador. Revisão de código, testes Python e contrato estático; nenhuma alteração de runtime/contrato e nenhuma execução concorrente do SDK.

## Achado P2 corrigido: Agenda escolhia Saúde antes da vaga

Na primeira versão revisada, `game/scripts/mechanics/notebook_screen.rpy:135–138` mantinha o botão Agenda ativo quando `projeto_escolhido` é falso. `game/scripts/mechanics/agenda_semanal.rpy:54–65` permite reservar pelo calendário, e `game/logic/agenda_semanal.rpy:43–56` grava na rota devolvida por `current_route()`, que recai em Saúde quando `chosen_job` está vazio.

Reprodução antes do ajuste: começar jogo, recolher notebook, abrir mochila → notebook antes da vaga → Agenda → próxima semana → reservar curso aberto na quinta. A reserva fica em `agenda_semanas["saude"][2]`. Ao fechar a agenda, a aba Mensagens pode exibir o mentor de Saúde. Escolher Startup em seguida consulta a agenda de Startup, vazia, embora a pessoa tenha acabado de reservar uma atividade. Isso ainda assume o projeto errado e faz a reserva parecer perdida.

A reprodução isolada com os helpers produtivos confirmou: `notebook_projeto_escolhido()` falso; `agenda_reservar(2, "quinta", "aula")` verdadeiro; mensagem com remetente `developer_requirements`; após `chosen_job="startup"`, `agenda_estado(2, criar=False)` retorna `None`, mantendo a reserva sob Saúde. A ligação dos botões foi confirmada no fonte; o percurso não foi reexecutado no SDK nesta revisão.

Era uma lacuna residual do fluxo já existente, não uma regressão introduzida pelo novo predicado. O responsável aplicou o ajuste mínimo: `sensitive projeto_escolhido` no botão Agenda, com orientação curta para escolher a vaga. O teste agora tenta clicar antes da escolha, exige que a tela não abra e que `agenda_semanas` continue igual; nas três rotas escolhidas exige que o botão esteja sensível. Revisão do patch: o acesso normal fica fechado, preservando Saúde legada. O revisor não modificou runtime.

## Correção revisada

O novo `notebook_projeto_escolhido()` consulta a escolha real entre as três rotas. Para saves antigos sem essa escolha, reconhece contatos específicos da equipe/stakeholders de Saúde ou um registro obrigatório dessa rota. Joice não integra essa lista e extras da faculdade não integram `route_records("saude")`. A consulta não altera `chosen_job`, registros, contatos ou notas.

A tela condiciona título, lista e contagem de registros ao predicado, mantendo os dados de projetos já escolhidos e do legado Saúde. A condição não apaga informação persistida. Após o ajuste de Agenda acima, não identifiquei P1/P2 aberto nesses quatro arquivos.

## Verificação e preservação

- `python -B -m unittest tools.test_notebook_inicial -v`: 5 testes passaram nesta revisão. Cobrem Joice/extras, três escolhas reais, contato legado sem flag, registro obrigatório e legado só com companheira.
- SDK final notebook ciclo17: **9 casos/44 asserções/19 hooks aprovados**. Conferi o resumo em `X:/dev-tmp/requirements-whisper/continuidade-qa/notebook-ciclo17.stdout.txt`; a execução foi feita pelo responsável em janela serial. O caso pré-vaga verifica o botão base com `get_widget(..., base=True).is_sensitive()`, tenta o clique e confirma ausência de tela e de mutação da agenda. O mesmo teste exige Agenda ativa após cada uma das três escolhas. Não executei outra instância do SDK.
- `python -X utf8 -B tools/check_catalog_preservation.py --report X:/dev-tmp/requirements-whisper/continuidade-qa/notebook-inicial-preservacao-final.json`: **PASS, 508 verificações, zero erros e zero alterações a revisar**.
- `game/scripts/mechanics/notebook_screen.rpy` consta em `source_files` e na regra `notebook.screen`, que exige a consulta da lista e contagem da rota. As consultas continuam presentes e passam a ser condicionadas à escolha. A alteração é intencional e compatível com esse requisito; o checker não exige atualização de hash deste fonte.
- `game/logic/correspondencia.rpy`, `tools/test_notebook_inicial.py` e `game/tests/notebook.rpy` não constam em `source_files`; não há registro de revisão por hash desses quatro arquivos em `reviewed_source_changes`. Não é necessário atualizar o contrato apenas para silenciar drift, pois nenhum drift foi emitido. O contrato não foi modificado.

## Outros acessos antes da vaga

A busca por todas as referências produtivas a `agenda_semanal` encontrou somente o botão do notebook como abertura livre por `Show`. As duas chamadas `call screen` ficam em `agenda_conversa` e `agenda_planejar_proxima`, alcançadas pela rotina posterior à escolha. Não foi encontrado botão ou atalho de Agenda no HUD, relógio, mochila ou telas globais antes da vaga.

O painel “Objetos desta sala” do quarto usa armazenamento pessoal: `_interior_nota_chave` em `game/logic/interiores_exploracao.rpy:28–29` devolve `pessoal:quarto`, e `interior_nota_guardar`, linhas 119–122, grava `rota=None` e `semana=0`. `interior_exploracao_documentos` mantém essa nota nas três rotas e filtra eventuais respostas posteriores pelo mentor da rota atual. O quarto só oferece examinar, anotar e beber; a garrafa é estado global do inventário.

Foram executados os testes `test_personal_room_note_survives_route_choice` e `test_personal_note_does_not_leak_a_different_route_conversation`: ambos passaram. Uma reprodução adicional guardou a nota antes de qualquer semana, alternou Saúde/Startup/Corporativo e confirmou a mesma nota/documento, sem mudança de relógio, energia, aprendizagem ou registros. Nenhum ajuste foi necessário no quarto.

## Hashes dos fontes revisados

| Fonte | SHA-256 |
| --- | --- |
| `game/logic/correspondencia.rpy` | `3d91c499d8f210e0511c2fb8649ffbeab5d5feb5b3ecd283e73d7e8d326d4b9f` |
| `game/scripts/mechanics/notebook_screen.rpy` | `3efe0cebc5bd77e0712b9689efdba7dcddf999030e52c52b1e2f0a3ee8c7094d` |
| `tools/test_notebook_inicial.py` | `09d0b6155916e619816edb23aeb2576e83e1334f4c5279caa14e9926133e5e17` |
| `game/tests/notebook.rpy` | `c9f2c723ad6d081069bdafb0bc00508c04025c600071a39723ff0f722fb9265b` |
