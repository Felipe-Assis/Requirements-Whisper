---
name: camera-25d
description: Use ao colocar a câmera 2.5D (paralaxe entre fundo e personagens, cam25_foco/cam25_sai) numa cena da história, ou ao revisar uma cena que a usa. Não serve para o zoom 2D (cam_foco).
---

# Câmera 2.5D numa cena

Código: `game/ui/styles/camera25d.rpy`. Medidas e histórico: `docs/camera25d/processo.md`.

## Funções

```
cam25_foco(x=0.5, y=0.3, z=1.10, t=1.4, prof=1200.0, desfoque=2.0)
cam25_sai(t=1.0)
```

- `x`, `y`: ponto mirado, em frações da tela. `z`: ampliação dos personagens.
- `t`: duração em segundos. `prof`: distância do fundo. `desfoque`: desfoque do fundo.
- Os padrões são a variante E. O 2º argumento posicional é `y`; os demais ajustes, passe por nome.

```renpy
scene bg escritorio_interior_tarde
show developer_requirements neutral at left_zoom
$ cam25_foco(0.2)     # aproxima de quem está à esquerda
developer_requirements "..."
$ cam25_foco(0.8)     # desliza para a direita
developer_ai "..."
$ cam25_sai()
```

## Abrir

- Mostre o fundo antes: ele precisa ser de tela cheia e ter a tag `bg`. Sem `bg` na tela, a câmera
  anda mas o fundo não ganha profundidade.
- `cam25_foco` reaproveita o fundo que está na tela. Fundo com `at` próprio fica como está: a câmera
  aproxima, mas sem paralaxe nem desfoque.
- Não declare profundidade na cena (`scene bg ... at ...`): o fundo encolhe e sobra borda.

## Fechar

- Todo `cam25_foco` termina em `cam25_sai()` na mesma cena. Chamar `cam25_sai` sem foco não faz nada.
- Saia antes de mostrar artefato (`artefato_tela` fica na mesma camada) e antes de trocar de fundo:
  o fundo novo não recebe a profundidade sozinho.
- Feche cada câmera com a própria função (`cam25_sai` aqui, `cam_reset` no zoom 2D). Trocar sem
  fechar não deixa resíduo, mas dá um corte seco até o neutro.

## Limites

- A câmera anda no máximo `0.5 * (1 - 1/z)` da tela para cada lado; a função corta o excesso.
  Use `z` maior que 1; perto de 1 quase não há deslize.
- Valores fortes (`z` 1,30, `prof` 2500) tiraram quem ouve do quadro e fizeram os personagens
  parecerem escorregar.
- Testado só com dois personagens, no escritório. Três personagens, outros fundos, web, celular e
  tela sem a caixa de fala não foram testados. Objeto de cenário fora do `bg` se move com os
  personagens, salvo se a tag estiver em `CAM25_NO_FUNDO`.
- "Movimento dos personagens: não" desliga a câmera; "Transições: desligadas" a leva direto ao
  destino. A função já cuida disso, a cena não precisa testar.

## Verificação

Com o Python do SDK, num worktree ou cópia (o SDK grava em `game/saves`):

```
<sdk>\lib\py3-windows-x86_64\python.exe <sdk>\renpy.py <projeto> lint
<sdk>\lib\py3-windows-x86_64\python.exe <sdk>\renpy.py <projeto> test camera25d --savedir <pasta temporária>
powershell -File game/tests/autopiloto.ps1
```

`test camera25d` cobre as funções (preferências, saída, save, rollback) com uma cena própria, não a
sua. Olhe a cena no jogo: bordas, cabeças, quem ouve e os pés.
