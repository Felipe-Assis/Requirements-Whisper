# Avatares dos favores — 13/11/2026

Sete retratos individuais produzidos com image_gen built-in e inspecionados visualmente. Não são sprites de corpo inteiro nem recortes de CG usados como avatar. Nenhum arquivo preexistente foi substituído; fontes geradas, referências e hashes estão preservados no manifesto.

## Contrato de integração

Arquivos: `game/images/characters/favor_<id>/portrait.png`, para dora, iara, lia, guto, nair, ademar e nina. Todos são PNG RGBA 1254×1254, com crop sugerido `(0, 0, 1254, 1254)`. Usar a imagem inteira no círculo, sem ampliar pelo bounding box alfa: há pixels semitransparentes residuais nas bordas e a margem é deliberada. Os rostos e cabelos permanecem legíveis em 96 e 144 px na prova visual. O alfa foi preservado byte a byte; a maioria dos pixels do rosto tem alfa 253, conforme a saída da ferramenta, sem tratamento posterior.

O retrato pertence ao Character que fala. Guto não é alias de npc_roommate, e Lia do jantar não substitui outra Lia do elenco. Não exibir retratos por associação ao fundo ou à CG congelada quando outro personagem fala.

## Identidades e referências

- Dora: rosto maduro com sardas, mecha grisalha, coque baixo, brincos prateados e jaqueta oliva.
- Iara: pele morena, cabelo preto longo ondulado, argolas prateadas e blusa verde-petróleo.
- Lia: jovem adulta, trança castanha lateral, argolas douradas, camiseta vermelha e avental creme.
- Guto: jovem adulto negro, twists curtos, barba curta, argola e camiseta mostarda listrada.
- Dona Nair: mulher idosa negra, cabelo curto grisalho crespo, brincos âmbar e vestido terracota.
- Ademar: design aprovado em msg_5ca446b202ca, refinado com a fotografia existente cine_foto_ademar.png encontrada antes da geração. Rosto maduro, entradas, cabelo grisalho e bigode, camisa azul-petróleo. É participante/espectador e pessoa filmada no roteiro; não foi convertido em funcionário do cinema. Cor da camisa é decisão de arte, não dado deduzido da foto sépia. Sérgio, Ivo e Bento foram inspecionados para evitar duplicação de identidade.
- Nina: design aprovado na mesma mensagem, jovem adulta de pele clara oliva, cabelo castanho preso baixo e camiseta azul acinzentada. O cabelo preso acompanha o gesto já escrito; idade visual, rosto e paleta são decisões de arte, sem nova biografia. Não é nova NPC.

A sheet e as três CGs atuais foram abertas antes das gerações; o manifesto guarda cópias das referências efetivamente fornecidas à ferramenta. Ademar usa a foto como identidade e a sheet como estilo; Nina usa somente a sheet como estilo. As falas reais foram localizadas nos scripts e estão listadas com arquivo, linha e hash no JSON. Todos os sete já possuem falas nomeadas; não é necessário inventar diálogo para justificar um avatar.

## QA e limites

Cada saída foi inspecionada em resolução de geração. A prova `qa-miniaturas.png` mostra os sete retratos sob máscara circular em 96 e 144 px: rostos inteiros, silhuetas distintas, roupas reconhecíveis e ausência de fundo pintado. Essa composição é apenas evidência de QA, criada a partir das saídas intactas; não altera a arte de produção.

Verificados: RGBA real, alfa mínimo 0/máximo 255, dimensões quadradas, hashes iguais aos originais gerados, prompts UTF-8, arquivos de referência preservados. Expressões são neutras ou levemente acolhedoras; não representam todos os estados emocionais das falas. Não há props, profissão nova, corpo inteiro ou outfit adicional.

Runtime, teste normal/ampliado no SDK e captura da UI real pertencem ao integrador ctx_5f6e6bd9dd52 e permanecem pendentes nesta entrega de arte. Contrato confirmado em msg_1047d4f1db36. Sem alterações de runtime, HTML, áudio ou commit.

Checklist: auditoria de identidades/falas concluída; sete gerações concluídas; alfa e miniaturas conferidos; proveniência e contrato entregues. TodoWrite não está disponível nesta sessão; acompanhamento registrado aqui.
