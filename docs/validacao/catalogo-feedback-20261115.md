# Cat?logo de intera??es ? feedback de 15/11/2026

Atualizei as galerias dos cart?es existentes em `docs/catalogo/interacoes-data.js` e o texto de estado em `docs/catalogo/interacoes.html`. Os 31 cart?es e as galerias preexistentes foram preservados.

As capturas versionadas agora mostram os estados atuais da garrafa cheia/vazia, espera e resposta do chat roteirizado, sinais de mensagens recebidas com e sem movimento, amizade ap?s rollback, apar?ncias revisadas de Edson e Ot?vio, amostras de emotes, estados do terra?o em hor?rios diferentes e continuidade de retorno entre dias. As imagens antigas da garrafa, da arte anterior de R28 e dos cart?es de dia foram rotuladas como hist?ricas. A captura de transi??o do snapshot de continuidade informa que o helper ainda n?o estava commitado naquela execu??o.

As legendas identificam fixtures e seus limites. O texto n?o apresenta as amostras como uma campanha percorrida manualmente nem como cobertura completa.

## Verifica??es

- `node --check docs/catalogo/interacoes-data.js`: passou.
- Verifica??o de refer?ncias das galerias: 146 caminhos de imagens, nenhum ausente; 31 cart?es mantidos.
- Browser do Orca em 390 px e desktop (viewport 1440 px): 31 cart?es, sem overflow horizontal e sem imagens com erro de carregamento.
- Galeria operada por teclado: Enter abriu a captura, o foco foi para ?Fechar captura?, Esc fechou e restaurou o foco ao bot?o de origem.
- `python tools/check_game_guide.py --check`: 53 documentos e 3.041 links locais, zero erros. Esse checker n?o inclui `interacoes.html`.
- `python tools/check_catalog_preservation.py`: 573 verifica??es, zero falhas; resultado `REVIEW` por 13 diverg?ncias de revis?o em fontes e artes de jogo existentes no workspace compartilhado. Nenhuma diverg?ncia aponta para os arquivos deste cat?logo.

N?o rodei Ren?Py nem fiz playthrough; as capturas permanecem evid?ncias de estados espec?ficos conforme seus manifestos de origem.
