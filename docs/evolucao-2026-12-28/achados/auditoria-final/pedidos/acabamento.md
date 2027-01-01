# Acabamento das cenas do jogo inteiro

Branch `evo/acabamento`, em X:/dev-tmp/requirements-whisper/trabalho/evo-acabamento. Saídas em X:/dev-tmp/requirements-whisper/evolucao/acabamento. Vaga: `VAGAS="acabamento" bash X:/dev-tmp/requirements-whisper/evolucao/vez.sh <comando>`.

Umas cenas têm nuvem, vento, vapor e luz; outras, da mesma importância, estão paradas. A ladeira é da frente `evo/ar-ladeira`: não mexa nela nem em `game/ui/styles/ar_de_cena.rpy`, mas use as peças de lá quando o commit sair.

## 1. Mapa primeiro
Faça `mapa.tsv` com todo fundo que aparece na história, nos favores, na cidade e nos finais: lugar, hora, quantas vezes e por quanto tempo quem joga o vê, o que já tem (céu, vento, água, luz, sombra, reflexo, vapor, poeira, telas, gente, profundidade) e uma nota de 0 a 3 comparada à melhor cena do mesmo tipo. Junte às notas as fotos de `X:/dev-tmp/requirements-whisper/evolucao/provas/consistencia/costura-depois-*`. Mande a lista em ordem de ganho e siga sem esperar resposta.

## 2. Aplicar, do mais visto para o menos
- **Fora:** orla, aterro, praça, terraço, campus, feira, barca, ponto de ônibus, campo da Copa. Céu, água, copa, sombra de nuvem, reflexo em piso molhado quando choveu.
- **Dentro:** facho e poeira onde há janela com sol, chuva no vidro, monitores e luz que trocam devagar, vapor, reflexo em vidro e piso polido, luz de fora mudando com a hora.
- **Momentos altos** de cada rota (a virada da semana 6, a entrega, o palco, a festa, o beijo, os finais): uma aproximação com profundidade e a luz a favor, conforme a regra de cena.
- Cena fraca sobe ao nível da melhor do mesmo tipo. Cena que já está boa não ganha efeito só para ter. Diga no mapa quais ficaram paradas de propósito e por quê.

Faça por lotes, com commit e prova em cada um, para a coordenação juntar aos poucos. Não mexa nos arquivos que `evo/relogio`, `evo/3e` e `evo/pendencias` estejam mudando: anote o encaixe.

## O que o dono pediu
"Na cena da ladeira, podia ter mais movimento e animações e efeitos, não? Me parece que a qualidade entre as cenas está variada, por exemplo, o movimento da pipa, movimento das nuvens quando convier, movimento do mar ao fundo, etc. Dê os toques finais onde fizer sentido ser mais cinemático, assim como efeitos de iluminação, sombra, filtros, transições, paralaxe, reflexões, HD 2.5D, etc., mas não necessariamente mudar a composição das cenas que já existem ou refazer do zero. É uma etapa de aperfeiçoamento."

## O que vale nas duas frentes
- A composição fica: mesmos lugares, enquadramento, pessoas e falas. Separar em camadas a arte que já existe pode (recortar a pipa, tirar as nuvens pintadas e pôr as mesmas andando). Arte nova só para o que ficava escondido atrás de um recorte.
- Use o que o jogo já tem antes de criar: `ui/styles/movimento_ambientes.rpy` e `movimento_interiores.rpy` (nuvem, sombra de nuvem, folha solta, ave, inseto, vapor, poeira, sol, copa, janela, chuva, reflexo), `ui/styles/mar.rpy` (água), `luz_planos.rpy`, `sombra_planos.rpy`, `camera25d.rpy`, `passagens.rpy`. Leia `docs/arte/regra-de-cena.md` e o skill `camera-25d`, em `.claude/skills`.
- Um vento só por cena: copa, varal, rabiola, sombra e folhas seguem a mesma rajada (`rw_vento`), com atraso e força próprios. Nada balança em relógio separado.
- Efeito tem causa: reflexo onde há água, vidro ou piso polido; facho onde há janela e sol; sombra do lado contrário da luz, com a hora certa. Os votos da rodada 12 pedem luz forte e sombra projetada pela luz.
- Cinemático na chegada, na virada e no silêncio. Durante a fala, o fundo respira devagar e não disputa com a leitura. O dono já pediu chegadas sem exagero.
- Com "Movimento na tela" ou transições desligadas, a cena fica parada e bonita, igual à de hoje. A versão do navegador leva o mesmo desenho com menos partículas.
- Medida: sozinha na máquina, a cena fica em 60 quadros por segundo em 1080p, e o custo por quadro não passa de 1,3 vez o da fachada mais pesada de hoje. Não deixe efeito rodando depois que a cena sai.
- Nada de texto, fala, hora do relógio ou estado salvo mudando. Foto, álbum e print usam o quadro parado: confira que continuam certos.

## Como provar
Olhe em movimento, não numa foto só: guarde de cada lugar uma sequência de 4 a 6 s, antes e depois, em WebP animado de 960 px (há Pillow em X:/audio-local/repos/chatterbox/.venv/Scripts/python.exe), mais uma foto em tamanho real. A coordenação monta com isso a página para o dono. Confira emendas de camada, tremor, pulo na volta do ciclo, borda vazia com paralaxe e pessoas flutuando.
Lint limpo, as suítes dos lugares tocados e `tools/test_passagens.py`, `test_fusoes.py` e `test_transicoes_camera.py`. Um jogo por vez, pela vaga indicada. Base atual: `evo/costura-cena`, que já contém `evo/junta`. Junte `evo/junta` antes da última rodada. Relatório de até uma página.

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
