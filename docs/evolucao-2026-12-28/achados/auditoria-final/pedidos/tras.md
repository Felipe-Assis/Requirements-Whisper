# O que aparece atrás da peça da frente quando a câmera anda

## O achado
No Aterro, com a câmera 2.5D indo para a direita, a árvore do primeiro plano anda mais que o resto e descobre o que foi pintado atrás dela (`game/images/movimento/mov_aterro_tras_dia.webp`, `mov_aterro_tarde_tras.webp`, `mov_aterro_tras_noite.webp`). Nessa pintura há um risco claro vertical (sobra de um tronco de palmeira), manchas marrons e um halo em volta das folhas. Aparece num movimento real: `st_sabado_corte_aterro` usa (0.72, 0.36, 1.08), e `bento_aterro` e `nara_aterro` passam por perto (`game/data/planos_g2.rpy:287`). No extremo (1.0, 1.0, 1.34) a sobra parece uma moldura de janela borrada no canto.
Fotos: `X:/dev-tmp/requirements-whisper/evolucao/tras/achado-risco.jpg` (em cima o jogo, embaixo a camada) e `achado-seis-cameras.jpg` (colunas: parada, 0.72/0.36/1.08, 0.9/0.36/1.12, 0.2/0.36/1.12, 1.0/1.0/1.2, 1.0/1.0/1.34; linhas: dia, tarde, noite). A sonda que fotografou é `sonda-cameras.rpy` na mesma pasta.

## O pedido
1. Refaça a pintura de trás do Aterro nas três luzes: céu com nuvem contínua, copa da árvore do meio e palmeira completas onde a árvore da frente cobre, grama até a borda. Sem risco, mancha, halo nem textura repetida. Use as ferramentas que o projeto já usa (`tools/movimento/mascaras.py`; para pintar, as de `tools/arte/`). A arte que se vê com a câmera parada não pode mudar em nada: compare ponto a ponto.
2. Procure a mesma falha em TODO lugar com peça de primeiro plano que anda com a câmera: praça, orla, copa, abrigo, pontes, campo, ladeira, terraço, laje, largo, feira, fachadas, interiores com `cenario_frente` e planos de `RwPlano`/`luz_planos`. Para cada um, liste os movimentos de câmera usados de verdade na história (cam25_foco, g2_passeio_camera, chegada, favores, encontros), fotografe nos dois extremos desse conjunto, nas luzes do lugar, e olhe as bordas da peça da frente uma a uma. Movimento que nenhuma cena usa não precisa de conserto: anote.
3. Corrija o que aparecer pelo mesmo caminho. Não mude composição, arte vista parada, posição de câmera nem texto.
4. Teste: `evo_abertos::camera_na_borda` falhou uma vez em seis porque uma folha solta passou pela faixa de céu medida (4,5 com limite 3; o contorno de verdade fica, a folha passa). Meça em três instantes separados e use o menor. Acrescente uma checagem que reprove sobra na pintura de trás nos movimentos reais, se der para medir sem falso alarme; se não der, diga por quê e deixe a folha de fotos como prova.
5. Antes e depois de cada correção em `X:/dev-tmp/requirements-whisper/evolucao/tras/provas`, olhados um a um. Rode evo_abertos, camera25d, evo_movimento, vida_lugares dos lugares tocados, conferir_fundos, `tools.test_vida_lugares` e lint.

Não toque em `intermissao.rpy`, `mapa_screen.rpy`, `movimento_ambientes.rpy` (a frente evo/janelas está neles; se precisar de uma linha em movimento_ambientes, avise antes), nem em `luz_planos.rpy`, `sombra_planos.rpy`, `luz.tsv` (frente evo/cobertura). Até quatro jogos ao mesmo tempo, sempre pelo `EVO/vez.sh`. Mande merge_ready com o SHA; se a busca do item 2 achar muita coisa, mande antes a lista e um primeiro SHA só com o Aterro.

## Avisos desta rodada

- Pedido do dono agora (01/01/2027): "pode retomar e continuar full speed com o maximo de subagentes" e "Lembrando-se dos planos ja passados e aprovados para nao se perder ou haver regressao".
- Base: `evo/junta`, a versão conjunta. A main está atrás. Três frentes ainda vão entrar: ladeira (`evo/ar-ladeira`), lugares abertos e Aterro (`evo/abertos`) e luz nas pessoas (`evo/luz-gente`). Falta que estiver nelas não é perda: aponte a branch.
- Leia a cópia principal dos documentos em `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper/docs/evolucao-2026-12-28/`. **Voto mais novo vale sobre o antigo**: confira `votos.md` e as linhas "Trocado: não volta atrás" antes de chamar algo de perda. Não refaça nem mude composição aprovada.
- Nunca abra o jogo direto. Use sempre `bash X:/dev-tmp/requirements-whisper/evolucao/vez.sh <python do SDK> <renpy.py> <projeto> test <suite> --savedir <pasta>`: ele espera a vez e abre no Desktop 1. No máximo dois jogos seus ao mesmo tempo. A CPU já está cheia: tempo estourado se repete antes de virar defeito.
- Ponha relatório e listas em `X:/dev-tmp/requirements-whisper/evolucao/<frente>/`, aos poucos, não só no fim. Antes de rodar ferramenta que grava arquivos, confira para onde ela grava e não sobrescreva evidência de outra tarefa.
- Termine com `merge_ready` (se houver commit) e `worker_done`, citando SHA e caminho do relatório.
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
