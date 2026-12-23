# Changelog do tema "ataque" (cena com Kauã)

- Branch: `temas-ataque`, criada de `86569965` (`evolucao25d-final`) em 23/12/2026.
- Proposta aprovada: `proposta-temas/index.html` e `minijogos.html` ("Porta fechada, luz acesa"). O minijogo de rede
  (`jogo-rede.html`) não foi aprovado e não entrou.
- Mais novo no topo. Um commit não contém o próprio SHA: a linha mais nova diz "este commit" e recebe o SHA no seguinte.

## Entradas

| Data e hora (-03) | SHA | Cenas | Arquivos compartilhados tocados e o quê | Pendências |
|---|---|---|---|---|
| 2026-12-23 12:53 | este commit | co_16b: ilustração das 7h10 refeita, com monitor e celular de costas para o jogador e a luz da tela no rosto de Kauã | nenhum | a prancheta de Ingrid (co_qualidade, pose mesa_neutral, arte anterior) mostra a lista para o jogador enquanto ela escreve |
| 2026-12-23 12:32 | `96f9411d` | co_16b: o aviso da decisão não cobre mais o cartão do chamado | game/scripts/mechanics/hud_faixa.rpy (o cartão entra nas telas que fazem os avisos esperar) | nenhuma; olhado com texto normal e maior |
| 2026-12-23 12:24 | `45b427dc` | co_16b (nova, semana 6): "Foi o Edson que ligou?", duas decisões, extra "Porta fechada, luz acesa", minijogo com a conquista "Plantão das Sete e Quinze" | game/story/rota_corporativo/co_16_codificacao.rpy (chama a cena antes do tempo livre); game/data/cgs.rpy (c4); game/data/intermissoes_corporativo.rpy (extra); game/data/rostos.json e emotes_cabecas.json (poses campo e campo_serio de Edson); game/logic/audio_local.rpy (cena na lista de tensão); game/scripts/mechanics/hud_faixa.rpy (seção "Cenas" nas conquistas e no aviso); game/tests/autopiloto.rpy (joga o minijogo); game/tests/intermissoes.rpy (o extra novo não conta entre os do tempo livre); game/tests/rostos_vivos.rpy (poses campo são de enquadramento próximo) | leitura em voz alta e controle não testados; o dono ainda pode ajustar a lista "Cenas" |
| 2026-12-23 12:24 | `dfcdf38c` | tempo livre: Startup semana 5 (Otávio e a fatura da nuvem) e Saúde semana 7 (Mateus e Sônia, uma hora sem sistema) | game/data/audio_voice_cues.json (só números de linha) | na recepção a câmera é a 2D: na 2.5D Sônia saía de trás do balcão, que faz parte do fundo |

## Onde ajustar

- Conquista: `ROUTES["corporativo"]["conquistas_cenas"]`, em `game/logic/co_porta_luz.rpy`. Não entra nas contagens de projeto,
  tempo livre, registros nem final. Para tirar, basta esvaziar essa lista.
- Minijogo: regras em `game/logic/co_porta_luz.rpy`, tela em `game/scripts/mechanics/co_porta_luz.rpy`. "Deixar com a equipe"
  leva à versão contada (`co_16b_contencao`).

## Conferido

- Lint limpo. Suítes: temas_ataque, evolucao25d_corp, intermissoes, cgs, rostos_vivos, conquistas_consulta, hud_faixa, rotas,
  evolucao_corporativo, cronologia_semanal, audio_direction, mecanicas e oficina_farol.
- Piloto do começo ao epílogo: Corporativo (primeira, ultima, aleatorio:1), Startup e Saúde (primeira, ultima), sem erros.
- Save gravado em `86569965` no fim da co_16 abre na versão nova e segue até a cena.
- Testes de `tools/`: 1 erro em 732, `test_joice` (`g1_tira_gente` dentro da cena), em arquivos que este trabalho não tocou.

## Lições

- Ação de tela que devolve valor encerra o `call screen`: `Function(rw_audio_ui, ...)` na lista de Concluir pulava o resumo.
- No teste, `$ variavel = ...` pode ficar só no escopo do teste; use `store.variavel` quando a tela for ler o valor.
- `Transform(fit="cover", xysize=...)` não recorta o que passa da caixa; use `crop`.
- Quem está de frente para o jogador, do outro lado da mesa, vê a tela; o jogador vê as costas dela. Diga isso no pedido da imagem.
