# Ilustrações de momentos importantes

Direção proposta em 11/11/2026 após o usuário aprovar a qualidade da primeira capa com Joice e Emily, mas pedir uma capa conceitual. A imagem com as duas pessoas fica preservada como estudo editorial; não comprova um encontro escrito no roteiro e não será inserida como lembrança canônica sem essa cena existir.

## Como usar no jogo

CG é uma ilustração de uma cena importante, apresentada durante o acontecimento: ocupa a tela, conserva o diálogo legível e devolve o jogador ao cenário quando a cena termina. Não precisa ser um vídeo. As primeiras candidatas devem vir de momentos que o jogador realmente alcança, sem substituir o ritmo de exploração por uma sucessão de imagens.

| Momento candidato | Direção visual | Condição para aparecer |
| --- | --- | --- |
| Primeira chegada à universidade | Mochila, pátio e movimento do campus vistos pelo estudante | Chegada já existente; sem inventar rosto definitivo do protagonista |
| Primeira peça testada por Joice | Mãos, tecido e anotações de movimento; expressão de concentração | Preparação do concurso e modalidade escolhida |
| Apresentação do projeto | Pessoas e protótipo da rota, com identidade visual do projeto | Apresentação realmente realizada; aparência deve refletir decisões salvas |
| Jantar da República | Mesa compartilhada e contribuições visíveis | Refeição realizada; composição respeita escolhas e convidados presentes |
| Encontro com o gato | Joice e o gato preto num espaço familiar, sem nome impresso | Visita correspondente do jardim; só mostrar relação e apelido já estabelecidos |
| Última conversa da campanha | Ambiente da rota com objetos ou pessoas que permaneceram | Epílogo e consequências obtidas, sem presentes ou amizades inventados |

## Consistência

- Anexar sprites atuais dos personagens, roupa usada naquela cena e fundo correto como referências ao gerador.
- Preservar rosto, corpo e cabelo preto da Joice; não transformar ilustração em um novo design do elenco.
- Gerar variantes somente quando a diferença narrativa aparecer na imagem. Texto, apelidos e valores ficam no motor.
- Não mostrar foto descartada, pessoa ausente ou sala desbloqueada em percurso que não os obteve.
- Preferir corte de mãos/objetos ou ponto de vista quando a imagem revelaria uma identidade do protagonista que o jogo não definiu.
- Respeitar movimento reduzido; uma transição breve é suficiente. Uma futura galeria só desbloqueia a CG depois de sua cena.

## Revisão abrangente do roteiro

A [auditoria dos momentos para CGs](cgs-momentos-auditoria.md) levantou **47 candidatos**: 20 P1, 17 P2 e 10 P3. Cada ficha contém label, acontecimento, personagens, hora/local, condições, variantes e arte existente. Os números de linha sem marca de conferência devem ser revistos antes da produção; esta seleção é editorial e não mede frequência observada com jogadores.

| Grupo | Candidatos | Direção principal |
| --- | ---: | --- |
| Abertura, transportes e fechamento | 3 | Preparar o dia, perceber a cidade e voltar ao quarto transformado |
| Saúde | 10 | Escuta clínica, conflito de escopo, aniversário da equipe e apresentação |
| Startup | 9 | Chegada ao casarão, realidade financeira de Bia, colaboração e demo day |
| Corporativo | 9 | Problema do chamado sem solução, memória de Jorge e implantação |
| Joice | 9 | Jardim, fotografia, moda em movimento, chuva, passeio e celebração |
| Outros favores e cotidiano | 7 | Pingo, jantar compartilhado, varal, feira e sessão do cineclube |

## Primeira onda: 14 bases, com variantes controladas

| ID da auditoria | Momento selecionado | Condição visual |
| --- | --- | --- |
| T1 | Despertar e organizar o dia | Ponto de vista do estudante; não definir rosto ou gênero |
| S1 | Emily apresenta a equipe | Somente pessoas presentes no roteiro |
| S4 | Surpresa de aniversário de Mateus | Contribuições como camadas, sem atribuir presente não escolhido |
| S6 | Apresentação final da Saúde | Mostrar a apresentação, sem antecipar aprovação |
| U1 | Chegada ao casarão da GranaGo | Tainá e identidade do ambiente |
| U2 | Bia explica a realidade por trás dos gastos | Ouvir a pessoa, sem glamourizar dificuldade financeira |
| U5 | Bia no palco do demo day | Antes da reação ao resultado |
| C1 | O chamado resolvido sem solução registrada | SGC como artefato reconhecível |
| C2 | Celebração e despedida de Jorge | Objetos e homenagem variam apenas pelo ramo jogado |
| C3 | Equipe na implantação de madrugada | Hora, cansaço e situação do lançamento coerentes |
| J1 | Encontro com o gato no jardim | Nome fora da imagem; mesma base serve aos retornos |
| J2 | Instante de fotografar Joice | Orla ou café; não confundir CG do encontro com foto autorizada |
| J3 | Apresentação da peça de Joice | Roupa adequada e movimento, antes do resultado |
| J5 | Celebração com Joice na semana 8 | Casa ou campus conforme o convite |

São 14 bases editoriais, **não 14 imagens prontas**: C2, J2 e J5 podem exigir variantes materiais. Uma partida não deve ver todos os candidatos; as CGs acompanham a rota e os favores escolhidos. Joice mantém quatro bases na primeira onda e nove momentos no plano completo. A segunda onda começa pelos demais P1, incluindo a pausa na chuva com Joice, a entrevista clínica, o conflito de escopo, a celebração da startup e o passeio de Pingo.

Antes de gerar CGs, aproveitar a arte que já existe: jardim e gato, Pingo nas poses disponíveis, praça e peças dos projetos. A auditoria encontrou ligações ausentes e figurinos que precisam ser conferidos; corrigir isso pode resolver parte dos momentos sem uma nova ilustração. Essas correções visuais são uma etapa própria, não devem ser anunciadas como realizadas por este documento.

## Estado

Atualizado em 11/11/2026. Este documento nasceu como plano de direção; o estado atual é outro:

- **Decisão de produção:** as 14 bases viraram 17 PNGs (J1, J2 e J5 com duas imagens cada; C2 com uma base só, sem camadas de presente). Ver [decisões de produção](cgs-decisoes-producao.md) e [produção da onda 1](cgs-producao-onda1.md).
- **Ganchos:** os 14 ganchos existem no roteiro (`game/scripts/mechanics/cgs.rpy`, `game/data/cgs.rpy`; detalhes em [integração das CGs](cgs-integracao.md)).
- **Arquivos:** os 17 PNGs estão em `game/images/cgs/`, cada um com hash igual ao do seu manifesto em `docs/arte/cgs-gerados/` (`saude.json`: 4, `startup-corporativo.json`: 6, `joice.json`: 7) e com prancha de QA do artista com a caixa de diálogo real em `docs/arte/cgs-gerados/qa/`.
- **O que ainda falta:** em todos os manifestos `integrado` é `false`. O QA é do artista (prévia no navegador, não execução no SDK); falta a aprovação do coordenador, que só vem depois da etapa dos fundos. Com os arquivos atuais passam `cgs` 10/10, `cgs_ganchos` 25/25, `cgs_final` 3/3, `cgs_capturas` 38/38 e `favores_historias` 13/13 (relato do dono); as diferenças de captura restantes vêm de outras frentes. Nenhuma CG está concluída nem aprovada em tela.
- **Fundos:** o usuário alertou que um novo acabamento dos interiores pode exigir ajustes nas CGs. O plano de materiais está em [interiores-materiais-identidade.md](interiores-materiais-identidade.md); só os quatro fundos do piloto foram regerados e aplicados.

## Ordem de execução (coordenador, 11/11/2026)

1. Seleção dos fundos: comparar os interiores recentes e mapear quais CGs dependem de cada sala.
2. Fundos: piloto e acabamento, preservando geometria, portas, móveis e áreas clicáveis, com as variantes de luz. Seleção informada pelo coordenador: piloto no consultório da Saúde (dia e noite), que afeta S6: as cenas 6 e 21 usam `bg escritorio_medica`, que `game/data/backgrounds.rpy:23` aponta para `images/evolucao/interiores/saude_consultorio_dia.png`, o arquivo do piloto; depois o quarto (T1), avaliado sem refazer a CG de antemão; o escritório compartilhado, de maior risco, numa fase posterior.
3. Revisar só as CGs afetadas por um fundo alterado; as demais dos 17 PNGs são preservadas, sem regeneração completa.
4. QA visual final e integração.
5. Novos momentos de CG numa onda posterior.

Depois do passo 4 vêm o commit e o pacote. Plano e frentes paralelas: [preparação visual e CGs](../plans/2026-11-11-preparacao-visual-cgs.md). O [levantamento de portas, objetos e áreas clicáveis](../validacao/interiores-hotspots-impacto.md) foi entregue (5 portas físicas preservadas e 13 faixas genéricas viraram atalhos rotulados fora da arte; os atalhos foram aprovados na captura; a sobreposição dos avisos sobre os objetos da sala foi corrigida e aprovada pelo coordenador na captura do balcão com 3 avisos e texto maior, com folga de cerca de 10 px e sem prova para títulos de três linhas; as demais capturas ainda não foram vistas pelo coordenador; nenhum fundo muda por isso); o [mapa de dependências entre fundos e CGs](interiores-cgs-dependencias.md) foi entregue (consultório → S6; quarto → T1 só se a mudança aparecer no ângulo da CG; escritório compartilhado depois).

Frentes ativas em 11/11: piloto do consultório (dia e noite) e 2 estudos do quarto em produção em `docs/arte/interiores-piloto/`, fora de `game/`, sem integração e sem mexer em T1 até o QA; revisão visual independente de 11 CGs de Saúde e Joice em andamento. Nenhuma CG nova está sendo gerada.

Testes de lógica, a correção de J2, os 77 pares e o atlas seguem em paralelo. Nenhuma CG é marcada como arte final antes dos fundos. Só os quatro fundos do piloto (consultório e quarto) foram aplicados, com backup.

**Piloto dos fundos (11/11):** consultório dia e noite e quarto manhã e noite foram gerados em `docs/arte/interiores-piloto/` e aprovados pelo coordenador nas pranchas comparativas para integração e teste. Foram aplicados em `game/` pelo integrador, com os originais em `docs/arte/interiores-piloto/originais/` (hash conferido) e as trocas registradas no contrato de preservação do catálogo; o teste no SDK e o QA final ainda faltam. Revisões de CG por causa deles e da [revisão independente](../validacao/revisao-visual-cgs-saude-joice.md): S6 (materiais, 1671×941 nativos), J3 (refinamento mínimo da manga e da lateral do vestido, que corrige a contradição com o vestido sem mangas) e J5 campus (prato). O coordenador aprovou as três pranchas para teste no motor; os três arquivos estão em `game/` com hash igual aos manifestos. A rodada final no SDK com os 4 fundos e as 17 CGs passou, segundo o worker: lint e todas as suítes, com uma regressão do quarto corrigida. O coordenador aprovou as folhas de captura dos 4 fundos; tudo entrou nos commits `6b3ded6` e `6abab77` e no pacote 1.7.0-cenas. As CGs seguem sem aprovação artística final por imagem, e os manifestos do produtor mantêm `integrado: false`. Novas CGs e o escritório compartilhado ficam como proposta futura, sem implementação. Novas CGs só depois dessa consolidação.

A capa conceitual é um recurso de menu. O estudo com Joice e Emily permanece comparável no catálogo; não é apresentado como captura, cutscene entregue ou evento jogável.
