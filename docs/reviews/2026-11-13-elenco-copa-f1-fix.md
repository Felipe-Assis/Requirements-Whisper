# Correção F1 — colega de República no jantar

13/11/2026 · Ren'Py 8.5.3.26051504 · pasta canônica, HEAD `619e2be` + árvore de trabalho. Sem commit, sem HTML.
Origem: achado F1 de [`2026-11-13-elenco-copa-final.md`](2026-11-13-elenco-copa-final.md). F2 (fundo molhado da Copa) vai para arte e integrador do futebol; F3 (cabelo de Renato na CG) é preferência e não foi tocado.

## Decisão

`hide npc_roommate` logo na primeira fala deixava o colega falando sem sprite e sem retrato em 4 falas do `preparar`; as falas dele no `retorno` e na `continuidade` já tinham o mesmo problema (sem `show` em lugar nenhum), então a correção cobre os três estágios.

Escolhi **sprite de corpo inteiro num transform de apoio próprio**, sem arte nova e sem retrato local:

- O sprite é o `npc_roommate neutral` que a cena já usava. O retrato na caixa só existe para as 7 pessoas dos favores; o colega não ganha retrato, então nenhuma fala de Lia, Guto ou narração herda retrato dele.
- `favor_colega_cozinha` (xpos 930, ypos 960, zoom 0,5; mesma escala e mesma linha dos pés de Lia e Guto) fica no vão livre do piso entre os dois. Foi declarado no próprio `05_jantar.rpy`, então **não houve módulo compartilhado e nada em `sprite_transforms.rpy`, `favores_mundo.rpy` ou Copa**.
- Geometria medida sobre os PNGs reais (alfa ≥128, as 6 poses de Lia e as 6 de Guto, nas duas roupas): o colega ocupa x 816–1044; a borda direita mais larga de Lia é 754 (folga de 62 px) e a borda esquerda mais larga de Guto é 1098 (folga de 54 px). Nenhuma pose se cobre, e o colega está de pé no piso, não sobre a mesa.
- Guto continua sendo Guto; o colega nunca usa a tag dele.

Onde o colega aparece:

| Estágio | Quando |
|---|---|
| `preparar` | em cena desde a primeira fala, junto de Lia e Guto; sai antes da CG e volta depois dela; fica durante as falas do prato, dos turnos e das partes e na fala final; sai no fim (`hide`), inclusive na recusa |
| `retorno` | entra na primeira fala dele ("Opa. A sobrevivente." ou "O segundo grupo veio…") e fica até o fim |
| `continuidade` | entra em "A minha voltou limpa…" ou "Antes de outra…" |

Lia e Guto continuam saindo de cena no trecho em que "se sentam" (falas 71–75 do arquivo); o colega, que fica limpando, permanece em pé. Nessas falas de Lia/Guto sentados a caixa continua mostrando o retrato deles, como antes da correção (comportamento da integração dos sete, derivado do código, não capturado).

## Delta e hashes

| Arquivo | SHA-256 |
|---|---|
| `game/story/favores/05_jantar.rpy` antes (= lista seletiva dos sete) | `a3291b5ddfbfdddba2858f8a43e7a836c4198d1b39f3a9ad944b1d2ebdfb3d5d` |
| `game/story/favores/05_jantar.rpy` depois | `f5a33eac5147eb7f500909e58302987aa45ca15434e48bad7b41c31cbf7016e6` |
| `game/tests/colega_jantar.rpy` (novo) | `7ec3271bb3beef3346d468b6afcc3007ddc68686ba2471e57abcbd2c439bfdce` |
| `docs/reviews/2026-11-13-elenco-copa-f1-fix.patch` | delta exato (+1 transform, 1 `hide` removido, 7 `show`, 1 `hide`); o arquivo "antes" foi reconstruído e confere com o hash acima |
| `docs/reviews/2026-11-13-elenco-copa-f1-fix-captura.jpg` | `abbf77784e1c1dc65a17b85c5d58fea2bc40e5c54545c0309c0699356b378989` |

`lista-seletiva-integracao.json` e `snapshot-integracao-final.json` dos sete registram o hash antigo do `05_jantar.rpy`; ficam como histórico e este documento os supera para esse arquivo. Não os editei.

Diff total de `05_jantar.rpy` contra o HEAD (inclui a integração dos sete): 52 inserções, 1 remoção. Regras, custos, escolhas, itens e retornos não mudaram; só imagens e o transform.

## Resultados no SDK

Janela curta usada só por mim (14h29–14h50), sem outros processos Ren'Py. Saves, capturas e logs no X, numa pasta própria; os saves retidos da Copa não foram tocados.

| Verificação | Resultado |
|---|---|
| Lint | limpo: 6.352 blocos, 384 menus, 563 imagens, 134 telas (iguais ao baseline anterior) |
| `colega_jantar` (nova) | **12 casos / 70 asserções, aprovados** |
| `corpos_favores` | 62 casos / 308 asserções, aprovados (igual ao baseline) |
| `corpos_favores_isolamento` | 11 / 36, aprovados |
| `avatares_favores` | 16 / 79, aprovados |
| `favores_historias` | 13 / 34, aprovados |
| CPU (`unittest`: campeonato, favores, integração, portas, avisos, corpos) | 89 OK |
| Mutação | com o arquivo revertido ao comportamento antigo (hide na primeira fala, sem reexibir após a CG) os 8 casos de `preparar` falharam e os de `retorno`/`continuidade` seguiram passando (a mutação só tocou `preparar`); arquivo restaurado e hash conferido antes da rodada final |

A suíte `colega_jantar` percorre a cena real em texto normal e ampliado: abertura (colega sozinho e depois com Lia e Guto), **recusa** (custos de hora e energia inalterados, nada sobra em cena), **prato**, **turnos**, **partes** (com `Rollback` entre a fala de Guto e a do colega), fala final com Lia e Guto fora de cena, devolução da panela, **retorno** com panela emprestada e **continuidade** com panela devolvida. Em cada fala do colega afirma: sprite na tela, transform próprio, tag de fala `npc_roommate`, sem retrato herdado e sem CG; durante a CG, nenhum dos três em cena; no fim, nenhum vazamento. Não cobre a roupa alternativa do colega (não existe) nem as combinações de `panela`/`cardapio` fora das listadas.

## Captura selecionada

`2026-11-13-elenco-copa-f1-fix-captura.jpg` (cópia reduzida de `colega_turnos.png`): o colega bocejando, de pijama, entre Lia e Guto, com a fala "Eu fico para limpar e guardar as cadeiras". Sem sobreposição, pés na mesma linha, mesa e pia livres. Também inspecionei `colega_retorno_maior.png` (texto ampliado, roupas alternativas de Lia e Guto): o rosto e o gesto dos três ficam acima da caixa; a caixa maior cobre mais as pernas, como no resto do jogo. As 18 capturas originais (normal e ampliada) ficam em `X:/dev-tmp/requirements-whisper/jantar-colega-13nov/capturas/motor/`, junto com os logs em `…/sdk/`.

## Limites e pendências

- Sem áudio (driver dummy), sem Web, sem campanha completa; o estado de entrada é controlado, como nas outras suítes de favores.
- O aviso de "Conquista · Marco" que aparece no canto das capturas vem do estado do teste, não da correção.
- `traceback.txt` na pasta de logs é da rodada de mutação (falha esperada, linha 81 do teste), não da final.
- Não removi `.rpyc` nem outros arquivos do projeto. Capturas de regressão e de mutação e meus saves (8 MB) foram apagados do X; permanecem 66 MB de capturas e logs úteis para revisão (C: não foi usado para temporários).
- SDK liberado de volta ao coordenador: nenhum processo meu em execução.
- Para o commit: `game/story/favores/05_jantar.rpy` (já na lista dos sete, hash novo), `game/tests/colega_jantar.rpy`, o `.patch`, o `.jpg` e este documento.
