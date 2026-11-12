# Sessões alternativas — A Ponte das Nuvens e Cidade Orbital

Produção de 12/11/2026, tarefa task_2089d1c6ea8f. Seis PNG originais feitos com image_gen built-in, além dos três de Maré de Estrelas registrados em cinema-abertura.json. As nove imagens são quadros planos para a camada do telão, não fundos da sala nem filmes completos. A seleção em revisitas é independente da missão Quando a rua acorda.

## Arquivos e sequência

Todos os caminhos abaixo partem de game/images/favores/cinema/.

| Filme | Arquivo | Legenda sugerida |
| --- | --- | --- |
| A Ponte das Nuvens | ponte_nuvens_01.png | A mensageira cruza a passarela suspensa. |
| A Ponte das Nuvens | ponte_nuvens_02.png | O guardião vegetal abre passagem. |
| A Ponte das Nuvens | ponte_nuvens_03.png | A cidade-jardim aparece na neblina. |
| Cidade Orbital | cidade_orbital_01.png | A técnica localiza a falha no anel. |
| Cidade Orbital | cidade_orbital_02.png | O drone recompõe a irrigação do jardim. |
| Cidade Orbital | cidade_orbital_03.png | Horas depois, o jardim recuperado acompanha as luzes da cidade. |

IDs acordados com o integrador: ponte_nuvens e cidade_orbital.

## Direção e inspeção

A Ponte das Nuvens mantém uma mensageira adulta de pele castanha, tranças, túnica verde, faixa marfim e estojo cilíndrico de terracota. A primeira imagem fixou personagem e materiais; foi inspecionada antes de gerar as demais. O guardião é um arco vegetal sem anatomia humanoide, com nós luminosos em forma de sementes. A cidade prolonga as arcadas claras, jardins suspensos, cachoeiras e passarelas. Os três planos preservam paleta verde/azul e focos brancos.

Cidade Orbital mantém uma técnica adulta de cabelos grisalhos curtos, macacão índigo e remendos coral. A estação possui cerâmica, cobre, jardins em anel e cúpula envidraçada. A falha é legível por vazamento, plantas murchas e alerta; o segundo plano mostra o reparo; o terceiro fecha a válvula, apaga o alerta e recupera as plantas após uma elipse temporal. A identificação do drone vem do casco cerâmico baixo e hexagonal e dos sensores ciano. A quantidade e articulação dos apoios variam entre planos: limitação visível aceita para esta sequência estática, inadequada como referência de rig de animação.

Cada imagem foi inspecionada após geração. As referências locais foram abertas com view_image antes de uso. Não se observaram textos, logos ou silhuetas icônicas de franquias. As ações permanecem legíveis em composição ampla, mas detalhes finos de mecânica se perdem no tamanho do telão. Movimento de raiz, reparo e passagem do tempo são sugeridos por cortes e legenda, não animação.

## Proveniência e verificação

filmes-alternativos.json guarda prompts integrais, arquivos originais preservados, referências, hashes SHA-256 e notas por quadro. Verificação local: os seis PNG decodificam, têm assinatura PNG e 1672 × 941 pixels; cada cópia é byte a byte idêntica à origem. Resolução próxima de 16:9, não Full HD nativo. Sem redimensionamento ou filtro local.

Para a geometria do telão e os limites do encaixe, consultar cinema-abertura.md. Usar contain, preservando proporção. O integrador recebeu caminhos, IDs e legendas; cabe a ele confirmar projeção, navegação, salvamento e rollback no runtime. Nenhum SDK foi iniciado por este worker; runtime, HTML, áudio e quadros preexistentes da missão não foram editados. Os commits ficam com a coordenação do workspace compartilhado.

TodoWrite não estava disponível entre as ferramentas expostas; o andamento foi registrado nos manifestos e na comunicação Orca.
