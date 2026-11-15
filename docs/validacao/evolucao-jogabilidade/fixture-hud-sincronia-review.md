# Revisão independente do fixture HUD

Alvo: `6afb020..423ba575477c18a29bd48d28d0159f8e910e9268`, somente `game/tests/hud_faixa.rpy`. Sol, 15/11/2026. **SPEC: aprovado. QUALIDADE: aprovada. Findings: nenhum.** Sem merge, edição na main ou mudança de produto pelo revisor.

O caso `escolha_esconde_avisos` fixa transições 0 antes de entrar no cenário, guardando o valor anterior. O `after testcase` já existente restaura transições, texto maior e demais preferências. O timeout e as assertions de fila/choice permanecem iguais. Isso retira do teste focado no HUD a dependência de uma transição ainda em curso; não altera o ritmo da partida.

O caso novo compara o valor restaurado com o que o caso anterior guardou e confere texto maior. Seu encadeamento é intencional: rodei a **suite inteira**, não interpretei o PASS desse novo caso sozinho como prova de restauração. O relatório do autor também registra mutação do `after` com falha dessa assertion; não repeti essa mutação SDK nesta revisão.

Reteste independente no SDK **8.5.3.26051504 / Python 3.12.7**: **11 casos PASS, zero FAIL, 29 assertions**, 84,687 s no motor. Fonte exata do commit candidato, SHA256 `e02f0ed7084597904906651e24e7e2b4d3fb729f53b37cdbc2677b80c4e207a7`.

Usei outro snapshot lean em `X:/dev-tmp/Requirements-Whisper/sol-integracao-final-20261115a/sdk-hud-candidate`, copiando as fontes já verificadas e substituindo apenas o arquivo de teste pela versão obtida com `git show 423ba57:game/tests/hud_faixa.rpy`. O produto de `879fb8b` e `6afb020` foi comparado: nenhum diff em `game/` entre essas duas bases. Os assets atuais continuam somente em searchpath de leitura, e ambos os savedirs pertencem a X. O snapshot e o timeout originais foram preservados.

Comando do runner: `python X:/dev-tmp/Requirements-Whisper/sol-integracao-final-20261115a/retest-hud-candidate.py`; a chamada SDK completa está em `sdk-hud-candidate.txt`, resultado em `sdk-hud-candidate.json`. O diff do candidato contém somente esse teste e passou `git diff --check`.

O gate original da main mantém registrado seu timeout. Os probes independentes já mostravam clique imediato funcionando com transições 0 e mouse após espera/teclado funcionando com transições 2. A origem exata da transição pendente não foi identificada; não há atribuição a `with`/dissolve no label de teste. A correção é de sincronização do fixture, sem evidência de bloqueio do fluxo legítimo da escolha.

Não houve repetição da descoberta Python, de outros cruzamentos SDK, escuta ou full campaign. A integração pertence ao coordenador; o resultado do candidato só se aplica à main após integrar essa mesma versão.
