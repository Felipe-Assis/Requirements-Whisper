# Cafés por localidade — produção de 12/11/2026

Entrega: **10 PNGs novos**, gerados com **image_gen built-in** e inspecionados visualmente, sem alterar `empresa_cafe_manha/tarde.png` (copa Polo), CGs, runtime, HTML ou áudio. Sem SDK/commits. Nomes comunicados ao integrador ctx_025ed6959295 antes da produção; manifesto `cafes.json` contém prompts integrais, referências, fontes nativas e SHA-256.

## Famílias e consumidores

Todos os PNGs abaixo ficam em `game/images/bg/`; nomes propostos de alias iguais aos stems, a declarar pelo integrador.

| Localidade | Arquivos | Uso real |
| --- | --- | --- |
| cafe_esquina | cafe_esquina_manha, cafe_esquina_tarde, cafe_esquina_noite, cafe_esquina_chuva | POI do café da Startup, mesa de Joice semana 2, favor de fotografia no café quando chove. Manhã/início de tarde usam manhã neutra; tarde tem sol mais baixo; noite é seca; chuva é dia encoberto, não noite universal. |
| casarao, térreo público | cafe_casarao_dia, cafe_casarao_tarde, cafe_casarao_noite | cidade_casarao visitável pelas rotas e st_07_social às 17h30 com mesa para três perto da janela. Não confundir com cafe_esquina, outro ID de lugar. |
| torre_vertice, café público térreo | cafe_torre_terreo_dia, cafe_torre_terreo_noite | POI cafe Corporativo e cidade_torre comum às rotas. Dia neutro atende manhã/início e meio de tarde; sem variante de pôr do sol hipotética. |
| Torre, copa interna de andar não especificado | copa_torre_tarde | co_07_cafe, 15h30–16h15, “café do andar”. Porta para corredor corporativo; não térreo comercial. Nenhum número de andar fixado. Não foram geradas outras horas sem consumidor confirmado. |

O compartilhamento de um café público entre rotas é legítimo. A copa Polo continua exclusiva dos usos internos apropriados; nenhuma dessas novas famílias a sobrescreve.

## Referências e âncoras

Inspeção prévia com view_image: ícone cafe_esquina do mapa, CG j2_cafe, artefato foto_joice_cafe_reflexo_tranquila, novas fachadas diurnas Casarão/Torre, hall transicao_elevador; escada já inspecionada na primeira rodada desta sessão. A referência da CG orientou apenas mesa/janela/posição de conversa, não a reprodução da copa como comércio.

- **Esquina:** âncora manhã aceita antes das três derivações. Esquadrias verdes e toldo listrado do mapa/retrato; balcão comercial e mesa redonda com duas cadeiras junto à janela direita. Dia, tarde, noite e chuva preservam composição.
- **Casarão:** primeira saída teve geometria aceita, mas luz quente de fim de tarde, embora prompt pedisse dia. Foi classificada corretamente como `cafe_casarao_tarde`; dia neutro e noite derivaram dessa âncora. Arcos verdes, reboco ocre, azulejo, madeira e ligação com escada estabelecem identidade própria.
- **Torre térreo:** âncora dia aceita antes da noite. Vitrine/porta voltadas para rua, toldo coral da fachada, pedra clara e inox; nenhuma catraca ou recepção de segurança copiada para o café.
- **Copa Torre:** uma base com luz neutra de 15h30, corredor interno, armários laminados, bancada e máquina de expresso. Sem vitrine comercial ou toldo.

Todas as bases têm mesas vazias e não contêm pessoas, alimentos servidos, canecas, celulares, documentos, marcas ou textos. Máquinas, vitrines vazias e plantas são elementos permanentes. Conteúdo de consumo/atendimento deve ser prop contextual; vitrine vazia não declara que o comércio está fechado.

## QA visual e continuidade

| Família | Inspeção confirmada | Limite concreto |
| --- | --- | --- |
| Esquina | Mesma porta central, janela direita, bancada esquerda, duas cadeiras e mesa nas quatro saídas. Reflexos de luminárias à noite; gotas/rua molhada na chuva com interior seco. | Preserva intenção de mesa/janela de J2, não sua arquitetura antiga; revisar CG conforme abaixo. |
| Casarão | Três cadeiras, janela esquerda, passagem central para escada e bancada direita mantidas. Dia com luz neutra; noite sem feixes de sol e janelas escuras. | Noite adicionou duas arandelas visíveis na circulação; bases claras não as mostram. Registrar pequena diferença permanente, evitar crossfade pixel a pixel. Mesa está baixa para diálogo ampliado. |
| Torre térreo | Porta e vidro à esquerda, mesas laterais, centro livre; noite troca sol por downlights/reflexos e exterior escuro. | Cadeiras sobre o fundo exigem pose sentada/oclusão própria; não colocar sprite em pé sobre elas. |
| Copa Torre | Porta do corredor livre, mesa lateral esquerda e bancada ao fundo, luz natural neutra com luminárias locais. | Número de andar não determinado; não usar vista como prova de piso 12 ou 15. |

Materiais foram avaliados visualmente: vidro com transparência/reflexos, madeira com desgaste/veios e brilho limitado, tecido fosco, metal direcional, piso com resposta própria. Nenhuma variante foi criada por filtro. As dez saídas nativas são 1536×1024 e seus hashes coincidem com os arquivos copiados; não houve recorte ou reamostragem.

## Geometria para o integrador

Coordenadas aproximadas na **imagem nativa 1536×1024**, medidas por leitura visual, não hotspots testados. O `bg_cobrir` atual retém y80–944 e amplia 1,25×: `x_tela=1,25*x`, `y_tela=1,25*(y-80)`. A caixa ampliada que começa em y648 corresponde a y598 nativo. Validar com sprites reais, fonte ampliada e mouse/teclado antes de aprovar cenas sentadas.

| Família | Porta / circulação | Apoio de objetos | Zona em pé recomendada |
| --- | --- | --- | --- |
| Esquina | Porta x675–950, y165–635; preservar acesso à frente | Mesa redonda x875–1270, y530–605; usar área superior do tampo, próximo de (1060,550), para prop pequeno | x450–700, piso em y780–900; não ocupar cadeiras à direita com sprite em pé |
| Casarão | Arco central x610–970, y130–730, passagem até a escada | Mesa x240–500, y590–635; **parte coincide com diálogo ampliado**. Ajustar câmera/oclusão ou enquadramento da interação; não declarar prop legível sem teste | Centro x650–950, piso y820–920, sem obstruir permanentemente entrada |
| Torre térreo | Porta envidraçada x355–650, y145–650, corredor central livre | Mesa direita x1100–1345, y510–548; prop pequeno perto de (1210,525) | x650–930, piso y800–920 |
| Copa Torre | Porta corredor x380–605, y200–660 | Bancada x645–1270, y466–505; mesa esquerda x15–360, y515–625, porção baixa encoberta pelo diálogo | Centro/direita x750–1100, piso y810–920 |

Estes fundos não fornecem máscaras de oclusão. Personagem sentado exige pose e camada de móvel ou enquadramento adequado; reduzir sprite em pé sobre cadeira não resolve. Não conceder acesso a corredor/escada só porque a porta aparece. Os atalhos atuais continuam sob controle de navegação.

## Dependência real da CG J2

`game/images/cgs/j2_cafe.png` foi inspecionada antes da geração: retrata Joice ao lado de mesa redonda e janela **de madeira**, com armários, pia e micro-ondas da antiga copa ao fundo. A imagem nova mantém a ideia de mesa à direita junto ao vidro, mas estabelece café comercial de esquadrias verdes, conforme o mapa e o retrato do favor. Logo **a CG não está visualmente compatível por completo**.

Revisão necessária por responsável de CG: conservar Joice, identidade, roupa, pose sentada, mesa redonda/apoio e chuva; substituir apenas ambiente para o novo café (janela verde, balcão comercial sem copa/micro-ondas). O artefato `foto_joice_cafe_reflexo_tranquila.png` já usa caixilho verde e toldo; comparar também `foto_joice_cafe_cadeira_riso.png` antes de declarar a família de fotos toda compatível (este segundo não foi inspecionado nesta rodada). Nenhuma CG/retrato foi editada aqui.

## Proveniência e preservação

São arquivos novos, sem originais sobrescritos. Referências preexistentes permanecem nos caminhos originais; seus hashes estão no JSON. As fontes nativas do gerador também estão registradas e preservadas no diretório gerenciado do Codex. Prompts e classificação da saída do casarão documentados. Nada depende apenas de cache temporário: as dez entregas foram copiadas no repositório.

Não foi necessário criar temporários, instalar dependências ou usar Docker. TodoWrite indisponível nesta sessão: inspeção/referências, geração/QA visual e manifesto/verificação concluídos. QA no motor e revisão de J2 permanecem pendências explícitas da integração, não aceites inferidos.


## Complemento autorizado: chuva noturna

cafe_esquina_chuva_noite.png foi gerado a partir da ancora noturna, com geometria preservada, gotas no vidro, pavimento externo molhado e reflexos de postes; interior seco e mesa vazia. Inspecao visual concluida, 1536x1024; prompt, fonte e hashes em cafes.json. Consumidor concreto: foto_joice, etapa preparar, local cafe, a partir das 18h. Retorno e continuidade nao estabelecem chuva; envelope deve restaurar fundo. A CG correspondente e j2_cafe_noite.png, documentada em cgs-cafe-entrevista.md. Revisar crop/oclusao no motor com integrador; nenhum runtime alterado nesta entrega.
