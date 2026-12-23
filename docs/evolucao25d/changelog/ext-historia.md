# Changelog de `ext-historia`

Mais novo no topo: data e hora | SHA | o que mudou | arquivos compartilhados tocados.

| Quando (-03) | SHA | O que mudou | Compartilhados |
|---|---|---|---|
| 2026-12-23 17:13 | e193e9cc | Almoço da semana 5 em que Sônia escreve o risoto para o jogador, a receita que Joice cita na semana 7 | `scene_16`, `tests/autopiloto.rpy` (cena obrigatória da Saúde) |
| 2026-12-23 14:22 | 38ff3757 | Conferência de quem está em cena no teste dos encontros | nenhum |
| 2026-12-23 14:18 | 15e5a1ae | Ilustração de Sônia e Joice em 16:9, com as cabeças dentro da tela | nenhum |
| 2026-12-23 14:10 | 9e1ef49c | Decisão do dono: Sônia no lugar de Joseph na cozinha, com Joice; Vinícius e Kauã passam a conversar com o jogador, sem Joice. Ilustração nova `encontro_sonia`; saem `joice_visita_joseph` e `joice_visita_kaua`. `joice_visitas.rpy` vira `encontros_semana7.rpy` | `cgs.rpy`, `scene_19`, `st_17`, `co_17` |
| 2026-12-23 13:43 | 7375ef71 | Notebook da mesa do coworking de costas para nós, num plano só desta cena | `tests/cenario_frente.rpy` (um nome na lista) |
| 2026-12-23 12:46 | 8cee7f55 | Extensões de Joseph, Vinícius e Kauã e os três encontros da semana 7 | `scene_14`, `scene_19`, `scene_20`, `st_14`, `st_17`, `st_18`, `co_15`, `co_17`, `co_18`, `audio_sfx_cues.json` |

## O que entrou

| Cena | Semana | Gancho | Plano |
|---|---|---|---|
| Joseph e o defeito na biblioteca do Renan | 4 | `scene_14`, depois da reunião | `escritorio_tarde_quadro`, com o relato aparecendo no quadro |
| Almoço com Sônia, no caminho de toda partida | 5 | `scene_16`, entre a reunião da manhã e o café da tarde | refeitório aberto e mesa com bandejas (`refeitorio_almoco_sonia`) |
| Risoto do deploy | 8 | `scene_20`, na celebração | `escritorio_noite_bancada` |
| Joice e a receita de Sônia (opcional, para quem conhece Joice) | 7 | `scene_19`, antes do quarto | cozinha da república, ilustração nova e mesa com risoto (`cozinha_risoto_noite`) |
| Vinícius e a lata | 4 | `st_14`, antes das 20h40 | terraço à noite |
| Vinícius e as oitenta letras (opcional) | 7 | `st_17`, antes do quarto | coworking à noite, plano aberto e mesa (`startup_mesa_visita_noite`), com o contador da loja |
| O caderno, o palco e a despedida | 8 | três pontos de `st_18` | coxia e ilustração nova do palco |
| A agenda do salão | 5 | `co_15`, antes do ensaio | janela da tarde, com a agenda na tela |
| Kauã e o campo errado (opcional) | 7 | `co_17`, depois do tempo livre | café da torre e plano novo da mesinha (`cafe_torre_mesa_noite`) |
| Saída do prédio | 8 | `co_18`, antes do convite | fachada da torre |

Estado novo: `joseph_relato`, `joseph_recado`, `st_pitch_corte`, `co_kaua_agenda` e `encontros_semana7`. Vazio quer dizer save
de antes destas cenas, e cada desfecho tem uma fala para esse caso.

## Diferenças do plano

- A mensagem `co_s5` e o gancho dela em `co_15` ficaram com `ext-celular`. Poses e ilustrações também vêm de lá; aqui não há declaração repetida.
- Café com Kauã às 18h, e não às 17h30: a ilustração é noturna, e assim a luz não muda no meio da conversa.
- Em `st_17`, "A Tainá aprova amanhã" virou "A Tainá ainda lê antes de ir para a loja", porque a semana 8 diz que a versão já tinha ido para a revisão das lojas. Quem ficou até as 20h recebe o recado na escada, porque a cena já tinha dito que ia para casa.
- O plano previa Joice nos três encontros. Por decisão do dono, ela só fica na cozinha, com Sônia. Na semana 8, Joseph continua levando o risoto dele, e Joice manda mensagem só para quem cozinhou com ela.
- A semana 6 não foi usada: está reservada para a proposta de temas.

## Para quem for juntar

- `cgs.rpy`: `ext-celular` registrou `joice_visita_joseph` e `joice_visita_kaua`. Esta branch troca a primeira por `encontro_sonia` e apaga a segunda. Se a junção trouxer as duas de volta, retire-as: ficariam na galeria sem poder ser abertas.
- `images/planos/startup_mesa_noite_meio.webp` continua com o notebook de frente para nós nas outras cenas que usam essa mesa.
- `game/data/audio_sfx_cues.json` guarda números de linha: depois de juntar, rode `python tools/linhas_citadas.py --corrige`.

## Verificado

- Lint limpo. Autopiloto: 6 partidas (três rotas, primeira e última escolha) até o epílogo, 8 de 8 registros e nenhum erro.
- Saves reais gravados na base (`92fc9a8f`) em seis pontos: todos abrem e seguem pelas cenas novas.
- Suítes: `encontros_semana7` (nova, 44 casos), `cgs`, `cenario_frente`, `quadros_cena`, `evolucao_saude`, `evolucao_corporativo`, `camera25d`, `escritorios_profundidade`, `evolucao25d_g3` e `ponta_a_ponta` passam. `joice_projetos`, `rostos_vivos` e `evolucao25d_corp` passaram antes da troca por Sônia e não foram repetidas.
- Depois do almoço com Sônia, foram repetidos lint, autopiloto, `encontros_semana7`, `evolucao_saude`, `cenario_frente`, `camera25d` e `ponta_a_ponta`. As outras suítes e os saves antigos não foram repetidos.
- Todas as cenas foram vistas em captura, em 1920x1080.

## Falhas que não são desta branch

- `planos_startup`, caso `registro_completo`: um lugar em x 1790, fora da faixa do teste. O arquivo é igual ao de `evolucao25d-final`.
- `audio_cenarios`, caso `copas_consumidores`: compara com capturas antigas numa pasta fixa de outro trabalho. A conferência do som, que vem antes, passa.
- Três erros em `tools/` (`test_avatares_favores`, `test_corpos_favores`, `test_joice`) vindos do commit de `ext-celular` usado como base.

## Não verificado

- Texto maior: a cozinha foi vista em captura e cabe; Vinícius e Kauã foram testados sem travar, mas sem captura olhada.
- Som ouvido por uma pessoa e revisão independente do código.
- Junção com a versão mais nova de `ext-celular`.
- Save feito entre o almoço da semana 5 e a semana 7, antes desta mudança: segue sem o almoço, e a cozinha explica a receita na narração.

## Aprendizados

- `renpy.showing` pode devolver `None`: use `bool()` ao comparar com `True` ou `False`.
- Carregar um save apaga as variáveis que o teste definiu antes: defina depois do `FileLoad`.
- `python hide` dentro de um caso de teste não enxerga o parâmetro do caso.
- Ilustração de tela inteira precisa ser 16:9: em 3:2 o jogo corta em cima e embaixo.
- O autopiloto copia a worktree quando começa: editar nessa hora faz todas as partidas falharem.
