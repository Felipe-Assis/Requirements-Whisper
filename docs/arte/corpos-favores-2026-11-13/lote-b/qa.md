# Lote B — Nair, Ademar e Nina

Produção autorizada: 18 sprites, dois figurinos e três gestos por pessoa. Retratos preservados. Contrato: `../contrato-cenas.md`, integrador `ctx_5f219fcc57c2`.

## Acompanhamento

- Concluído: leitura do plano, falas e contrato; inspeção dos retratos e referências do elenco.
- Concluído: gerar e inspecionar as 18 imagens com image_gen built-in, uma imagem por chamada; duas tentativas substituídas preservadas no arquivo de fontes.
- Concluído: validar alfa, dimensões, hashes e continuidade; retratos iguais ao HEAD.
- Concluído: manifesto entregue ao integrador; as 20 fontes desta rodada foram verificadas por hash no X e suas cópias no C removidas. Nenhum arquivo de outra rodada foi removido.

## Figurinos e gestos

Nair: vestido terracota do retrato/CG e sandálias marrons; alternativa com blusa oliva suave e saia creme. Mantém cabelos grisalhos, idade, pele negra e brincos âmbar. Acolhimento de mãos baixas, convite de palma aberta e resposta com mão ao peito. Não carrega luminária ou objeto dependente de escolha.

Ademar: camisa petróleo, calça cinza escura e sapatos marrons; alternativa com camisa creme de manga curta. Mantém cabelo grisalho, bigode e rosto do retrato. Escuta, explicação de palma aberta e reação bem-humorada. Participante do cineclube, sem uniforme ou crachá.

Nina: camiseta azul acinzentada, jeans escuro e tênis claros; alternativa com blusa vinho discreta e calça carvão. Mantém cabelo castanho preso baixo e rosto do retrato. Base: acolhimento, braço levantado para explicar a tensão da roupa, limite com palma calma. Alternativa: acolhimento, comparação das dobras com as mãos vazias, resposta tranquila. Sem protótipo ou autorização de imagem incorporada.

## Limites

QA de imagem e metadados não demonstra uso no motor. Integração, posição, oclusão, persistência e capturas de consumidores são responsabilidade do integrador. Fontes desta rodada serão arquivadas no X com hash; nenhuma fonte alheia será removida.

## Resultado da inspeção individual

As 18 saídas finais foram vistas durante a geração: cabeça, mãos e pés completos; anatomia e identidade coerentes; figurino constante dentro de cada trio; gestos com silhuetas distintas. Não há texto, móveis, entregas antecipadas ou objetos de resultado nos finais. A primeira reação de Nina continha balão de fala: foi rejeitada e corrigida pelo próprio image_gen. O primeiro neutral de Nair foi substituído após pedido de recorte; a inspeção posterior do canal alfa esclareceu que o halo mostrado na prévia RGB está majoritariamente em pixels transparentes.

| Pessoa | Base N / E / R | Alternativa N / E / R | Linha dos pés (bbox alfa > 8, limite exclusivo) |
|---|---|---|---|
| Nair | braços baixos / convite de palma aberta / mão ao peito e palma de acolhimento | braços baixos / duas palmas abertas / aceno de despedida | 1525–1526 |
| Ademar | braços baixos / palma aberta / mão na nuca, humor discreto | braços baixos / aponta para si e oferece palma / palma de recusa modesta | 1516–1518 |
| Nina | braços baixos / aponta costura com braço erguido / palma de limite | braços baixos / mãos comparando alturas de dobras / mão ao peito e outra no quadril | 1523–1524 |

Todos os finais são PNG RGBA 1024×1536. Alfa original preservado, sem recorte, redimensionamento ou edição por script. O alfa bruto contém resíduos de opacidade 1–8 fora do contorno principal; por isso o manifesto informa tanto bbox bruto quanto bbox acima de 8, em vez de prometer recorte matematicamente perfeito. Validar sobre cenários claros/escuros no motor. A prévia que exibe RGB de pixels transparentes não demonstra halo opaco em jogo. As mãos expandidas de Nair chegam perto da margem direita, ainda sem corte; considerar essa largura ao posicionar.

`manifesto.json` é a entrega final: 18 assets, 20 fontes com prompts e hashes, referências inspecionadas e comprovação dos retratos intactos. `medidas-parciais.json` foi a comunicação inicial de Nair/Ademar e está supersedido pelo manifesto. Fontes ficam em `X:/dev-tmp/requirements-whisper/corpos-favores-13nov/lote-b/`, retidas como proveniência autorizada, sob responsabilidade deste lote/coordenador; não são capturas descartáveis.

Nair conserva o vestido da CG da feira; Ademar conserva retrato e fotografia histórica, sem carregar a placa dessa foto; Nina conserva seu retrato, sem inventar CG própria. Oito referências do elenco foram abertas para orientar acabamento e proporções. Nenhuma alteração de roteiro, áudio, retrato, HTML, SDK, campeonato ou commit pertence a esta entrega.
