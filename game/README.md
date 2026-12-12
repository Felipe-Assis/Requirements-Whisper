# Código do jogo

O projeto Ren'Py é a pasta acima de `game/`. Na [cópia canônica](../BASE-DO-PROJETO.md), abra [Jogar.cmd](../Jogar.cmd). Em outra cópia, adicione a raiz ao launcher do SDK 8.5.3.

O fluxo começa em [script.rpy](script.rpy), passa pela abertura no quarto e seleciona Saúde, Startup ou Corporativo. As cenas ficam em `story/`, os dados em `data/`, as regras em `logic/` e as telas em `scripts/mechanics/`. O celular usa [conversas roteirizadas](../docs/roteiros/convivencia.md), e as regras de áudio ficam em `logic/`.

- [Guia e blueprint](../docs/guia/README.md)
- [Roteiros](../docs/roteiros/README.md)
- [Atlas HTML](../docs/catalogo/integral.html)
- [Validação](../docs/validacao/revisao-2026-12-12.md)

`tests/` contém as suítes do motor e o piloto automático. Essa pasta fica fora do pacote distribuído. Compilados, cache e saves são gerados localmente e não devem ser adicionados ao Git.
