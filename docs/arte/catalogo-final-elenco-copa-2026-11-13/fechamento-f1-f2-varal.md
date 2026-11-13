# Fechamento documental — F1/F2 e Varal

Esta atualização substitui o estado intermediário do catálogo, sem reescrever as evidências anteriores. Permanecem 15 favores jogáveis, 42 corpos dos sete personagens, 18 poses esportivas e duas CGs da Copa. O commit documental cabe ao coordenador; sua coordenação permanece em andamento.

## Fontes e alcance

- [Snapshot F1/F2](../campeonato-2026-11-13/integracao/snapshot-f1-f2-corrente.json): colega da República distinto de Guto e fundos secos próprios da Copa. As fontes alteradas depois pelo Varal seguem o snapshot mais recente.
- [Ajuste de âncoras](../campeonato-2026-11-13/integracao/ancoras-audio-npc.patch): referência documental, sem alegação de audição.
- [Snapshot Varal](../varal-serie-2026-11-13/integracao/snapshot-varal.json), [QA](../varal-serie-2026-11-13/integracao/qa-motor.md), [contrato](../varal-serie-2026-11-13/integracao/contrato.md) e [manifesto das fotos](../varal-serie-2026-11-13/manifesto.json).
- [Manifesto dos fundos secos](../campeonato-2026-11-13/arte/fundo-seco/manifesto.json).

O Varal apresenta três fotos para a série confirmada, uma para o recorte histórico e nenhuma na etapa ainda pendente. A consulta não cobra tempo nem concede item. O reflexo de Iara permanece visualmente ambíguo; não foi declarado inequivocamente resolvido.

## Evidência atual e histórica

O registro anterior de 62 assets foi preservado. Mudanças nas fontes invalidam seus checks quando o snapshot não corresponde mais ao checkout: testes de regressão aprovados não autorizam combinar capturas antigas com hashes novos. As capturas das regressões de corpos/Copa não foram encontradas no diretório atual consultado; os resultados continuam nos relatórios dos integradores, sem promoção automática no catálogo.

[O registro novo](ocorrencias-f1-f2-varal.json) associa três fotos e dois fundos secos aos hashes atuais, às fontes do snapshot Varal, ao teste de 44 casos/196 asserções e às capturas selecionadas preservadas. Os checks são limitados às condições registradas, sem alegar campanha inteira, web ou audição artística.

## Acompanhamento

Leitura e conciliação concluídas; verificações documentais registradas no arquivo `verificacao-f1-f2-varal.json`. TodoWrite não está disponível nesta sessão. Nenhum SDK foi executado e nenhum runtime, asset ou áudio foi alterado nesta rodada. Arquivos de testes de jogo de outros trabalhadores foram preservados.
