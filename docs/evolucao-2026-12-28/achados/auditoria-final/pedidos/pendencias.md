# Pendências pequenas já combinadas

Branch `evo/pendencias`, em X:/dev-tmp/requirements-whisper/trabalho/evo-pendencias, a partir de `evo/junta` (1a5d5d48). Saídas em X:/dev-tmp/requirements-whisper/evolucao/pendencias.

O dono pediu para integrar o que foi feito, terminar o que já estava planejado e deixar o jogo com cara de obra única. Aqui entram só combinados que ficaram entre uma entrega e outra. Nada de ideia nova, a não ser que ligue duas partes.

## 1. Descobrir o que falta de verdade
Leia, na raiz principal (C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper), `docs/evolucao-2026-12-28/achados/implementacao/entregas/conferencia-31-12.md` e as caixas abertas de `encaixes.md` na pasta acima dela. As duas listas são mais velhas que o código: confira cada item na branch antes de mexer. Grave `inventario.md` com item, situação (feito, com arquivo e linha; falta; é de outra frente) e prova.

## 2. Fazer, se ainda faltar
- P09: foto da equipe. Tira sem som repetido, clarão só na borda, confirmação com o número real da foto.
- C09: lista de compras em Notas. C16: dia do celular. C15 e C17: conversas dos joguinhos.
- Aviso único quando item e kit chegam juntos; último objeto da mochila.
- "Onde eu parei" com as frases de `entregas/3b/onde-eu-parei.md`, com os cuidados escritos lá.
- Uma lista só de aplicativos: `NOTEBOOK_APPS` e `CEL_APPS` dizem o mesmo em dois lugares.
- Bilhete da mesa: uma tela por rota, no padrão das outras.
- `hud_avisos` sobre a Valéria em `co_05`; `$ rw_audio_chamada()` em `mensagens_recebidas.rpy:102`; clique perdido em `fim_da_semana`; Notebook do epílogo abrindo a nota da entrega.
- Nome "da Joice" e "do Guto", exceto "desenho de Joice".
- Menos partículas na versão leve (R4).
- Restos da narração antiga e comentário velho em `app_byebyefumo.rpy`.

Não faça: inglês, guia visual, catálogo de artes, vozes, versão, publicação. Não toque em arquivo que `evo/relogio`, `evo/costura-cena` ou `evo/3e` estejam mudando (`git diff --name-only evo/junta...<branch>`): anote o encaixe com a troca exata e siga. O que mudar história ou for escolha do dono vai para uma lista de perguntas, sem aplicar.

## 3. Provar
Lint limpo e os testes das telas tocadas, com caso novo só quando o erro passaria calado hoje. Vaga: `VAGAS="pendencias" bash X:/dev-tmp/requirements-whisper/evolucao/vez.sh <comando>`, um jogo por vez. Texto novo segue X:/dev-tmp/requirements-whisper/evolucao/humanizer/SKILL.md (use as regras, não execute). Fala com voz não ganha `id` antigo. `python tools/palavras_por_cena.py evo/junta HEAD game/story` não pode mostrar cena menor. Entregue `relatorio.md` de até uma página, antes e depois das telas mudadas e `textos-novos.md` para o inglês.

## Regras comuns

- Projeto: visual novel educativa em Ren'Py 8.5.3 (SDK em `C:\Program Files (x86)\renpy-8.5.3-sdk`). Você está numa pasta de trabalho própria, com uma branch própria, criada a partir da `main` local. Leia `CLAUDE.md` e o plano `docs/plans/2026-12-29-evolucao-implementacao.md`: "Como trabalhar", "Verificação local" e a sua frente. O aceite de cada código está em `docs/evolucao-2026-12-28/decisoes.md` (colunas e "Comportamento aprovado, item a item"). Consulte `docs/APRENDIZADOS.md` para os cuidados de teste. A mídia pesada de `docs/` pode faltar na sua pasta de propósito.
- O dono autorizou implementar e está ausente. Decida o que for técnico e registre. Pergunte à coordenação só o que mudaria história aprovada ou contrato de outra frente. Não espere em laço.
- Edite só os arquivos reservados à sua frente. Precisa de outro arquivo? Descreva o encaixe no relatório ou pergunte.
- Preserve labels, nomes de variáveis salvas, retornos `from` e `id` de falas traduzidas. Estado salvo usa `default` uma vez. Português simples e natural nos textos; quem joga não tem gênero definido.
- Menor mudança que atenda ao contrato. Sem abstração para o futuro. Comentário só para restrição que o código não mostra.
- Não rode `translate english` no repositório: entregue a lista de textos novos ou alterados; a coordenação extrai por lote.
- Testes: nunca use a pasta do repositório para rodar o jogo. Copie `game/` para `X:\dev-tmp\requirements-whisper\evolucao\<frente>\projeto` (robocopy /E, sem saves, cache, __pycache__ e *.rpyc) e use `--savedir` e `RENPY_PATH_TO_SAVES` dentro da mesma pasta. Confira destinos fixos de captura nas suítes antes de rodar. Não toque nos saves do jogador. No máximo um processo do Ren'Py por vez: há outras frentes testando.
- Prove o defeito antes e o conserto depois. Teste que já falhava antes da sua mudança deve ser separado e informado, não escondido nem afrouxado.
- Nunca leia `docs/.env`. Nada de push, serviço externo, download, instalação ou gasto. Não envie dados do projeto para fora.
- A luz cai com frequência aqui: faça commit assim que cada parte estiver provada, sem esperar o fim da tarefa.
- Faça commit local na sua branch, um por funcionalidade, com uma linha em português e sem trailer `Co-Authored-By` nem linha de autoria de IA. Se o Git recusar por permissão, deixe as mudanças no disco e avise.
- Ao terminar, apague a sua cópia de teste em X: (só a pasta que você criou, com caminho literal). Se for bloqueado, informe o caminho.

## Relatório final

Curto: o que mudou por código, prova de cada um (suíte e resultado, antes e depois), arquivos tocados, textos novos para tradução, encaixes pedidos, pendências reais, SHAs, modelo e esforço em uso (diga "desconhecido" se não souber).
- **Esboço aprovado.** Antes de escrever ou mudar uma tela, abra `docs/evolucao-2026-12-28/achados/implementacao/esbocos.md`, veja qual protótipo vale para a sua frente e **olhe as imagens dele** em `X:\dev-tmp\requirements-whisper\evolucao\referencias\`. Entregue a captura do jogo ao lado do esboço e explique cada diferença grande. Se o arquivo não estiver na sua pasta, leia o da cópia principal do projeto.
- **Não perder nada.** Leia as linhas da sua frente em `docs/evolucao-2026-12-28/achados/implementacao/encaixes.md` (na cópia principal, se faltar na sua pasta). No relatório, diga o que cumpriu e liste em separado o que deixou para outra frente, com arquivo, função e quem faz.
- **Fila da máquina.** Todo comando que abre o Ren'Py (test, lint, compile, distribute) roda por `bash X:/dev-tmp/requirements-whisper/evolucao/vez.sh <comando...>`. São quatro vagas para todas as frentes. A fila atende por ordem de chegada; se sair com 75, repita o mesmo comando na hora e o seu lugar continua. Na chamada, dê tempo de sobra para a espera.
- **Teste parado:** às vezes o jogo abre sem a placa de vídeo e a suíte não anda. Se `log.txt` da cópia parar em `Initializing sw renderer`, encerre só o seu processo e repita. Use limite de tempo por suíte (`timeout 1200` nas longas, `timeout 600` nas outras), sempre dentro do `vez.sh`, e trate o estouro como falha a investigar, nunca como aprovação.
- **Base sempre atual:** antes da última rodada de testes e das capturas finais, junte a `main` local na sua branch (`git merge main`) e teste esse resultado. Nunca copie arquivo inteiro de outra branch ou de uma cópia de teste por cima do seu; junte o commit. Se vir uma tela, uma carinha ou um texto antigo que o plano manda trocar, não crie em cima dele: diga qual é e quem troca.
- **Testes Python também:** antes de entregar, rode todos os `tools/test_*.py` em paralelo (`python -m unittest tools.<módulo>`), além das suítes do jogo. Se um falhar, diga se é teste atrasado ou defeito.
- Na sua pasta enxuta faltam docs/arte, docs/catalogo e docs/validacao. Teste Python que falhe só por `FileNotFoundError` nessas pastas não é defeito: liste e siga, que a coordenação roda na main.
- Se mexer em linhas do roteiro, rode `python tools/linhas_citadas.py --corrige` antes do commit.
- **Nunca defina `GIT_DIR` nem `GIT_WORK_TREE`,** e não rode `test_full_catalog` nem outro teste que crie repositório fora de um clone de verdade. Em 30/12 isso gravou no git compartilhado. Quem precisar desse teste deixa para a coordenação, que o roda na main.
- Arquivo temporário só dentro da sua pasta em `X:/dev-tmp/requirements-whisper/evolucao/<frente>/`, nunca em `/x/`, na raiz do X: ou no `/tmp`. Para comparar listas, use `comm <(...) <(...)`, sem gravar arquivo.
- **Suítes em paralelo na mesma cópia:** o motor grava preferências também em `game/saves`, mesmo com `--savedir`. Duas suítes ao mesmo tempo trocam preferências entre si e falham sem defeito. Antes de rodar em paralelo, ponha um arquivo vazio chamado `saves` dentro de `game/` da cópia; o motor desiste dessa pasta.

## Para não parar esperando permissão
- Não use `rm` com caminho em variável (`rm "$f"`, `rm "$P/$d/..."`), nem dentro de `for` ou de `bash -c`. O comando trava num pedido que ninguém vai aprovar. Prefira escrever em nome novo e deixar a sobra para a coordenação, listada no relatório. Se precisar mesmo apagar algo seu, use caminho literal completo.
- Um pedido recusado não se repete por outro caminho: siga sem ele e conte no relatório.
- Antes de qualquer suíte visual, aponte `RW_INSPECAO_DIR` para a sua pasta em `X:/dev-tmp/requirements-whisper/evolucao/`.
- Só afirme que apagou, passou ou mediu depois de conferir.
