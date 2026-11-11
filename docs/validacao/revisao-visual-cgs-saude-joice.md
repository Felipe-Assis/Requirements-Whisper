# Revisão visual independente — CGs Saúde e Joice

Registro em 2026-11-11T21:07:39.746Z. Base: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`.

Parecer sobre os bytes identificados abaixo: **7 aceitáveis, 2 aceitáveis condicionais ao fundo piloto e 2 com revisão localizada necessária**. Esta revisão não concede aprovação do coordenador e não altera o estado de integração. Nenhum arquivo de arte, manifesto, HTML ou runtime foi modificado.

## Método e alcance

Foram visualizadas efetivamente as 11 imagens finais e suas 11 pranchas de QA, incluindo os dois quadros de 1280×720 de cada prancha: caixa normal de 310 px e ampliada de 390 px no canvas 1920×1080. As pranchas usam a moldura real de diálogo e sua geometria; são composições de QA existentes, não evidência de uma execução do motor nesta revisão. Todas as CGs deste recorte têm resolução nativa de 1672×941, sem alteração dos bytes nesta revisão.

A comparação incluiu os sprites e fundos referidos nos manifestos, a prancha canônica de cinco personagens de S4 e os aliases atuais em `game/data/backgrounds.rpy`, `game/data/favores_mundo.rpy`, `game/data/joice.rpy` e `game/data/campus_rotina.rpy`. Também foram lidos o trecho do concurso de Joice e a cena da semana 8. Prompts e históricos foram tratados como proveniência; não substituem a observação da imagem nem criam cânone novo.

Os julgamentos abaixo distinguem defeito observável, escolha artística e limitação da referência existente. Não há indicação de refazer o lote nem de corrigir temperaturas com filtro global.

## Parecer por CG

### T1 — aceitável condicional ao quarto piloto

O enquadramento diagonal organiza cama, janela e escrivaninha; cortina azul, parede neutra e roupa de cama clara equilibram a madeira. Notebook fechado, telefone, bloco com abas, caneta, garrafa e mochila têm acabamento legível. Não há corpo do protagonista. O conjunto de objetos fica livre com ambas as caixas.

A relação cama à esquerda/escrivaninha junto à janela corresponde ao fundo atual. A CG não deve ser usada como mapa de hotspots: a tela interativa `quarto_objetos.rpy` mantém posições próprias para notebook e celular. A correspondência final de materiais, mobiliário e pontos de referência depende do estudo de quarto em produção. **Reavaliar somente após a escolha do piloto; não há falha de acabamento que justifique regenerar agora.**

### S1 — aceitável

Emily está virada para receber o observador, com gesto aberto e tablet na outra mão. Rosto, rabo de cavalo, amarração laranja e roupa clara preservam sua referência. A ação de acolhida é legível, com mãos e tablet livres também na caixa ampliada. Os colegas distantes aparecem de costas, sem ampliar o elenco identificado.

Janelas, postos de trabalho e estante mantêm a leitura do escritório real. A iluminação azul/cinza e o céu claro dão diversidade térmica sem descolorir a pele. O gesto dirigido ao observador pertence à situação de chegada, sem aparência de retrato coletivo.

### S4 — aceitável

Mateus reage à surpresa no centro, enquanto Lucas, César, Daiana e Joseph voltam suas palmas e olhares para ele. As cinco identidades, cabelos, acessórios e roupas conferem com a prancha de referências: não se trata de cinco rostos substituídos pelo mesmo modelo. A diferença entre surpresa e alegria coletiva explica expressões e posturas.

Balões, bandeirolas, bolo, cartões e profundidade do escritório sustentam a comemoração. As mãos em aplauso e os objetos narrativos permanecem acima das duas caixas. Luz predominantemente neutra, com cores festivas locais; não há necessidade de retirar todo o calor da cena.

### S6 — aceitável condicional ao consultório piloto

Michelle, Nathalia e Emily concentram-se no notebook, com gestos distintos: mão no queixo, mãos reunidas e apoio junto à cadeira. Michelle mantém cabelo castanho com grisalho, blusa lilás e jaleco; Nathalia mantém coque loiro, roupa clínica verde, máscara no pescoço e jaleco; Emily mantém cabelo e roupa aprovados. Rostos, mãos e tela não são obstruídos pelas caixas.

A aparência de sala de estudo, com estantes, madeira e quadros botânicos, **já está no arquivo real usado pelo alias `escritorio_medica`**. É um limite de caracterização ambiental, não uma invenção exclusiva desta CG. A nova proposta de consultório poderá exigir correspondência localizada de ambiente. Não há base para refazer personagens ou aplicar frio global antes da escolha do fundo piloto.

### J1_seco — aceitável

Banco, vaso grande, fachada pêssego, esquadrias verdes e torneira mantêm os pontos reconhecíveis do jardim atual. O gato preto de olhos âmbar está deitado ao lado do vaso, em escala pequena coerente com o banco. Não há tigela antecipando entrega, nome pintado ou personagem extra.

A distância respeitosa é uma escolha de enquadramento compatível com o encontro; não constitui perda de qualidade por si só. Sombras de folhas e luz seca dão acabamento ao piso. O corpo inteiro do gato fica visível nas duas caixas.

### J1_chuva — aceitável

Conserva os mesmos banco, vaso, torneira e posição protegida do gato. Piso molhado, reflexos, chuva e perda de contraste na paisagem fazem uma variação de clima efetiva. O azul/cinza ambiental contrasta com a pequena luz quente da fachada, sem tornar o animal de outra cor ou criar outro jardim.

Gato, vaso e pontos de orientação ficam acima de ambas as caixas. O alias de jardim chuvoso do jogo parte do mesmo fundo base; esta CG desenvolve essa situação com desenho próprio de chuva, sem deslocar os marcos do lugar.

### J2_orla — aceitável

Joice conserva cachos pretos soltos, argolas, coração, corpo e vestido mostarda de passeio com frente triangular ligada ao pescoço, cinto claro e fivela redonda. Mãos reunidas no colo e sorriso contido correspondem à preparação para a fotografia. A pose voltada ao observador é pertinente a este momento.

Banco, calçada ondulada, árvore, palmeira, mar e edifício envidraçado correspondem à orla real. Azul do céu e da água oferece contraste térmico claro em relação ao jardim seco e à casa. Rosto, mãos e parte superior do figurino permanecem livres na caixa ampliada.

### J2_cafe — aceitável, com limite ambiental herdado

A roupa de passeio, os cachos pretos e os acessórios de Joice permanecem reconhecíveis. A janela com chuva e as superfícies azul/cinza separam esta imagem do passeio ensolarado. Xícara, gesto das mãos e rosto ficam visíveis inclusive com caixa de 390 px; a folga das mãos é menor que na orla, mas não há obstrução na prancha examinada.

O ambiente parece copa: armários, pia, cafeteira e aparelhos sobre bancada. Isso corresponde ao BG efetivamente apontado por `favor_cafe_esquina → empresa_cafe_tarde`. **A eventual decisão de dar ao café da esquina arquitetura comercial própria pertence à revisão desse alias/fundo**, e exigiria conferir esta CG depois. Não classificar como erro de correspondência exclusivo da imagem atual.

### J3 — revisão localizada necessária

O salão, estrutura verde, painéis e praticável correspondem ao Mercado real. O manequim mantém a peça amarela simplificada da referência; não há troféu, classificação ou resultado antecipado. Rosto e cachos pretos de Joice permanecem identificáveis. Pessoa, peça e gesto na cintura ficam livres nas duas caixas; apenas base do manequim/pernas entram na área ampliada, sem ocultar a peça.

**Desvio concreto de figurino:** o sprite `passeio_neutral.png` e J2_orla têm frente alta triangular sustentada junto ao pescoço. J3 mostra corpete tomara-que-caia e colar independente. Corrigir localmente o decote para a roupa aprovada, preservando rosto, corpo e restante do vestido.

**Conflito narrativo existente:** `game/story/favores/03_concurso_joice.rpy:66` descreve retirar fio da própria manga; o passeio aprovado não tem mangas e a imagem leva a mão à cintura. O prompt final já evita manga imaginária. É necessário alinhar o gesto narrado com o figurino decidido, sob responsabilidade narrativa; não inventar mangas na arte para ocultar a divergência. A expressão atual é contida, mas a divergência verificável está no figurino/gesto, não em suposta falha anatômica.

### J5_casa — aceitável

O brinde tem sorriso aberto, copo elevado e a outra mão junto ao peito; ambas as mãos são legíveis e coerentes com o gesto. Joice mantém cabelo preto preso com mechas junto ao rosto, argolas, coração e vestido magenta de um ombro com a flor grande, conforme o sprite de celebração. Não há proximidade física que imponha romance.

Sofá, janela, arara e mesa de criação correspondem à casa atual. Croquis e amostras no mural sustentam o trabalho em andamento, sem placa de conclusão de coleção. Copo, rosto, mãos e mural continuam visíveis na caixa maior. A janela foi tratada com céu neutro em vez do pôr do sol fixo do BG de referência; o horário da semana varia por rota, portanto não se deve inferir que esta CG precisa ser noturna.

### J5_campus — revisão localizada necessária

A sala reconhecível conserva esquadrias verdes, faixa inferior verde, quadro branco, plantas, livros e cadeiras azuis. Dois figurantes de costas não se tornam novos personagens nomeados. Joice mantém identidade, cabelo preto preso e roupa de celebração. Copo e mão aberta expressam conversa e brinde, com rosto e mãos livres nas duas caixas. O verde sombreado do exterior é distinto do calor da casa, sem pele globalmente azulada.

**Obstrução concreta:** na caixa normal de 310 px, prato e lanche estão visíveis; na ampliada de 390 px, a borda cobre o prato e quase todo o lanche, restando apenas o topo dos alimentos. A narrativa explicita o lanche compartilhado na mesa, e ele diferencia o ramo do campus. Ajustar sua posição ou enquadramento de modo natural sobre a mesa e testar novamente as duas caixas. Não é necessário alterar identidade, roupa ou temperatura para resolver esse ponto.

## Prioridades e limites

1. J3: restaurar o decote da roupa de passeio aprovada; resolver a divergência de manga/gesto com a narrativa.
2. J5_campus: dar espaço real ao prato/lanche acima da caixa ampliada, preservando a mesa e o gesto do brinde.
3. T1 e S6: aguardar os fundos piloto e comparar arquitetura, materiais e marcos visuais antes de qualquer decisão de revisão da CG.

Nas demais imagens não observei defeito claro de mãos/anatomia ou troca de identidade que exija nova produção neste recorte. Isso não afirma perfeição em qualquer ampliação nem valida todos os estados do motor. A diversidade de temperaturas já aparece em orla azul, jardim seco, jardim chuvoso, café cinza, escritório neutro e casa aquecida. Madeira e iluminação local quente permanecem escolhas de ambientes específicos; sua presença isolada não é defeito de acabamento.

## Evidências dos arquivos examinados

Caminhos relativos à base canônica acima. SHA-256 dos bytes lidos nesta revisão. Cada prancha contém os dois estados de diálogo descritos no método.

| CG | Arquivo / dimensões | SHA-256 |
|---|---|---|
| t1 | `game/images/cgs/t1.png` · 1672×941 | `7ecde768916ac0586d71220fad553f1e4e6495f212a1039dfc19a67fc6275977` |
| t1 | `docs/arte/cgs-gerados/qa/saude-t1-dialogo.png` · 2560×1210 | `89624789ed37614b0c5d8edcd559858789f99fb99dbe0d64fcd5aca49a35cf26` |
| s1 | `game/images/cgs/s1.png` · 1672×941 | `a09123d105b444b8b3355189371b91f42fd45e6492a5238bd081b057e7f86a65` |
| s1 | `docs/arte/cgs-gerados/qa/saude-s1-dialogo.png` · 2560×1210 | `68822e84976b8608f6a5ca1d29b87b1d7d0a3ae6d0e0c5d03f8cbb0dba4c16f5` |
| s4 | `game/images/cgs/s4.png` · 1672×941 | `9019b07d046376f83b2b908e31850a76b04b233303b6e647f09593d8f0cd8a1e` |
| s4 | `docs/arte/cgs-gerados/qa/saude-s4-dialogo.png` · 2560×1210 | `e8a0b73033118620cb3cb303fcbf8b474e0626028a812b7a7fc265284e58a2cb` |
| s6 | `game/images/cgs/s6.png` · 1672×941 | `06bc34b5e84450f983942a2bdf39189b6e01f5e50a39bd713e94bf77390b41e9` |
| s6 | `docs/arte/cgs-gerados/qa/saude-s6-dialogo.png` · 2560×1210 | `6baae500f440f2982a9edcfc18cbf4b1598149ca2a30ee219f41f56f6958c5f7` |
| j1_seco | `game/images/cgs/j1_seco.png` · 1672×941 | `68f6e747f51b3f82527c7344ad41f0106348cb3dacaa4b4bd92147346cc7d9d5` |
| j1_seco | `docs/arte/cgs-gerados/qa/j1_seco-720p-dialogo.png` · 2560×820 | `deda7ed09b141d71a7b17273436a81ccce0597e565ab64f8a9ec453cec8ecf9f` |
| j1_chuva | `game/images/cgs/j1_chuva.png` · 1672×941 | `373c7958fd82953faf01ddb04b9c0d4f057732024f21fb1534b1ab42c9ee4489` |
| j1_chuva | `docs/arte/cgs-gerados/qa/j1_chuva-720p-dialogo.png` · 2560×820 | `e21b4386b1af916ba6fc8354ef149adc106b7e9d4c6b08fbe7e29004e4f00e3c` |
| j2_orla | `game/images/cgs/j2_orla.png` · 1672×941 | `a379317ff64542e399a3efd9296ebc91872046b88625776ac4737c667585dec8` |
| j2_orla | `docs/arte/cgs-gerados/qa/j2_orla-720p-dialogo.png` · 2560×820 | `3aaf4cf5011acda1e92f618e5b73778e943522aad2af34668cae2eed1d231c99` |
| j2_cafe | `game/images/cgs/j2_cafe.png` · 1672×941 | `642331c63b9ff2d6eb20eb78e6e21bb5434a56588847151ea49fa05ce9be412e` |
| j2_cafe | `docs/arte/cgs-gerados/qa/j2_cafe-720p-dialogo.png` · 2560×820 | `ed1525410cef04ed95764039825bb3a9f77b952547af55d3698510aa961fdd03` |
| j3 | `game/images/cgs/j3.png` · 1672×941 | `e7215265fd103c45272d62d234ef2ca68a0f21d240f49a8df7467cf33635f9d5` |
| j3 | `docs/arte/cgs-gerados/qa/j3-720p-dialogo.png` · 2560×820 | `1072069fa2e9a36659e86f0e5e5029a8cd6bf774c28179b7ad84ce2f92eb7eac` |
| j5_casa | `game/images/cgs/j5_casa.png` · 1672×941 | `b0ed4dac23d88ff6c8701dc9f29f1d364119e9e5ecf0338f0b55a6ebd3cbe7ce` |
| j5_casa | `docs/arte/cgs-gerados/qa/j5_casa-720p-dialogo.png` · 2560×820 | `82d6eb50e0d0a5bdf7f0dba1d1961b6824be49e3b28c5a16c2e408b7a68ae0fb` |
| j5_campus | `game/images/cgs/j5_campus.png` · 1672×941 | `a7bc9d711b05823d2bd773bdc113da76fb681a5e2b7d024c6348aeaf97d42768` |
| j5_campus | `docs/arte/cgs-gerados/qa/j5_campus-720p-dialogo.png` · 2560×820 | `9785f1fd9fbf950314f26a5d971f1e8f1a6fd9278a9c6cbbff12e9826f550c58` |

### Fontes principais de comparação

Também foram visualizados os sprites e os quadros de referência do elenco Saúde nas pranchas; a lista abaixo fixa os manifestos e as principais fontes de ambiente/figurino relevantes aos limites e achados.

| Fonte | SHA-256 |
|---|---|
| `docs/arte/cgs-gerados/saude.json` | `522f507daafb6d62d8b6c30bb4c048f96b5df7ce82236154a859c18a57882c3f` |
| `docs/arte/cgs-gerados/joice.json` | `077574a553b5a0af95dc9f04f47194324666411177b993d0a1bc8bd6e8026c58` |
| `game/images/evolucao/quarto/quarto_manha_base.png` | `e5f5e9b51328a7660f6e07616e6394235eab5209cc6a34887f7747cd5685a24f` |
| `game/images/evolucao/interiores/saude_consultorio_dia.png` | `5122078eea349398d2f56c13db37a306d7290d32ab8b800181fc616432bc9c5b` |
| `game/images/characters/joice/passeio_neutral.png` | `cec746013b10d8d1af760056e9a59a224c2fda93bb13c46cafa1fc634f4db917` |
| `game/images/characters/joice/celebracao_positive.png` | `02e0b56aa917afeccfc210ff22f8bae5d6de06690d44c0927b094f061a8a04a3` |
| `game/images/favores/animais/gato_deitado.png` | `5474b785648bfb84d46af019a5225b10f90b925afe501408bcf94770aa35185b` |
| `game/images/favores/objetos/manequim_peca.png` | `0778a00f2010b668c10526e313c131c4005e31258b0181c4757cb93952c594df` |
| `game/images/favores/bg/jardim_joice.png` | `01d2c24456d6f54ffa7e161e8b7bb49abc4d86710e70ef8e1fec08a9224dc2e4` |
| `game/images/favores/bg/orla_tarde.png` | `c6edbf003ab0d19a60e8453ba7506a73829533a39779b3f055aa0cdae3c6cdfd` |
| `game/images/bg/empresa_cafe_tarde.png` | `57e6a14c4fba47435bde23deb1137a0695eaa4eb3d6b1a532ce468bc54761556` |
| `game/images/favores/bg/mercado_salao.png` | `0820a9c75e9dc7b6ce93ada686a96c0cb0a82b38e2c552255b39145cc0f0ca25` |
| `game/images/evolucao/joice/casa_tarde.png` | `8a9a57990f8a132a9829828c424801d0664fa5dc0379ca1d9c0197e18215e60d` |
| `game/images/evolucao/campus/campus_mesa.png` | `a7b67b597395edecf0678c8be2fa7e8e7c5515a2d8e8042c297c1d722d27cd25` |
