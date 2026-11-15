# Re-revisão independente — sentinelas E8 `0e12821..1427fd3`

**I1, literal com porcentagem: ADDRESSED.** `tools/check_catalog_preservation.py` passou a exigir consumidor sintático reconhecido para excluir templates; a execução em memória confirmou que `images/100%completo.png` permanece na lista de referências, enquanto `images/%s.png` usado com `% tipo` é tratado como template. Os testes também cobrem literais com chaves, consumidores apenas em comentários/strings e uso ambíguo do template nomeado de emote.

**I2, sobrescrita e Call comentado: ADDRESSED.** O reconhecedor do tile confere bindings diretos únicos, encadeamento das guardas e ações suportadas; a execução em memória confirmou que sobrescrever `_disponivel` e substituir Call por Jump com Call em comentário são rejeitados, mantendo o caso canônico aceito. Os testes adicionais cobrem sobrescritas, guardas fora do bloco, ações e whitespace. A análise não interpreta Ren'Py arbitrário, efeitos indiretos nem macros: alteração legítima da estrutura reconhecida requer revisão da sentinela.

**SPEC: aprovado para os achados e escopo desta correção. QUALIDADE: aprovada para esta rodada.** Não encontrei nova quebra concreta no fix diff. Não se aprova o catálogo real, as artes R28 nem a suíte global por este parecer.

Li as saídas de 43 testes direcionados relatados, sem reexecutá-los. Comparei os JSONs anteriores e posteriores: findings integralmente iguais, `REVIEW`, zero erros e 30 revisões pendentes. Executei `git diff --check 0e12821 1427fd3` e o diff de produção/contrato/históricos indicado: ambos exit 0; não há alteração no contrato ou em `game/`. Os contraexemplos anteriores foram conferidos com Python em memória, sem criar fixtures ou modificar o checkout.

Os aceites de fontes e artes e os ensaios E8 continuam pendentes da coordenação e dos respectivos owners. Não fiz merge, limpeza, execução do SDK, audição ou alterações de arquivos do projeto.
