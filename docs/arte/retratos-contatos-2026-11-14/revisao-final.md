# Revisão independente dos retratos — 14/11/2026

**Aprovado no escopo visual e de mapeamento, sem achados bloqueantes.** Os 47 contatos agora apontam retratos dedicados de cabeça/busto; não resta um sprite de corpo inteiro nas imagens selecionadas pelos cadastros do celular.

Esta frente fez somente leitura de fontes/PNGs e produziu este parecer e a [folha final dos 47 retratos em 140 e 96 px](qa-47-retratos-finais.png). Não gerou arte, alterou assets, executou SDK/testes gerais, fez commit ou tentou limpeza. A verificação nativa da interface pertence à coordenação.

## O que foi conferido

- Os 47 IDs finais foram extraídos dos dicionários reais de `friends_data.rpy`, `contatos_cidade.rpy` e da entrada de Joice. O conjunto de IDs permanece igual ao [inventário anterior](auditoria-antes/inventario.json), sem contatos inventados ou nomes trocados.
- Todos os 47 caminhos existem, abrem como PNG RGBA e são retratos dedicados. Os 47 hashes são distintos: não há reutilização acidental do mesmo PNG entre duas pessoas.
- Os 31 retratos que já eram adequados mantêm o mesmo caminho e exatamente os mesmos bytes do inventário anterior. A correção ficou nos 16 casos planejados.
- Os 16 caminhos corrigidos correspondem exatamente aos targets da auditoria: 15 retratos novos e o retrato atualizado de Rafa. Cada PNG final confere com o hash aprovado no respectivo manifesto dos lotes A/B. Os 16 sprites usados como referência permanecem byte a byte iguais às fontes da auditoria anterior.
- Não há `portrait_crop` genérico nos novos cadastros. A grade lê `AMIGOS_DATA[cid]["portrait"]` em um `fixed` de 140×140 e aplica `Transform(..., xysize=(140, 140), fit="contain")`. A variante indisponível recebe a mesma imagem e o efeito cinza. O chat recebe `amigo_info["portrait"]` do mesmo cadastro e apresenta essa imagem em 96×96, com `fit="contain"`.

Essa leitura confirma qual arquivo cada tela seleciona e as dimensões explícitas na fonte. A folha usa redução proporcional e composição alfa com Pillow para inspeção; ela não substitui a confirmação de renderização/escala no motor que a coordenação executa separadamente.

## Inspeção visual

Foram vistas as folhas `qa-retratos.png` e `qa-140-96.png` de ambos os lotes, os 16 sprites originais da auditoria e a folha final de todos os 47. Os novos retratos mantêm o rosto, cabelo, idade aparente, acessórios e roupa das suas fontes atuais:

- **Rafa:** cabelo preto despenteado e fones preservados, com expressão animada da referência atual. O cabelo marrom do retrato antigo não foi reintroduzido.
- **Sônia, Seu Ivo e Dona Célia:** cabelo, óculos/acessórios, roupa e idade coerentes; os dois participantes idosos continuam com leitura de idade, sem troca pela identidade de Ademar/Nair.
- **Joana, Rayane e Ítalo:** tranças e blusa laranja de Joana; cachos loiros e camiseta verde de Rayane; cachos curtos/laterais baixas, camiseta vinho e alça da mochila de Ítalo. Nenhum deles usa um retrato de outro participante.
- **Helena:** cabelo prateado, óculos amarelos, brincos e roupa roxa preservados.
- **Nara, Sérgio, Antônio, Aline e Bento:** corte assimétrico escuro de Nara; cabelo/barba ruivos e grisalhos de Sérgio; cabelo curto e colete verde de Antônio; presilha amarela, cabelo curto ondulado e blusa azul de Aline; óculos redondos, cabelo rente e camisa salmão de Bento. Todos correspondem às respectivas fontes.
- **Tomás, Danilo e Renato:** cachos ruivos/camiseta azul; cachos pretos curtos/regata terracota; cabelo preto, óculos e camisa azul com gola branca, respectivamente. As três identidades da Copa permanecem distintas.

Os rostos permanecem reconhecíveis em 140 e 96 px. Não observei corpo inteiro, pés, mãos grandes desviando o foco, cabelo importante cortado, halo opaco em torno da figura ou troca de roupa/identidade nos novos retratos. Todos usam cabeça e parte dos ombros/peito. Os retratos anteriores têm proporções e recortes legados um pouco diferentes entre si, mas continuam legíveis e não voltaram a mostrar uma figura inteira.

## Preservação e limites

Nenhum asset ou fonte de outra frente foi alterado. Nenhum processo SDK, recurso Docker, branch ou worktree foi criado nesta revisão. A validação de hashes/mapeamentos foi feita por leitura e composição de inspeção, sem executar os blocos Python do jogo.

O único temporário adicional foi `X:/dev-tmp/requirements-whisper/retratos-contatos-20261114/auditoria/revisao-final.json`, com os 47 mapeamentos e hashes finais, para a preservação/limpeza centralizada. A pasta já continha as evidências da auditoria anterior. Nenhuma exclusão foi tentada; não foram tocados alvos de limpeza bloqueados de entregas anteriores.
