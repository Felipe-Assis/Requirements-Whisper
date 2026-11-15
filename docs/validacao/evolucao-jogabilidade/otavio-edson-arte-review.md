# Revisão independente R28 — e1f2b64

**SPEC estático: APROVADO. QUALIDADE estática: APROVADA para integração experimental**, sem achados Critical, Important ou Minor identificados na arte e proveniência examinadas. Aceite final depende de teste no motor e avaliação humana; esta revisão não os substitui.

## Avaliação por família

- **Otávio / st_techlead — aprovado estaticamente:** neutral, thinking, serious, portrait e três retornos examinados em composição antes/depois nos fundos claro e escuro; imagens base e retrato também abertas individualmente. Cabelo grisalho muito curto, óculos, bigode e cavanhaque tornam a identidade reconhecível entre expressões e figurino. Cardigan, caneca, relógio e camisa de retorno seguem coerentes com as poses, e a cor da pele é visualmente próxima da base.
- **Edson / co_solicitante — aprovado estaticamente:** neutral, thinking, portrait, base_positive e três retornos examinados na composição comparativa; base e retrato também abertos individualmente. O afro baixo e os traços faciais distinguem Edson, com capacete, celular, colete e roupas/poses reconhecíveis. As expressões e a cor da pele permanecem visualmente coerentes; o resultado mantém desenho simplificado.
- **Comparação:** folha de retratos 96/140 px, fundo claro e escuro, compara ambos a Joseph e Emily. As silhuetas de cabelo, óculos e barba permitem distinguir os três; não considero semelhança numérica de cor como prova de igualdade pixel a pixel. Quatro blobs de Joseph coincidem com a base.

## CGs e referência narrativa

Inspecionei a folha das 40 CGs e S4 ampliada. O homem careca de blazer marrom em S4 corresponde ao Joseph identificado pelo manifesto de Saúde e pela presença de developer_coding na cena 15; não há razão para alterá-lo. U4/U9: st_14_comemoracao usa fundo startup_terraco_noite e sprite st_techlead separado; o fundo aberto mostra pessoas de costas, sem rosto identificável. U6 é proposta no inventário e st_18 usa sprites; C8 é proposta, e co_18 usa a imagem co_farol_consulta como artefato enquanto Edson é sprite separado. Não localizei rosto inequívoco dos dois incorporado nas CGs triadas; personagens minúsculos ou de costas não permitem prova absoluta de identidade. Nenhuma regeneração de CG está justificada pelas referências verificadas.

## Integridade e limites

Comparei os blobs 9f424a5 e e1f2b64 aos hashes antes/depois do manifesto: todos os 14 coincidem e mantêm RGBA e dimensões (12 sprites 1024×1536, dois portraits 520×430). Os quatro arquivos developer_coding são idênticos à base, e o diff não altera CGs ou código de jogo. A documentação registra image_gen embutido, modelo não informado, prompts e caminhos dos arquivos gerados; estes caminhos existiam na leitura. Não infiro modelo ou aprovação humana.

Próximo passo: integração experimental pela coordenação e verificação no Ren'Py dos emotes e respectivas âncoras em todas as poses, retratos de contatos/chat e cenas reais, inclusive posicionamento/recorte e continuidade de U4/U6/U9/C8. Dimensões e alpha não comprovam encaixe visual no motor. Não executei o jogo nem aprovo visualmente em nome do usuário.

## SHA-256 final dos 14 arquivos

- game/images/characters/st_techlead/neutral.png: 3225880b9d7b24ae8326426b36028696fcb3c78c90c71a0b6cc9885b6308e367
- game/images/characters/st_techlead/thinking.png: 01260d41a3d3bbacb76a817931f604a67d6345d9bf60bfaa48d676f6a07a5a7d
- game/images/characters/st_techlead/serious.png: 0c1e560158c1ff6bcac81c1c57fb24c7812555af41af72f40071accdc1ab62aa
- game/images/characters/st_techlead/portrait.png: 049252e01f21108afbc4b92352008812d511770e3107d375f9da89ab2eeb6aa0
- game/images/evolucao/figurinos/st_techlead_retorno.png: 5612b574b7387833fd8667eb16a3974ee406621ecb366660803c88cde133be24
- game/images/evolucao/figurinos/st_techlead_retorno_positive.png: 8331e6bc70f52c922ef27697585471680a441a2104246ecb6e13fe945f951bca
- game/images/evolucao/figurinos/st_techlead_retorno_thinking.png: d5a2ca9de7202026dc0f91cb8a36b08f67f84447a744cf24dd58b851fa89d7c9
- game/images/characters/co_solicitante/neutral.png: baf9286df519cab48096de1736d27f7b646428b8225e95eac5807f32707f1eb2
- game/images/characters/co_solicitante/thinking.png: f055305029c98e8cd8c9ee83a7be484c2e3c41cf0fcb8b330bfc6c8d1b3d8208
- game/images/characters/co_solicitante/portrait.png: 1cac72e165b202cc42ce49684861cada0570402831be26f207b5303cb7f35d1f
- game/images/evolucao/figurinos/co_solicitante_base_positive.png: 022b047f4363a88f91deaa47d9af28bc881548a6509662025fa99f2b561dcf89
- game/images/evolucao/figurinos/co_solicitante_retorno.png: dc5bd9e1e36f37a8c9a558fcfe6e5018a7720fc22701642db75371baf9a1b447
- game/images/evolucao/figurinos/co_solicitante_retorno_positive.png: da7039462125f4b58096df529140c018ac5cac54277af6997d33a95130d0ffce
- game/images/evolucao/figurinos/co_solicitante_retorno_thinking.png: 6a65bd610d92da155003f57fc89e0adef6fdf66758383126fecd7daf3997ac23

## Joseph preservado — SHA-256

- game/images/characters/developer_coding/neutral.png: b1fabdfa463bddea492f1a6f8d924e5ed9454a42ad8145e706abc763150a7c3d
- game/images/characters/developer_coding/portrait.png: b2e06403fd1bf64ba6a4ce91120ce00d21015e925948340129f04f2f04cdf929
- game/images/characters/developer_coding/serious.png: 265cface91f822f76f6d8182089f146c78f000434993dc4ce85c9f92de39fd26
- game/images/characters/developer_coding/thinking.png: 8c790a2e7c02eafcf952f6ee6829d6f25a789b928d269cbde86aaeedaef8d38f
