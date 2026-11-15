# Re-revisão independente — correção I1/I2 do checker

Escopo `95ce414..5c8e4e6b776f9c74e984b36bdab394f1d9056ac2`, branch Sol, incluindo correção `8e5a8ae`. Revisão somente leitura: não alterei fontes, testes, produto ou contrato e não executei fixtures legadas nem SDK.

## Veredictos

- **I1: ADDRESSED.** Os três botões reconhecidos rejeitam `sensitive False` e propriedades `sensitive` duplicadas; o literal `True` com comentário continua aceito.
- **I2: ADDRESSED.** `show screen inventory_button` é exigido exatamente uma vez no nível principal suportado, pelo helper e pelo padrão do contrato.
- **SPEC: aprovado** para as duas correções solicitadas.
- **QUALIDADE: aprovado** para este lote; o reconhecedor permanece finito, com os limites já documentados.

## Achados

- **Critical:** nenhum novo.
- **Important:** nenhum novo.
- **Minor:** nenhum novo dentro do escopo desta correção.

## Evidências

- Reproduzi em memória, sobre textos obtidos do commit alvo via `git show`, os dois casos da revisão anterior. Os três botões com `sensitive False` retornaram `False` nos respectivos helpers; `show screen inventory_button` sob `if False` também retornou `False`. As fontes reais originais retornaram `True`. Os três botões aceitaram `sensitive True # sensitive False` e rejeitaram propriedades duplicadas `False` seguidas de `True`. Não escrevi fontes nem iniciei o jogo.
- Os novos testes percorrem `hud_mochila`, `portal_candidatar` e `portal_confirmar` com propriedades falsas, tabulação e comentários, e verificam os positivos. A regressão da guarda falsa verifica tanto o helper quanto o checker completo do fixture. Os testes anteriores de overrides, ações e comentários continuam no arquivo.
- A leitura do diff confirma somente alteração da regra `intro.inventory` no contrato, sem alterações de produto ou da fixture de aprendizagem. Comparei estruturalmente `baseline_commit`, `reviewed_source_changes`, `reviewed_asset_changes` e `assets` entre os commits: todos iguais. Os arrays completos de findings do checker final anterior e atual são iguais.
- Logs versionados registram 29 testes de catálogo PASS, 53 testes dirigidos PASS e checker real **REVIEW**, 549 verificações, zero erros e 31 revisões pendentes. O relatório de preservação informa os 47 hashes anteriores mantidos; não reexecutei a verificação integral desses arquivos. O RED de sete falhas/subfalhas e o probe anterior estão arquivados; não repeti a execução completa. `git diff --check 95ce414 5c8e4e6` não apontou problemas.

## Limites

Não se afirma que o checker interprete toda a linguagem de telas ou todas as guardas dinâmicas; a aprovação cobre os dois falsos positivos concretos e os padrões suportados. O SDK não foi repetido para esta mudança restrita ao checker e seus testes. As 31 revisões do catálogo e a limpeza de pasta bloqueada permanecem sob coordenação, sem alteração dos aceites históricos.
