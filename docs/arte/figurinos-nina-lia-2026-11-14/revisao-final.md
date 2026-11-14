# Revisão independente dos figurinos — 14/11/2026

## Estado da revisão

**Lia e Nina aprovadas, sem achados bloqueantes no escopo visual e estrutural inspecionado.** A revisão de Nina foi concluída após o freeze de seus sete ativos, incluindo o retrato. A revisão é somente de leitura de fontes e assets; este parecer é o único arquivo escrito. Não executei SDK, geração de imagem, commit ou limpeza.

## Lia

Inspecionei `lia/qa-sprites.png` e `lia/qa-rostos.png`, que mostram as três alternativas antes/depois sobre cinza. O figurino tem blusa assimétrica terracota, uma alça do lado da trança e ombro oposto exposto, pantalona clara e sandálias marrons. A alça fica parcialmente coberta pela trança, de forma coerente nas três poses. A combinação se distingue da camiseta verde com jeans anterior.

Rosto, tom de pele, idade adulta, corpo, trança, argolas e gestos permanecem reconhecíveis entre a referência e as variantes. A pose explicando mantém a mão aberta e a outra na cintura; reação mantém as mãos juntas. As três expressões são distintas, com mesma roupa, lateral do ombro exposto, corte da calça e calçado. Não observei deformação que prejudique a leitura ou halos sobre a composição cinza.

Conferi os três PNGs ativos contra `lia/procedencia.json`: hashes finais exatos, PNG RGBA 1024×1536 e alpha zero em mais de 35% do canvas. Os hashes anteriores conferem com os bytes no commit registrado no inventário. Os quatro ativos preservados de Lia — principal neutro, explicando, reação e retrato — continuam byte a byte iguais à referência Git.

Não há achado bloqueante de Lia no escopo inspecionado.

## Nina

Inspecionei `nina/qa-sprites.png`, `nina/qa-portrait.png` e `nina/qa-avatares.png`. Abri também os PNGs ativos `explicando.png` e `alternativo_explicando.png` em tamanho próprio para conferir braços, mãos, tecido e rosto. As seis poses mantêm a mulher jovem adulta, pele retinta, corpo esguio, afro preto muito volumoso e argolas. Não observei clareamento incoerente, mudança de idade ou perda do volume do cabelo entre os figurinos.

O vestido tem alças, cintura marcada, saia evasê acima do joelho e estampa geométrica em ocre, coral e azul-petróleo. Losangos, ziguezagues e a faixa de cintura conservam a mesma linguagem e distribuição de cores nas três poses; as dobras acompanham os gestos. A alternativa combina regata coral canelada, short jeans de cintura alta com barra dobrada e rasteirinha marrom, com leitura cotidiana e distinta do vestido. Calçados e acessórios permanecem coerentes dentro de cada roupa.

Os gestos são distintos e legíveis: a principal explicando aponta a região do braço levantado; reação ergue a palma; na alternativa explicando, uma mão demonstra uma distância sobre a outra; a alternativa reação leva uma mão ao peito e mantém a outra na cintura. As expressões correspondem às poses. Não observei mãos fundidas ou deformação que prejudique a leitura. A composição sobre cinza mostra cabelo e contornos preservados, sem fundo opaco ou halo importante.

O retrato usa o vestido e conserva rosto, cabelo, pele e argolas reconhecíveis em relação às poses. A imagem própria é RGBA 1254×1254, compatível com os crops ativos do mapa e do celular. As provas circulares de 96 e 144 px mostram rosto legível, cabelo volumoso e alças estampadas; não há troca pela roupa casual ou camiseta anterior.

Conferi os sete hashes finais contra `nina/procedencia.json`, os anteriores contra os bytes do commit registrado e a cadeia `supersede` contra o manifesto histórico da convivência. Todos conferem. Os seis sprites são RGBA 1024×1536, com mais de 35% do canvas em alpha zero e base da figura em y=1514, mantendo a margem de 22 px. A verificação independente confirma os dados de `nina/verificacao-estrutural.json` sem reescrever manifestos anteriores.

O diff de `game/images` contém exatamente os dez ativos esperados: sete de Nina e três alternativas de Lia. Não houve inclusão de um consumidor adicional nem alteração de outra família.

## CGs e artefatos

Os 52 hashes registrados em [auditoria-cgs.md](auditoria-cgs.md) continuam exatos: 40 CGs e 12 artefatos/objetos preservados. Permanece a decisão de não regenerar CGs: Nina não é representada nelas; Lia aparece somente com a roupa principal de avental, preservada. Os figurinos alternativos estão nos sprites.

## Limites

As folhas de inspeção permitem comparar identidade, gesto, roupa e transparência das imagens em conjunto; não substituem a observação no SDK, que pertence à coordenação. A troca de roupa não altera declarações nem consumidores, mas esta frente não certifica os testes de execução da entrega.
