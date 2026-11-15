# Avisos do HUD sob telas modais (antes e depois)

Capturas do motor (Ren'Py 8.5.3, 1920x1080, reduzidas para 1440x810 em JPEG), partida real, pela suíte opt-in `game/tests/objetos_sala_modal_capturas.rpy`, em texto normal e maior (`_maior`). Não são aprovação humana de qualidade visual.

- `antes_*`: `16cf1f6` (merge da `main` em `08278a2`, R28, com o checkpoint R30 `02ae497`), sem esta correção.
- `depois_*`: com a correção.

No antes, os cartões "Na mochila" (zorder 150) ficam sobre o título e os campos do currículo, do portal e do convite. No depois, eles esperam enquanto a tela modal está aberta (`depois_curriculo`, `depois_portal_*`, `depois_convite`, `depois_guia_passo`) e voltam ao fechá-la, na mesma ordem e abaixo do botão "Objetos desta sala" (`depois_sala_depois_do_portal`, com a garrafa ainda em voo).

A fila não é consumida nem descartada enquanto espera, **na mesma sessão** (sem teto, mesmo com mais de oito avisos); carregar um save limpa os avisos e não reemite os antigos, preservando itens e contatos. O tempo de cada aviso recomeça quando a coluna volta (mesmo comportamento das telas que já os pausavam). Mapa e interior continuam abrigando os avisos.
