# Changelog do guia visual

Branch `guia-visual`, criada de `evolucao-total` em `b994f1ae`.

- Nova página `docs/catalogo/novidades.html` ("O que há de novo"), gerada por `tools/guia/novidades.py` a partir de
  `novidades.json`, do git, dos changelogs e das pastas de entrega. O `guia.html` ganhou o atalho no menu e na capa.
- Depois de cada junção: `python tools/guia/novidades.py`. Cena nova entra em `novidades.json`; arte nova, commits,
  verificações e pendências entram sozinhos. Uma pendência sai quando existe o changelog com o nome indicado no JSON.
- Arquivos compartilhados: `tools/guia/montar.py` (atalho), `tools/guia/LEIA-ME.md`, `docs/catalogo/guia.html`.

## Sem verificar

- A tabela da fase 2 da cidade viva só aparece depois que ela for commitada na branch dela.
- As gravações são links para os arquivos em X:, que somem quando as pastas de entrega forem apagadas.
- As cenas novas ainda não entraram nos capítulos do guia antigo, só na página nova.
- Navegadores além do Edge e tela de celular de verdade.
