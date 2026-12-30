# Frente 2G, primeira parte: Frescobol, Xô, Pombo! e o menu Joguinhos

Modelo Claude Opus 5.6, esforço high, configurados pelo Orca (`ctx_22c262a4acd2`). Branch `evo/2g`, seis commits locais, sem push.

| SHA | O que entrou |
|---|---|
| `096f5c7c` | Regras, desenhos, sons e `tools/joguinhos/` |
| `ada67d13` | Menu único e tabela por rota e semana (C15) |
| `6cd52ef6` | Frescobol (C17) |
| `1d393610` | Xô, Pombo! e a suíte `evo_jogos` |
| `c8aebb30` | Cabe Mais Um no menu |
| `f3ded9d9` | Captura de teste falha se a partida estiver em pausa |

## Provas
| Prova | Resultado |
|---|---|
| `evo_jogos` | 13 casos, 54 verificações, tudo passou: regras e limites, tabela, convite, teclado, dois dedos, ouvir as colunas, save no meio e no fim, pausa do trabalho, dupla com a Joice |
| Python × JavaScript | 1200 partidas, 6.752.395 passos, nenhuma diferente. Maior diferença numérica 1,08e-09. `comparacao-js-python.md`; scripts em `comparador/` |
| `dispositivos` | 10 casos, 33 verificações, passou |
| `celular_feedback` | 9 casos, 49 verificações, passou |
| Lint | Limpo |
| Tempo por quadro | Média de 0,70 a 1,28 ms; 99% abaixo de 4,2 ms; pior de 53 a 63 ms. `tempo.txt`. Mede só o Python, sem a placa de vídeo |
| Capturas | `lado-a-lado-*.jpg`, `texto-maior.jpg`, `movimento-desligado.jpg` e os originais em `renpy/` |

`dispositivos` e `celular_feedback` rodaram só depois da mudança. Como nada falhou, não rodei a versão anterior.

## Defeitos achados e corrigidos
- O motor bloqueia eventos de dedo por padrão, então dois dedos não funcionariam. Liguei os eventos; o caso `dois_dedos` passa.
- Numa rodada de capturas a janela perdeu o foco, o jogo pausou e as fotos saíram da tela de pausa, com a suíte passando. Agora a captura falha nesse caso. Refiz e olhei todas as de partida.

## Decisões
- A tela do Cabe Mais Um não existia no Git. Foi feita aqui a partir do protótipo aprovado, com as mesmas regras e os mesmos cinco níveis. É mais do que "ícone e encaixe".
- As falas "No próximo encontro" do protótipo (`DEPOIS`, `jogos11.js:203`) são de história e ficaram de fora. A frente das cenas deve usá-las.

## Encaixes para as outras frentes
- Convite aceito: `$ jogos_tem.add("frescobol")` (ou `"louca"`, `"pombo"`).
- Ícone do celular (2A): `call joguinhos_abrir from celular_joguinhos`.
- Pausa do trabalho: `call joguinhos_abrir(pausa=True) from ...`. Se `_return` vier preenchido, a pausa foi gasta, inclusive ao sair no meio. Pontos de entrada, em `game/story/intermissoes/`: `saude/comum.rpy:704,714`; `startup/s01.rpy:35,51,69`; `corporativo/s04.rpy:201`, `s05.rpy:263`, `s06.rpy:317`, `s07.rpy:146`, `s08.rpy:131`. Confira as linhas depois do merge.
- Partida dentro de conversa: `call jogos_partida("frescobol", "joice") from ...`. A conversa segue igual com qualquer resultado.
- Epílogo (`scripts/mechanics/epilogo_vivo.rpy:377`): `$ jogos_epilogo = True` antes de abrir a tabela.
- Cenas: `jogos_ponto_de("co_qualidade", "pombo")` lê o número da pessoa; `$ jogos_segredo = True` quando o apelido for revelado; `$ jogos_fixar_revanche()` para a volta do Léo.

## Textos para tradução
`textos-novos.md`: 538 textos dos cinco arquivos, 4 já traduzidos.

## Pendências
- Não testei em celular de verdade nem no build web. O toque foi testado com eventos simulados.
- O pior quadro (cerca de 60 ms) não foi investigado; suponho que seja o primeiro carregamento das imagens.
- `CHANGELOG.md` e `APRENDIZADOS.md` estão fora dos arquivos reservados; não mexi.

## Limpeza
Apaguei as duas cópias que criei hoje em `evolucao\2g\jogo`. Sobraram em `X:\dev-tmp\requirements-whisper\evolucao\2g` cerca de 2,2 GB de 29/12 (`projeto`, `sonda`, `regras`, `pag` e arquivos soltos, como `ruins.json` e `lista.z`). São da sessão anterior desta frente e não há registro meu de tê-los criado, por isso não apaguei. As fontes do jogo em `projeto` são versões antigas do que está no Git, e o comparador já foi copiado para `provas\2g\comparador`. A coordenação pode autorizar a exclusão.
