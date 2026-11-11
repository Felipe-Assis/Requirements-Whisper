# Preservação na integração dos favores e da HUD

Revisão do coordenador em 11/11/2026, sobre os diffs da base canônica. Esta revisão autoriza mudanças específicas; não transforma testes isolados em partidas humanas completas.

## Mochila

O botão conserva os PNGs `item mochila_idle` e `item mochila_aberta_vazia_idle`, a ação `ShowMenu("inventory_screen")`, o texto alternativo e `focus_mask True`. A alteração de posição é deliberada: a HUD aprovada pelo usuário reúne a mochila e os demais indicadores na faixa superior. O botão agora tem identificador `hud_mochila`, transformação `hud_mochila_escala`, `xpos 22` e `ypos (HUD_TOPO + 6)`. Assim, exigir as antigas coordenadas `(30, 30)` impediria a composição solicitada sem proteger uma funcionalidade.

A regra `inventory.hover` mantém a exigência das imagens, da ação e da máscara e passa a conferir essa ancoragem explícita. Não autoriza remover hover, trocar imagens ou perder o acesso ao inventário. A seção adicional de itens dos favores não substitui os itens anteriores.

## Mapa e tempo livre

O diff de `game/logic/intermissao.rpy` acrescenta pontos de extensão dos favores à lista de locais, opções e rótulos; os locais passam pelo estado de disponibilidade dos favores. Os nomes adicionais usam `FAVORES_PESSOAS`; as funções padrão não acrescentam opções na ausência da extensão. A ação `favor` usa sua chave e custo próprios através da montagem existente, preservando a contabilidade de deslocamento, tempo e energia.

Também foram examinadas duas mudanças pequenas: `im_amizade` mede o ganho efetivo antes de registrar o resumo, evitando registrar aumento quando a pessoa já está em 10; o aviso textual de conquista é suprimido apenas quando a camada de splash está habilitada, evitando duplicação. O desbloqueio da conquista permanece independente da sua apresentação.

O hash original de `intermissao.rpy` permanece intacto no contrato; a revisão anterior é conservada em `previous_reviews`. O novo hash aceita somente os bytes examinados. Uma alteração posterior volta a gerar divergência e exige nova conferência.

## Evidências e limites

O worker da HUD reportou lint limpo, `hud_faixa` 8/8, `hud_faixa_colisoes` 8/8, `favores` 7/7 e `conquistas_consulta` 4/4. O auditor confirmou oito casos de navegação no motor e as correções dos documentos e do ganho efetivo de amizade. As capturas estão em `docs/validacao/capturas/hud/`; a cobertura por favor e campanha está em `favores-matriz.md`.

Esses resultados não substituem a comparação final de hashes nem a validação das campanhas ainda em execução. O verificador de preservação continua sendo estático. Os manifestos históricos de imagens, mapa e catálogo não são reescritos por esta revisão.
