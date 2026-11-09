# Contatos completos e texto maior

Data: 2026-11-09. Fontes: `game/scripts/mechanics/contacts_screen.rpy` e suíte opt-in `game/tests/contatos_completos.rpy`.

## Antes e depois

Com Joice, Saúde tem 11 contatos e as demais rotas têm 7. A grade antiga não tinha viewport: o painel de Saúde ultrapassava as bordas superior e inferior da tela, embora os textos ainda coubessem por pouco. As seis capturas de `contatos-antes` também mostraram que normal e maior geravam os mesmos bytes nas três rotas; a tela não usava o ajuste de tamanho.

A tela agora filtra os contatos conhecidos antes de montar a grade, respeita o texto maior e limita a rolagem aos cartões. Fechar, descrição e instruções permanecem fora dessa área. O grid mantém Bia e Joice lado a lado, eliminando o vão observado na quebra automática do hbox. Cada cartão tem um ID `contato_<cid>` para foco e teste. A ação de abrir o chat continua usando `Call`, e o retorno volta à mesma cena.

## Verificação

SDK Ren’Py 8.5.3, ciclo `contatos-final`: **9 casos, 48 asserções e 19 hooks aprovados**. O lote cobre:

- Seis combinações de rota e tamanho de texto, com todos os contatos liberados. Entrada por `call screen`, fechamento real pelo botão e retorno à mesma fala.
- Três percursos por teclado: PgDn alcança o fim da grade, o foco vai para o ID de Joice, Enter abre seu chat e Esc retorna à cena.
- Reabertura com somente Joice conhecida: o cartão dela existe, os IDs dos demais contatos estão ausentes da árvore e Esc fecha a lista.

A primeira rodada teve 8 casos aprovados e um timeout no fechamento por foco da fixture. O fechamento das capturas passou a usar clique no ID existente; os três casos específicos de teclado foram mantidos e reforçados para alcançar o último contato. A rodada intermediária passou em 9 casos/39 asserções; o lote final acrescentou a comprovação dos contatos filtrados.

Log externo: `X:/dev-tmp/requirements-whisper/continuidade-qa/contatos_completos-contatos-final.stdout.txt`. Capturas: subpasta `capturas/contatos-final/` da mesma pasta de QA. A rodada final usou `RENPY_PATH_TO_SAVES` em `contatos-final-profile`, no X:, além do savedir isolado. O SDK foi liberado ao coordenador após a conclusão.

## Capturas inspecionadas

Foram abertas individualmente as seis grades cheias em normal/maior, o fim de Saúde em fonte maior e a lista de Startup com somente Joice. Os cinco itens abaixo foram encaminhados ao HTML; a imagem do topo de Saúde não mostra os 11 contatos simultaneamente.

| Arquivo em `capturas/contatos-final/` | SHA-256 |
| --- | --- |
| `contatos_completos_saude_maior.png` | `b36d44d1664ccabac796a6dc76c4f66f7f4031aa5fdbdc34e298c713a4e3d4f7` |
| `contatos_completos_startup_maior.png` | `69408b0c280af451294322ab92d727e5b488c4e424cd13b772863887df24b6a2` |
| `contatos_completos_corporativo_maior.png` | `64b29f0647e0f3715155300c883adb60b8995fb8d9634831fca5b3fd8ec81059` |
| `contatos_so_joice_startup_maior.png` | `210313bbf42689aefec08623bf739684107f0a1178de5e1c13240a47d2cb7d36` |
| `contatos_fim_saude_maior.png` | `0f922024e0764779f6f5fa38c23e38ea2860342494f2b3160c2c0c3f7988421f` |

Limites: são fixtures de interface, não uma campanha completa. O frame de uma lista curta ainda conserva espaço residual; isso não representa cartões de desconhecidos. As capturas não comprovam todas as combinações de disponibilidade, idioma ou estado de amizade. Não houve mudança no backend nem envio de mensagem externa nesses testes.
