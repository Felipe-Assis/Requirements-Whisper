# Auditoria de efeitos, UI e alarme

Data: 11/11/2026. Checkout examinado: branch local `main`, integração de áudio 1.6.1. Escopo: leitura do código e dos arquivos locais; nenhum SDK, jogo ou modelo executado. Nenhum runtime, roteiro ou asset alterado. Não houve escuta nesta auditoria: conclusões sobre timbre são inferências do sinal, dos prompts e das ligações no código.

## Controle do trabalho

TodoWrite não estava disponível nesta sessão; checklist equivalente:

- [x] Ler instruções e rastrear chamadas, canais e eventos.
- [x] Conferir arquivos instalados, referências e lacunas.
- [x] Comparar alarme original, raw, masters e duas variantes.
- [x] Registrar diagnóstico e propostas proporcionais, sem mudar o jogo.

## Parecer

O alarme atual tem uma diferença técnica grande em relação ao original: concentra 82,40% da energia espectral acima de 6 kHz, com pico dominante em 7,924 kHz. O original concentra 89,40% entre 250 Hz e 2 kHz, com pico em 1,951 kHz. Isso sustenta investigar um caráter agudo e pouco parecido com o “BIP BIP BIP” escrito na cena. Não é clipping. Trocar cegamente pela variante 02 não resolve esse critério: nela, 97,94% da energia fica acima de 6 kHz.

A integração contém bastante material sem ligação às ações: há 129 arquivos SFX/UI, mas somente 42 caminhos distintos com uso estático identificado. Aceitar e concluir favores já possuem sons específicos. A sensação de som genérico pode vir da combinação de confirmação/foco aplicada globalmente, muitos eventos especializados ainda desligados e síntese tonal semelhante nos avisos. Isso é hipótese fundamentada em implementação e metadata, pendente de escuta contextual.

## Alarme: execução e ganho

| Evidência | Comportamento encontrado | Consequência |
|---|---|---|
| `game/story/act1_descoberta/scene_1_quarto.rpy:10–15` | Ajusta `music` e `sound` para 1,0, toca o OGG legado e inicia música | Alarme ignora o ganho relativo 0,65 do helper `rw_audio_sfx`; música começa junto e depois entra no resolver de contexto |
| `game/story/act2_levantamento/scene_5_preparacao_entrevista.rpy:19–29` | Narração anuncia o alarme; só depois toca o arquivo, antes de vestir-se e sair | Início ocorre após avançar a fala que anuncia o som; não necessariamente sincronizado com a frase |
| `game/data/audio_local.json:1676` e `game/logic/audio_local.rpy:252–254` | Callback substitui `audio/effects/alarm_clock.ogg` por `audio/local/sfx/alarm_clock.wav` | A história preserva o caminho antigo, mas o jogador recebe a entrega local 01 |
| Ambas as cenas | Sem `loop`, `fadein`, `fadeout` ou `stop sound` explícito para o alarme | Arquivo termina sozinho; duração acompanha o WAV, não o gesto de desligar o despertador. Na cena 5 pode atravessar a mudança de fundo se o texto avançar rápido, até terminar ou ser substituído pelo próximo `play sound` |
| `rw_audio_sfx`, linhas 69–73 | Outros SFX disparados pelo helper usam `relative_volume=.65` | Diferença de cerca de 3,74 dB no multiplicador relativo em relação ao alarme direto, antes dos demais volumes do mixer |
| `rw_audio_volumes`, linhas 203–212 | Ducking altera música e `rw_ambience`, não `sound` | Voz não reduz automaticamente o alarme por esse helper |

Não existe uma chamada de alarme em cada rota: são exatamente duas ocorrências no roteiro, nas cenas compartilhadas acima. A callback de nome não adiciona controle de repetição nem os guardas de skip/rollback usados pelos helpers.

### Comparação mensurada

Medição por leitura com libsndfile/soundfile e NumPy já instalados no ambiente `X:/audio-local/repos/stable-audio-3/.venv`. Amostras normalizadas para ±1; RMS considera todos os canais e toda a duração; clipping contado para `abs(amostra) >= .999`. FFT do sinal médio dos canais, sem ponderação perceptual. “Janelas baixas” significa RMS abaixo de −50 dBFS em blocos de 10 ms; não significa silêncio digital nem defeito por si só, pois pausas entre bipes entram na contagem.

| Arquivo | Duração | Pico / RMS dBFS | Início / final abaixo de −50 dBFS | Janelas baixas | Pico espectral | Energia >6 kHz |
|---|---:|---:|---:|---:|---:|---:|
| Original `game/audio/effects/alarm_clock.ogg` | 2,833 s | −1,06 / −17,60 | 1,45 / 5,46 ms | 12,01% | 1.951 Hz | ~0,00% |
| Instalado = entrega `alarm_clock_01.wav` | 4,661 s | −5,17 / −26,09 | 2,93 / 16,35 ms | 77,25% | 7.924 Hz | 82,40% |
| Master 01 | 4,661 s | −5,17 / −26,09 | 2,93 / 16,24 ms | 77,25% | 7.924 Hz | 82,40% |
| Raw 01 | 5,000 s | −32,95 / −54,18 | 29,82 / 385,19 ms | 84,60% | 7.924 Hz | 82,40% |
| Entrega 02 | 4,328 s | −6,81 / −27,59 | 2,52 / 15,46 ms | 81,71% | 8.191 Hz | 97,94% |
| Master 02 | 4,328 s | −6,81 / −27,59 | 2,52 / 15,46 ms | 81,71% | 8.191 Hz | 97,94% |
| Raw 02 | 5,000 s | −22,52 / −43,93 | 6,30 / 691,93 ms | 85,40% | 8.187 Hz | 97,94% |

Todos os arquivos acima tiveram zero amostras no limiar de clipping. Original: estéreo, 96 kHz; novos: estéreo, 44,1 kHz. Diferenças pequenas entre master e entrega decorrem dos arquivos/quantização; não indicam nova seleção.

Proveniência conferida:

- Instalado e entrega 01: SHA-256 `09ff97530c46a97bb6a762d015c84008a37a8635e1e76acb7bd149d1e82e6890`.
- Master 01: `5a6b43261f1abf2feda8e1fe519f4399bce3df3772cc67f945168d19d664bd22`.
- Entrega 02: `decb6589a2a5913654ee6dbded21634c687d4adcb0a2800d12d905da17b9b676`.
- Os registros `metadata/sfx__alarm_clock__01.json` e `__02.json` pedem “short gentle digital alarm clock beeping”, com `loop: false`. Ambos continuam com `human_review: pending` e `runtime_integrated: false`, embora a seleção 01 esteja instalada: metadata de produção não é fonte confiável isolada para o estado da integração.
- Metadata declara −20 LUFS em ambos os masters; ganho de +27,78 dB em 01 e +15,71 dB em 02, sem limiter. True peak aproximado 4× registrado: −4,79 e −6,47 dBTP. São valores do mastering existente, não nova medição de LUFS/true peak nesta auditoria.
- `editing: trim+fade` e mastering de ganho não documentam EQ corretiva. A distribuição espectral praticamente idêntica entre raw/master/entrega confirma que o problema tonal já estava na geração e foi preservado. RMS global menor que o original não descarta incômodo: frequência, transientes, pausas e contexto alteram a percepção.

### Correção proposta para o alarme

Recomendação técnica entre as três opções: **recuperar o original OGG** como primeiro candidato. Ele é mais curto, tem energia principal na faixa de um bip reconhecível e evita a concentração extrema em 8 kHz dos dois takes novos. O original tem pico e RMS maiores, portanto recuperar também exige ajustar seu ganho na cena. Ordem pelos critérios medidos: original → take 01 → take 02. Essa ordem não é aprovação por escuta nem garante adequação artística em todos os dispositivos.

1. Comparar em escuta o original e a entrega 01, no quarto com música, ambiente e voz. O original é um candidato existente para recuperação imediata; esta auditoria não o aprova artisticamente sem escuta.
2. Usar duração curta, em torno de 2–3 s, ou uma sequência de poucos bipes; sincronizar a entrada com a narração e desligar com fade curto no gesto de acordar. Decidir explicitamente se o alarme é one-shot ou toca até a ação; não repetir 4,6 s por acidente.
3. Se recuperar a entrega 01, experimentar redução da faixa aguda/low-pass e redução de ganho, sempre comparando a inteligibilidade do bip. Como só 1,75% da energia está abaixo de 2 kHz, EQ não transforma essa tomada no original: pode apenas abafá-la. Preferir outra fonte se perder identidade.
4. Caso nenhuma existente passe, gravar ou sintetizar um despertador simples com fundamental perto de 1–2 kHz, envelope definido, pausas reconhecíveis e sem cama sonora. Não há justificativa para gerar mais variações aleatórias antes de testar o original e uma síntese controlável.

## Cobertura real de arquivos

Contagem por caminho distinto em `assets.sfx`/`assets.ui`, presença física conferida e rastreio de callbacks, tabelas dinâmicas e `legacy_sfx` no código de produção. `game/tests` foi excluído. Referência estática indica caminho ligado; não comprova que o jogador alcançou a ação, herdou o estilo ou ouviu o som. Nomes iguais em SFX e UI foram separados por caminho, evitando contar `ui/bag_open.wav` como uso de `sfx/bag_open.wav`.

| Família | Instalados e presentes | Com ligação estática | Sem ligação identificada |
|---|---:|---:|---:|
| SFX | 73 | 17 | 56 |
| UI | 56 | 25 | 31 |
| Total | 129 | 42 | 87 |

SFX ligados: `alarm_clock`, `applause_small`, `bus_door`, `cell_vibration`, `cup_place`, `door_enter`, `elevator_move`, `group_laugh_soft`, `laptop_open`, `phone_ring_soft`, `typing_short`, `walk_campus`, `walk_sidewalk`, `walk_stairs`, `walk_tile`, `water_drink`, `water_fill`.

UI ligada: `achievement_unlocked`, `bag_close`, `bag_open`, `camera_shutter`, `contact_unlocked`, `favor_accept`, `favor_complete`, `favor_update`, `item_inspect`, `item_lend`, `item_receive`, `item_return`, `map_close`, `map_open`, `minigame_check`, `notebook_close`, `notebook_open`, `reward_object`, `travel_arrive`, `travel_depart`, `ui_back`, `ui_confirm`, `ui_focus`, `ui_toggle_off`, `ui_toggle_on`.

As 31 UI sem ligação identificada: `choice_commit`, `clock_commit`, `dialogue_advance`, `document_check`, `document_close`, `document_open`, `favor_available`, `favor_renegotiated`, `favor_return`, `load_confirm`, `map_destination`, `map_focus`, `map_place_unlocked`, `map_zoom`, `memory_unlocked`, `message_new`, `message_send`, `minigame_revise`, `objective_update`, `photo_review`, `project_delivery`, `project_pending`, `reward_access`, `save_done`, `travel_accept`, `travel_cancel`, `travel_preview`, `travel_unavailable`, `ui_tab`, `ui_unavailable`, `volume_preview`. Não é recomendação de sonorizar todas; só ligar ações existentes que se beneficiem do feedback.

## Eventos: o que funciona e o que falta

| Ação | Implementação atual | Proposta usando material existente |
|---|---|---|
| Aceitar/concluir quest | `logic/favores.rpy:89,149` chama `favor_accept`/`favor_complete`, prioridade 3; mutadores evitam repetição. Observer não duplica essas duas cues | Preservar. Testar colisão com outros avisos e distinguir o timbre da confirmação comum |
| Atualizar/receber/emprestar/devolver/entregar | `rw_audio_favor` mapeia cinco eventos para `favor_update`, `item_receive`, `item_lend`, `item_return`, `reward_object` | Já ligados; revisar sincronismo com fila HUD. `saiu` fica sem som especializado |
| Mochila/notebook/mapa/tela objeto | `rw_audio_tick:191–197` compara presença de quatro screens e toca abrir/fechar | Já existe. Não cobre toda abertura visual de objeto: `show item`, `quarto_pegar`, documentos e exploração de interiores não são os quatro screens observados |
| Abrir objetos e manipular materiais | Banco contém caixa, documentos, páginas, zine, lápis, caneta, clipe, tecido etc.; maioria sem chamada | Ligar só gestos explícitos nas histórias e objetos: `box_open/close`, `document_open/close`, `page_turn`, `pen_mark`, `paper_handle`, `zine_open`, `object_place`. Não reproduzir a cada renderização/hover |
| Usar água | `objetos_uso.rpy:47,52` passa ações pelo `rw_audio_use`, que só toca após retorno verdadeiro | Preservar; exploração de interiores chama `interior_acao` por outro caminho e não ganha automaticamente `water_drink/fill` pelo wrapper |
| HUD | Inventário, contato, energia e conquista têm hooks; amizade usa `AMIZADE_EVENTOS`, mas áudio não se registra nessa lista | Evitar beep por cada variação numérica; priorizar mudanças relevantes. Não adicionar som de amizade para cada fala sem necessidade |
| Conquista | Poll de `hud_conquistas_vistas` dispara `achievement_unlocked` | Já existe. Som surge na atualização de estado, enquanto HUD pode enfileirar visual depois: verificar alinhamento e conflitos |
| Mapa: foco, destino, novo lugar, indisponível | Abrir/fechar próprios; botões herdam foco/confirm globais. `mapa_screen.rpy:547–548` muda foco e painel sem cue específica | `map_focus`, `map_destination`, `map_place_unlocked`, `travel_unavailable` estão prontos. Novo lugar hoje também possui caminho legado `MAPA_SOM_NOVO_LUGAR = cell_vibration`, de semântica telefônica |
| Cursor | `style.button.hover_sound = ui_focus` global, não som de movimento livre | Manter silêncio em movimento comum; diferenciar apenas foco navegável relevante. Testar herança em imagebuttons e controles de acesso por teclado |
| Travessia | `intermissao_fluxo.rpy:143–154` inicia/termina transporte; `MAPA_MEIOS` recebe ônibus/metrô ambiente e quatro SFX de andar/elevador. Canal `rw_travel` em loop com fadein 0,25/fadeout 0,3 e volume do meio (0,6 ou 1,0 nos dados) | Revisar pontos de loop dos SFX curtos. Há banco para freio, porta ônibus/metrô, parada, elevador chegando e validar passagem, ainda sem ligação. Não tocar todos em toda viagem |
| Acerto/revisão em atividades | `feedback_positive.ogg` vira `ui/minigame_check.wav` nas cenas antigas; não há hook geral de resultado nas atividades e oficinas novas | Ligar `minigame_check`/`minigame_revise` ao resultado confirmado, não ao simples clique; `document_check` para conferência pertinente |
| Entrega/pendência de projeto | Assets `project_delivery`/`project_pending` presentes sem chamada | Ligar à confirmação efetiva da entrega e ao resultado, preservando texto claro |
| Mensagens | Roteiro toca vibração herdada; `message_send/new` sem chamada | Se necessário, ligar a envio aceito e recebimento efetivo, respeitando fila e erro; não tocar em polling |

## Fontes da uniformidade e perdas de feedback

`audio_local.rpy:263–272` configura dois canais de UI, ambos mixer `sfx`, sem loop. `config.play_channel` usa `rw_ui`; todo botão que herda `style.button` recebe `ui_confirm` e `ui_focus`. Eventos semânticos usam `rw_notice`, com volume relativo 0,7. Assim um clique pode tocar a confirmação curta em um canal e um aviso maior no outro. A herança concreta precisa ser conferida em jogo, especialmente para imagebuttons.

Os metadata UI explicam a semelhança sem exigir a hipótese de arquivo duplicado: `ui_confirm` (120 ms) e `favor_accept` (550 ms) usam frequências 523/784 Hz; `favor_complete` (780 ms) usa 523/659/784 Hz; `reward_object` (240 ms) usa 523/659 Hz; todos `numpy-synthesis`. Foco é 660 Hz por 55 ms. São variações da mesma paleta, com diferenças de envelope/duração; aceitar e concluir não são o mesmo arquivo genérico, mas podem parecer parentes próximos demais no contexto. As versões UI de mochila/notebook/câmera são extratos próprios de efeitos, não os WAV longos de SFX.

`rw_audio_ui:32–46` descarta eventos com prioridade menor **ou igual** nos 220 ms após o anterior, independentemente do nome. Prioridade maior entra, mas substitui o áudio anterior no mesmo `rw_notice`; após 220 ms qualquer prioridade pode entrar e interromper uma cue longa. Prioridade 3 não garante terminar `favor_complete` de 780 ms. Isso é política implementada; sem execução não se afirma ocorrência concreta de perda em uma partida.

O polling de screens percorre mochila → notebook → mapa → objeto: se duas mudanças forem percebidas na mesma interação, uma cue de mesma prioridade pode ser descartada. O observer de energia toca toggle em qualquer mudança, inclusive custos narrativos: a frequência desses pequenos tons precisa de escuta antes de acrescentar mais feedback. `rw_audio_after_load` reseta o histórico de screens/contexto, mas não o snapshot específico de conquistas; verificar carga/rollback e não confundir estado estático com execução aprovada.

Há ainda substituições legadas que mudam a semântica: todo `bus.ogg` vira porta de ônibus; `ambiente_reuniao.ogg` vira ambiente CAB em `sound`, ao mesmo tempo que o resolver pode tocar outro ambiente em `rw_ambience`. Isso não representa automaticamente freio/trânsito nem todas as reuniões. Corrigir ligações contextuais com o banco existente antes de produzir sons adicionais.

## Ordem recomendada e recursos novos

1. Resolver alarme e seus limites de início/fim; comparar original e alternativa controlada com escuta.
2. Preservar os eventos específicos já presentes, corrigindo interrupção/supressão apenas onde uma reprodução confirme perda. Para cues importantes, uma fila curta ou regra de substituição por evento pode bastar; não há motivo para criar um novo subsistema de áudio completo.
3. Ligar resultados de atividade e confirmação de entrega, depois mapa e gestos físicos claramente descritos. O banco existente cobre essas necessidades; não gerar novos assets só porque ainda não foram chamados.
4. Fazer uma sessão curta de escuta de UI com cliques, teclado, mochila, mapa, quest e conquista. Ajustar densidade e hierarquia; foco deve ser discreto, aceitação breve, conclusão reconhecível. Se a paleta continuar genérica após integração/ganho, produzir uma pequena família revisada de foco/confirmação/aceite/conclusão, com envelopes e intervalos mais distintos. Isso é necessidade artística condicional, não ausência física de arquivos.

Verificação futura em runtime: alarme nas duas cenas (avanço lento/rápido), viagem normal/pulada/transições desligadas, aceite+item+conquista consecutivos, conclusão seguida de abrir mochila, resultados corretos/revisão, navegação por teclado, carregar/rollback/skip e sliders de efeitos/voz. Esta auditoria não substitui esse playthrough nem marca a revisão humana dos metadata como concluída.
