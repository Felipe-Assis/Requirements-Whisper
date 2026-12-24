# Direção de áudio

O áudio combina música de lugar e de situação, ambiência, efeitos de ações, avisos da interface e vocalizações curtas de personagens. O jogo reproduz arquivos locais; os modelos e ferramentas usados na produção não rodam durante a partida. Não há dublagem integral das falas.

Os vinte favores têm doze temas próprios, com chaves `favor_*` que não
substituem as músicas dos lugares. As cinco histórias de Joice compartilham
`favor_joice`, com ganhos 0,45/0,40/0,35; Mostra e preparação/devolutiva da
Prova compartilham `favor_helena`. O jardim continua independente. A visita
livre usa o lugar, e o dono da atividade é restaurado ao sair. A
[matriz de etapas](audio-favores-matriz.csv) separa cálculo de percurso no SDK.
Na [audioteca final](../catalogo/audio-favores.html), quatro temas têm escolha
explícita do autor e oito têm produção/integração delegada. As duas alternativas
não escolhidas do [piloto histórico](../catalogo/audio-favores-piloto.html)
continuam preservadas à parte. Receitas, seeds, hashes, medições e autoridade
de escolha estão na [entrega](../design/audio-favores-entrega-20261114.json).
Não se atribui audição humana individual às oito faixas delegadas.

Depois do primeiro favor concluído, a recompensa opcional é um tocador na
mochila. Quem adiar pode recebê-lo depois pela própria mochila. Ele mostra
somente músicas encontradas nesta partida, registradas desde antes da aquisição
quando o canal começa de fato, inclusive com mute. Menu, previews, skip e MP3
legados transitórios não alimentam a coleção. Save/load e rollback acompanham
posse, coleção e escolha; reiniciar a campanha limpa tudo.

A escolha manual dura até o fim do dia, com retorno imediato à trilha da
história. Silêncios de prova, projeção e pausas dirigidas suspendem e depois
retomam a escolha. Fim do dia a limpa; tensão e celebração não suspendem por si.
O mixer musical, ganho da cena, crossfade e redução durante voz continuam
valendo. Intermissão e agenda recalculam o contexto, sem restaurar a captura
de uma faixa manual já desativada. O canal continua decodificando no mute,
silenciosamente, para confirmar início real sem pressupor escuta.

## Camadas e gatilhos

| Camada | Papel | Fonte principal |
|---|---|---|
| Música | Dá identidade ao lugar e acompanha foco, tensão, comemoração e encerramento | [audio_local.json](../../game/data/audio_local.json), [rw_audio_direction](../../game/logic/audio_local.rpy) |
| Ambiência | Situa escritório, rua, sala, chuva, animais e projeção | [bindings por fundo](audio-por-fundo.csv), [audio_local.rpy](../../game/logic/audio_local.rpy) |
| Efeitos de cena | Materializam ação narrada, como porta, objeto e passos | [audio_sfx_cues.json](../../game/data/audio_sfx_cues.json) |
| Efeitos da interface | Confirmam foco, escolha, aceite, posse, conclusão e viagem | [assets.ui](../../game/data/audio_local.json), [HUD](../../game/scripts/mechanics/hud_faixa.rpy) |
| Vocalizações | Concordância, dúvida, percepção, surpresa e pequenas risadas | [audio_voice_cues.json](../../game/data/audio_voice_cues.json), [audio_local.rpy](../../game/logic/audio_local.rpy) |
| Transição | Marca chegada e fim de dia sem prolongar a trilha anterior | [audio_transition_cues.json](../../game/data/audio_transition_cues.json) |

O registro local contém 89 chaves musicais, 60 de ambiência, 73 efeitos e 57 avisos de interface. Há 59 identidades na tabela de vozes, incluindo falantes que não equivalem aos 47 objetos `Character` do inventário. Essas quantidades descrevem tabelas, não número de músicas ou vozes necessariamente ouvidas numa campanha. [audio-recursos.csv](audio-recursos.csv) lista cada chave e arquivo.

## Música por situação

| Situação | Direção em uso |
|---|---|
| Moradia e cidade | `casa`, `casa_noite`, `republica`, `cidade`, `onibus`, `metro` |
| Ponto de ônibus com Joice | silêncio na chegada, `joice_ponto` na espera e `joice_valsa` a partir do beijo; `joice_calma` baixa na ligação |
| Saúde | `saude_escritorio`, `saude_escuta`, `saude_foco`, `saude_celebracao` e música do ambulatório |
| GranaGo | `startup`, `startup_foco`, `startup_tensao`, `startup_celebracao`, `startup_apresentacao` |
| Compasso | `corporativo`, `corporativo_foco`, `corporativo_tensao`, `corporativo_plantao`, `corporativo_celebracao` |
| Estudo e convivência | `estudo`, `campus`, `campus_noite`, `cafe`, `terraco`, `refeitorio` |
| Joice | `joice`, `joice_chuva`, `joice_noite` e contexto do lugar |
| Favores | `feira`, `galeria`, `academia`, `pontes`, `patio_animal`, `cineclube`, `jardim`, `varal`, `orla_parque` |
| Resultado e créditos | `epilogo_reflexivo` e `menu`, conforme o contexto |

A seleção final considera fundo, rota, label, momento declarado e se uma atividade está aberta. O mesmo escritório pode usar música social, foco ou tensão. A CG do demo day tem direção de apresentação e muda para reflexão no resultado. O silêncio também é um estado escrito, como no momento específico da comemoração corporativa.

Por isso, [audio-por-fundo.csv](audio-por-fundo.csv) mostra o **vínculo base**, não a trilha definitiva de toda cena nesse fundo. [recursos-por-cena.csv](recursos-por-cena.csv) inclui comandos explícitos do roteiro, mas a direção automática fica nos helpers. Uma auditoria que lê só `play music` deixa de fora parte importante da trilha atual.

## Transições, voz e legibilidade

A música principal continua no mixer de música. [audio_crossfade.rpy](../../game/logic/audio_crossfade.rpy) usa um canal auxiliar apenas para a cauda da faixa anterior quando a posição permite sobreposição segura. Trocas interrompidas, skip e rollback usam caminhos controlados e limpam a cauda. Isso evita tratar dois canais como duas músicas independentes persistentes.

As vocalizações vêm de padrões de fala e de cues com personagem, texto e arquivo de origem. O espaçamento evita repetir a voz da mesma pessoa a cada linha. Skip e rollback suprimem efeitos oportunistas; carregamento e retomada precisam respeitar o estado de áudio da cena. O sistema reduz música em contextos de fala e seleciona intensidade conforme a atividade.

Ao conferir uma história, escute entrada, mudança de assunto, CG, escolha, saída e retorno ao mapa. Verifique se a fala curta é da pessoa certa, se o som corresponde à ação e se o ambiente anterior para ao sair. Arquivo presente, binding declarado ou teste de seleção não comprovam volume confortável, ausência de fadiga ou qualidade percebida numa escuta completa.

## Reações, feedback e emotes (evolução de 14/11/2026)

**Gestos vocais.** Além dos prefixos literais (`Uhum`, `Hum`, `Ah`…) e das deixas por fala, [audio_voice_rules.json](../../game/data/audio_voice_rules.json) infere um gesto não lexical pelo sentido da abertura (concordância, compreensão, hesitação, surpresa, riso ou suspiro escritos). Palavras ditas (`sim`, `não`, `certo`) continuam exigindo o texto. A inferência fica em silêncio em atividade, nos momentos `foco`/`problema`/`silencio`/`projecao`, com documento ou tela modal aberta e em linhas `(mensagem…)`. Ela respeita o espaçamento por pessoa e deixa três falas entre gestos automáticos. Deixas editoriais têm precedência: a curadoria de 14/11 está em [curadoria_vozes_20261114.json](../../tools/audio/curadoria_vozes_20261114.json) e é aplicada por `tools/audio/apply_voice_curation.py`.

**Variantes.** Os 70 gestos mais usados têm o segundo take real do banco instalado (`<reacao>_b.wav`, ver [audio-vozes-variantes-20261114.json](../design/audio-vozes-variantes-20261114.json)). Ninguém ouviu nem transcreveu esses takes, então `voice_variants_ativas` fica `false` e o jogo toca sempre o preferido. Depois do A/B humano, ligar a chave faz os takes alternarem por pessoa e reação. Nada é sintetizado de novo.

**Densidade.** `py -3 tools/audio/voice_density.py --md saida.md` simula as regras na ordem textual das cenas. Na Saúde S1–S4 a média passou de 21,7 para 6,2 falas elegíveis por reação, e o maior trecho sem reação caiu de 46 para 26 falas. Isso mede cobertura, não ritmo nem conforto de escuta.

**Feedback semântico.** O dono de um resultado chama `rw_audio_feedback(evento)` uma vez, no ponto da mutação: `confirmacao`, `adequado`, `revisar`, `apoio`, `registro`, `item_recebido`, `item_emprestado`, `item_devolvido`, `mensagem`, `missao`, `conclusao`, `fim_dia`, `acesso` ou `kit`. O manifesto (`feedback` em `audio_local.json`) decide o arquivo. Um evento fora da tabela devolve `None`, para o chamador poder usar outro som. `rw_audio_ui` e `rw_audio_feedback` passam por um único `_rw_audio_notice`:
  - Um som de prioridade maior em curso não é cortado.
  - Uma rajada de prioridade igual ou menor em 0,22 s também não corta o anterior.
  - Nos dois casos, ganhos (prioridade ≥ 2) entram na fila e foco ou confirmação (prioridade 1) são descartados.

  O mesmo evento na mesma fala, em menos de 1 s, é ignorado. Skip e rollback silenciam. A etapa de favor (`atualizado`) sai como `missao`. A família original `fb_*` é gerada por `tools/audio/feedback_family.py` ([medições](../design/audio-feedback-piloto-20261114.json)). Item recebido/emprestado/devolvido, missão, conclusão e fim do dia continuam com os sons já integrados (`item_*`, `favor_update`, `favor_complete`, `day_end`). O piloto fica registrado em `pilot` para comparação humana.

**Emotes.** `vn_emote_mostrar(tag, tipo)` e `vn_emote_limpar()` ficam em [reacoes_visuais.rpy](../../game/scripts/mechanics/reacoes_visuais.rpy). O sinal vale só para a fala em que foi pedido, ancorado à cabeça medida no alpha de cada pose ([emotes_cabecas.json](../../game/data/emotes_cabecas.json)). A tela fica na camada `master` e acompanha a câmera (`cam_foco`) junto com o sprite. Ela desvia de cabeças vizinhas, do sinal de releitura e da coluna de avisos da HUD. Se os dois lados estiverem bloqueados pelos avisos, o sinal espera oculto. Ele some ao avançar e em menu, tela modal, CG, skip, rollback, load ou ausência do personagem. Nos favores, `favor_<nome>` é resolvido para a tag genérica `favor_pessoa`. No celular, `vn_emote_icone(tipo)` entrega o sinal estático para a tela do chat. Com movimento reduzido o sinal é estático. `persistent.vn_emotes` desliga tudo. Os momentos editoriais estão em [emotes_cenas.json](../../game/data/emotes_cenas.json), gerados de [curadoria_emotes_20261114.json](../../tools/curadoria_emotes_20261114.json) por `tools/apply_emote_curation.py`. O registro casa por arquivo e fala, nunca pela pontuação. O sinal de releitura de documento continua separado e é obstáculo para o emote.

## Arquivos de produção e arquivos reproduzidos

[tools/audio/README.md](../../tools/audio/README.md) explica produção, edição, masterização e instalação. Amostras e alternativas de casting em documentação não devem ser confundidas com os arquivos escolhidos em `game/data/audio_local.json`. O catálogo de áudio HTML permite ouvir arquivos; só o vínculo no runtime define qual é chamado. A [matriz de recursos](audio-recursos.csv) usa os vínculos locais, não o catálogo de propostas de produção.
