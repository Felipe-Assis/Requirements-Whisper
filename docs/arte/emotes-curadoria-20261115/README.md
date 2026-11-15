# Curadoria de emotes — 15/11/2026

O registro passou de 41 para 55 momentos, escolhidos por fala e personagem visível. A frequência anterior era baixa porque a lista editorial tinha poucos pontos; não há detecção por pontuação. A nova curadoria inclui encontros de tempo livre nas três rotas. Os 15 tipos e seus arquivos existentes foram preservados. A fonte reproduzível é `tools/curadoria_emotes_20261115.json`.

Contagem por rota (cenas compartilhadas contadas à parte):

| Grupo | Antes | Depois | Tipos depois (quantidade) |
|---|---:|---:|---|
| Saúde | 12 | 16 | cansaço 3, confusão 1, constrangimento 2, dúvida 1, frustração 1, ideia 3, preocupação 2, reflexão 1, riso 1, surpresa 1 |
| Startup | 8 | 13 | afeto 2, alegria 1, alívio 1, confusão 1, constrangimento 1, ideia 1, reflexão 2, riso 2, surpresa 2 |
| Corporativo | 7 | 12 | afeto 1, alívio 1, constrangimento 3, determinação 1, frustração 1, ideia 1, preocupação 2, reflexão 1, riso 1 |
| Compartilhado | 14 | 14 | afeto 1, alegria 2, constrangimento 3, frustração 1, ideia 2, lembrança 1, reflexão 1, riso 2, surpresa 1 |

As imagens `emotes_*` foram capturadas pelo SDK 8.5.3 em cenas de teste, nas três rotas e com texto normal e maior. A comparação de câmera usa zoom 1,2; o manifesto registra erro máximo de 0,4 pixel na borda do emote. As capturas demonstram posicionamento nos cenários de teste, não validam cada pose ou toda combinação de HUD por percepção humana. A arte de Otávio e Edson pode mudar após esta captura; não houve alteração de PNG nem recalibração de âncoras.

`python -m unittest tools.test_emotes`: 5 testes aprovados. No SDK, `inspecao_emotes::tres_personagens`: 6 casos aprovados; `inspecao_camera::quatro_capturas`: aprovado. A suíte `emotes_personagens` teve 26 casos aprovados e um timeout em `n2_load_atravessando_troca_de_pessoa`; isso impede declarar a regressão de load aprovada nesta execução. Os testes usaram snapshot e diretórios de save isolados em X:.

O motor e suas preferências não foram alterados. A exclusão do diretório temporário `X:/dev-tmp/requirements-whisper/emotes-curadoria-worker-20261115` foi bloqueada pela política da ferramenta; permanece para limpeza pelo coordenador.
