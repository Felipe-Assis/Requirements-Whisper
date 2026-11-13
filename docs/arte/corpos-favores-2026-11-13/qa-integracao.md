# Integração dos sete corpos — 13/11/2026

## Alcance e versão

Integração de 42 PNGs dos manifestos `lote-a/manifesto.json` e `lote-b/manifesto.json`: sete pessoas, duas roupas e três gestos por roupa. Todos os gestos têm consumidores em cinco histórias de produção, não apenas em testes ou galeria. Retratos anteriores permanecem intactos. Roupas alternativas aparecem em outro encontro; Nina usa a alternativa na continuidade no Mercado, não na confirmação no Polo. Ademar permanece participante, Guto não substitui o colega de República.

O snapshot final associa fontes, artes e evidências por SHA-256. Os snapshots de contrato e de integração B são históricos, supersedidos quanto ao estado atual. Não regeneramos HTML nem fizemos commit. O coordenador consolida esta frente com a Copa; o delta compartilhado em `game/logic/favores_mundo.rpy` desta frente acrescenta somente as sete tags à limpeza.

## Verificações

- `corpos_favores`: 62 casos / 308 asserções. Duas roupas, três gestos, sete personagens, horários 11h e 19h, texto normal e ampliado; cinco recusas, saída ao mapa e save/load/rollback do gesto.
- `corpos_favores_isolamento`: 11 casos / 36 asserções. Quatro CGs sem corpo/retrato duplicado, quatro cancelamentos de folha, projeções curta/comentada sem Ademar e retorno correto, save/load/rollback da alternativa. A roda sem projeção integra a matriz principal.
- `avatares_favores`: 16 casos / 79 asserções. Falas reais com corpo, isolamento de narração/CG/consulta, retrato sem corpo e save/load/rollback/saída.
- CPU: cinco testes passaram, exigindo aliases, arquivos e consumidores dos 42 gestos; supressão de retrato, limpeza incluindo Copa e posição inteira do Guto.
- `presenca_elenco`: 32 casos / 146 asserções passaram, incluindo seletor, empate, acesso, ausência de contato e consumidores das três rotas. Lint de 13/11 às 13h10 limpo: 6.352 blocos, 384 menus, 563 imagens e 134 telas. SDK liberado explicitamente ao coordenador por `msg_80da6e5a1a0c`.

As capturas vêm de cenas reais chamadas por fixtures controladas. Não representam uma campanha inteira percorrida. Hora, roupa e estado de favor são preparados explicitamente; isso não altera a agenda do produto. Os testes diretos de recusa/cancelamento preservam hora/energia da fixture; a tabela de custos e as condições de acesso não foram alteradas.

## Inspeção visual e correções

Inspecionados os 42 arquivos em pranchas com fundos claro/escuro, comparados com o elenco existente e suas CGs de identidade. Inspecionada a prancha final de 14 composições: cada pessoa em roupa base diurna com texto normal e alternativa noturna com texto ampliado. Ademar no foyer e Nina no ateliê também foram abertos em captura individual ampliada. A prancha e os PNGs completos permanecem no X com hashes; a prancha compacta acompanha esta entrega.

As áreas de rosto e gesto ficam livres do HUD e do diálogo; as pessoas não foram assentadas sobre mesas. A faixa de diálogo cobre parte das pernas como no elenco existente. A inspeção é das escalas capturadas, não garantia de ausência de resíduos alfa em qualquer zoom. Não houve alteração dos pixels das artes.

Corrigido um erro real de posicionamento: `ypos` calculado como float fazia Ren'Py interpretar a posição de Guto como relativa e deixá-lo fora da tela. A posição agora é inteira e compensa a linha dos pés entre gestos, com diferença máxima de um pixel por arredondamento. Ademar foi reduzido de zoom 0,56 para 0,47 após comparação com Celina no motor. Os wrappers restauram o estado anterior da cena ao sair; corpo local suprime retrato, enquanto a apresentação remota conserva a moldura existente.

## Histórico de tentativas e limites

Tentativas iniciais de testes tiveram esperas incompletas por menus/folhas; foram corrigidas nas fixtures. A regressão dos avatares esperava uma fala antiga como primeira fala de Ademar; passou após apontar para a nova entrada sobre conferir o programa. O teste de projeção precisou avançar por teclado e esperar o arquivo de cada quadro, em vez de `Return()` fora da ação da tela. Esses resultados falhos não foram apagados nem contados como aprovação.

A primeira execução de isolamento abortou por `OSError: [Errno 28] No space left on device`. O coordenador liberou espaço e autorizou a retomada exclusiva; as execuções seguintes usam logs, capturas e saves no X. Sem build de distribuição, sem HTML, sem alterações no áudio ou nos 63 arquivos autorais. Driver de áudio dummy: nenhuma alegação de audição artística. Web, campanha inteira e todas as combinações narrativas continuam fora deste teste proporcional.

Evidências de trabalho: `X:/dev-tmp/requirements-whisper/corpos-favores-13nov/integracao/`. Retidas para revisão do coordenador; não são fontes de arte descartáveis. Fontes nativas dos produtores e seus mapas de preservação permanecem sob responsabilidade deles.
