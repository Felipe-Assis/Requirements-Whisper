# Mainquests visuais, progresso e ocorrências — 13/11/2026

## Coordenação
- Em andamento (única etapa coordenadora): reconciliação documental pós-commit 2d30817, verificações do catálogo e entrega ao coordenador para commit documental.

> Integração consolidada em `2d30817`. Pendências de arte, runtime e SDK nas seções abaixo são registros históricos de cada janela; não reabrem entregas concluídas. O catálogo atual verifica cada evidência por hash e não transfere checks antigos para fontes alteradas.

## Entregas e ordem
1. Primeira auditoria entregue (campos não resolvidos explícitos): preservar estado autoral/áudio e enumerar ocorrências por arquivo, alias, label/cena, rota, semana, horário e condição; explicitar campos não resolvidos.
2. Catálogo inicial implementado e verificado: seção Ocorrências nos cards/lightbox e filtro de estado; marca de execução somente com hash da imagem, fontes, teste e captura verificados. Referência estática, reserva, proposta e arquivada ficam distintas.
3. Contratos de consumidores entregues: seis prioridades documentais autorizadas com ownership de código/screens desta frente; sete CGs com entradas/saídas e âncoras diurnas encaminhadas ao produtor. Aguardar manifestos de arte; contrato e quad real do quarto em [contrato-consumidores](../arte/mainquests-progresso-2026-11-13/contrato-consumidores.md). Não gerar arte nesta frente.
4. Integração final: mural do quarto condicionado por flags efetivamente alcançadas, sem antecipar conquistas; preservar inventário/hotspots/abertura/tempo. Registrar variantes vazias intencionais e possíveis vestígios sem depreciar por nome.
5. Verificação: geradores/links/renderização/determinismo; pedir janela exclusiva antes de SDK e registrar alcance exato. Sem commits pelo worker.

## Decisão de UI
Estender o catálogo por localidade existente: estado textual no card e lista de ocorrências no lightbox, com script, condições e evidências. Reusar tokens, tipografia, filtros nativos e diálogo existentes. Uma página de testes separada esconderia o vínculo imagem/jogo; um check global inferido por regex confundiria referência com execução. A escolha é evidência explícita por ocorrência, com hashes que invalidam o check quando imagem ou fonte mudam.

## Supersessão e limites
O plano de 12/11 é histórico: encerrou com commit principal 2e59e29, embora seu cabeçalho guarde texto intermediário. Esta rodada não reabre arte aprovada nem transforma QA localizado anterior em campanha inteira. Autorais/áudio preexistentes preservados. Nenhum NPC novo sem função real; nenhuma geração de arte nesta frente. Aprovação de arte, integração declarada e execução comprovada são estados diferentes.

Primeira entrega: [auditoria e pendências](../arte/mainquests-progresso-2026-11-13/auditoria-inicial.md). Contratos externos e integração final continuam pendentes; a coordenação permanece a única etapa em andamento.

## Cobertura das sete CGs — decisão do coordenador
Cada momento deverá ter CG em todos os contextos naturais válidos. Âncora primeiro, seguida de matriz de períodos e salas; somente variantes comprovadamente necessárias entram em lote concreto. Reuso de enquadramento interno exige inspeção visual, e fallback sem CG permanece pendência de produção. Nenhum ajuste de agenda, custo, recusa ou cancelamento para acomodar arte.

## Entrega de código das seis prioridades
Implementação pronta para teste: [relatório e limites](../arte/mainquests-progresso-2026-11-13/implementacao-documentos.md). Sete testes de projeções e cinco do catálogo passaram. SDK, screenshots contextuais e lint aguardam janela exclusiva; mural e CGs são frentes separadas ainda em produção/integração. A coordenação permanece em andamento.

## QA localizada das seis prioridades concluída
Janela 01h38–01h44 encerrada: 14 casos/42 asserções documentais + 6 casos/46 asserções de artefatos, lint limpo. [Evidências e limites](../arte/mainquests-progresso-2026-11-13/qa-documentos.md). Esta atualização supersede a pendência SDK da entrega inicial para este escopo; CGs/quarto/fachadas permanecem separados. Coordenação única continua em andamento.

Revisão compacta do documento concluída: janela 01h55–01h57, 14/42 e lint limpo; snapshot-qa-documentos-compactos.json supersede somente a apresentação anterior. Coordenação geral continua em andamento.

## Marco de integração das sete CGs e quarto

Sete hooks integrados, 49 casos/251 asserções passaram; três composições ampliadas (Celina, Bento/Pingo e Sérgio) têm correção localizada pendente, sem aceite integral do lote. [Relatório corrente](../arte/mainquests-progresso-2026-11-13/qa-sete-cgs-quarto.md). Mural por registros e revisão demonstrada integrado; validação do quarto em curso. Cinco CGs restantes e fachadas seguem com produtores. Coordenação única permanece em andamento.

Atualização após a janela 02h10–02h21: quarto 8 casos/48 asserções, fachadas República/Aceleradora 7/38 e regressão dos favores 31/107 passaram; lint limpo às 02h20m59. Isso supersede a pendência de validação do quarto acima, somente nos contextos registrados. SDK liberado; cinco CGs, três correções de composição e seis famílias de fachadas continuam aguardando entregas estáveis. Catálogo verificado em desktop/mobile com 776 arquivos e 2.869 links; dez imagens têm execução amostrada sustentada por hashes, não aceite de toda a campanha. Coordenação permanece a única etapa em andamento.

Atualização 02h51: [oito famílias de fachadas e oito CGs, incluindo Prova](../arte/mainquests-progresso-2026-11-13/qa-fachadas-cgs-revisadas.md). Fachadas 55/392, transporte 17/163, CGs 55/269, quarto 14/84; lint limpo. As três oclusões anteriores foram corrigidas e recapturadas, supersedendo essa pendência. Demais quatro famílias de CGs aguardam consolidação/variantes e integração. SDK liberado, sem freeze; coordenação única continua em andamento.

Atualização 03h03: Antônio corrigido e recapturado; cinco preparos passaram 30/210, lint limpo. [Snapshot atual deste recorte](../arte/mainquests-progresso-2026-11-13/snapshot-qa-antonio.json). Pendência textual anterior supersedida; IDs e PNGs neutros preservados. Abrigo noturno próprio autorizado ao produtor para continuidade com o Varal, ainda sem entrega ou QA. A etapa coordenadora permanece a única em andamento.

## Encerramento da janela final de SDK

03h33: 146 casos/679 asserções e lint limpo; [relatório final dos 14 favores](../arte/mainquests-progresso-2026-11-13/qa-cgs-favores-final.md). Entregas de CGs/variantes/abrigo e correção textual de Antônio integradas e testadas nos contextos discriminados; supersedem as pendências antigas acima. Fotos do Varal reposicionadas na corda após inspeção real. SDK liberado. Revisão documental/checks e consolidação do coordenador em andamento, sem afirmar commit realizado.

Freeze documental desta entrega: 785 arquivos, 35 checks atuais por hash, 2.871 links válidos, 83 movimentos históricos íntegros e quatro regressões de classificação passaram; render desktop/mobile e determinismo confirmados. [Lista seletiva](../arte/mainquests-progresso-2026-11-13/lista-seletiva-final.json). A revisão/consolidação permanece com o coordenador, única etapa em andamento até informar commit real; nenhum commit pelo worker.
