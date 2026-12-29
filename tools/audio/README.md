# Produção local de áudio

## Temas dos favores — 14/11/2026

As quatro escolhas do autor e as oito famílias adicionais autorizadas estão em
`docs/design/audio-favores-selecao.json`. Os temas da história usam chaves
`favor_*`; não substituir os arquivos dos lugares. A seleção de Joice usa o
mesmo master nas três histórias; Helena compartilha Mostra e Prova.

O lote adicional fica em
`X:\audio-local\producao\requirements-whisper-20261111\favores-trilhas-20261114`;
o piloto anterior continua em `favores-piloto-20261114`. Para retomada, usar
`favor_tracks.py plan`, `produce.py --plan docs/design/audio-favores-complemento-jobs.json --kind music --limit 2 --log-path <log exclusivo no X:>`,
`master_assets.py --root <pasta do lote>`, `favor_tracks.py install` e
`favor_release.py`, nessa ordem. Um processo por vez na GPU. O instalador geral
também reaplica a seleção dos favores quando esse arquivo existe.

`timesignature` segue o campo do ACE-Step instalado; `beats_per_bar` mede
semínimas para a emenda (3/4 = 3, 6/8 = 3). O padrão antigo continua 4.
As oito gerações pedem 92 s para resultar em loops de aproximadamente 85–90 s
após alinhamento e sobreposição; raw fica intacto. O compasso solicitado e as
medidas espectrais não comprovam percepção de gênero nem qualidade artística.

Ver `docs/catalogo/audio-favores.html` e a entrega JSON correspondente para
autoridade de escolha, receitas e limites. As oito faixas adicionais não têm
aprovação humana individual alegada; foram integradas sob autorização delegada.

Os modelos e seus ambientes ficam em `X:\audio-local`, fora do Git. Os arquivos desta pasta transformam o planejamento em lotes que podem ser retomados. Os resultados ficam em `X:\audio-local\producao\requirements-whisper-20261111`.

## Executar

Abra PowerShell na raiz do projeto completo (`Renpy Projects\Requirements-Whisper`). Antes de gerar, carregue o ambiente:

```powershell
. 'X:\audio-local\ambiente.ps1'
$env:ACESTEP_CHECKPOINTS_DIR = 'X:\audio-local\cache\acestep'
$env:ACESTEP_PROJECT_ROOT = 'X:\audio-local\repos\ACE-Step-1.5'
$env:PYTHONFAULTHANDLER = '1'
```

Execute **um comando de geração por vez**, para não disputar a VRAM:

```powershell
# Novos candidatos A/B; preserva os arquivos já gerados e seus metadados.
& 'X:\audio-local\repos\Qwen3-TTS\.venv\Scripts\python.exe' tools/audio/produce.py --kind voice_design --voice-batch-size 4

# Palavras/interjeições: somente personagens de audio-casting-escolhas.json.
& 'X:\audio-local\repos\Qwen3-TTS\.venv\Scripts\python.exe' tools/audio/produce.py --kind voice_base

# Risadas e suspiros, com as mesmas referências escolhidas.
& 'X:\audio-local\repos\chatterbox\.venv\Scripts\python.exe' tools/audio/produce.py --kind vocalization

# Música: processos curtos reduzem o custo de uma interrupção nativa no Windows.
# Repita até mostrar PENDING music 0.
& 'X:\audio-local\repos\ACE-Step-1.5\.venv\Scripts\python.exe' tools/audio/produce.py --kind music --limit 4

& 'X:\audio-local\repos\stable-audio-3\.venv\Scripts\python.exe' tools/audio/produce.py --kind ambience
& 'X:\audio-local\repos\stable-audio-3\.venv\Scripts\python.exe' tools/audio/produce.py --kind sfx
& 'X:\audio-local\repos\Qwen3-TTS\.venv\Scripts\python.exe' tools/audio/produce.py --kind ui
```

`--characters joice,st_mentora` filtra o elenco. `--limit 2` limita as tarefas pendentes. `--voice-batch-size` aceita 1, 2 ou 4; quatro foi testado nesta RTX 5070 Ti. Os metadados registram a seed real do lote, IDs e posição de cada candidato; para reproduzir uma tomada em lote, conservar esses dados e a mesma ordem. Um arquivo só é pulado quando existe e seu SHA-256 corresponde ao metadado. Não sobrescreva manualmente os resultados; guarde revisões com outro nome. Os prompts dos candidatos existentes ficam nos metadados da tomada, mesmo quando a direção para gerações futuras muda.

Depois dos lotes:

```powershell
# Música -20 LUFS, ambiente -26 LUFS, efeitos físicos em torno de -20 LUFS.
# Limite de pico tem prioridade; sons <400 ms não recebem normalização LUFS.
& 'X:\audio-local\repos\chatterbox\.venv\Scripts\python.exe' tools/audio/master_assets.py
& 'X:\audio-local\repos\Qwen3-TTS\.venv\Scripts\python.exe' tools/audio/check_assets.py

# Testes sem carregar modelos nem usar GPU.
& 'X:\audio-local\repos\chatterbox\.venv\Scripts\python.exe' -m unittest discover -s tools/audio -p 'test_*.py'
```

Na conferência final do lote inteiro, acrescente `--require-complete` a `check_assets.py`; essa opção falha se algum ID planejado estiver ausente. Durante a produção, a conferência normal registra o que falta sem tratar a geração ainda em curso como erro. O carregador do Qwen consulta metadados do Hugging Face mesmo com os pesos em cache; o modo `HF_HUB_OFFLINE=1` não funcionou neste caminho.

## Escuta e referências

Abra `AUDICAO.md` na pasta de produção. `raw` preserva as saídas dos modelos; `masters` contém música/ambiente/foley editados em WAV float; `entrega` contém PCM16 ou OGG; `audicao/vozes` contém as referências A/B. A pasta `metadata` registra o prompt, seed, edição, hash e estado de cada tomada. As referências selecionadas não recebem nova normalização depois de usadas no Base.

As escolhas, incluindo as seis iniciais preservadas, estão em `docs/design/audio-casting-escolhas.json`. Joice utiliza `casting__st_mentora__b`; Tainá utiliza A. Cada pessoa tem uma referência diferente. Acrescentar outra escolha exige comparar os candidatos; um A ainda não ouvido não é aprovação. A direção para os próximos candidatos é português brasileiro do Rio de Janeiro, carioca discreto, preservando os contrastes individuais das fichas. Vinícius é a exceção: nasceu em Campinas e fala como paulista. Dona Nair nasceu em Feira de Santana. As decisões estão em `docs/personagens.md`.

O Base não recebe `instruct` emocional. Cada reação é uma proposta de interpretação; pontuação não garante diferença entre “ah” de compreensão e surpresa. Chatterbox recebe somente tags não verbais, sem frases em inglês. A continuidade da voz, a emissão correta e o sotaque exigem escuta.

`docs/design/audio-ligacoes-cenarios.json` guarda a proposta original e suas anotações. Os vínculos usados no jogo ficam em `game/data/audio_local.json`. A reinstalação com `tools/audio/install_game.py` preserva esses vínculos ao atualizar os arquivos de áudio. Se o manifesto estiver ausente, recupere-o do Git antes de reinstalar. O inventário descreve os gatilhos dos objetos, HUD, mapa, travessias e favores.

## Retomar e conferir

Se o processo encerrar, preserve os arquivos completos e repita o comando. A exportação OGG usa blocos curtos para evitar stack overflow observado na libsndfile do Windows. O ACE-Step também teve uma interrupção nativa durante offload depois de várias trilhas; preserve o log, rode em processo novo e não instale dependências por tentativa. O cache de progresso do ACE-Step fica no repositório do sintetizador, fora do jogo.

A masterização valida os arquivos em staging antes da troca e registra a operação em `.mastering` na pasta de produção. Se houver interrupção entre a troca e o metadado, a próxima execução conclui a operação. Preserve o journal e os stagings até a recuperação. Um arquivo alterado fora da produção interrompe essa recuperação. Para bancos vocais, trocar a referência escolhida torna as tomadas da referência anterior pendentes de geração; o hash da referência faz parte da conferência de retomada.

`verificacao.json` informa contagem gerada e prevista e falhas técnicas. Não comprova que a fala corresponde ao texto, que um ruído representa o objeto correto, que a emenda musical é boa ou que um gatilho do jogo funciona. Esses pontos são conferidos na audição e, após aprovação, no motor. Nenhum serviço precisa rodar durante o jogo.

## Revisão do fluxo, complementos e mix

Consulte `docs/design/audio-revisao-fluxo.md` e o CSV de inserções antes de integrar. Os complementos ficam em uma subpasta própria; não sobrescrevem as 528 tomadas originais. `audio-complementos-jobs.json` contém gerações por modelo; `audio-ajustes-mix.json` contém somente derivações CPU. `audio-revisao-entrega.json` reúne ambos para a conferência completa, pois compartilham a mesma pasta de saída.

No diretório deste projeto, depois de carregar `X:\audio-local\ambiente.ps1`:

```powershell
# Retomar somente as gerações pendentes. Um modelo por vez na GPU.
& 'X:\audio-local\repos\ACE-Step-1.5\.venv\Scripts\python.exe' tools/audio/produce.py --plan docs/design/audio-complementos-jobs.json --kind music --limit 2
& 'X:\audio-local\repos\stable-audio-3\.venv\Scripts\python.exe' tools/audio/produce.py --plan docs/design/audio-complementos-jobs.json --kind ambience
& 'X:\audio-local\repos\stable-audio-3\.venv\Scripts\python.exe' tools/audio/produce.py --plan docs/design/audio-complementos-jobs.json --kind sfx

# Derivações e masterização devem rodar em sequência na mesma pasta.
& 'X:\audio-local\repos\chatterbox\.venv\Scripts\python.exe' tools/audio/review_mix.py
& 'X:\audio-local\repos\chatterbox\.venv\Scripts\python.exe' tools/audio/master_assets.py --root 'X:\audio-local\producao\requirements-whisper-20261111\revisao-fluxo-20261111'
& 'X:\audio-local\repos\chatterbox\.venv\Scripts\python.exe' tools/audio/preview_mix.py
& 'X:\audio-local\repos\chatterbox\.venv\Scripts\python.exe' tools/audio/check_assets.py --plan docs/design/audio-revisao-entrega.json --require-complete
```

As receitas registram hashes das fontes; fonte musical alterada interrompe a retomada antes de carregar o modelo. Mudar a referência ou os parâmetros de um cover torna a tomada pendente. Para comparar artisticamente duas receitas, prefira outro ID/caminho. Nas alternativas de EQ, `raw` preserva a fonte sem filtro; o corte é aplicado antes de emenda/loudness. A retomada verifica a receita para não filtrar novamente. Nos recortes de UI, `raw` já é o gesto extraído; a fonte completa permanece no pacote original.

Os alvos de loudness e cortes por arquivo ficam nos planos. Pico tem prioridade sobre LUFS; UI muito curta usa ajuste por pico. A prévia de 38 segundos é uma demonstração fora do jogo. Aprovação artística e funcionamento no motor permanecem etapas distintas.

## Atualizar a audioteca HTML

Rode `tools/audio/catalog.py` com o Python do Chatterbox na raiz do projeto. O comando confere os hashes das 600 tomadas, produz recortes OGG em `docs/catalogo/amostras-audio`, grava `audio-data.js` e reconfere cobertura e âncoras narrativas. A retomada reutiliza amostras quando fonte, receita e hash continuam iguais. A prévia é separada das 600 tomadas. `docs/catalogo/audio.html` funciona offline; não usa os caminhos absolutos do X: para reproduzir. Metadados preservam a localização do original.


## Casting delegado e risadas

As 59 referências estão fixadas em `audio-casting-escolhas.json`: seis escolhas diretas do autor e 53 por direção delegada. Não atribuir às 53 a marca de escolha individual do autor. As novas opções C ficam em `audio-casting-retomadas.json`; `build_jobs.py` as conserva ao reconstruir o plano. Os A/B anteriores continuam como histórico de comparação.

`--voice-batch-size 8` foi testado no Qwen Base nesta RTX 5070 Ti; o lote nunca cruza personagem ou referência. O VoiceDesign foi testado até quatro. O Base registra seed efetiva, IDs e posição no lote; reproduzir exige conservar a composição do lote. Os seis bancos existentes são reutilizados quando hash e referência continuam iguais.

Cada pessoa tem oito palavras/interjeições, dois takes cada, e cinco famílias de vocalização, dois takes cada. As três famílias novas de riso usam tags suportadas, temperatura e edição de duração/intensidade. `prepare_vocalization` não muda o pitch; raw preserva a geração completa. Alterar receita de riso torna a entrega pendente, mesmo com a mesma referência.

## Reações e feedback — 14/11/2026 (E7)

Tudo em CPU e sem modelo. A ordem de retomada é:

```powershell
py -3 tools/audio/apply_voice_curation.py            # deixas da curadoria -> audio_voice_cues.json
py -3 tools/audio/apply_voice_curation.py --refresh  # reancora linhas deslocadas por outras edições
py -3 tools/audio/install_reacoes.py                 # fb_* + 2º take do banco; idempotente
py -3 tools/audio/voice_density.py --md saida.md     # densidade estática por grupo/cena
```

`feedback_family.py` sintetiza a família `fb_*` com semente fixa (motivos próprios em Ré maior, timbre de lâmina de madeira, ruído filtrado). Não usa samples nem melodias de terceiros. A seleção de variantes usa apenas o segundo take de `audio-vozes-banco.json` que cumpre duração e pico. `install_game.py` reaplica essas adições ao reconstruir o manifesto. Nenhuma escuta humana é alegada nesses arquivos.
