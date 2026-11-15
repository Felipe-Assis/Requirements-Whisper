# Avisos do HUD sob telas modais (antes e depois)

Capturas do motor (Ren'Py 8.5.3, 1920x1080, reduzidas para 1440x810 em JPEG), partida real, pela suíte opt-in `game/tests/objetos_sala_modal_capturas.rpy`, em texto normal e maior (`_maior`). Não são aprovação humana de qualidade visual.

- `antes_*`: `16cf1f6` (merge da `main` em `08278a2`, R28, com o checkpoint R30 `02ae497`), sem esta correção.
- `depois_*`: com a correção.

No antes, os cartões "Na mochila" (zorder 150) ficam sobre o título e os campos do currículo, do portal e do convite. No depois, eles esperam enquanto a tela modal está aberta (`depois_curriculo`, `depois_portal_*`, `depois_convite`, `depois_guia_passo`) e voltam ao fechá-la, na mesma ordem e abaixo do botão "Objetos desta sala" (`depois_sala_depois_do_portal`, com a garrafa ainda em voo).

A fila não é consumida nem descartada enquanto espera, **na mesma sessão** (sem teto, mesmo com mais de oito avisos); carregar um save limpa os avisos e não reemite os antigos, preservando itens e contatos. O tempo de cada aviso recomeça quando a coluna volta (mesmo comportamento das telas que já os pausavam). Mapa e interior continuam abrigando os avisos.

## Sequência longa de avisos com imagem (10 itens com voo)

Medição no motor (`game/tests/hud_modal_voos.rpy`, opt-in), texto normal e maior; `antes_voos10_*` é o código de `be817cd` e `depois_voos10_*` o de `fix2`. Resultado:

| | antes | depois |
|---|---|---|
| Atraso de entrada fixado ao enfileirar (s) | 0 a 3,6 (cresce com a fila) | 0, 0,4 e 0,8 (máx. 0,8) |
| Espera do cartão antes de aparecer (s) | 0,9 a 4,5 | 0,9 a 1,7 |
| Drenagem total dos 10 (s) | 24,8 | 20,0 |
| Ordem | 1 a 10 | 1 a 10 |
| Leitura de cada cartão (s) | ~3,4 a 4,6 (algumas amostras ~2) | igual |

O atraso de voo era fixado pelo número de voos pendentes ao enfileirar e podia já estar velho quando o cartão entrava; agora o escalonamento de 0,4 s vale só entre os cartões que aparecem juntos. As amostras de ~2 s de leitura aparecem antes e depois (podem ser artefato da estimativa); não foram alteradas.
