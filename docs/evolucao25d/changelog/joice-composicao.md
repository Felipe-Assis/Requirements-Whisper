# Changelog de `joice-composicao`

Joice deixa de parecer par de outros personagens, entra em cena quando o jogador a chama e senta de verdade no sofá.
Base: `03758c78`. Um commit não contém o próprio SHA.

## O que mudou

| SHA | Mudança |
|---|---|
| `da180ab2` | Sofá da semana 5: Joice sobe para o assento (x 700, y 668, zoom 0,49); a sombra dos quatro planos sai da frente da almofada e vai para baixo do quadril e dos pés |
| `3c880ea0` | Cartaz, conta da sopa, camisas e plaquinha começam só com o NPC e o jogador, que chama e apresenta Joice; sete ilustrações refeitas; poses `joice mesa_conta_neutral` e `mesa_conta_positive` com olhos, boca e âncora de emote |
| `2d4dd079` | Guto sai de cena antes de a câmera cortar para a chegada de Joice; a fala dele na apresentação não soa como cantada |
| `a2ba92b3` | Saves antigos levam Joice para o assento; a mesa da sopa abre só com Guto |
| `b29c9723` | Chegada de Joice à conta da sopa |
| `c8a3b11c` | Save antigo feito no meio do cartaz volta a abrir (`cartaz_ja_se_conhecem` nasce verdadeira) |

- `guto_joice_apresentados` guarda a apresentação, que acontece uma vez: no cartaz, na conta da sopa ou na página de Joice, o que vier antes.
- Quem ainda não conhece Guto recebe o convite do cartaz por Rafa (`cartaz_sopa_convite_rafa`).
- Save feito com Joice na frente do sofá vai para o lugar novo na primeira interação (`joice_sofa_save_antigo`, em `config.start_interact_callbacks`).

## O que ficou

- Todas as cenas só de Joice com o jogador, com o olhar e a expressão que tinham.
- `encontro_sonia`, projetos com Davi, César e Edson, encontros da semana 7 e as risadas com os dois Joões: sem clima de par.

## Arquivos compartilhados tocados

`game/data/joice.rpy`, `game/data/cenarios_g1.rpy`, `game/data/favores.rpy`, `game/data/rostos.json`, `game/data/emotes_cabecas.json`,
`game/data/audio_voice_cues.json`, `tools/cenarios/joice.py`, `tools/jogos_convivencia/arte.py`, `docs/roteiros/`.
Os JSON são gerados: em conflito, refaça com `tools/emotes_cabecas.py` e `tools/linhas_citadas.py --corrige`.

## Para o guia

- Item 26 (celular): a imagem `arte-cgs.webp` ainda mostra Joice na cozinha com Joseph e no café com Kauã, cenas que não existem mais.
  Troque por `arte-poses.webp` e tire a cópia em `docs/catalogo/novidades`.
- Itens 2, 17, 22, 23 e 24 (cartaz, lanterna, conta, camisas, plaquinha): troque as fotos pelas novas.

## Limites conhecidos

- Se a plaquinha for feita só na semana 7, Bento pode encomendar as tulipas antes de ser apresentado a Joice.
- `g1_planos`: `prova_no_quadro` (dois casos) e `plano_volta_do_save` da mostra já falhavam na base; procuram falas que `216cee56` reescreveu.

## Aprendizados

- Data: 2026-12-23. Contexto: vagas de jogo. O que aconteceu: `mkdir vaga && ...; teste; rm -r vaga` seguiu mesmo com a vaga ocupada, rodou sem vaga
  e apagou a de outra sessão. Regra: só rode se o `mkdir` deu certo e só devolva, com `rmdir`, a vaga que você criou.
- Data: 2026-12-23. Contexto: pose sentada. O que aconteceu: a figura parecia flutuar porque a sombra do fundo estava desenhada na frente da almofada.
  Regra: ao mover quem senta, mova junto a sombra em `SENTADA` (`tools/cenarios/joice.py`) e em `assento` (`tools/jogos_convivencia/arte.py`).
- Data: 2026-12-23. Contexto: save antigo. O que aconteceu: em `after_load_callbacks` o jogo ainda estava num ponto anterior da cena, sem Joice no sofá,
  e o ajuste não fazia nada. Regra: ajuste de imagem em save antigo vai em `config.start_interact_callbacks`, como já faz `g2_save_antigo`.
