# Câmera 2.5D: o que foi testado e como repetir

Teste de 22/12/2026, descrito em `docs/superpowers/specs/2026-12-22-camera-25d-design.md`.
Nenhuma cena da história usa esta câmera ainda.

**Resultado:** com a arte atual dá para ter profundidade sem recortar nada. A variante E é a
recomendada: aproxima 10%, põe o fundo a 1200 de distância e o desfoca de leve.

## Como funciona

O fundo vai para longe (`zpos` negativo) e o `zzoom` devolve o tamanho dele. Os personagens ficam
no plano da tela. Quando a câmera anda, o fundo se move menos que eles. Com a câmera no centro, o
quadro é igual ao da cena 2D.

```renpy
scene bg escritorio_interior_tarde
show developer_requirements neutral at left_zoom
$ cam25_foco(0.2)     # aproxima de quem está à esquerda
developer_requirements "..."
$ cam25_foco(0.8)     # desliza para a direita
developer_ai "..."
$ cam25_sai()         # obrigatório na mesma cena, antes de artefato
```

O código está em `game/ui/styles/camera25d.rpy`. Os valores padrão de `cam25_foco` são os da E.

**Limite de borda.** Com o fundo do tamanho da tela, a câmera só pode andar
`metade da tela × (1 − 1/z)` para cada lado, em qualquer profundidade. A função corta o
deslocamento nesse limite. Por isso, sem aproximar não há deslize.

## Variantes

| | Ampliação | Fundo | Tempo | Desfoque | Diferença entre personagem e fundo no deslize |
|---|---|---|---|---|---|
| A estático | – | – | – | – | 0 |
| B zoom 2D atual (`cam_foco`) | 1,04 | – | 0,8 s | – | 0 |
| C sutil | 1,06 | 600 | 1,2 s | – | 39 px |
| D forte | 1,30 | 2500 | 1,0 s | – | 416 px |
| **E escolhida** | 1,10 | 1200 | 1,4 s | 2 | 99 px |

A última coluna foi calculada pela geometria da câmera, em 1920 px, de um personagem ao outro.
As observações de cada uma estão em `manifest.json`.

## O que foi tentado, em ordem

1. **Profundidade declarada na cena (`scene bg ... at fundo25`).** O fundo encolheu quando a
   câmera ligou e sobrou borda em volta (`falha-1-zzoom.webp`; o magenta é uma placa de teste atrás
   do cenário). Pelo código do motor, o `zzoom` é calculado ao desenhar o fundo e depende de a
   perspectiva já estar ligada; o desenho antigo ficou guardado. Agora `cam25_foco` mostra o fundo
   de novo junto com a câmera, e a cena não declara nada.
2. **Saída.** Pelo mesmo motivo, o fundo volta ao plano da tela primeiro e a perspectiva sai 0,1 s
   depois. A imagem não muda nesse intervalo, então não há salto.
3. **Primeira captura.** Saiu em 2880x1620, pela escala do Windows, e levava mais de 1 s por quadro.
   Com `RENPY_HIGHDPI=1` e PNG sem compressão, sai em 1920x1080 e as cinco variantes levam uns 3 min.
4. **E com ampliação 1,14 e desfoque 4.** Quem ouvia ficava cortado demais, e o desfoque
   apagava o traço do desenho e parecia filtro de foto.
5. **E com 1,10 e desfoque 2.** Quem ouve segue no quadro e o fundo recua sem perder o desenho.
   Ficou esta.

## O que foi conferido

- **Bordas:** nenhuma borda vazia nos 705 quadros. O detector acusa a falha 1, então funciona.
- **Cabeças:** inteiras nas fotos vistas das variantes C, D e E. A mira padrão é a altura dos rostos.
- **Nitidez:** os personagens não perdem, porque a arte é maior que o tamanho mostrado. O fundo já é
  ampliado 1,25 vez na cena normal; a câmera soma cerca de 5% na E e 8% na D, sem perda visível.
- **Pés:** a caixa de fala cobre os pés e o piso, e isso esconde o deslize. Numa fala sem caixa ou com
  a interface escondida, o escorregão pode aparecer. Esse caso não foi testado.
- **Continuidade:** sem salto quando o desfoque ou a perspectiva liga e desliga.
- **Preferências e saída** (`game/tests/camera25d.rpy`, 32 execuções com os parâmetros), comparando fotos byte a byte:
  - Movimento "não": igual à cena sem câmera em todas as falas.
  - Transições desligadas: a câmera vai direto ao destino, sem animação.
  - Depois de `cam25_sai`, a cena, o artefato, a câmera 2D e a cena seguinte ficam iguais aos de quem
    nunca usou a 2.5D.
  - Rollback e save com a câmera ativa voltam ao enquadramento certo.
- **Rollback no teste:** a primeira versão falhou, e falhou igual com a câmera desligada. O rollback
  não para na primeira fala depois do `Jump` do teste. O teste ganhou uma fala antes; não era a câmera.

## Correções depois da revisão independente

Cada uma ganhou um teste que falhou no código anterior.

1. **Fundo refeito pelo nome.** `cam25_foco` e `cam25_sai` mostravam o fundo de novo só pelo nome, e
   cenas que usam `what=` ou `scene expression ... as bg` ficariam com outra imagem ou sem nenhuma.
   Agora o próprio fundo que está na tela é reaproveitado.
2. **Fundo mais alto que a tela.** Apareceu ao testar o item 1: `cenario_cobrir` gera 1920x1280 preso ao
   topo, e a câmera o centralizava, com um pulo de 100 px. O fundo agora vai dentro de uma caixa do
   tamanho da tela, na posição em que a cena o desenhou.
3. **Clique rápido depois de `cam25_sai` e `cam_foco` em seguida.** A perspectiva e a profundidade ficavam
   presas. Agora `cam_foco` corta a câmera 2.5D antes de começar.
4. **Câmeras misturadas.** `cam_foco` seguido de `cam25_sai`, ou `cam25_foco` seguido de `cam_reset`,
   deixava zoom preso. Até a ordem correta `cam_foco`, `cam_reset`, `cam25_foco`, `cam25_sai` deixava
   resíduo. O jogo guarda qual câmera foi usada por último e cada saída desfaz a câmera certa. Oito
   ordens foram testadas, com e sem espera entre os cliques, e todas terminam no quadro neutro.
5. **Testes que só passavam em conjunto.** `rollback` e `save_com_camera_ativa` agora tiram a própria foto
   de referência e rodam sozinhos: `test camera25d::rollback`.

## Limites

- Só vale para fundo com a tag `bg`. Fundo com `at` próprio (como em `st_10_almoco`) fica como está: a
  câmera aproxima, mas sem paralaxe nem desfoque.
- Saia da câmera antes de trocar o fundo da cena.
- Objetos do cenário fora do `bg` ficam no plano dos personagens e se moveriam com eles.
- Trocar entre esta câmera e `cam_foco` sem sair da anterior funciona, mas com um corte seco para o neutro.
- Personagens em profundidades diferentes ficaram de fora: as reações (emotes) são posicionadas no
  plano da tela e poderiam desalinhar. Não testado.
- Três personagens, inclinação da câmera, versão web e celular não foram testados.

## Como repetir

Num worktree ou cópia, porque o SDK grava em `game/saves`:

```
python tools/camera25d/capturar.py                 # tudo; refaz animações, fotos e manifesto
python tools/camera25d/capturar.py --variantes e   # só uma
python tools/camera25d/capturar.py --demo          # abre o jogo; "Iniciar" leva à demonstração
```

Os ajustes ficam em `CAM25_VARIANTES`, em `game/tests/camera25d_demo.rpy`. O relógio do jogo anda
1/15 s por foto, então o resultado não depende da velocidade da máquina. As observações do manifesto
são mantidas na recaptura; reveja-as se mudar um ajuste.

Testes: `python.exe renpy.py <projeto> test camera25d --savedir <pasta temporária>`, com o Python do SDK.

## Página de comparação e skills

`comparacao.html` abre com duplo clique e não usa rede; precisa dos `.webp` da mesma pasta. Tem a
escolha lado a lado, uma seção por variante, a tabela, a recomendação e um campo para copiar a
avaliação. Para refazer, depois de recapturar ou editar o manifesto:

```
python tools/camera25d/montar_html.py
```

Prós, contras, o deslize medido e o que não foi verificado são escritos à mão no script. Se os
ajustes de uma variante mudarem, o script avisa e a página marca o texto como desatualizado.

Skills do projeto:

- `.claude/skills/camera-25d/`: como usar a câmera numa cena.
- `.claude/skills/comparar-visual/`: como capturar variantes, registrar e montar a comparação; serve
  para outros efeitos.
