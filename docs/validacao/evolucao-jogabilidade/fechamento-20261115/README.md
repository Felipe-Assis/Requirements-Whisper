# Verificação anterior aos novos feedbacks de 15/11

Esta pasta preserva a rodada da coordenação sobre `f37a95b`, anterior às revisões de Otávio, Edson, terraço, celular, emotes e continuidade solicitadas depois. Apesar do nome histórico da pasta, seus resultados **não são a validação do código final posterior**.

Naquela base, a descoberta Python executou 581 testes: nenhuma falha/erro e um skip opt-in de CG. O teste opt-in foi executado separadamente e passou. O lint 8.5.3 em snapshot de fontes no X: terminou sem diagnósticos. `provenance.json`, `source-records.json`, `python-results.json` e os logs registram a base exata, fontes, assets consultados e comandos. O manifesto registra hashes dos originais arquivados; finais de linha do checkout podem ser normalizados pelo Git.

O SDK usou snapshot, savedir primário e secundário no X: e assets consultados somente para leitura. A conferência de metadados dos saves canônicos ficou igual durante esta rodada isolada. Isso não comprova a sessão inteira: um lint canônico anterior coincidiu com atualização de `persistent`, conforme ressalvas gerais. Não houve restauração ou exclusão de saves reais.

`retention-inventory.json` é um inventário histórico de metadados, sem seguir reparse points nem ler o conteúdo de saves. Contém recursos preservados por bloqueio de exclusão, origem ambígua ou trabalho alheio; não é autorização para remover tudo que lista. A coordenação mantém responsabilidade pela revisão em 22/11/2026 ou antes de qualquer exclusão futura. Recursos retirados posteriormente constam nos relatórios mais novos.

Os relatórios de 15/11 mais recentes, com evidências próprias de cada mudança, ficam em `docs/arte/*-20261115`, `docs/validacao/celular-feedback-20261115` e `docs/reviews/2026-11-15-startup-continuidade-worker.md`. O catálogo interativo é `docs/catalogo/interacoes.html`.
