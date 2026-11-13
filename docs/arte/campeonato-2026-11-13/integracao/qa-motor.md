# QA no motor — Copa do Aterro

13/11/2026. Ren’Py 8.5.3.26051504, Python 3.12.7, Windows. Projeto canônico, sem cópia alternativa. Janela exclusiva `msg_e98ba41bb47b`; áudio dummy. Logs, capturas e saves de teste no X, via launcher pequeno que redireciona `path_to_logdir`; SDK instalado preservado.

## Percursos e inspeção

Fixtures abrem as semanas 3, 4, 6 e 7 em Saúde, Startup e Corporativo, com texto normal e ampliado. O despacho é `im_executar`, usando origem declarada pela rota, viagem real e cobrança de 30/30/30/15 minutos; só a segunda etapa reduz energia em um. A CG é escolhida pelo relógio real: Startup chega às 18h15 e termina às 18h45 na semana 6. Não depende de data do computador. A execução consolidada aprovou 28 casos e 207 asserções, sem falhas.

18 poses têm consumidores autorados e capturas em grupos nas quatro cenas. Inspecionados rostos, mãos/props, roupas A/B, caixa normal/ampliada e ambas CGs. Os sprites não foram editados; a escala preserva três corpos separados. Diálogo cobre parte inferior dos corpos como no restante do jogo; menus usam o layout existente e podem passar sobre parte do cabelo. CG reserva a região inferior à mesa e mantém rostos/gestos acima da caixa. Avatares da mesa recortam os próprios sprites, sem outra identidade. A exposição do Varal e a ligação gratuita ao abrigo permanecem presentes.

Formulário: seletores de time, quantidade, canal e repetição; botões reais de receber e conferir. Casos 4/5/8/9 e repetição são executados pelo clique, nas duas fontes. Página longa usa rolagem, com rodapé de saída sempre disponível. Consulta é acessada pelo botão do documento no notebook; abas, regulamento, Tab e Escape não alteram estado/custo. Não é imagem de formulário.

## Histórico de falhas

As primeiras fixtures tinham uma ação mutante dentro de `assert eval`; Ren’Py avalia a condição duas vezes, de modo que a segunda publicação era corretamente recusada. A ação foi separada da asserção. Retornos injetados na tela foram substituídos por cliques e esperas pelo estado. Page Down completo ultrapassava o botão de envio na fonte normal; o teste do formulário passou a usar rolagem parcial real. Esperas pela saída instantânea da tela foram substituídas por esperas pelo estado gravado. A memória auxiliar de custo criada no teste depois do checkpoint não sobrevivia ao load; ela passou a ficar no objeto de teste fora do save, sem mudar o estado do produto.

Tentativas `test-1`, `test-2`, `test-5` e `formulario-2` permanecem como falhas/execuções interrompidas, nunca como aprovação. `formulario-1` errou somente o identificador CLI (ponto em vez de `::`). Não houve alteração no motor para fazer testes passarem. As correções desta janela são nas fixtures e na troca da palavra técnica “Fixture” por “Exemplo” no site.

## Limites e retenção

CPU e fixtures não comprovam todas as decisões anteriores de energia da campanha; testam saldos controlados e usam os helpers reais. Não houve escuta de áudio, build de distribuição, HTML ou campanha completa. Fontes nativas de arte ficam sob o produtor; os 20 finais foram verificados por hash. Evidências no X ficam retidas para revisão do coordenador; não foram criados containers, imagens Docker, branches ou worktrees. Nenhum recurso de outra frente foi removido.

## Resultado final e reprodução

- `test campeonato`: **28 casos / 207 asserções**, aprovado em 138,305 s (`sdk/test-final.txt`).
- Checks legados: `favores::catalogo_e_aceite_idempotente`, `favores_integracao::mapa_so_oferece_etapas_abertas_na_semana`, `favores_historias::quinze_historias_com_etapas_reais`: **3 casos / 13 asserções**, aprovados.
- CPU: cinco suítes listadas no estado de integração, **82 testes**, aprovados (`sdk/cpu-final.txt`).
- Lint final 13h42: limpo, 6.352 blocos, 384 menus, 563 imagens e 134 telas (`sdk/lint-final.txt`).
- 20 hashes de arte esportiva e todos os hashes runtime/test do snapshot dos sete: sem divergência após os testes.

Comando principal: Python embutido do SDK 8.5.3, `sdk/run_sdk.py . test campeonato --savedir <X>/sdk/saves --overwrite-screenshots --report-detailed`. O wrapper fica na pasta de evidências; `SDL_AUDIODRIVER=dummy`, `RW_INSPECAO_DIR=<X>/capturas`, `RW_INSPECAO_FASE=motor`. O ponto é sempre o projeto canônico. A suíte está desabilitada por padrão e roda pelo nome. Nenhum teste dos sete foi reescrito.

SDK liberado explicitamente ao coordenador em `msg_39c9a30d4212`; repasse ao integrador dos sete solicitado em `msg_9e9becc697eb` porque Orca não permite mensagem direta entre esses dispatches. Nenhum processo deste worker permanece no motor. A revisão automática bloqueou o comando de limpeza dos saves/persistent com “blocked by policy”, sem motivo adicional: permanecem 44 arquivos, 6.758.642 bytes, em `X:/dev-tmp/requirements-whisper/campeonato-13nov/integracao/sdk/saves`, preservados como exceção de limpeza: coordenador/root responsável pela triagem, sem contornar a política. A limpeza não está concluída. Capturas, logs, launcher de reprodução e hashes ficam retidos para revisão do coordenador. Sem worktree, branch ou recursos Docker criados/removidos. SDK e caches compartilhados preexistentes foram preservados.

Fechamento funcional autorizado em `msg_c3e7fa9d12d2`, com a exceção de limpeza acima e áudio externo pendente. Fontes, artes e documentos congelados para a atualização HTML pelo coordenador; nenhuma nova execução SDK ou alteração de áudio nesta etapa.
