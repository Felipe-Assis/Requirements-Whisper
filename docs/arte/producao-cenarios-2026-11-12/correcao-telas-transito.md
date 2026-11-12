# Correção de telas, trânsito e escritórios — 12/11/2026

Esta entrega substitui a decisão anterior de manter as telas do coworking apagadas. O feedback pediu trabalho visível no cenário; consulta ampliada sozinha não resolve. A ampliação de escritórios foi autorizada pelo coordenador na mensagem msg_aa19df6d4737 e os nomes foram confirmados pelo integrador ctx_025ed6959295 em msg_f4b8a67fc63d.

## Arquivos entregues

| Arquivo em game/images/bg/ | Uso |
|---|---|
| startup_coworking_manha.png | Trabalho em andamento, luz diurna |
| startup_coworking_tarde.png | Mesmo espaço e trabalho, fim de tarde |
| startup_coworking_noite.png | Mesmo espaço, telas acesas com luz noturna |
| transito_manha.png | Letreiro legível URBANO, base compartilhada |
| transito_botafogo_manha.png | Letreiro legível BOTAFOGO, somente chegada st_01 |
| escritorio_interior_manha_ocupado.png | Saúde: dois figurantes nos postos traseiros |
| escritorio_interior_tarde_ocupado.png | Saúde: mesma ocupação, luz de tarde |
| escritorio_interior_noite_ocupado.png | Saúde: uma pessoa ao fundo, três telas ativas |
| compasso_escritorio_manha_ocupado.png | Compasso: três figurantes atrás, corredor livre |
| compasso_escritorio_tarde_ocupado.png | Compasso: mesma ocupação, luz de tarde |
| compasso_escritorio_noite_ocupado.png | Compasso: uma pessoa à esquerda ao fundo, poucas telas ativas |

Onze PNGs nativos 1536×1024, copiados sem pós-processamento. SHA-256 dos destinos confere com cada fonte do gerador. Prompts completos, referências, fontes e hashes estão em `correcao-telas-transito.json`. Os quatro arquivos substituídos estão preservados em `originais-correcao-telas-transito/`; os seis escritórios vazios permanecem nos caminhos originais e seus hashes constam como referências. Festas, CGs, runtime, HTML e áudio não foram editados. Nenhum SDK ou commit foi executado.

## Coworking: conteúdo visível e contrato

O notebook focal direito mostra editor com árvore de arquivos e linhas indentadas; o notebook central mostra dois wireframes móveis. Os dois notebooks traseiros mostram comunicação de equipe e quadro de tarefas. Os três celulares exibem formulário, lista e placeholder de imagem. São interfaces ilustrativas de trabalho em andamento, não conteúdo funcional nem dados legíveis: não há saldos, usuários identificados, resultados de teste ou implantação concluída.

Os post-its da divisória continuam sem texto. A base não antecipa 1.0 nem quarta-feira. O integrador confirmou projeção em perspectiva de artefatos reais por etapa, com alpha limitado ao interior da tela, preservando moldura e apoio no tampo. Estados: métricas em st_01; Kanban em st_15/semanas6–7; lançamento em st_18/semana8; demonstração conforme produto existente. A leitura ampliada permanece complementar; os estados também precisam aparecer no ambiente. Essas camadas pertencem à integração e não foram geradas como gráficos fictícios nesta entrega.

A mesma camada emissiva pode servir aos três horários se não pintar luz ambiente por cima da moldura. Não achatar um retângulo sobre o notebook inclinado. O integrador deve validar registro e oclusão com sprites antes de fechar a composição.

## Letreiro e percurso

Rastreio: `st_01_chegada` descreve ônibus em Botafogo e chegada ao Casarão; `scene_5_preparacao_entrevista` usa a mesma base para ir ao escritório; `st_18_lancamento` usa a base diurna às14h20 rumo à Aceleradora Maré pelo túnel. O mapa situa o Polo na Cidade Universitária e a aceleradora no Cais da Maré. Portanto BOTAFOGO não pode substituir universalmente a base compartilhada.

Acordo com integrador: URBANO é identificação de serviço, não destino; BOTAFOGO é a variante contextual da chegada Startup. Ambos foram gerados com letras claras e inspecionados, sem necessidade de fallback textual. A integração deve selecionar a variante só em st_01. Se outras cenas passarem a exigir destino específico, usar contexto real do mapa e camada textual legível; não derivar bairro das montanhas ou inventar número de linha. Tarde/noite não foram alteradas: nenhum consumidor exige que sejam a mesma linha de Botafogo. O legado transito_dia também permanece intacto.

## Escritórios: ocupação sem contradizer roteiro

Novas variantes `_ocupado` permitem ao integrador preservar chegada antecipada, vazio explícito e encerramento com as bases anteriores. Não substituir todos os aliases globalmente. Os figurantes são adultos anônimos, pequenos, sentados em planos posteriores, sem duplicar personagem nomeado. Saúde tem duas pessoas de dia e uma à noite; Compasso tem três de dia e uma à noite. No Compasso noturno a pessoa está no setor esquerdo traseiro, e não no centro do corredor.

Telas Saúde: formulário vazio, requisitos, editor, lista e comunicação; sem prontuários, nomes ou sucesso. Telas Compasso: editor focal, protótipo e documento nas telas centrais, comunicação/tarefas atrás. A base não cria uma versão factual do SGC: C1 e as interfaces reais continuam sob seu próprio contrato. Foram acrescentados cadernos abertos/copos somente nos postos ocupados; nenhum adereço original foi apagado intencionalmente.

Corredores, áreas de atuação e cadeiras dianteiras ficam livres. A seleção por cena deve considerar que os figurantes pintados não desaparecem ao ocultar sprites; usar base vazia quando o texto afirma que todos foram embora ou que o jogador está só. A noite ocupada não significa escritório cheio.

## Geometria e perspectiva

Coordenadas nativas, estimadas visualmente com tolerância de3px, ordem superior esquerdo → superior direito → inferior direito → inferior esquerdo. Mesma referência aproximada nos três horários de cada família; conferir máscara final antes de compor.

| Superfície | Quadrilátero |
|---|---|
| Coworking: notebook focal | (1161,582), (1253,594), (1227,690), (1142,669) |
| Saúde: monitor frontal direito | (1089,456), (1195,467), (1185,540), (1081,528) |
| Compasso: monitor frontal direito | (1206,510), (1397,509), (1398,619), (1206,620) |
| Ônibus: painel de letreiro | (301,305), (690,291), (691,340), (291,355) |

Para cover em1920×1080: escala1,25 e deslocamento vertical−100px. O notebook coworking fica aproximadamente em x1428–1566/y628–763; portanto sprite direito/diálogo expandido podem ocultá-lo. O monitor Compasso fica em x1508–1748/y536–675, à direita do corredor e dos centros de sprites informados (x500/750/1000, pés960). Saúde fica em x1351–1494/y470–575. Não é certificado de ausência de colisão; precisa de QA com os sprites efetivos.

Não há garantia de igualdade pixel a pixel fora das intervenções: image_gen preservou visualmente a arquitetura, porém texturas, sombras pequenas e detalhe de objetos variam. Ajustes finos de máscara devem usar os PNGs finais, não um original antigo.

## QA e limites

- Todas as referências foram vistas antes de gerar; âncoras tarde do coworking e manhã de cada escritório foram inspecionadas antes das demais variantes.
- Cada uma das onze saídas foi inspecionada visualmente: material, conteúdo de tela, presença/escala dos figurantes, apoios, geografia e iluminação.
- Foram geradas prévias descartáveis com o recorte central y80–944, como cover16:9, em1920×1080 e960×540. Todas as onze foram vistas em960×540; coworking tarde e Botafogo também em1920×1080. Letreiros legíveis em ambos os tamanhos; categorias das telas reconhecíveis na janela menor, sem prometer leitura de código/chat.
- O terceiro celular usa placeholder ilustrado, não gráfico financeiro. Os documentos e mensagens não têm texto factual legível.
- As prévias não incluem HUD, diálogo, sprites ou camadas do integrador. Não houve execução do jogo, teste de save ou validação de gatilhos; isso fica com a integração.
- A base coworking tarde continua fim de tarde. Usar manhã/diurna para st_18 ao meio-dia, conforme acordo anterior.
- Temporários de QA foram criados apenas em X:/dev-tmp/Requirements-Whisper/task_76594c400f08/qa. A remoção foi bloqueada pela política de execução, mesmo após conferência do caminho; a pasta permanece para limpeza pelo coordenador. São 22 prévias descartáveis, não fontes únicas. Fontes gerenciadas pelo image_gen permanecem no local exigido pela ferramenta.

TodoWrite não está disponível nesta sessão. Rastreio, alinhamento, preservação, geração, inspeção e hashes concluídos; integração contextual e QA no motor são a etapa seguinte do integrador.

