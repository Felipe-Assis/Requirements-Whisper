# Re-revisão independente — N3 fila de áudio

Escopo `0a26828..efc7c9fca0d39075b07ac9435065fd9d953fa07f`, branch Opus: produção `8a919ec` e evidência `efc7c9f`. Revisão somente leitura; não executei SDK no checkout canônico, fixtures de caminhos fixos ou testes que alterem produto/saves.

## Veredictos

- **I1: ADDRESSED.** As duas chamadas de `queue` passam `clear_queue=False`; o teste real entre interações confirma os três arquivos na ordem esperada.
- **I2: ADDRESSED para o cenário reproduzido.** O decisor sincroniza o registro com o canal; os casos reais de rollback e load não ressuscitam a conquista desfeita e preservam o novo contato após o resultado que o interrompe.
- **SPEC: aprovado** para N3, com os limites declarados do canal.
- **QUALIDADE: aprovada**, com observações menores de evidência e mute abaixo. N2 permanece como no lote anterior, sem alteração neste diff.

## Achados

- **Critical:** nenhum.
- **Important:** nenhum novo identificado no escopo dirigido.
- **Minor — teste de mute:** o relatório informa que o canal é parado pelo SDK e que não há caso dedicado a mute nesta rodada. Os gates de skip/rollback, dedup e prioridade continuam nos testes existentes; não afirmar que o novo sincronizador foi comprovado especificamente sob todas as mudanças de mute. Validar em integração se esse cenário for requisito de aceitação mais amplo.
- **Minor — `git diff --check` das evidências:** os cinco logs SDK brutos rastreados têm espaços finais e linhas finais em branco. O autor declara que os preservou como saídas brutas; `git diff --check 0a26828 efc7c9f -- game tools` está limpo, mas o check do intervalo completo não está. Não alterar silenciosamente os logs e seus hashes; tratar conforme a política de evidência da integração.

## Evidências

- A sincronização usa `renpy.music.get_playing` antes da decisão; não estima fim por duração WAV. A fila registra somente apresentação, fora do estado de jogo; o callback de load limpa registro e marcador de som cortado. A guarda de som cortado cobre o intervalo em que o SDK ainda informa o arquivo anterior durante fade, e uma mutação que a retira é relatada e arquivada como falha. O novo fake modela `clear_queue`, reset por interação e fade, melhorando a lacuna do fake anterior.
- Examinei os JSONs versionados: `green/n3_interacoes_separadas.json` informa `fb_adequado → achievement_unlocked → contact_unlocked`; após a marca em `green/n3_rollback.json` e `green/n3_load.json`, há `contact_unlocked → fb_adequado → contact_unlocked`, sem a conquista anterior. O segundo contato representa retomada do evento legítimo interrompido por prioridade maior, não segundo ganho do estado. O relatório também traz preempções repetidas e mesmo passo; os testes verificam arquivos reportados pelo canal, não timbre percebido.
- Os logs versionados registram RED da produção anterior, 30 testes Python dirigidos e 93 de regressão, SDK `audio_reacoes` 16 casos, `audio_local` 10, `emotes_personagens` 27 e lint limpo. Não repeti essas suítes. Conferi os SHA-256 dos **32 arquivos** listados no README contra os blobs Git de `efc7c9f`: todos coincidem. `voice_variants_ativas` e `reacoes_visuais.rpy` não foram alterados neste intervalo.
- As suítes `audio_favores` e `audio_direction` continuam relatadas como abortadas no preparo de `cgs.rpy:73`, fora deste escopo; não são PASS e a comparação com main não foi repetida nesta rodada. Sem SDK real de integração, não atribuo resultado adicional a elas.

## Limites

A reconciliação por nome de arquivo não distingue duas ocorrências simultâneas do mesmo arquivo: conforme relatório, pode repetir um ganho. Enquanto o SDK ainda identifica o som cortado e ele retorna à fila, um aviso menor pode esperar; esses limites não são prova de perda da sequência testada. A amostragem verifica o arquivo informado pelo canal, não mixagem, conforto, timbre ou audição humana; não se declara cobertura universal de fila ou campanha integral.
