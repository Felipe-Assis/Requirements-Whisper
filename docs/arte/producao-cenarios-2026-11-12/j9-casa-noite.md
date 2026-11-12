# J9 — revisão dos estudos à noite

- [x] Inspecionar J9 final e BG casa_noite; preservar J9 e seu hash.
- [x] Gerar variante via image_gen; revisar identidade, mãos, folhas e iluminação.
- [x] Instalar bytes nativos 1672×941 e conferir hashes/dimensões.

`game/images/cgs/j9_casa_noite.png` resolve o encontro da semana 6 da Startup, que começa às18h, conservando a mesma função narrativa e o figurino casa. J9 diurna permanece intacta; backup em `j9-casa-noite-originais/j9_casa.png`. JSON contém referências/hashes, prompt integral e fonte nativa preservada.

QA visual: mesma câmera, sorriso, olhar, mãos, cardigã verde, calça terracota, brincos e colar; cachos permanecem pretos. As duas versões do desenho continuam nas mesmas posições. Céu azul-escuro, montanha em silhueta e janelas acesas; manchas de sol eliminadas da mesa/piso, substituídas por luz superior do ambiente, com sombras de contato e madeira/papel legíveis. Não houve filtro global nem novos objetos.

Integração: no mesmo gancho de `joice_semana_6`, ramo ouvir e casa/roupa casa, escolher esta CG à noite; J9 original segue16–18h. Usar a mesma função existente para reconhecer noite, sem mudar relógio nem cobrar novamente. A arte já é noturna: não aplicar `cg_noite`. Manter entrada limpa por clique e saída antes do menu, como no roteiro. Continuidade do diálogo e consequências inalteradas; não afirmar que jogador presenciou teste ausente.

Limite: inspeção estática, sem SDK; integrador testa acesso nas três rotas e a captura com UI/transições. Igualdade pixel a pixel não garantida. Nenhum runtime, áudio, HTML ou commit alterado. TodoWrite indisponível; checklist registra etapas.
