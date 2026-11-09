# Integração das três rotas — 9 de novembro de 2026

Base: jogo completo em `GitHub/Renpy Projects/Requirements-Whisper`, runtime original `d6b9403`. A prévia divergente foi usada como referência para adaptar interações; seu hub não substitui o roteiro original.

## Entrega desta fatia

- Abertura no quarto, escolha entre as três vagas, mapa com agendas, mochila à esquerda, celular/chat, deslocamentos e critérios dos finais preservados.
- Notebook ampliado com documentos, mensagens e retorno às bancadas da própria rota. Leituras e revisões acompanham a evidência da partida.
- Saúde: sequência de cadastro executável, comparação antes/depois e dúvida clínica explícita quando falta a pista sobre cadastro provisório.
- Trocado: excluir, cancelar, confirmar, editar e desfazer por ID; organização de três módulos aplicada ao app e retomada visualmente no encerramento.
- Farol: comparação com legado, patch, quatro casos, RN-07, perfis, auditoria e reabertura com texto literal. A amostra não altera a janela de produção do roteiro.
- Água cheia/vazia, reabastecimento em local válido e caneta emprestada/devolvida em encontros escritos, sem recompensa por repetição.
- Coleta de notebook/celular no quarto e três inspeções opcionais de objetos, com anotações consultáveis e sem novo custo de tempo.
- Dezenove PNGs novos: oito fundos dia/noite, cinco objetos separados e seis sprites de três figurinos adicionais. Emily, Lorena e Jorge mantêm sua identidade e a roupa ao mudar de pose no encontro.
- [Caderno visual da evolução](../catalogo/evolucao.html), com capturas reais, controles de iluminação/pose, leitura crítica e roteiro manual. O [atlas original](../catalogo/index.html) continua separado e íntegro como referência histórica.

## Evidência de verificação

O [relatório de percursos](integracao-percursos.md) registra as tentativas, falhas, correções e reexecuções. Não se transforma uma rodada global vermelha em verde por omitir os casos que falharam.

- Baseline: 69 casos e 366 asserções passaram; descanso Saúde conferido em execução adicional.
- Global da integração: três percursos completos e três com tempo livre pulado chegaram aos finais, além dos ramos de noite/descanso e retorno do chat. A rodada revelou cinco problemas na preparação de saves dos testes.
- O teste acrescentado pelo percurso real encontrou também um defeito produtivo: ações dentro da bancada não eram retidas no load. A correção usa `renpy.retain_after_load()` nas ações e na abertura do input Farol, sem bloquear rollback.
- Após essa correção, 70 casos agrupados passaram, incluindo o save alcançado por `Start()` e o rollback dos objetos. A única falha restante dessa rodada foi o DSL de digitação do teste Farol, antes de salvar; nenhuma asserção falhou. A reexecução final com evento de texto, a leitura no mesmo statement e a migração passaram juntas: três casos e 22 asserções, em 7,833 s. O notebook pode retornar à fala ao carregar; ao reabri-lo, a leitura permanece registrada.
- Interiores: 30 casos e 105 asserções passaram, incluindo os três sublocais reais, persistência, retorno, duplicatas e horários. Capturas de objetos, folhas, figurinos e oficinas foram inspecionadas com fonte normal e maior.
- Preservação estática: 389 verificações sem falhas ou divergências; 13 testes do verificador passaram. Os manifestos históricos não foram reescritos. As cinco fontes alteradas têm pares de hashes revisados; as 19 artes novas também têm hashes protegidos.
- HTML: inspecionado em 1440×1000 e 390×844, sem rolagem horizontal. Imagens e links locais carregaram; abas, dia/noite e as duas poses dos três figurinos funcionaram. A página não depende de CDN, contas ou servidor.

Os relatórios de [revisão independente](integracao-revisao-final.md), [interiores](integracao-interiores.md), [oficinas](integracao-oficinas.md) e [preservação](integracao-preservacao.md) detalham seus próprios limites. A seleção de capturas incorporada ao catálogo é permanente; as demais capturas e logs intermediários podem ser limpos depois da integração.

## Limites e continuação

Esta fatia não conclui todo o plano de evolução. Ainda faltam figurinos para o restante do elenco, mais clima e interiores, cursos/atividades extras, oferta de água ou alimento a NPCs e arrastar/soltar no organizador. A organização atual funciona por clique e teclado. Novos instrumentos devem ampliar decisões concretas sem substituir os sistemas de tempo, energia e cidade existentes.

A compatibilidade de um save original da abertura tem uma fixture própria de QA; isso não certifica todos os saves antigos avançados. O serviço remoto do chat não foi acionado nestas verificações. Duração, ritmo e diversão ainda precisam de partidas observadas com jogadores; o tempo do runner não estima a duração de uma partida humana.

## Integração e limpeza

A implementação foi integrada por fast-forward à `main` da cópia completa: `c081680` contém o jogo e `012b56d` contém catálogo, arte documentada e verificações. O verificador voltou a passar na main: 389 verificações, zero falhas e divergências. O diff preexistente foi comparado byte a byte antes/depois, e os hashes dos 46 arquivos não rastreados preexistentes permaneceram iguais.

O worktree `integra-mundo-original` estava limpo e seu HEAD era ancestral de main; ele foi removido pelo Git, seguido de prune e exclusão da branch já integrada. O servidor HTTP temporário foi encerrado e nenhum processo SDK da tarefa ficou ativo. O SDK e a cópia doadora preexistentes permanecem. Nenhum Docker foi usado e nenhum push foi feito.

A política automática rejeitou a remoção nativa de `X:/dev-tmp/Requirements-Whisper/integracao-original` com `blocked by policy`, antes da execução. Restam nessa pasta logs, saves de QA, scripts de teste extraídos e capturas intermediárias. As fontes do jogo, os 19 PNGs, a seleção de capturas do catálogo, os relatórios e a fixture antiga já estão preservados na main. Pequenos snapshots/logs do navegador também permanecem em `.playwright-mcp/` da cópia curta. Não houve tentativa de contornar o bloqueio usando outra API.

Verificação final de fonte: `lint --compile` passou sem erros ou avisos em 09/11/2026 às 14:17:40, com 5.358 blocos de diálogo, 277 menus, 242 imagens e 71 telas. As seleções temporárias de testes foram retiradas. Os três casos finais passaram juntos, e não restou processo SDK desta tarefa.
