# Auditoria de conteúdo de todos os fundos — 12/11/2026

## Escopo e cobertura

Geometria, cores e iluminação aprovadas são preservadas. Avaliação de objetos/equipamentos, decoração, sinais de uso e ocupação, sem geração de arte, alteração de runtime ou SDK. [Abrir HTML completo](../../catalogo/fundos-conteudo-auditoria.html) · [Catálogo de produção](../../catalogo/cenarios-direcao-arte.html) · [Inventário completo](inventario.json).

Foram enumeradas **724 imagens** em todas as pastas de game (PNG/JPG/JPEG/WebP/SVG, excluindo cache/saves/tl), incluindo 148 candidatos a fundo e 576 imagens classificadas explicitamente fora da ambientação de locais. As 148 contêm 140 bases/variantes registradas ou selecionadas, sete legados sem vínculo ao arquivo e uma tela de apresentação; registro não prova alcance de todas as cenas. Não se confundem os 148 arquivos com as 67 famílias, os 138 registros/construções de caminho ou as 97 entregas da galeria de produção.

**Inspeção do snapshot: 148/148 imagens em 67 famílias**, por 12 pranchas iniciais e uma suplementar de sete imagens, com 27 originais pareados em outras três pranchas. Houve reinspeção individual de coworking manhã/noite e ateliê tarde que mudaram durante o trabalho; a prancha inicial permanece histórica. A auditoria visual de conteúdo não certifica letras pequenas, identidade fina dos figurantes, alinhamento pixel a pixel, reflexos dinâmicos nem interação no motor. Os hashes no inventário delimitam exatamente a versão do parecer.

## Achados

- Cafés esquina/Casarão/Torre têm máquinas e vitrines, mas a maior parte das vitrines está vazia e não há atendimento visível: propor produtos/utensílios e atendentes condicionais. Não confundir copas internas com comércio.
- Bandejão e refeitórios estão equipados, porém serviço, bandejas, alimentos e usuários precisam de estados de funcionamento. Pessoas e refeição do jogador não podem virar decoração permanente.
- Escritórios de expediente perderam pessoas e telas em comparação aos originais; a variante explicitamente vazia deve continuar vazia. Festa Polo observada já ganhou pessoas/telas em revisão concorrente; avaliar reação ao evento e evitar duplicação do elenco. Compasso inicialmente vazio ganhou três variantes ocupadas no complemento; a seleção por contexto ainda precisa ser validada.
- Coworking: gráficos repetidos nos originais; primeiras revisões neutralizaram telas. Reinspeção mostra código/apps, três celulares e trabalhadores nas novas manhã/noite. Isso corrige a ausência visual, mas não garante compatibilidade com cada etapa ou o turno noturno.
- Ateliê: primeira prancha sem máquina/ferramentas; reinspeção diurna tem máquina de costura, linhas, tesoura, tecidos dobrados, fita/régua e moldes. Não pedir novamente o que já apareceu; validar a continuidade noturna e a interação. Bancada/cadeira/manequim/carretel já possuem usos e podem conflitar com novos props.
- Pontes: desenhos que existiam no varal foram retirados; propor exposição de trabalhos comunitários e materiais de atividade coletiva. Não antecipar caderno concluído ou duplicar Aline/Pingo. Sala comum tem mural grande vazio.
- Campus já tem garrafa, mochila, canecas, livros e estojo: o risco é duplicar inventário, não simplesmente encher a mesa. Biblioteca/lab/consultas têm necessidades diferentes.
- Recepção clínica, academia e foyer: responsável deve ser presença de cena; não pintar cópia da recepcionista/Malu/Celina. Hall do elevador já mostra atendente. Metrô/ônibus interior já têm passageiros.
- Cinema: versões vazio e público foram vistas; não confundir existência de PNG com aceite de integração. Foyer ainda precisa cartaz contextual na moldura. Filme e texto legível são camadas próprias.
- Trânsito: manhã observada tem URBANO, tarde/noite na prancha ainda sem letreiro legível; revisão está com produtor. Não copiar GÁVEA do legado para qualquer percurso.
- Galeria, arquivo, jardim, casa Joice e transições têm sinais de uso suficientes ou necessidades pontuais: manter não significa acrescentar figurantes em todos os planos. Fachadas e áreas de circulação devem continuar livres.

## Rastreio e exclusões

O inventário lista cada arquivo, tamanho, hash e categoria; cada fundo tem registros literais, aliases, consumidores por identificador e evidência de seleção dinâmica quando aplicável. As buscas por stem não são usadas como prova de atividade dos sete legados, pois aliases homônimos apontam para novas bases. Todos os registros de image bg e construção de caminho encontrados foram mantidos. Variantes noturnas por matriz são registros, não arquivos adicionais; não são reavaliadas cromaticamente nesta tarefa.

CGs e quadros de filmes têm acervo próprio e ficam fora da revisão de local; sprites, figurinos, objetos, documentos, ícones do mapa e UI são enumerados com motivo de exclusão. Originais em docs são comparações/proveniência e não duplicam o número de fundos do jogo. Em pares sem original observado, a ficha diz explicitamente que não é possível afirmar perda.

## Responsabilidade e continuidade

Não foram abertos workers novos. Cozinhas ctx_5f233e1f0587; telas/trânsito ctx_9a56a628d0ef; público/festa/cinema ctx_c50e343fe49c continuam donos das revisões já em execução. As propostas restantes devem ser priorizadas pela coordenação antes de atribuir produção. Nenhum feedback visual novo substitui os gates de posse, presença, horário ou missão do roteiro.

A etapa1 coordenadora do plano permanece a única em andamento. Rastreio documental (TodoWrite indisponível): inventário concluído; inspeção e parecer por família concluídos no snapshot; HTML e verificação documental concluídos. Fonte da página: inventario.json; renderizador tools/build_background_content_audit.py, sem parecer inferido pelo gerador. Atualizações devem mudar a fonte e regenerar, não editar somente o HTML.

## Complemento encontrado durante a inspeção

Sete novos arquivos foram incluídos e vistos na prancha novos-snapshot-01.jpg: três Compasso ocupado, três Polo ocupado e ônibus Botafogo manhã. As variantes ocupadas mostram pessoas e telas; não substituem automaticamente bases vazias. Botafogo é destino específico, não o letreiro para todas as viagens. As contagens foram atualizadas para148 candidatos/724 imagens; nenhuma nova imagem foi criada por esta auditoria.

## Conferência final do snapshot

Os hashes delimitam as versões inspecionadas. Novas mudanças depois da conferência precisam de reinspeção; isto não é freeze nem aceite do lote dos produtores. Na conferência final, os 148 hashes correspondiam às versões inspecionadas e não havia novos arquivos fora do inventário. Foram validadas 1.992 referências locais, sem destino ausente, e a página renderizou 67 famílias/148 variantes sem erro de JavaScript; o filtro de Ateliê Mercado retornou uma família. A visualização móvel de 390 px não apresentou transbordamento horizontal. As capturas html-desktop.png e html-mobile.png foram inspecionadas. O diff não apresentou erros de whitespace; nenhum SDK ou teste de runtime foi executado.


O renderizador reproduziu o HTML sem alteração de hash a partir da fonte documental; isso não é determinismo final do jogo. Servidor e aba de verificação encerrados, pasta temporária própria no X: e snapshot auxiliar do navegador removidos; pranchas e capturas finais permanecem como evidência documental. Nenhum commit foi feito nesta sessão compartilhada.


## Ampliação de critérios — decoração e atendimento

As 67 famílias agora distinguem decoração extra proposta, atendimento necessário e estado da proposta. A revisão não se limita a recuperar itens perdidos: inclui identidade por cartazes, quadros, plantas, louça e objetos apropriados, com sugestões específicas para 33 famílias e manutenção justificada nas demais. Prioridade P1 para identidade funcional e serviço; P2 para detalhes complementares. Não aplicar o mesmo conjunto decorativo a todos os lugares nem povoar locais fechados ou momentos solitários.

Balcões abertos sem NPC responsável existente precisam de atendente trabalhando. Nos locais com responsável previsto, conferir sua presença efetiva no roteiro antes de acrescentar outro: não duplicar Celina, Malu ou recepcionista. Copas internas e cozinhas domésticas não viram comércio por esta regra.

Quatro arquivos mudaram desde a inspeção visual anterior, conforme hashes atuais registrados em criteria_revision no inventário. Os hashes observados e pareceres anteriores foram preservados; esta rodada não incorpora essas alterações como arte visualmente aprovada. A entrega estável, a reinspeção e a comprovação de presença no motor continuam pendentes. Rastreio desta rodada: critérios e fichas concluídos; regeneração e verificação documental concluídas (TodoWrite indisponível).

Verificação desta revisão: 1993 referências locais sem destino ausente, 67 famílias com campos de proposta/atendimento/estado e regeneração com hash HTML idêntico. Não foi repetida a captura visual: o layout existente foi preservado, com novos parágrafos e a seção de critérios; capturas anteriores permanecem históricas. Nenhum SDK, runtime, arte ou áudio foi alterado.


## Reinspeção ateliê/Pontes — ctx_e55590826ee8

Quatro bases e quatro originais conferidos por SHA-256 contra atelie-pontes-vida.json e vistos na prancha atelie-pontes-vida-comparacao.jpg. Máquinas/materiais/moldes e desenhos/organizador decorado agora constam como entregues e reinspecionados; pareceres e hashes anteriores preservados em review_history. Carretel coral remapeado no código para (875, 449), tamanho (60, 52), em game/logic/favores_mundo.rpy; isto não comprova apoio no motor. Variação local aproximada de 15 px no tampo traseiro relatada pelo produtor, sem promessa de alinhamento pixel a pixel. QA de apoio, props, sprites e HUD pendente; outros lotes continuam em produção, sem freeze. Rastreio: manifesto e reinspeção concluídos; atualização documental concluída; verificação documental concluída (TodoWrite indisponível).

Verificação: oito hashes reconferidos, links da auditoria e das seções novas sem destinos ausentes, IDs únicos nas três páginas e regeneração idêntica. Prancha comparativa inspecionada; não houve nova captura do HTML nem execução de SDK.


## Vida nos refeitórios — ctx_a31337e29b9e

Seis variantes ocupadas comparadas visualmente às seis bases preservadas nas pranchas vida-refeitorios-1/2.jpg: serviço/atendentes, usuários ao fundo e mesas próximas livres, com decoração botânica no bandejão/Polo e geométrica na Torre. Inventário ampliado de 148 para 154 fundos, 67 famílias, de 724 para 730 imagens; 576 exclusões permanecem. IDs 149–154 adicionados sem renumerar histórico. Dezoito hashes conferidos: seis saídas, seis bases atuais, seis backups. Consumidores e registros estáticos atualizados por busca do identificador; isto não comprova execução de testes existentes. QA motor, cardápio e sinalização contextual permanecem pendentes. Decoração muda na alternância vazio/ocupado; noite Polo 1671×941, demais 1672×941, sem prometer dissolução alinhada.

Trânsito tarde/noite permanece ilegível e em fila ctx_208418e85f53 após Celina; manhã entregue não encerra a família. Nenhum runtime, arte, áudio ou SDK alterado. Rastreio documental: contrato/hash, inspeção visual, atualização e verificação concluídos; TodoWrite indisponível.

Verificação: 2067 referências locais da auditoria e 8 das seções novas sem destino ausente; regeneração idêntica. Na conferência atual, 5 fundos conhecidos mudaram após o parecer e 0 arquivos novos não pertencem ao snapshot; listas explícitas no JSON, sem freeze. Pranchas inspecionadas, sem nova captura do HTML nesta rodada.


## Pontes comum/plantão e feira — ctx_fb6a9e5d0f2d

Seis arquivos, cinco imagens únicas reinspecionadas nas pranchas vida-pontes-feira-1/2.jpg, com três originais/referências preservados. Duas revisões mantêm IDs134/135; quatro caminhos novos ampliam o inventário a 158 fundos/67 famílias/734 arquivos. Noites Pontes têm hash idêntico intencionalmente; não são duas gerações. Mural, aviso, materiais e seis cestas observados em Pontes; vendedores, visitante, mercadorias e bebedouro observados na feira, com mesa de Nair livre. Reflexos mais fortes à tarde e novas luzes noturnas constam como limites, sem promessa pixel a pixel.

Aliases noturnos/feira encontrados em game/data/favores_mundo.rpy e seletor de ocupação em game/logic/favores_mundo.rpy; isto não testa a execução. Texto contextual/acessível, gates, portas, props, atores, HUD e transições seguem pendentes. Feira vazia e dois arquivos sala_fazer conservam seus hashes observados. Sem SDK, arte, runtime, áudio ou commits. TodoWrite indisponível; contrato, inspeção, atualização e verificação documental concluídos.

Verificações: nove hashes do manifesto e três bases preservadas conferidos, IDs/caminhos únicos, 2141 referências da auditoria e 8 das seções novas sem destino ausente, renderização determinística pelo gerador. Sem nova captura do navegador nesta rodada. Nove fundos conhecidos alterados após parecer permanecem sinalizados e seis novos arquivos concorrentes (laboratórios ativos e sprites Celina) estão listados fora do snapshot, sem classificação visual antecipada. Não há freeze.


## Reconciliação Celina/trânsito e laboratório/Farol — ctx_5614263a6556

Sete imagens Celina vistas: três gestos por roupa e um retrato; classificadas fora de fundos. Dois letreiros agora mostram URBANO; quatro bases ativas laboratório/Farol vistas e comparadas aos originais. Inventário acumulado: 162 fundos/67 famílias/745 arquivos, com 583 exclusões explícitas. Doze arquivos conhecidos alterados fora deste lote aguardam reinspeção; cafés continuam sujeitos à entrega final. Quatro novos fundos, dois fundos substituídos e sete imagens de personagem não são treze fundos novos.

Vinte e três conferências de hash: 11 registros de medidas (sete Celina, dois trânsitos, dois originais), quatro saídas laboratório/Farol e oito verificações base/backup. Placas de oferta/devolução conferidas em informacoes_cenarios.rpy e integracao-localidades.md: implementadas, perspectiva/leitura/estado ainda pendentes. Fontes do catálogo de favores corrigidas e regeneradas para retirar Celina de sem_sprite; inventário histórico de favores não foi promovido a integrado. HTML integral, sidequests, direção de arte e auditoria reconciliados, sem editar arte/runtime/SDK.

Verificação: referências locais [2177, 7, 7, 7] sem destino ausente (auditoria inteira e seções novas), quatro páginas renderizadas sem pageerror, 67 famílias e seções presentes; captura reconciliacao-celina-html.png vista. Gerador da auditoria reproduziu hash idêntico. Recuperação Celina registrada no diagnóstico como bem-sucedida, sem atribuir causa raiz. Rastreio: leitura, inspeção, atualização e verificação concluídos; TodoWrite indisponível. Sem freeze ou QA final.


## Lote estável cozinhas/cafés — ctx_400c9338ea74

16 saídas, 16 originais e 16 fontes nativas conferidos (48 hashes), quatro pranchas antes/depois inspecionadas. Louça/uso nas cozinhas, um micro-ondas na copa Polo, vitrines/produtos/decoração e atendentes nos três cafés observados. Todos os 12 hashes concorrentes anteriores foram reconciliados; pareceres supersedidos preservados em review_history. Contagem permanece 162 fundos/67 famílias/745 arquivos: são substituições, não 16 novas bases no inventário. Matriz-estados-cozinhas-cafes.json separa 16 produzidos/16 revisados/zero validados nesta rodada; complemento da matriz24 não muda fechamento de fichas.

J2/J2noite ainda aguardam entrega de correção localizada da continuidade de vitrine/decoração; histórico de testes não aprova essa revisão. Integrador inicia QA de props, pose, máscara, crop e HUD. Máquina Esquina compactada, área livre Polo reduzida e pano em puxador adjacente entre câmeras registrados nos manifestos; sem garantia pixel a pixel.

Verificação: links locais [2194, 7, 7, 7] sem ausências (auditoria completa e seções novas), regeneração idêntica, contagens sem duplicação. Pranchas vistas, sem nova captura do navegador nesta rodada; layout existente preservado. Nenhum SDK/runtime/arte/áudio modificado. Rastreio leitura, inspeção, atualização e verificação concluído; TodoWrite indisponível. Sem freeze ou aceite global.


## S4 — continuidade dos monitores, ctx_a39df4cef6b4

Original e saída vistos individualmente: cinco pessoas/gestos e elementos da festa visualmente consistentes; telas agora com código/documento/wireframe, laptop frontal fechado. Hash final dccebd1e050ffbdbbae7b96419cbbf140b5b3c84c5afe3d0045f02c78dc54fbe confere com manifesto e fonte nativa; original também conferido. Dados da galeria preservam hash/parecer anterior no histórico e marcam captura existente como histórica. Catálogos integral/sidequests/principal, inventário e plano atualizados sem aumentar contagens. Nove links das seções novas resolvem e fonte JS foi validada como JSON; gerador da auditoria executado. Sem nova captura HTML, SDK ou edição runtime/arte/áudio. Transição final no motor pendente; J2/J2noite e mostra ainda em produção. Rastreio leitura, inspeção, atualização e verificação concluído; TodoWrite indisponível.


## Reconciliação QA vida9–11 — ctx_ead2806a51b2

Relatório integracao-localidades.md, snapshot-qa-vida4.json e logs finais lidos; seis logs confirmam PASSED para serviços35/39, localidades25/68, novos15/39, cinema39/87, conteúdos9/28, S4 1/2. Visuais13/38, salas78capturas, coworking12/24 e1/5 são atribuídos ao relatório do integrador. Lint15h55 limpo; áudio dummy, ANGLE2 Windows. Doze capturas selecionadas vistas em qa-vida9-11-amostras.jpg, sem equiparar amostra a campanha.

Snapshot: 728/731 PNGs coincidem; J2/J2noite modificadas fora do aceite, S4 coberta pelo hash final e vida11. Manifesto reconciliacao-qa-vida9-11.json registra hashes das capturas. Galeria S4 aponta à captura vida11, preservando histórico. Celina seis gestos/retrato integrados e save/load coberto; dez cafés vistos pelo integrador. Conteúdo espacial integrado, leitura ampliada complementar. Vida4 sem Celina é fixture antiga, não evidência de presença.

Pendentes: duas J2, mostra_auditorio com mesa/cartões/persiana, áudio final, freeze/determinismo documental/commit. Não se declara campanha inteira, web ou áudio testado. Links [2195, 5, 5, 5] sem ausências e gerador idêntico; sem nova captura HTML ou execução SDK, sem edição arte/runtime/áudio. Checklist leitura, correlação, atualização e verificação concluído; TodoWrite indisponível.


## J2 estável e preparação de freeze — ctx_14aa1f31b29d

Duas CGs e originais vistos em j2-continuidade-comparacao.jpg; seis hashes conferidos (saídas/originais/nativos). Joice, reflexo humano único, gesto e objetos visualmente consistentes; serviço e decoração adicionados no fundo. Dados da galeria atualizados com histórico e status runtime pendente para estes hashes; capturas anteriores não aprovam nova CG. QA normal/ampliada/retorno aguarda evidência da janela atual. Mostra continua produtor, sem freeze.

Preparacao-freeze-documental.md/json lista etapas e arquivos para revisão/stage seletivo pelo coordenador, sem incluir ownership de arte/runtime/áudio. Fontes JSON válidas, seis links das seções novas resolvem e gerador de auditoria reproduz hash idêntico. Não foi repetida renderização no navegador nesta rodada; reservada ao freeze após última entrega. Rastreio leitura, inspeção, atualização e preparação concluído; QA/freeze externos pendentes, TodoWrite indisponível.

## Reconciliação final documental — vida12/14

J2 dia/noite: quatro hashes do snapshot conferidos e quatro capturas vistas, QA4/12 e lint16h21. Mostra: fonte/original e quatro capturas vida14 vistas; QA41/99, lint16h29, mesa/cartões/persiana e Helena à esquerda; texto ampliado complementa resumos pequenos. Os números pertencem às respectivas suítes e não se somam como cobertura independente.

Mostra é uma variante na família do auditório: 163 fundos,67 famílias,746 arquivos. Universo game/images + game/gui reenumerado sem arquivos novos omitidos; 163 hashes atuais conferidos sem divergência. Dois hashes antigos coworking manhã/noite reconciliados com correcao-telas-transito e snapshot vida4 após reinspeção individual. Copas Casarão/Torre reinspecionadas: bancadas/mesas vazias; extras de louça/aviso não entregues. Matriz atual preserva os33extras originais e prioridades25P1/17P2/25P3, sem produzido=aceito.

Renderização conferida no Orca: quatro páginas sem erro de console ou imagem com src quebrado; screenshot desktop e estado atual390px inspecionados. Corrigido overflow da tabela histórica vida9–11. Links locais conferidos; geradores auditoria/favores executados duas vezes com saídas idênticas. O relatório final preparacao-freeze-documental.md discrimina hashes e lista seletiva. Fontes de áudio/autor/runtime preservadas; sem SDK ou commit.

Na galeria principal, 27 hashes de versões anteriores foram reconciliados com o inventário corrente; pareceres/capturas antigas preservados em versionHistory, sem aprovar imagem nova por teste antigo. Os 98 caminhos da galeria agora correspondem aos hashes exibidos. 3.157 referências locais sem alvo ausente; lista seletiva atualizada para 58 caminhos totais. Capturas temporárias no X removidas e aba de QA encerrada.
