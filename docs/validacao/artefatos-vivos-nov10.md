# Artefatos vivos — 10/11/2026

Os documentos do notebook agora dão acesso a consultas visuais do trabalho já realizado na rota. Não há execução de caso, publicação de entrega ou mudança de decisão ao abri-las.

- Trocado: capacidade de duas vagas, cartões escolhidos e adiados, resultados efetivamente registrados nos casos da bancada e a composição atual do aplicativo. O quadro aparece também na tarde do planejamento, quando o roteiro descreve os cartões atualizados.
- ByeByeFumo: ordem escolhida, situação do acordo sobre CPF e fichas antes/depois da última tentativa válida. Mostra a ficha indevida quando uma recusa ocorre depois de gravar. Mudar a configuração retira a evidência anterior.
- Farol: comparação antes/depois de um caso correspondente à revisão, mudança, descrição e amostra atuais. A divergência entre SGC e portal fica explícita. A cópia do retorno de uso fica separada quando já está disponível na história. Na revisão cruzada, o rótulo passou a dizer “Caso correspondente à amostra atual”: o dicionário de evidências não registra cronologia quando um caso é repetido.

As consultas reutilizam os estilos `nb_*`, a composição `st_interface_previa` e o painel `co_farol_chamado`. Não acrescentam variáveis persistidas nem renomeiam identificadores. A fonte maior continua em 34 px e o botão de retorno permanece fora da rolagem.

## Evidência

| Verificação | Resultado |
| --- | --- |
| `python -m unittest tools.test_artefatos_vivos tools.test_notebook_inicial tools.test_entrega_projeto tools.test_joice_previa` | 32 testes passaram |
| SDK Ren’Py 8.5.3 `lint --compile` | Exit 0, sem erros ou avisos; 5.574 blocos, 300 menus, 373 imagens, 102 screens no checkout compartilhado |
| `test artefatos_vivos --report-detailed --overwrite-screenshots` | PASSED: 6 casos, 46 asserções, 13 hooks; 7,793 s |
| Capturas | 20 PNGs, todos 1920 × 1080, fonte normal e maior |
| `git diff --check` | Sem erros |

A suíte verifica planos com extras e planos revisados, ausência de testes, falha/passagem de cancelar exclusão, save/load da consulta chamada pelo roteiro, gravação prematura e ordem revisada no cadastro, divergência/publicação do Farol, seleção de outro chamado, acesso pelo notebook, retorno por botão/Esc/N e leitura sem mutação.

Na inspeção visual foram conferidos os cartões do Kanban, o aplicativo reutilizado, as fichas e o aviso da gravação indevida, o antes/depois corrigido e as duas versões do portal. Texto longo permanece na área rolável; nenhuma fonte foi reduzida para caber.

As capturas preservadas estão em [capturas/artefatos-vivos](capturas/artefatos-vivos/):

- [Plano com extras](capturas/artefatos-vivos/av_kanban_extras.png) e [plano revisado com evidência](capturas/artefatos-vivos/av_kanban_revisado.png).
- [Ficha gravada após recusa](capturas/artefatos-vivos/av_cadastro_gravacao_prematura_abaixo_maior.png) e [ordem revisada](capturas/artefatos-vivos/av_cadastro_ordem_corrigida.png).
- [Portal divergente](capturas/artefatos-vivos/av_farol_divergente.png) e [publicação atômica](capturas/artefatos-vivos/av_farol_publicado_maior.png).

## Limites da rodada

O teste de persistência usa uma chamada real a `call screen`, como a história. Um `Show` injetado diretamente pelo harness desaparece ao carregar o checkpoint da fala anterior; isso não foi tratado como garantia de restauração de uma interação que o roteiro nunca chamou. A consulta acessada por Documentos foi exercitada pela navegação real do notebook.

O auditor premium HTML apontou 55 ocorrências em arquivos preexistentes de `docs/catalogo` e `tools/arte/galeria`. Ele não verifica screens Ren’Py. O relatório temporário ficou no diretório de QA; não se afirma conformidade do jogo a partir desse auditor.

Uma execução global de Python durante o trabalho paralelo encontrou 3 falhas e 2 erros nos manifests de proveniência/arte ainda em construção e na revisão de `intermissao.rpy`. As falhas foram comunicadas ao coordenador para a rodada integrada. Não atingiram os 32 testes direcionados desta entrega.

Os processos de teste próprios terminaram. Foi usado o SDK existente, com saves, backups e logs isolados em `X:/dev-tmp/requirements-whisper/cidade-arte-qa/artefatos`, áudio dummy, renderer angle2, HiDPI 1 e janela fora da área visível. Nenhum recurso Docker foi criado. O diretório de QA permanece temporariamente para revisão do coordenador; seis capturas já foram preservadas neste relatório. As duas capturas do Farol foram substituídas por saídas finais do mesmo teste com o rótulo “Caso correspondente à amostra atual”, em 1920 × 1080 px; os arquivos foram copiados sem redimensionamento de `X:/dev-tmp/requirements-whisper/cidade-arte-qa/revisao/capturas/final`. Nessa rodada final, a suíte passou novamente: 6 casos, 46 asserções, 13 hooks, em 21,922 s. A limpeza final e a verificação global pertencem à integração.
