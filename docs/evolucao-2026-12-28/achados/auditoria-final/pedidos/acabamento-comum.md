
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

