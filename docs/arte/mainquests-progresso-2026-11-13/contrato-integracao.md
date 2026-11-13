# Contrato inicial de integração — 13/11

Ownership desta frente: catálogo/gerador/matriz, integração final de runtime após contratos; sem gerar arte nem alterar módulos em produção paralela. SDK ainda não reservado.

## Quarto

`quarto_objetos.rpy` é o dono atual dos dois objetos coletáveis: notebook em (1574,558), tamanho (210,39), e celular em (225,652), tamanho (95,18). `quarto_pegar` e a cena inicial cobram os minutos existentes; novo mural não muda coleta, áreas de clique ou abertura. Não pintar cópias do notebook/celular que persistam depois da coleta.

Já existe consulta `interior_objeto_texto(..., "mural")`, que usa `agenda_documentos(current_route())` e `agenda_semana_visivel()`: reserva não significa presença. Preferir estender esse conteúdo e sua composição visual à criação de outra tela de progresso. A conferência do kit já usa `item_notebook`, `item_celular`, `item_bloco_de_notas`, `item_caneta` e `item_garrafinha`.

A demonstração entregue tem fonte real: `projeto_entregas` / `projeto_entrega(rota)`; a cópia é preservada quando a bancada muda. `projeto_primeiros_ensaios` registra primeiro ensaio, mas não implica aprovação. `progresso_roteiro` sozinho não prova conclusão ou competência. Mural inicial pode ter calendário/plano e materiais neutros; certificados, aprovação e evidências surgem somente de estados confirmados.

Despertador: a abertura já toca `audio/local/sfx/alarm_clock.ogg`; há `item_alarme` e imagens `items/alarme.png`, mas `QUARTO_OBJETOS` não oferece coleta/clique de alarme. Antes de incluir um relógio físico, artista precisa declarar se ficará pintado ou em camada; não criar segundo alarme/ação nem mudar relógio do jogo.

Aguardado do artista: paths/hashes, geometria da parede/mural, área segura, dia/noite, objetos pintados versus camadas e limites. Aprovação da imagem não prova visibilidade do mural no motor.

## Mainquests e favores

Reusar artefatos vivos existentes (cadastro Saúde, gastos GranaGo, chamados Compasso) e snapshots de entrega. Um exemplo documental deve declarar os dados persistentes que mostra, label consumidor e condição; um diagrama ilustrativo não pode fingir resultado calculado. Equilibrar as três rotas pela necessidade pedagógica, não por contagem arbitrária de PNGs.

Aguardado do designer: matriz de lacunas, documento padrão reconhecível, campos reais/estados, módulo dono, label e escolha que o exibem, retorno e pendência. CG de favor deve declarar etapa/aceite/figurino/local e evitar antecipar conclusão.

## Evidência de catálogo

Check restrito a ocorrência com imagem, fontes, teste e captura por hash; mudou fonte/arte/evidência, perde check. Referências estáticas mantêm condições locais e campos não resolvidos explícitos. Vazio intencional, ocupado e não classificado são separados da execução; base sem pessoas pode receber NPCs/props por camada.
