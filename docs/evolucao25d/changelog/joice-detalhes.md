# Changelog de `joice-detalhes`

Mais novo no topo: data e hora | SHA | o que mudou | arquivos compartilhados tocados. Base: `80b1ce68` (`evolucao25d-final`).

| Quando (-03) | SHA | O que mudou | Compartilhados |
|---|---|---|---|
| 2026-12-23 14:59 | `d656357d` | abraço da semana 4 um pouco mais perto e blusa lisa como no desenho original; tapete das semanas 3 e 6 em plano mais aberto (`joice_chao_dia`, `_tarde`, `_noite`), com tapete e pernas acima da caixa | `game/data/cenarios_g1.rpy` (`JOICE_LUGARES`, `joice_sentar`, `joice_enquadramento`); `game/data/audio_local.json` (só acréscimos); `game/story/joice.rpy` (duas linhas do abraço); `game/tests/compatibilidade_joice.rpy` |

## Conferência

- Lint, 732 testes Python, `tools/audio/test_bindings.py` e as suítes `versoes_joice`, `g1_planos`, `joice`, `rostos_vivos` e `audio_local`.
- Saves de `80b1ce68`: seis encontros e um parado no tapete antigo (`joice_base` e `joice_carregado`).
- Fotos com texto normal e maior. Na pose do abraço só a blusa mudou, ponto por ponto; os recortes de olhos e boca foram conferidos sobre ela e não precisaram mudar.

## Sem verificar

- Piloto automático, `ponta_a_ponta` e `favores_campanha` não foram repetidos: nenhuma fala, escolha ou caminho mudou.
- O catálogo e o guia em HTML não foram refeitos. `tools/build_story_docs.py` acusa índices desatualizados já na base; aqui só o valor da câmera em `docs/roteiros/joice.md` foi acertado.
- O plano da manhã (`joice_chao_dia`) foi visto em montagem, não numa cena jogada.
- Os planos `joice_tapete_*` ficam no jogo sem uso novo, para saves antigos.

## Aprendizados

- Para mudar uma peça de roupa, gerar a pose inteira e aproveitar só a área da peça: rosto, cabelo e mãos não mudam nem precisam de recorte novo.
- Para afastar a câmera sem perder a escala, reduzir o plano pronto, deixar as bordas vazias numa guia e pedir só o que falta. O zoom da personagem cai na mesma proporção.
- Sombra cinza multiplicada sobre sol amarelo fica esverdeada; tirar menos vermelho.
- Plano trocado por outro com enquadramento diferente ganha nome novo: um save antigo guarda o lugar da pessoa e a mostraria no tamanho errado.
