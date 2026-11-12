# QA consolidado — fechamento do runtime

Atualização final de 12/11/2026, 16h30: as dependências abaixo foram entregues e a integração foi encerrada. Resultados e limites estão no fechamento de `integracao-localidades.md`; manifesto e lista de 118 arquivos têm hashes finais. A última rodada passou com 41 casos/99 asserções e lint limpo. O SDK está liberado. O roteiro abaixo é o plano histórico de verificação, não uma lista atual de bloqueios. Campanha integral, web e áudio permanecem fora da validação realizada.

Responsável: `task_81e4170cbaec`. A última janela SDK foi liberada; nenhuma execução nova está autorizada até reserva explícita. Este roteiro registra verificações pendentes, não resultados aprovados.

Dependência confirmada em `msg_70fb9aa382c7`: letreiros `transito_tarde/noite` serão corrigidos pelo produtor `ctx_208418e85f53` após os seis gestos de Celina. Exigir URBANO legível, preservando iluminação, clima e cena; conferir no fechamento. Não abrir produção paralela desses arquivos.

1. Conferir manifesto e SHA-256 de cada entrega final: cafés, seis refeitórios ocupados, ateliê/Pontes, letreiros e seis sprites de Celina. Inspecionar cada fonte antes das capturas. Atualizar snapshot final sem apagar hashes históricos de originais substituídos.
2. Registrar aliases e selecionar ocupação conforme cena e horário. Exercitar janelas noturnas abertas e fechamentos explícitos de outras semanas; preservar bases vazias. Conferir nomes e posições de Celina antes de ligar os consumidores existentes.
3. Solicitar janela exclusiva SDK com as artes estáveis. Executar lint e suites abaixo em sequência, com logs/capturas/saves no X:. Ler os resultados por suite: código zero do processo não substitui inspeção das asserções.

| Cobertura | Suite existente / complemento |
|---|---|
| Custos únicos, gates, visitas/retornos e estado consultável | `cenarios_novos`, `localidades_cenarios` |
| Seis famílias por relógio e cinco novos ambientes | `cenarios_transicoes`, `cenarios_ambientes` |
| Escritórios, reuniões e três rotas por localidade | `escritorios_composicao`, `salas_localidades_composicao` |
| Cartaz, notebook, camadas e save/load/rollback | `cenarios_vida`, `conteudos_localidades`, `conteudos_localidades_visual` |
| Três filmes, formatos originais e apoios dia/noite | `cinema_filmes_entregues`, `cinema_localidades`, `favores_historias` |
| Passagens e teclado | `favores_portas`; registrar qualquer timeout sem apagá-lo da evidência |
| Novas bases ocupadas e cafés | Adicionar casos de horário/fechamento às suites de localidades; capturas com HUD e fonte ampliada |
| Celina | Seis poses em preparação/evento/retorno/cabine, ausência durante projeção/saída, cancelar, save/load e rollback |

Depois dos testes, inspecionar capturas de contato dos objetos com móveis, oclusão e ordem das camadas, porta/cartaz livres, personagens existentes sem duplicação e ocupação coerente. As três rotas precisam de evidência própria; testes de helper isolado não equivalem a campanha completa. Se o percurso integral não for executado, declarar esse limite.

A captura sem áudio é adequada à composição; não valida trilhas, vozes ou efeitos da outra sessão. Não editar arquivos de áudio. Shader de perspectiva foi validado apenas com ANGLE2/Windows; navegador segue limite explícito até teste específico.

Fechamento: conferir hashes finais novamente, atualizar relatórios e manifesto, produzir lista exata de caminhos próprios e separar arquivos compartilhados que exigem revisão de hunks no commit seletivo. Preservar alterações anteriores, arte dos produtores e áudio. Não fazer commit como worker. Informar ao coordenador capturas/logs retidos no X: para revisão e remover apenas temporários próprios obsoletos após preservar evidência. Não marcar tarefa completa com dependência aberta.
