# Revisão independente — rollback com fade em rw_notice

Escopo dirigido da produção integrada `efc7c9f..ca705e10509a158f5bf6df7a6d3a34a4c845e723`: merge `75a1991`, correção `74aa276` e evidência `ca705e1`, incluindo prova de mute `cb01735`. O merge contém trabalho de outros owners; este parecer avalia somente a correção de áudio e suas evidências. Não alterei fontes, testes, logs ou hashes, nem executei SDK no checkout canônico.

## Veredictos

- **SPEC: aprovado** para a correção dirigida do rollback com fade e da limpeza de estado transitório no load.
- **QUALIDADE: aprovada**, com os limites de escopo e de audição abaixo.

## Achados

- **Critical:** nenhum.
- **Important:** nenhum identificado no escopo dirigido.
- **Minor — logs brutos:** os logs SDK versionados mantêm espaços finais e linhas em branco; o autor explicitou a exceção para preservar os hashes. `git diff --check 75a1991 ca705e1 -- game tools` está limpo; não reformatar os logs sem tratar seus pins.

## Evidências

- Comparei blobs: `75a1991:game/logic/audio_local.rpy` e `d2180f3` são ambos `f196e18a71a5cc3746284ff5aee8d4a5683d8a01`, portanto o RED usou a produção N3 integrada. A correção `_rw_audio_notice_limpar` apaga deque, marcador de corte, rajada e dedup, sem `default`, mutação de score, itens, contatos ou novos sons. O callback de load chama o helper; `config.interact_callbacks` o chama quando `renpy.in_rollback()`.
- Consultei o SDK local: `renpy/display/core.py:2452-2453` invoca `interact_callbacks` no início da interação e `renpy/exports/rollbackexports.py:63-70` define `in_rollback()` pela combinação de rollback do log e `game.after_rollback`. O gate de áudio continua recusando eventos durante rollback/skip. No caso testado, a limpeza ocorre antes do contato legítimo e a proteção de som cortado continua válida após ele.
- Examinei `green/r1/n3_rollback_fade.json`: na sonda `no_contato`, o canal ainda informa `achievement_unlocked` desfeito; o registro após resultado contém `fb_adequado, contact_unlocked`, e o canal depois da marca apresenta apenas resultado e contato. O log de decisões inclui `ui contact_unlocked` e requeue apenas do contato. O fade de 3 s é exclusivo da fixture para tornar a janela determinística, não configuração de jogo. O contato novo não é perdido no caso testado.
- O relatório distingue corretamente o RED: rollback real reproduziu reemissão; load real já passava e a perda por rajada imediata foi observada no fake. Não há base para afirmar que o SDK real de load falhava. O reset de rajada/dedup evita carregar o estado anterior; testes de mutação arquivados falham ao remover limpeza ou reset, e a produção foi restaurada segundo o relatório.
- Os logs versionados registram 32 testes Python PASS, seis seletores SDK dirigidos para rollback/load, mute e skip, mais duas rodadas dos dois casos de rollback, e lint limpo. Não reexecutei essas provas. Conferi SHA-256 dos **38 arquivos** listados no README contra os blobs Git de `ca705e1`: todos coincidem. A sequência reportada pelo canal é evidência de ordem, não de audição humana.

## Limites

A prova alarga a janela do fade apenas na fixture; não é campanha integral nem prova de todos os padrões de interação. Repetição de aviso idêntico após load é permitida pela limpeza do dedup, conforme contrato declarado. As suítes `audio_favores` e `audio_direction` continuam fora do escopo por aborto em `cgs.rpy:73`; não são PASS. Não houve escuta para avaliar timbre, mixagem ou conforto; a prova anterior de mute é de estado/canal, não percepção sonora.
