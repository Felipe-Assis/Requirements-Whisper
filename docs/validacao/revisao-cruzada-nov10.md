# Revisão cruzada — 10/11/2026

Revisão dos novos artefatos vivos por outro agente, com leitura das projeções, screens, hooks do notebook/roteiro, produtores de evidência e testes. Também foi revisto o incremento de cidade e suas condições de acesso. Não houve execução global repetida nem uso concorrente do SDK.

## Achado corrigido

O Farol chamava a evidência escolhida de “Último caso observado”. O dicionário conserva a posição de inserção quando um caso é executado novamente. Reprodução com o motor Python: patch `atomico`, sequência `normal → outro → normal`; a projeção identifica `outro`, pois ele produz a mesma amostra e continua por último no dicionário. Os dados antes/depois correspondem à amostra atual, mas a afirmação cronológica não era sustentada.

O rótulo agora diz “Caso correspondente à amostra atual”. A documentação foi ajustada. Não foi acrescentado estado de cronologia nem alterado o motor de ensaios. As duas capturas preservadas do Farol foram substituídas por saídas finais do SDK em 1920 × 1080, sem redimensionamento.

## Contratos conferidos

- A projeção recusa uma rota diferente da rota atual. Trocado exige plano existente, saúde exige bancada aberta e Farol exige inicialização já ocorrida. Abrir a consulta não inicia uma bancada.
- Os resultados do Trocado exigem revisão, patch e amostra iguais aos do ensaio. Escolher cartões só altera as colunas planejadas; os testes permanecem numa área separada, sem coluna de implementação concluída.
- O cadastro usa a validação de evidência existente. Alterar a ordem ou o acordo sobre CPF retira o antes/depois antigo.
- O Farol exige correspondência de revisão, patch, descrição e amostra. A nota interna fica fora do componente de consulta pública. A cópia de retorno de uso aparece apenas depois de preparada e em bloco separado.
- Os componentes de consulta não têm ações de gravação, teste ou entrega. Cópias retornadas para saúde/Farol são independentes do store. As saídas por botão e teclado ficam fora da área rolável.
- Nas capturas com fonte maior de cadastro e Farol, os blocos permanecem legíveis, com rolagem vertical e retorno visível. O novo rótulo do Farol cabe inteiro; o antes/depois e a divergência são identificáveis. O conteúdo que segue abaixo da borda permanece na rolagem.
- A cidade acrescenta POIs públicos próprios, sem copiar agendas de outras rotas. Consultório, central, servidores, CAB e auditório privado conservam seus gates. O acesso público à Aceleradora na semana 2 não abre o auditório privado da startup antes da semana 6.
- A oficina usa os custos e o registro semanal existentes; as noites de terça/quinta continuam limitadas ao campus. Visitas públicas são limitadas por local, sem contatos, amizade, pistas ou registros de outra rota.

Os cinco testes Python focais de artefatos vivos passaram. A reprodução acima usou as funções reais de `oficina_farol.rpy`, além da projeção nova. Não foram encontrados outros bloqueios concretos nesta revisão. Estado arbitrariamente corrompido no save não foi tratado como contrato suportado.

## Revisão da fonte preservada

O diff de `game/logic/intermissao.rpy` foi lido junto de `cidade_aberta.rpy` (dados, lógica e roteiro) e do fluxo `im_executar`. São três alterações: a chave de repetição de `visita_publica` inclui o local; as opções recebem as ações públicas declaradas no POI; e o encaminhamento de conteúdo reconhece visita e oficina. Os defaults e labels existentes não foram renomeados.

O bloqueio de terça/quinta continua antes da montagem das opções públicas. A preparação continua exigindo opção disponível; pagamento e recompensa continuam nos mesmos registros. A visita consome 15 minutos por local; a oficina consome 45 minutos e 1 energia, além do trajeto. As novas ações não entram nos ramos que concedem amizade, contatos, pistas ou registros privados. A memória da oficina consulta somente semanas anteriores da rota atual. Daiana propõe um exercício fictício de bairro, e a aula aberta explicita a participação como convidada, sem assumir vínculo docente permanente.

Após essa inspeção, o contrato registra o SHA-256 `a2c7ac17bdc34d4e54525bed1776b0e719ec802b3c32a30f53a929a94422c9e5` como revisão explícita da fonte. O hash original e as revisões anteriores foram mantidos; nenhum hash de mídia foi atualizado nesta revisão.

## Rodada final no SDK

Execução sequencial no SDK existente Ren’Py 8.5.3.26051504, com `RENPY_HIGHDPI=1`, renderer `angle2`, áudio dummy e saves/perfil/logs em `X:/dev-tmp/requirements-whisper/cidade-arte-qa/revisao`:

| Comando | Resultado observado |
| --- | --- |
| `lint --compile` | Exit 0, sem avisos; 5.578 blocos, 300 menus, 373 imagens, 102 screens |
| `test revisao_arte_nov10 --report-detailed --overwrite-screenshots` | PASSED: 3 casos, 3 asserções, 7 hooks; 5,799 s |
| `test artefatos_vivos --report-detailed --overwrite-screenshots` | PASSED: 6 casos, 46 asserções, 13 hooks; 21,922 s |
| Dimensões dos PNGs desta rodada | 23 arquivos, todos 1920 × 1080 |
| `python tools/check_catalog_preservation.py` | PASS: 508 verificações estáticas, 0 falhas e 0 alterações a revisar |
| `git diff --check` | Sem erros |

Foram inspecionados os três pares de personagens no enquadramento real, além de Kanban, cadastro com gravação indevida e Farol com fonte maior. Rostos, cabelos e acessórios ficam visíveis acima da caixa de diálogo; o texto das comparações cabe em duas linhas. Rayane mantém identidade e cabelo entre as roupas; Ítalo e Lucas permanecem distinguíveis pelo rosto, cabelo e figurino. Joice continua com mais detalhes no cabelo e na roupa que Emily; a captura registra essa diferença, sem afirmar igualdade de acabamento artístico.

As três comparações estão em [capturas/revisao-arte-nov10](capturas/revisao-arte-nov10/): [Joice e Emily](capturas/revisao-arte-nov10/comparacao_joice_emily_maior.png), [Rayane nas duas roupas](capturas/revisao-arte-nov10/comparacao_rayane_maior.png) e [Ítalo e Lucas](capturas/revisao-arte-nov10/comparacao_italo_lucas_maior.png). As cenas são fixtures de revisão opt-in, não trechos de uma partida completa. A rodada não repetiu as suítes globais nem as de cidade, universidade e mundo já verificadas pelo responsável.

Os processos do SDK terminaram; nenhum recurso Docker foi criado. Logs, saves e capturas intermediárias permanecem temporariamente no X: para a integração e limpeza pelo coordenador.

## Percursos completos após a nova consulta

A rodada adicional usa somente `ponta_a_ponta::rota_completa`, com os três parâmetros de rota, para verificar o fluxo até o epílogo e a chamada inserida em `st_15_gestao`.

A primeira tentativa encontrou um erro no autopiloto: sua prioridade de mapa não incluía `visita_publica` nem `oficina`, e `min(... index(acao))` lançava `ValueError` na intermissão. O traceback foi preservado em `revisao/percurso/traceback-prioridade.txt`. A correção acrescenta as duas ações ao fim da lista existente, registra a passagem pela tela de artefatos e usa o mesmo retorno das demais consultas. O percurso de startup ganhou uma asserção de que essa tela realmente foi atravessada; nenhum fluxo de produção foi alterado para satisfazer o teste.

Com o harness corrigido, a rodada passou: **3 casos, 37 asserções e 7 hooks**, exit 0, em 191,937 s. Saúde levou 62,053 s; startup, 63,158 s; corporativo, 64,678 s. Os três percursos chegaram ao menu final do epílogo, sem erros de execução, mídia ausente ou cenas obrigatórias faltando. A startup atravessou a consulta da cena 15 e continuou até o final. O teste usa a estratégia determinística “primeira”; não cobre todas as combinações de escolhas.

A execução carregou a versão `1.4-campus`, antes da troca do identificador de versão para a entrega. Saves, perfil e logs ficaram isolados em `X:/dev-tmp/requirements-whisper/cidade-arte-qa/revisao/percurso`; o resumo completo está em `percurso-final.txt`. O processo próprio terminou e os arquivos de erro gerados durante o diagnóstico foram movidos para essa pasta temporária.
