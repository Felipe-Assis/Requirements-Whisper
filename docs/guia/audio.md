# Direção de áudio

O áudio combina música de lugar e de situação, ambiência, efeitos de ações, avisos da interface e vocalizações curtas de personagens. O jogo reproduz arquivos locais; os modelos e ferramentas usados na produção não rodam durante a partida. Não há dublagem integral das falas.

Os quinze favores têm doze temas próprios, com chaves `favor_*` que não
substituem as músicas dos lugares. As três histórias de Joice compartilham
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

O registro local contém 44 chaves musicais, 60 de ambiência, 73 efeitos e 57 avisos de interface. Há 59 identidades na tabela de vozes, incluindo falantes que não equivalem aos 47 objetos `Character` do inventário. Essas quantidades descrevem tabelas, não número de músicas ou vozes necessariamente ouvidas numa campanha. [audio-recursos.csv](audio-recursos.csv) lista cada chave e arquivo.

## Música por situação

| Situação | Direção em uso |
|---|---|
| Moradia e cidade | `casa`, `casa_noite`, `republica`, `cidade`, `onibus`, `metro` |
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

## Arquivos de produção e arquivos reproduzidos

[tools/audio/README.md](../../tools/audio/README.md) explica produção, edição, masterização e instalação. Amostras e alternativas de casting em documentação não devem ser confundidas com os arquivos escolhidos em `game/data/audio_local.json`. O catálogo de áudio HTML permite ouvir arquivos; só o vínculo no runtime define qual é chamado. A [matriz de recursos](audio-recursos.csv) usa os vínculos locais, não o catálogo de propostas de produção.
