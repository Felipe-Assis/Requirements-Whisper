# Código do jogo

O projeto Ren'Py é a pasta acima de `game/`. Abra [Jogar.cmd](../Jogar.cmd) ou adicione a raiz ao launcher do SDK 8.5.3.

O fluxo começa em [script.rpy](script.rpy), passa pela abertura no quarto e seleciona Saúde, Startup ou Corporativo. Cenas ficam em `story/`; dados em `data/`; regras em `logic/`; telas em `scripts/mechanics/`; integração de chat e áudio em `python/`.

- [Guia e blueprint](../docs/guia/README.md)
- [Roteiros](../docs/roteiros/README.md)
- [Atlas HTML](../docs/catalogo/integral.html)
- [Validação](../docs/validacao/revisao-integral-2026-11-14.md)

`tests/` contém as suítes do motor e o piloto automático; não entra no pacote distribuído. Compilados, cache e saves são gerados localmente e não devem ser adicionados ao Git.
