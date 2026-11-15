# "Objetos desta sala" e portas sob telas modais (antes e depois)

Capturas do motor (Ren'Py 8.5.3, 1920x1080, reduzidas para 1440x810 em JPEG) da partida real, pela suíte opt-in `game/tests/objetos_sala_modal_capturas.rpy`. Texto normal e maior (`_maior`). Não são aprovação humana de qualidade visual.

- `antes_*`: `main` em `06d6d1a`, sem a correção.
- `depois_*`: com a correção (`f780350`).

| Estado | Arquivos |
|---|---|
| Currículo | `antes_curriculo`, `depois_curriculo` |
| Portal: lista, comparar, detalhe, confirmação | `*_portal_lista`, `*_portal_comparar`, `*_portal_detalhe`, `*_portal_confirmacao` |
| Convite e guia | `*_convite`, `*_guia_passo` |
| Trajeto inicial (cartão de texto) | `*_trajeto_cartao` |

No antes, o botão "Objetos desta sala" aparece sobre o título do currículo, do portal e do convite (`antes_curriculo`, `antes_portal_detalhe_maior`). No depois ele some enquanto a tela modal está aberta e volta ao fechá-la (coberto por teste, não por captura). No trajeto inicial o botão não aparecia na `main`; o teste cobre esse estado mesmo assim.

Os cartões "Na mochila" no canto esquerdo são avisos temporários do HUD (`hud_faixa`); existem antes e depois e não fazem parte desta correção.
