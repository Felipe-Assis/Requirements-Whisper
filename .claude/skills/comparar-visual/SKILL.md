---
name: comparar-visual
description: Use quando uma mudança visual do jogo (câmera, transição, desfoque, animação, enquadramento) precisar de variantes capturadas, olhadas e comparadas numa página HTML antes de o dono decidir.
---

# Comparar variantes visuais

Modelo pronto: `game/tests/camera25d_demo.rpy`, `tools/camera25d/capturar.py`,
`tools/camera25d/montar_html.py` e `docs/camera25d/`. Para outro efeito, copie e adapte.

## Passos

1. **Variantes.** Uma lista única em `game/tests/` (como `CAM25_VARIANTES`), com id de uma letra,
   nome e ajustes. Inclua a referência sem efeito e o que o jogo já faz hoje.
2. **Cena de demonstração.** A mesma sequência para todas, sem mudar cena da história.
3. **Captura.** Num worktree ou cópia: `python tools/camera25d/capturar.py`
   (`--variantes e` para uma só, `--demo` para ver no jogo, `--manter` para guardar os quadros).
   Precisa de Pillow, e a pasta de `--temp` (padrão no X:) tem de existir.
4. **Olhar.** Abra as fotos e a animação de cada variante. O detector de borda não vê cabeça
   cortada, perda de nitidez nem movimento estranho.
5. **Iterar.** Mude um ajuste, recapture e olhe de novo.
6. **Registrar.** Em `processo.md`, registre o que foi tentado, o que falhou e por quê. Em `manifest.json`,
   o campo `observacoes` (a recaptura o mantém; reveja se o ajuste mudou) e `recomendada`.
7. **Página.** `python tools/camera25d/montar_html.py` gera `comparacao.html`. Prós, contras, o
   deslize medido e a lista do que não foi verificado estão no próprio script.
8. **Entregar.** Diga qual variante você recomenda, como opinião, e o que ficou sem verificar. A
   escolha é do dono.

## Ao adaptar

- `FOTOS` em `capturar.py` são números de quadro ligados às falas da demonstração (`fala(n)`).
  Mudou a sequência, mude os números.
- O gravador usa relógio próprio (um passo de 1/fps por foto) e `RENPY_HIGHDPI=1`, para sair em
  1920x1080 independentemente da máquina.
- A captura abre o jogo na frente do usuário e leva minutos, parecendo travado. Avise antes.
- Clique ou tecla durante a gravação avança a fala. Use uma tela com `key ... NullAction()` (como
  `camadas_trava`). `modal True` não serve: a `pause` nunca termina. Confira o número de quadros.
- A placa magenta atrás do fundo e `tem_borda_vazia` acusam cenário faltando. Confirme com um caso
  que falha de propósito.
- A animação da página é reduzida (960x540, WebP com perdas). Julgue nitidez pelas fotos ou no jogo.
