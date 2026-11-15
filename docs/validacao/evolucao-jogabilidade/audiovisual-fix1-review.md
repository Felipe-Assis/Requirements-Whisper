# Re-revisão — correções da frente audiovisual E7 (Opus), rodada 1

Revisor: worker Orca `task_0dcc5ca1ef5c`. Revisão só de leitura: nada no checkout foi editado, mesclado, limpo ou executado pelo motor.
Alvo: `Felipe-Assis/jogabilidade-opus`, de `83f4e0d` até `6b31cb3`. O worktree estava limpo antes e depois.
Fontes: `opus-review-report.md` (rodada 0), a seção "Rodada 1" de `opus-audiovisual-report.md` e `opus-fix1-review-diff.txt` (só os arquivos de E7 e `favores.rpy`). Os merges da `main` com Terra e Sol já foram revisados nas frentes deles e não reabri esses lotes; só conferi a interface com E7.

## Veredictos

| Eixo | Veredicto |
|---|---|
| **SPEC** | **Os 5 Important foram tratados no código.** O de câmera (I3) está tratado no mecanismo, mas a captura entregue não comprova o efeito (ver I3). Missão, conclusão e favores/convivência saíram de lacuna para integração real. Continuam pendentes: escuta humana, `confirmacao` no portal, `vn_emote_icone` no celular e o teste `dispositivos` de Sonnet. O catálogo de áudio fica para a E8. Não há suíte global verde. |
| **QUALIDADE** | **Aprovável para integração. Nenhum Critical e nenhum Important novo.** Há três Minor novos, que registro para a revisão final. |

## Conferência dos findings da rodada 0

| Finding | Estado | Evidência (arquivo:linha no HEAD `6b31cb3`) |
|---|---|---|
| **I1** `acesso`/`kit` | **ADDRESSED** | `game/data/audio_local.json` traz `acesso` e `kit` → `reward_access`, prioridade 2. Evento desconhecido devolve `None` e registra `feedback_unknown` (`game/logic/audio_local.rpy`, função `rw_audio_feedback`). Atenção: o `inventario_feedback` de Sonnet retorna o resultado da API sem usar `None` como fallback, então a correção efetiva é a entrada na tabela, não o `None`. A contagem `("ui","message_new")` em `dispositivos.rpy` foi encaminhada a Sonnet e **continua pendente** fora desta branch. |
| **I2** prioridade única | **ADDRESSED** | `_rw_audio_notice` passa a ser o único decisor de `rw_notice` para `rw_audio_ui` e `rw_audio_feedback`. Prioridade menor nunca corta maior. Na rajada de 0,22 s, prioridade ≥ 2 entra na fila e prioridade 1 é descartada. O teste com a API real de Sol (`game/tests/audio_local.rpy`, `api_real_de_aprendizagem_com_prioridade`) cobre adequado → registro na fila → conquista na fila e reentrada silenciosa. Conferi que o `decisao()` integrado de Sol agora toca **dentro** da guarda de submissão (`game/logic/learning.rpy:160-161`). Limite que permanece: um som de prioridade **maior** que chega com fila pendente usa `renpy.music.play` e descarta a fila (ver N3). |
| **I3** câmera | **ADDRESSED no mecanismo; NÃO comprovado visualmente** | `screen vn_emotes` usa `layer "master"`. Conferi na fonte do SDK 8.5.3 (`renpy/display/scenelists.py:685-710`, `transform_layer`) que `camera_list` é aplicada à camada composta inteira, inclusive telas dessa camada, então sprite e sinal recebem a mesma câmera. **Contradição na evidência:** em `emote_camera.jpg`, o fundo é **idêntico pixel a pixel** ao de `emote_hud_oculto.jpg` e `emotes_saude.jpg`, que não têm câmera (diferença média 0,0 na faixa do teto, 700–940 × 0–90). Com `cam_aproxima`, zoom de 1,04 em torno de (0,5; 0,35), o teto deveria se deslocar cerca de 10–15 px. A câmera não estava ativa na captura, o que contradiz "Conferi a captura `emote_camera.jpg`". O teste `camera_real_leva_sinal_e_personagem_juntos` compara a âncora em coordenadas da camada, que não mudam com câmera, e confirma só que a tela está em `master`. Não prova o alinhamento na tela. Próximo teste no item P1. |
| **I4** risos destoantes | **ADDRESSED** | Saíram as deixas de Lorena (`st_14:44`), Joice (`joice.rpy:337`) e da doutora (`scene_21:102`). Conferi que nenhuma das três existe mais em `audio_voice_cues.json`, que passou de 205 para 202 deixas. O riso de `scene_11:53` foi mantido de forma justificada e marcado para escuta. |
| **I5** takes `_b` | **ADDRESSED** | Conferi `"voice_variants_ativas": false` no manifesto. O runtime só alterna quando a chave é verdadeira (`rw_audio_voice_file`), e `install_reacoes.py` regrava `False`, então reinstalar não religa. Os arquivos e a proveniência foram mantidos para o A/B. |
| M1 regex | ADDRESSED | `audio_voice_rules.json:70,87` foram reescritas com `\b` só nas palavras. A única fala que passa a casar é `st_ceo` "Sério? Essa parte dura quinze segundos!" (`intermissoes/startup/s01.rpy:229`) → surpresa, coerente com o texto. |
| M2 redesenho | ADDRESSED | `_vn_emote_posicionar` devolve `None` depois de `duracao + 0,9` s, acima do ciclo animado de 1,73 s e do estático. |
| M3 HUD | ADDRESSED | `_vn_emote_obstaculos` inclui a coluna de `hud_avisos`; com os dois lados bloqueados, o sinal fica oculto. Na captura `emote_hud_oculto.jpg`, o cartão "Contato adicionado" está à esquerda e não há sinal sob ele. Limites em N1/N2. |
| M4 | Adiado (aceito) | Leitura de "quem reagiu" em sprites sobrepostos: humana. |
| M5 | Adiado (documentado) | Casamento por texto PT-BR; em outro idioma o recurso some em silêncio. |
| M6 | Adiado (decisão editorial) | Deixa curada vale também em foco ou problema. |
| M7 | Adiado (aceito) | `voice_density.py` duplica a tabela de prefixos. |
| M8 | ADDRESSED | Contagens conferidas: 41 momentos = 31 − 2 (CG: `st_18:253`, `joice.rpy:269`) + 12 novos (11 favores/convivência + `joice.rpy:309`). Tipos 15. Distribuição Saúde 12, favores/convivência 11, GranaGo 7, Compasso 7, Joice 4. |
| M9 | ADDRESSED | O teste confere `item["animado"] is False`. |

## Itens da SPEC antes abertos

- **Missão.** `rw_audio_favor("atualizado")` → `rw_audio_feedback("missao")` → `favor_update`, o mesmo som e a mesma prioridade de antes. **Conclusão.** O hook autorizado em `game/logic/favores.rpy` (`favor_concluir`) troca `rw_audio_ui("favor_complete", 3)` por `rw_audio_feedback("conclusao")`, com o mesmo asset e a mesma prioridade, e mantém o fallback. A guarda `registro["concluido"]` vem antes, e `rw_audio_favor` ignora `concluido`, então não há som duplo. Isso cumpre o escopo autorizado: mesmo som e sem consequência para o estado.
- **Favores e convivência.** `favor_pessoa` é resolvido observando `favor_historia_pessoa`. O wrapper fica em `reacoes_visuais.rpy` no init 1; a função original é do init 0 em `game/data/favores_historias.rpy:110,167`, então a ordem está correta. A medida vem do arquivo exibido. Pedido para pessoa fora de cena é recusado, e o motor não mostra sinal com a camada `cg` ocupada (`cgs.rpy:10` cria `cg` acima de `master`).
- **Pendente de outros donos (correto não declarar integrado):** `confirmacao` no portal de Sonnet, `vn_emote_icone` no celular e a contagem do teste `dispositivos`.

## Novos Minor (registrados para a revisão final, sem expandir esta rodada)

- **N1.** `_vn_emote_obstaculos` mede a coluna de `hud_avisos` em coordenadas de tela, mas a âncora agora está em coordenadas da camada `master`. Com `cam_foco` ativo, a comparação erra até cerca de 4%. Hoje o impacto é nulo, porque não há `cam_foco` no roteiro.
- **N2.** `_vn_favor_pessoa`, em `reacoes_visuais.rpy`, fica fora do save e do rollback e não é limpo em `_vn_emote_apos_carregar`. Depois de um load ou rollback que atravesse uma troca de pessoa, a medida pode ficar desatualizada até a próxima chamada de `favor_historia_pessoa`. Na prática, isso reduz-se a um sinal ausente ou com medida padrão, nunca a um sinal na pessoa errada, porque o id precisa coincidir. Nada é afirmado sobre a sequência exata, que não testei.
- **N3.** Em `_rw_audio_notice`, um som de prioridade maior que chega com outros na fila usa `renpy.music.play`, que esvazia a fila de `rw_notice`. Avisos de prioridade 2–3 já enfileirados somem. Hoje só a prioridade 4 (`adequado`/`revisar`) poderia fazer isso, chegando depois de registro ou conquista no mesmo passo. Fica para a revisão final.
- **Observação sem ação:** com a tela em `master`, a tag `vn_emotes` aparece em `get_showing_tags("master")`. Conferi os outros leitores: `coworking_tela.rpy:97,120` e `informacoes_cenarios.rpy:112,119,154` (só `behind=atores`, inócuo) e `sprite_transforms.rpy:50-55` (filtra por `retrato_remoto`, inócuo). `scene` apaga a tela (`scenelists.clear`), e `vn_emote_mostrar` a mostra de novo sob demanda. Não encontrei quebra.

## Testes e evidências

- **Não reexecutei** nenhuma suíte Python nem SDK. A seção de captura (I3/P1) é uma contradição de evidência, não de suíte, e rodar o motor gravaria `log.txt` e cache no checkout preservado.
- Totais relatados pelo autor, conferidos só quanto à forma, contando testcases e parâmetros nos arquivos:
  - `audio_local` 10 e `audio_reacoes` 10 testcases;
  - `reacoes_visuais` = 1 testcase × 6 parâmetros;
  - `emotes_personagens` = 17 testcases, que dão 24 com os parâmetros;
  - `inspecao_emotes` = 5 testcases, que dão 11.

  Os resultados de 75 Python, `audio_direction` 10, `cinema_localidades` 43 e as falhas preexistentes ficam **como relatados**, sem reprodução minha. As falhas preexistentes são `favores`, `favores_integracao`, `campeonato`, `audio_favores` (parado em `prova_questao`, anterior à E7, sem base verde comparável), `favores_campanha` interrompida e `test_bindings`.
- Capturas vistas: `emote_camera.jpg` (contradição de I3) e `emote_hud_oculto.jpg` (coerente com M3).
- **Nenhuma escuta.** Nada aqui afirma audibilidade, fadiga ou adequação dos takes.
- **Não afirmo suíte global verde.** O catálogo de áudio fica pendente na E8.

## Pendências e próximos testes

1. **P1 (I3):** nova captura com `cam_foco(0.3, z=1.2, t=0)` e `pause` suficiente. Primeiro confirmar que a câmera está ativa, pelo deslocamento do fundo em relação a uma captura sem câmera ou por `cam_ativo` mais a lista de câmera da camada. Depois medir o sinal contra a cabeça em pixels de tela. Até lá, a afirmação "conferi a captura" não se sustenta.
2. Sonnet: trocar a contagem em `dispositivos.rpy` para `("feedback","mensagem")`, ligar `confirmacao` no portal e inserir `vn_emote_icone` no celular. Depois, rodar `dispositivos` + `audio_reacoes` juntos.
3. Escuta humana: piloto, densidade, `scene_11:53` e A/B dos 70 `_b` antes de religar `voice_variants_ativas`.
4. Depois da integração final: lint, as suítes E7 listadas, `apply_voice_curation.py --refresh`/`test_emotes` e o catálogo na E8.

## Minors adiados para a revisão final

M4, M5, M6, M7 (rodada 0) e N1, N2, N3 (esta rodada).

## Limpeza

Não criei arquivos fora deste relatório. Não executei o motor nem testes, e o checkout `jogabilidade-opus` ficou com `git status` vazio. Sem push, merge, limpeza ou novos workers.
