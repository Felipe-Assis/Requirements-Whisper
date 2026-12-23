# Changelog de `jogos-convivencia`

Três jogos curtos e opcionais dentro das cenas. Base: `10ebfbe6` (`evolucao25d-final`).

| Quando (-03) | SHA | O que mudou | Compartilhados |
|---|---|---|---|
| 2026-12-23 | `5ffe7532` | Três jogos opcionais, sala de Joice à noite, seis poses com rosto vivo, sons e testes | `rostos.json`, `emotes_*.json`, `audio_*.json`, `audio-recursos.csv`, `epilogo_vivo.rpy`, `notebook_screen.rpy`, `correspondencia.rpy`, `joice.rpy`, `autopiloto.rpy`, `intermissoes.rpy`, `rostos_vivos.rpy`, `build_full_catalog.py`, `test_interiores_exploracao.py` |

## Onde ver

| Jogo | Onde | Fica depois |
|---|---|---|
| O tapa certo | Corporativo, `co_07_cafe`, café da sexta | bilhete no notebook, conquista "Tapa documentado" e uma fala a mais na `co_14` |
| Só a lanterna | semana 5, casa de Joice, no sofá. Antes das 18h ela convida a esperar a chuva; quem chega de noite já encontra a sala escura lá fora | desenho no notebook ("Ver o desenho") e conquista "Meia hora sem luz" |
| Todo mundo de olho aberto | última cena das três rotas: recepção do Instituto, saída do palco e calçada da torre | foto no mural e no quarto do epílogo e conquista "Foto da equipe" |

Todos podem ser recusados, têm dica e nunca travam a história. As conquistas ficam em `conquistas_extra`; os 8 registros
e o final não mudam.

## Integração

- `game/tests/intermissoes.rpy`: a conferência de "todas as extras" passou a olhar só as da mentoria (`mentoria_conq*`),
  porque os jogos são opcionais. A branch `jogos-ludicos` fez a mesma troca.
- `epilogo_vivo.rpy` e `autopiloto.rpy` também mudaram em `jogos-ludicos`; os trechos são vizinhos e entram os dois.
- Prefixo próprio `jc_`. As conquistas de `jogos-ludicos` ainda não estavam commitadas; aqui há só o mesmo formato, sem nome repetido.
- `tools/test_interiores_exploracao.py`: às 19h da semana 5 a sala de Joice agora é `joice_casa_chuva_noite`; de dia segue `joice_casa_chuva`.
- Arte: 5 planos da sala à noite, 6 poses com rosto vivo e os objetos, por `tools/arte/gerar_codex.py`
  (pedidos em `docs/evolucao25d/prompts/jogos-convivencia.json`) e `tools/jogos_convivencia/arte.py`. Os três sons são sintetizados.
- Tela voltada para quem usa: na foto, Ingrid usa `co_qualidade/foto.png`, com o tablet virado para ela. A pose antiga
  (`neutral`, tela para nós) continua no resto do jogo.

## Verificação

- Lint limpo; 732 testes Python de `tools/` (2 pulados) e `tools/audio/test_bindings.py`.
- Suíte nova `jogos_convivencia`: 21 de 21. Também passaram `intermissoes`, `joice`, `g1_planos`, `epilogo_vivo`,
  `conquistas_consulta`, `notebook`, `correspondencia`, `rostos_vivos`, `evolucao_corporativo`, `audio_local`,
  `convivencia` e `mundo_rotina`. Parte delas rodou antes dos últimos acertos de texto.
- Autopiloto nas três rotas, escolhas `primeira` e `ultima`: seis epílogos, 8 de 8 registros, sem erro.
- Saves da base `10ebfbe6`: Joice 6 de 6; um save no meio da `co_07` abre e chega ao jogo novo, mantendo os `.rpyc` da versão antiga.
  Sem esses `.rpyc`, o mesmo save voltou para um ponto anterior da cena e o teste não chegou ao jogo.
- `corp_save_carregado`, caso `classificacao`, falha igual na base sem estas mudanças (espera `co_qualidade neutral`).
- Personas (simulação, só capturas): Bia, Ravi e Lúcia entenderam objetivo e fim; as dúvidas viraram ajustes de texto e de tela.

## Não verificado

- Arrastar a tira de fotos com mouse real, toque em tela e os três sons de ouvido.
- Os acertos feitos depois da revisão de código e das personas não passaram por nova revisão.
- Testes de `tools/audio` que pedem `soundfile` e `pyloudnorm`, ausentes nesta máquina.
- A junção com `jogos-ludicos`.

## Aprendizados

| Data | Contexto | O que aconteceu | Regra prática |
|---|---|---|---|
| 2026-12-23 | apagar as luzes da cidade na janela | o retângulo do vidro cortava a folha da planta que passa na frente | mascare também pela cor do que está na frente, e olhe a borda do recorte ampliada |
| 2026-12-23 | cenário 3:2 dentro de `Fixed` | `fit="cover"` passa do tamanho pedido e cobriu a moldura da foto | corte com `crop` o conjunto antes do `zoom` |
| 2026-12-23 | tela aberta por `Show` e por `call screen` | fechar com `Return` avançava a fala atrás do notebook | a tela recebe de onde foi aberta e só devolve valor na cena |
| 2026-12-23 | testes do motor | `Function(renpy.end_interaction, ...)` estoura no `run`, e o arraste simulado não muda `mouse.get_pressed` | clique nos botões de verdade; isole a leitura do mouse numa função que o teste troca |
| 2026-12-23 | plano novo e som novo | alias em Python passava no jogo, mas ficava fora do manifesto | declare em `game/data/audio_local.json` e rode `tools/audio/test_bindings.py` |
