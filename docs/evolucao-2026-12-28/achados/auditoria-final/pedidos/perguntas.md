# As frases de quem joga no Papo

Branch `evo/perguntas`, em X:/dev-tmp/requirements-whisper/trabalho/evo-perguntas, a partir de `evo/junta`. Saídas em X:/dev-tmp/requirements-whisper/evolucao/perguntas.

O dono abriu o celular no jogo e escreveu: "peguei uma estranha aqui nas mensagens 'da pra bater papo mesmo sem desenho novo?' me soa meio estranho e nao natural".

Ele tem razão, e a frase não está sozinha. A revisão anterior cuidou de quem responde. Em `game/data/chat_roteiros.rpy`, quem joga fala como questionário:
- As 43 aberturas (`_CHAT_APRESENTACOES`) repetem um molde: "Posso falar com você fora do balcão?", "Pode conversar sem estar na cozinha?", "Podemos conversar sem experimentar roupa?". Ninguém pede licença para conversar citando a profissão do outro.
- As outras listas têm perguntas de entrevista: "Você prefere manhã ou noite?", "Como você lida com uma partida ruim?", "O que te faz confiar numa conversa?", "Qual convite você gosta de receber?".
- As continuações (`_CHAT_PERGUNTAS_*`) e as duas escolhas que se repetem em toda conversa ("Conta mais." e "Vou nessa. Até mais!").

## O que fazer
1. Leia todas as frases que quem joga manda no Papo: `chat_roteiros.rpy`, `chat_fatos.rpy`, `recados_semanais.rpy`, as conversas dos joguinhos e as respostas a recado em `game/story`. Leia a conversa inteira, não a linha solta.
2. Teste cada uma em voz alta: alguém de vinte e poucos anos, no Rio, mandaria isso a essa pessoa, nessa semana? Se a frase só existe para dar deixa à resposta, refaça.
3. Mensagem de verdade nasce de alguma coisa: algo que aconteceu hoje, que a pessoa disse, uma foto, uma bobagem que você viu na rua e lembrou dela. Nem toda mensagem é pergunta: serve um comentário, uma provocação, um "lembrei de vc". Varie o feitio. Não troque um molde por outro.
4. Acerte a resposta quando ela depender da pergunta antiga, no jeito de quem responde. Resposta boa que ainda encaixa fica como está.
5. As duas escolhas fixas variam conforme a conversa e a intimidade, com o mesmo efeito de hoje.

## Cuidados
- Tom por pessoa: `X:/dev-tmp/requirements-whisper/evolucao/fala-natural/papo-jeitos.md` e `docs/personagens.md`. Quem joga é médio com colega, solto com amigos e cuidadoso com as doutoras, Seu Ivo, Dona Célia, Dona Nair e Seu Ademar. Sem marcar gênero de quem joga.
- A pergunta não pode citar o que quem joga ainda não sabe naquela semana, nem algo que só ocorre em outra rota. Os fatos fixados estão em `docs/evolucao-2026-12-28/achados/implementacao/fatos.json`, na raiz principal.
- Joice continua coadjuvante e com interesse próprio: ela não fica à espera de mensagem.
- Nada de conversa menor: some as palavras por conversa antes e depois. Não mexa em ids de assunto, condições, pontos de amizade nem no que libera coisa.
- Frase citada em teste, no caderno (`game/logic/caderno.rpy`) ou com voz muda junto. Mensagem de áudio com gravação: não troque a fala gravada; liste.
- Use as regras de `X:/dev-tmp/requirements-whisper/evolucao/humanizer/SKILL.md`, sem executar nada de lá.
- Siga antes o começo: grave `amostra.md` com as 43 aberturas, antes e depois, e faça commit delas primeiro. Depois o resto.

## Também
Passe os olhos nas escolhas de quem joga nas cenas opcionais (`game/story`, menus) e liste em `menus-estranhos.md` as que têm o mesmo defeito, com a troca sugerida. Não aplique: outras frentes estão nesses arquivos.

## Provar
Lint limpo e as suítes do chat (`chat_roteiro`, `chat_contextual`, `chat_presenca`, `evo_conversas`, `jogos_conversas`, `evo_celular`, `evo_curtir`; confira os nomes em `game/tests`). Vaga: `VAGAS="perguntas" bash X:/dev-tmp/requirements-whisper/evolucao/vez.sh <comando>`, um jogo por vez. Confira no jogo, em foto, que as frases novas cabem no balão e no botão nos dois tamanhos de texto. Base atual é `evo/junta`, não a main. Entregue `relatorio.md` de até uma página, `antes-depois.tsv` com todas as trocas e os textos novos para o inglês.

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
