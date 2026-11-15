# Revisão independente — fixtures e sentinelas do catálogo

Escopo `4b0c46e..95ce414c698a84e38951f4ece535cf2b03968114`, branch Sol, revisão somente leitura. Não foram alterados produto, testes, contrato, hashes históricos ou assets; não foram executadas fixtures legadas nem usados saves da main. A revisão de Terra `047fbb7` é independente deste parecer.

## Veredictos

- **SPEC: reprovado.** As novas sentinelas ainda aceitam dois casos concretos em que o acesso ou a ação de UI fica inoperante.
- **QUALIDADE: reprovado para o checker.** A fixture de documento e a preservação histórica têm evidência positiva, mas o reconhecimento estático precisa rejeitar os casos abaixo antes de servir como proteção das propriedades prometidas.

## Achados

- **Critical:** nenhum.
- **Important I1 — `tools/check_catalog_preservation.py`, `_ui_action`: propriedades que desativam o botão passam.** O reconhecedor exige ID, action e guarda, mas ignora `sensitive False`. Em verificação independente exclusivamente em memória, parti do texto real de `95ce414` e acrescentei `sensitive False` na mesma indentação do `id` de `hud_mochila`, `portal_candidatar` e `portal_confirmar`; `_inventory_hover_valid` e `_intro_portal_valid` respectivamente retornaram `True` nos três casos. O botão deixaria de executar a ação apesar de a sentinela reconhecer ID e action. Não é exigência de interpretar Ren'Py arbitrário: é uma propriedade literal anuladora no próprio botão reconhecido. Acrescentar negativos para as três posições e rejeitar ou revisar propriedades que anulem a interação.
- **Important I2 — `docs/catalogo/preservation-contract.json` (`intro.inventory`) e `_intro_portal_valid`: acesso à mochila pode ser inalcançável.** A regra de `show screen inventory_button` é uma busca sem ancoragem de escopo de execução. Uma mutação em memória do texto real, trocando a linha principal por `if False:` seguido da mesma linha indentada, preservou todos os `patterns` e fez `_intro_portal_valid` retornar `True`. As três chamadas de currículo/portal/convite são protegidas por indentação, mas a ativação da mochila continua aceita dentro de guarda falsa. Exigir a ativação efetiva no nível suportado e adicionar regressão negativa. A presença das demais coletas não resolve esse caso.
- **Minor:** nenhum adicional.

## Evidências positivas e limites

- `game/tests/revisao_aprendizagem.rpy` espera o documento real `co_doc_ciclo_legado`, verifica título e primeira/última etapas, ausência de `co_ok_manutencao`, fecha com Esc e então alcança a choice. As asserções anteriores permanecem, sem novo Jump ou mudança de timeout.
- O reconhecedor associa IDs e actions pela hierarquia de indentação e rejeita guardas extras entre seus pais; AST restringe action/provider. Há negativos para chamadas comentadas/condicionadas, Return alternativo, ações embrulhadas e propriedades `id`, `action` e `hover` duplicadas. Esses negativos são úteis, mas não cobrem `sensitive False` nem o `show screen` sob guarda falsa, demonstrados acima. O limite de não interpretar toda a linguagem continua válido e não torna seguros esses casos locais concretos.
- Comparei os campos estruturados `baseline_commit`, `reviewed_source_changes`, `reviewed_asset_changes` e `assets`: iguais entre base e alvo. Os logs arquivados informam 79 testes Python OK; as três suítes SDK somam 40+16+10 casos e 204+78+32 asserções. `checker-final.txt` registra REVIEW, 549 verificações, zero erros e 31 revisões pendentes; isso não é PASS global. A igualdade dos 47 artefatos e a reparação textual UTF-8 sem nova execução são evidências relatadas em `protection-verification.json`; não as reexecutei integralmente.
- `git diff --check 4b0c46e 95ce414` não indicou problemas. As duas reproduções acima chamaram funções do checker com strings obtidas via `git show`, sem escrever fontes ou executar o motor; não foram repetidas as suítes completas nem houve playtest ou audição.

## Próximo passo

Corrigir I1 e I2 no reconhecedor e acrescentar casos negativos dirigidos, preservando hashes, revisões e fixtures sintéticas. Repetir os testes apropriados e verificar que as 31 pendências de revisão continuam explícitas; o parecer não condiciona essa correção a aprovação dos assets ou do catálogo global.
