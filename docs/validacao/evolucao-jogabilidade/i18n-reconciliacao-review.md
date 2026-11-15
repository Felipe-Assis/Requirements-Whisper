# Revisão E8 — reconciliação de i18n em 18ac124

**SPEC: NÃO APROVADO. QUALIDADE: NÃO APROVADA**, por uma lacuna concreta no detector de placeholder ativo. A reclassificação e os 32 comentários foram conferidos independentemente; não identifiquei perda das fontes originais.

## Important — teste aceita texto ativo desatualizado

Em tools/test_localizacao.py:46–50, placeholders_desatualizados compara apenas o original comentado ao conjunto de falas do roteiro; falas_originais em :29–36 usa a próxima linha ativa apenas para decidir se há bloco ativo e não examina seu conteúdo. O caso negativo em :85–94 muda o comentário, mantendo a linha ativa correta: portanto não testa o inverso.

Reprodução independente, em memória, das funções extraídas do commit: com roteiro "{i}Fala nova.{/i}", comentário # "{i}Fala nova.{/i}" e linha ativa "Fala antiga.", a função devolve [] em vez de sinalizar o ID. Um placeholder português defasado pode continuar visível mesmo após atualizar o comentário, e a suíte passa. Acrescentar caso negativo que altere apenas o placeholder ativo e validar sua ligação ao roteiro, preservando distinção entre placeholder português e traduções inglesas legítimas. A falha é de cobertura do verificador; não encontrei evidência de linha ativa efetivamente alterada neste lote.

## Itens conferidos

- Os 728 legacy_id permanecem na mesma ordem, e files[], date, origin e note são idênticos ao snapshot de 7da77b6. Exatamente 19 entradas mudaram: seis arquivadas e 13 migradas para strings, com previous_current_id e histórico coerente.
- Os 19 IDs existiam nas versões anteriores aos respectivos commits fbde57b, 080b2d0 e df02065; os 15 destinos declarados das 13 entradas migradas existem no código de documentos e em blocos de strings inglesas. A verificação é de vínculo textual, não prova de tradução inglesa completa.
- O diff dos oito arquivos TL altera 32 comentários; ao remover {i} e {/i}, cada comentário novo coincide com o anterior. Todas as linhas não comentadas desses arquivos permanecem iguais, incluindo IDs e falas ativas. A matriz registra 32 pares e o autor registra 38 arquivos e 2.461 linhas ativas iguais.
- O relatório do autor declara Python 9 OK, SDK localizacao 6/6, traducao_abertura 4/4, documentos_estudos 17/17 e lint limpo. Os logs da pasta exclusiva foram removidos conforme o relatório; trato esses números como relato, não execução independente. Não executei suítes nem usei os dois JSON entre_False/entre_True, invalidados pela sobrescrita acidental. O inglês continua parcial e muitos blocos são esqueletos em português.

## Identificação do conteúdo revisado

SHA-256 dos blobs Git 18ac124:
- tools/test_localizacao.py: 4850c9b968382222074563061a79cee4736cbec2fb662d91c3928504f843b613
- docs/validacao/recuperacao-ingles-local.json: e22ae878b18f9f01cccae0deef25b6d8e30cf231966eef7ebcead8492d995b9a
- docs/validacao/evolucao-jogabilidade/i18n-reconciliacao-20261115.json: 5a4d9378565b78dc560c5f061ff8998b5bcfb9faaebd8cdcd6e8d1e072871950

Não modifiquei testes ou fontes. Próximo passo: corrigir a cobertura do detector e rever a regressão negativa de texto ativo, sem exigir tradução integral nesta entrega.
