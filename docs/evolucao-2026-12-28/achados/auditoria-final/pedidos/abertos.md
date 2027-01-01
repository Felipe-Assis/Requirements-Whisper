# Lugares abertos inteiros: Aterro, orla, praia, praças, ruas e terraço

Pasta X:/dev-tmp/requirements-whisper/trabalho/evo-abertos, branch `evo/abertos`, saída de `evo/acabamento` (que já traz `evo/costura-cena` e `evo/junta`). A base é `evo/junta`, não a main. Saídas em X:/dev-tmp/requirements-whisper/evolucao/abertos. Vaga: `VAGAS="abertos" bash X:/dev-tmp/requirements-whisper/evolucao/vez.sh <comando>`.

## Pedido do dono
"No Aterro, por exemplo, poderia ter o bondinho se mexendo. Dê uma atenção especial às cenas. Veja o que se perdeu. Tente adaptar para se integrar à versão atual sem regredir nada. Acredito que pode ter mais cenas com regressões e coisas que se perderam na parte dos multiplanos, paralaxe, reflexos, iluminações, efeitos, animações, transições, pequenos itens que se mexem onde convém, mar, vento, folhas, pássaros, nuvens, sol, árvores, luzes de prédios na janela que mudam, filtros, 2.5D. Não é para refazer do zero, apenas corrigir onde convém e faz sentido."
Antes ele disse: "o leve movimento de nuvens ou árvore, coisas bem sutis", "varal balançando ocasionalmente", "precisam ser consistentes e ter nas outras cenas também".

## O que já se sabe
O Aterro tem duas metades que nunca se juntaram. `RW_AMBIENTES["aterro"]` (movimento_ambientes) dá nuvem, folha, sombra e aves, com o mar parado. `mar_aterro()` (mar.rpy) dá mar e barca e substitui o fundo inteiro: nuvens, folhas e aves somem ("a luz da 1A não é composta por cima"). Quem chega pelo Corporativo vê uma metade; quem chega pelos favores e pela Copa vê a outra.
A narração de `s06.rpy` diz que "o bondinho sobe devagar", e ele não existe na arte.

## Trabalho
1. **Aterro, primeiro e completo.** Uma composição só, em toda visita, de dia, na tarde dourada e de noite: mar, barca, nuvens, copa da amendoeira e palmeiras, sombra no calçamento, aves, postes acesos e reflexo na baía à noite, paralaxe da árvore e do poste com a câmera. Funciona igual com a câmera 2.5D, nas fotos da Copa no Aterro e com chuva.
2. **Bondinho.** Dois carrinhos pequenos no cabo do Pão de Açúcar, com o cabo fino que o sustenta, em lugar geográfico certo para a vista da arte: um sobe enquanto o outro desce, devagar, com parada nas pontas. À noite, uma luzinha. Na narração da semana 6 ele tem de estar subindo. Use-o em toda vista do jogo em que o Pão de Açúcar aparece grande o bastante (terraço, ônibus, laje, abertura, mapa), sem forçar onde não caberia. Atenção: o morro da orla e da praia não é o Pão de Açúcar.
3. **Mesma conta nos outros lugares abertos:** orla e praia (todas as horas e as ilustrações com a Joice, menos a figura dela), praça, feira, ruas, fachadas, campus por fora, cais, terraço, quadra e campo. Em cada um, procure no histórico a melhor versão que a cena já teve (`git log -S`, commits de movimento, mar, câmera, luz e sombra, e as páginas aprovadas `rodada-4`, `rodada-10`, `rodada-12`, `abertura-e-mar`) e diga o que falta hoje e por quê.
4. **A causa comum.** Onde dois sistemas se substituem em vez de se somar (RwAmbiente, RwVivo, MarVivo, chuva, luz_planos, sombra_planos, filtro da hora, câmera, foto), faça um compor o outro pela peça comum. Não crie um quarto sistema.
5. Um caso de teste por lugar medindo cada parte (água, céu, folha, bondinho) com a câmera ligada e desligada, e pelos dois caminhos de chegada. Modelo: `a_camera_nao_apaga_o_movimento`, em evo_cenas.

## Medida
Quem para e olha percebe; quem lê não se distrai. Composição, arte, horário, fala e fato ficam como estão. Nada do que entrou depois pode sair.

## Divisão
`evo/acabamento` (Astra) fica com os interiores, a tabela por fundo e os testes dela. `evo/ar-ladeira` fica com a ladeira e a peça dos acontecimentos ocasionais (`game/ui/styles/ar_de_cena.rpy`): use-a quando sair. Os lugares abertos são seus.
Commits pequenos, um por lugar. Avise a coordenação quando o Aterro estiver pronto, com filme de antes e depois (WebP de 8 s) para o dono ver. Guarde em `abertos/achados.tsv` cada perda encontrada: cena, o que tinha, commit, o que fez.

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
