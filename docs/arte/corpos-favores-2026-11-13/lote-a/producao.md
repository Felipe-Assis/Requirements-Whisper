# Lote A: corpos dos favores

Entrega de arte: 24 PNGs individuais, quatro pessoas, duas roupas e três gestos por roupa. Geração exclusiva por image_gen, sem recorte ou edição de pixels por script. Canvas nativo 1024 × 1536, RGBA.

## Acompanhamento local

- Concluído: leitura do plano, contrato e cenas jantar/varal; inspeção dos quatro retratos, duas CGs e cânones Emily, Cesar e Lucas.
- Concluído: 24 renders aceitos individualmente e arquivos instalados.
- Concluído: hashes, alfa, dimensões e retratos originais verificados.
- Pendente externo: integração e capturas normal/ampliada pelo integrador ctx_5f219fcc57c2. Nenhum SDK executado neste lote.

## Roupas e continuidade

| Pessoa | Base | Alternativa |
|---|---|---|
| Dora | Jaqueta oliva, camiseta creme, calça escura, botas | Camisa ferrugem, jeans índigo, mesmas botas |
| Iara | Blusa petróleo, calça escura, mocassins | Camiseta creme, saia midi azul-marinho, mesmos mocassins |
| Lia | Camiseta vermelha, avental creme, calça escura, tênis bege | Blusa verde-sálvia, jeans azul, mesmos tênis |
| Guto | Camiseta mostarda listrada, calça escura, tênis marrons | Camisa azul aberta sobre camiseta creme, calça bege, mesmos tênis |

O contrato liga a base ao encontro preparar e a alternativa ao retorno: Dora/Iara em 07_varal.rpy; Lia/Guto em 05_jantar.rpy. Uma roupa por encontro. Arquivos neutral, explicando e reacao não implicam troca de roupa. Nenhum objeto de recompensa, mobília ou fundo foi acrescentado.

## Inspeção visual

Cada saída foi aberta no retorno da ferramenta e aceita antes da cópia final. Conferidos rosto, cabelo, acessórios, roupa, anatomia aparente e ambos os pés completos. As bases neutras foram avaliadas antes das variações. A silhueta muda pelos braços e tronco, não apenas por olhos/boca.

- Dora: convite com palma aberta; reação pensativa. Uma tentativa de explicando trocou o relógio de pulso em relação à base; foi rejeitada e corrigida via image_gen.
- Iara: explica o conjunto com as duas mãos; reação base firme com palma erguida, alternativa acolhedora com mão próxima ao peito.
- Lia: base neutral veio com mãos abertas em dúvida, compatível com Como assim sete; explicando eleva uma palma e apoia a outra mão na cintura; reacao base põe as duas mãos na cintura. Alternativa neutral relaxada, explicando com palma elevada e reacao de alívio com mãos unidas.
- Guto: neutral com braços baixos, explicando com palmas abertas e reacao com uma mão na nuca e outra aberta, em ambas as roupas.

## Medidas para integração

As medidas abaixo usam alfa >=128 e coordenadas em pixels do PNG. O eixo do canvas é x=512; o centro da bbox muda com os gestos e não deve ser usado como pivô corporal. A linha do último pixel sólido serve de apoio para o integrador, não garante encaixe aprovado no cenário.

| Arquivo | Bbox alfa >=128 | Linha inferior | Resíduos alfa 1–8 |
|---|---|---:|---:|
| game/images/characters/favor_dora/neutral.png | (323, 47, 721, 1505) | 1504 | 17508 |
| game/images/characters/favor_dora/explicando.png | (90, 46, 793, 1507) | 1506 | 17755 |
| game/images/characters/favor_dora/reacao.png | (334, 47, 708, 1504) | 1503 | 12666 |
| game/images/characters/favor_dora/alternativo_neutral.png | (318, 47, 726, 1502) | 1501 | 18216 |
| game/images/characters/favor_dora/alternativo_explicando.png | (85, 43, 771, 1506) | 1505 | 26543 |
| game/images/characters/favor_dora/alternativo_reacao.png | (328, 45, 694, 1503) | 1502 | 13316 |
| game/images/characters/favor_iara/neutral.png | (306, 28, 741, 1513) | 1512 | 17174 |
| game/images/characters/favor_iara/explicando.png | (136, 25, 889, 1513) | 1512 | 16547 |
| game/images/characters/favor_iara/reacao.png | (259, 27, 797, 1516) | 1515 | 14298 |
| game/images/characters/favor_iara/alternativo_neutral.png | (290, 26, 743, 1509) | 1508 | 14629 |
| game/images/characters/favor_iara/alternativo_explicando.png | (156, 29, 863, 1507) | 1506 | 12499 |
| game/images/characters/favor_iara/alternativo_reacao.png | (164, 28, 756, 1509) | 1508 | 12245 |
| game/images/characters/favor_lia/neutral.png | (172, 44, 862, 1502) | 1501 | 20383 |
| game/images/characters/favor_lia/explicando.png | (122, 42, 827, 1504) | 1503 | 19019 |
| game/images/characters/favor_lia/reacao.png | (227, 43, 794, 1502) | 1501 | 20018 |
| game/images/characters/favor_lia/alternativo_neutral.png | (307, 41, 718, 1502) | 1501 | 22410 |
| game/images/characters/favor_lia/alternativo_explicando.png | (143, 37, 822, 1506) | 1505 | 23565 |
| game/images/characters/favor_lia/alternativo_reacao.png | (321, 40, 704, 1503) | 1502 | 17554 |
| game/images/characters/favor_guto/neutral.png | (299, 23, 737, 1488) | 1487 | 18908 |
| game/images/characters/favor_guto/explicando.png | (123, 14, 802, 1518) | 1517 | 14333 |
| game/images/characters/favor_guto/reacao.png | (241, 16, 834, 1500) | 1499 | 17306 |
| game/images/characters/favor_guto/alternativo_neutral.png | (299, 23, 740, 1489) | 1488 | 15126 |
| game/images/characters/favor_guto/alternativo_explicando.png | (108, 17, 774, 1499) | 1498 | 15644 |
| game/images/characters/favor_guto/alternativo_reacao.png | (232, 19, 876, 1504) | 1503 | 15527 |

## Limites e proveniência

O alfa real foi conferido numericamente, com áreas totalmente transparentes e corpo quase opaco. Há resíduos de alfa baixo; a inspeção sobre os fundos reais e em escala ampliada continua a cargo do integrador. Não houve limpeza ou ajuste de alfa por script. Os alvos de posicionamento do prompt não foram atingidos de modo pixel-exato: usar as medidas reais acima.

manifesto.json registra SHA-256, dimensões, alfa, prompts completos, fontes originais e mapa dos arquivos arquivados no X. Cada asset também tem JSON e prompt separados. Referências preservadas em X:/dev-tmp/requirements-whisper/corpos-favores-13nov/lote-a/refs; fontes aceitas e tentativa rejeitada permanecem no mesmo arquivo de proveniência em X, por solicitação do usuário e sob retenção do coordenador. Os quatro portrait.png coincidem com o manifesto anterior.

Nenhum runtime, HTML, áudio, plano raiz ou personagem fora do lote foi editado. Sem SDK ou commit pelo produtor. O uso efetivo das 24 variações ainda deve ser demonstrado pela integração: declarações de imagem e contrato não contam como consumo.

Nota de apoio: Guto base varia de y=1487 (neutral) a y=1517 (explicando), delta de 30 px no canvas nativo. Ajustar apoio por variante e conferir salto visual no SDK antes de aceitar o posicionamento.
