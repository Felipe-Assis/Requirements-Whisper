# Revisão independente — universidade e metadados das capturas extras

Alvos independentes: `f065f4f..39a2507` e `42b89b2..8c7ce84`. O relatório de retificação de metadados solicitado não estava presente no momento da revisão; examinei o commit diretamente.

## 39a2507 — SPEC aprovado; QUALIDADE aprovada

O diff altera somente `game/tests/universidade.rpy`. A preparação escolhe semana 3 na Saúde e semana 2 nas demais rotas, exige sucesso da reserva e usa `im_executar` com a semana preparada; a interação condicional trata o menu do laboratório e preserva as quatro asserções do resultado, inclusive tempo, energia, registro e ação. Não há chamada direta à tela da aula no caminho testado.

A matriz existente registra as nove combinações rota/semana: somente Saúde na semana 2 recusa a reserva e não oferece aula. A evidência de cliques registra Saúde semana 3 passando pelo menu, abrindo a tela e retornando às 19h30, com 30 minutos, energia 7 e o registro correspondente. O log final registra 6 casos e 21 asserções aprovados; o log de mutação mostra falha com 5 de 6 casos ao voltar Saúde à semana 2, e o relatório informa mensagem explícita. Não reexecutei o motor. Não há achados Critical, Important ou Minor neste commit.

## 8c7ce84 — SPEC aprovado no estado atual; QUALIDADE com ressalva Important

Os dois Minors do parecer anterior estão **ADDRESSed** no estado publicado: README e manifesto distinguem janela solicitada 1920×1080 de PNG real 2880×1620 e JPEG 1440×810; os quatro IDs só em tamanho normal estão nomeados. O manifesto diferencia hash físico CRLF `839ad4a0d12aa2d8c712348673b1e069db79cc17df56dbed79ce125aa91ed365` do blob LF `5a6e10ef4eb522f7c7058b4d921f7665cc3a008aca685ff5d0b2bb13a2ea93c8`, sem afirmar medição dos bytes carregados pelo Ren'Py. A ressalva histórica da captura de Saúde por chamada direta permanece e é distinguida da validação posterior de acesso real.

**Important — a regeneração documentada desfaz a correção**: `docs/catalogo/capturas-interacoes-extras/build_manifest.py:79` ainda produz a descrição antiga de 1920×1080 e, nas linhas 82–92, reconstrói e sobrescreve `manifest.json` sem os novos campos de dimensões, variantes e proveniência. Como `README.md:10` oferece esse script para recriar o manifesto, uma regeneração normal descarta silenciosamente as retificações aqui aprovadas e volta a publicar a descrição ambígua. Ajustar o gerador para preservar ou emitir os metadados corrigidos e verificar uma regeneração em saída isolada antes de aprovar a durabilidade; não é necessário alterar imagens nem reexecutar o SDK para isso.

Comparei os JSONs dos dois commits: `capturas`, `estados_sem_imagem` e os totais são idênticos; o diff contém apenas README e manifesto, sem alterações de assets ou hashes de captura. A aprovação SPEC refere-se ao conteúdo atual e não à regeneração futura. Nenhum outro achado Critical ou Minor foi identificado.

## Limites e pendências

Diagnóstico baseado em código e evidências registradas, sem nova execução de SDK, teste de saves antigos, audição ou verificação de teclado. As capturas históricas da Saúde permanecem em cenário preparado por chamada direta; o novo teste confirma separadamente o caminho da semana 3, sem transformar as imagens antigas em uma captura desse percurso. O worktree e as evidências retidos seguem sob coordenação.
