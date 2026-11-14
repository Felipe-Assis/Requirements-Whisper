# Retratos dos contatos — 14/11/2026

Pedido: revisar todos os NPCs e garantir que os contatos exibam seus retratos, corrigindo referências a corpo inteiro.

## Acompanhamento

- Concluído: inventário visual dos 47 contatos, recursos existentes e diagnóstico do recorte no motor.
- Concluído: produzir 16 retratos próprios e corrigir referências, preservando identidades e figurinos atuais.
- Concluído: conferir grade/chat, salvar provas e executar testes pertinentes.
- Concluído: integrar os arquivos próprios à main local no commit `6b76f1d`, seguido da atualização documental e do catálogo; sem push.
- Em andamento, bloqueado pelo ambiente: limpeza única dos descartáveis próprios, com inventário prévio e registro abaixo.

TodoWrite não está disponível nesta sessão; este registro acompanha a execução. Não alterar trabalho paralelo de áudio, mapa, inventário, DESIGN.md ou cenas que já estavam modificados. Temporários exclusivos em `X:/dev-tmp/requirements-whisper/retratos-contatos-20261114/`; preservar originais no Git, registrar prompts, fontes e hashes antes da limpeza e não repetir exclusões bloqueadas. Nenhum alvo retido das entregas anteriores será tocado. Não criar Docker, worktree ou branch; commits próprios na main local, sem push.

## Diagnóstico e direção

A [auditoria visual inicial](auditoria-antes/relatorio.md) encontrou 31 retratos próprios corretos e 16 referências a sprites com `portrait_crop = (160, 0, 704, 704)`. A captura do jogo confirmou cabeça pequena e tronco excessivo. O [diagnóstico do SDK](diagnostico.md) confirmou que o crop é aplicado: o problema é o enquadramento genérico, sem retratos próprios. O retrato antigo de Rafa existe, mas ainda mostra cabelo marrom; será substituído pela identidade de cabelo preto já aprovada.

Serão 15 arquivos novos e a atualização do retrato de Rafa. Cada novo retrato mostra cabeça e ombros em close, com fundo realmente transparente, cabelo completo, roupa e acessórios atuais, preservando idade, pele e feições. Formato quadrado RGBA 1024×1024, legível em 140 e 96 px. Não trocar sprites, figurinos ou CGs.

A grade mantém seu espaço de 140×140, com `fit="contain"` no mesmo Transform que define o tamanho e sem uma segunda escala que distorça retratos não quadrados. O chat usa o mesmo recurso em 96×96. Os estilos, nomes, ordem, amizade, disponibilidade, teclado e retorno à cena continuam sob os componentes existentes. DESIGN.md e UX-CONTRACT.md foram lidos; nenhum token ou fluxo novo é necessário.

Antes da correção, a suíte de contatos passou 9 casos/54 asserções, mas suas capturas revelaram o enquadramento inadequado. Uma nova regressão de cadastro falhou nos 16 casos esperados: rejeita sprites/recortes genéricos e retratos compartilhados. A cobertura nativa passa a abrir cada um dos 16 contatos corrigidos e Emily como amostra de retrato não quadrado, em texto normal e ampliado, conferindo a imagem e o nome efetivamente entregues ao chat.

## Resultado e verificação

**47 contatos com retratos próprios, existentes e distintos.** Foram criados 15 arquivos e atualizado o retrato antigo de Rafa; os 31 retratos adequados e os 16 sprites usados como referência permanecem byte a byte preservados. Não houve mudança de identidade, figurino de cena, CG, ordem de contato ou desbloqueio. A [revisão independente](revisao-final.md) aprovou o conjunto sem bloqueios; o [inventário final](inventario-final.json) registra nomes, caminhos, dimensões e hashes.

- [Todos os 47 retratos em 140 e 96 px](qa-47-retratos-finais.png).
- [Lote A](lote-a/relatorio.md): Rafa, Sônia, Ivo, Célia, Joana, Rayane, Ítalo e Helena.
- [Lote B](lote-b/relatorio.md): Nara, Sérgio, Antônio, Aline, Bento e os três participantes da Copa.
- [Grade antes](evidencias/contatos-antes.png), [grade corrigida](evidencias/contatos-depois.png), [Rafa no chat](evidencias/chat-rafa.png) e [retratos não quadrados](evidencias/retrato-nao-quadrado.png).

As gerações usaram `image_gen` embutida pelo runner Codex autenticado do projeto, sem API de imagens ou chave. Cada source foi visto antes da produção; cada saída foi inspecionada individualmente e em folhas 140/96 px. Os diretórios dos lotes preservam prompts completos, referências, sessões, fontes geradas e hashes finais.

**134 testes Python passaram**, abrangendo cadastro, chat/contexto, convivência, retratos/arte, localização e catálogo. **55 casos no motor passaram, com 509 asserções**: 45 de contatos e 10 de chat roteirizado. Os casos globais marcados skipped não foram executados. [Resultados estruturados](verificacao-final.json), [unittest](unittest.txt), [contatos no SDK](contatos_completos-sdk.txt), [chat no SDK](chat_roteiro-sdk.txt) e [lint final limpo](lint.txt).

Foi reproduzida uma lacuna de saves com o chat aberto: o argumento `char_image` poderia conservar o caminho antigo do sprite. Dois casos de motor falharam antes da correção. A tela passou a consultar o retrato do contato ativo no cadastro atual, mantendo o argumento para compatibilidade/fallback. Os mesmos casos agora passam em texto normal e ampliado, incluindo salvar/carregar e checagem do arquivo efetivo do widget. O [adendo de revisão](diagnostico.md) aprovou essa correção.

Os contratos existentes de teclado, fechamento e retorno à cena foram exercitados. A auditoria HTML genérica não mede screens Ren’Py e foi interrompida sem relatório; não é usada como evidência de aprovação. O [escopo de verificação](escopo-verificacao-ui.json) registra esse limite. Nenhuma alteração foi feita em DESIGN.md ou no contrato de interação.

## Limpeza e preservação

A tentativa única de excluir os descartáveis desta tarefa foi rejeitada antes de iniciar: `rejected: blocked by policy`, sem motivo mais específico fornecido pela ferramenta. Nenhum alvo foi apagado ou repetido por outra ferramenta. O [inventário de retenção](limpeza.json) registra os 17 caminhos absolutos, tamanhos e hashes: **16 diretórios de geração em C: / 26.249.914 bytes**, mais a raiz exclusiva no X: / **185.832.876 bytes**. Total retido: **212.082.790 bytes**. Responsável: coordenação desta entrega; revisão em 14/11/2026. Nenhum alvo bloqueado de tarefas anteriores foi tocado.

Prompts, referências, finais, provas e logs aprovados foram incorporados ao Git antes da tentativa. Os saves e backups sintéticos foram removidos pelo `finally` de cada runner; nenhum processo SDK ou geração desta tarefa permaneceu ativo. O diretório sintético de preferências do lint está incluído no inventário retido. Fotos, saves reais, fontes originais e trabalho de outras sessões foram preservados.

Não foram criados ou removidos worktrees, branches ou recursos Docker. A conferência mostrou apenas o checkout canônico na main; as consultas ao engine Docker não conectaram porque ele estava indisponível, e ele não foi iniciado. Espaço livre observado após o bloqueio: **C: 98,61 GiB; X: 324,34 GiB**.
