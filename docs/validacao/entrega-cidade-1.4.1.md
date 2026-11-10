# Cidade 1.4.1 — entrega de 10 de novembro

Conteúdo integrado em `a8189b8`, com título de janela corrigido em `cc72dc4`, na main local da cópia canônica em `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`. A cópia antiga de Documents/GitHub/Requirements-Whisper não recebeu esta atualização.

## O que mudou

- Rayane tem cabelo loiro escuro ondulado nas seis imagens ativas. O estudo intermediário não foi adotado e está arquivado separadamente.
- Joice mantém rosto, roupas e expressões, com proporções revistas em 17 sprites. As 18 imagens anteriores, incluindo o retrato que não mudou, foram preservadas. O atlas oferece comparação antes/depois.
- Ítalo recebeu seis sprites com anatomia menos alongada, comparada ao elenco original no motor.
- As três rotas permitem visitas a espaços públicos dos outros prédios. As equipes, documentos e salas privadas continuam vinculados ao emprego escolhido.
- A Aceleradora oferece uma oficina opcional a partir da semana 2, com Daiana como convidada. Custa 45 minutos e 1 energia, além do trajeto; a escolha fica registrada e pode ser lembrada em outra visita.
- O notebook apresenta Kanban, cadastro do ByeByeFumo e portal Farol conforme o estado da partida. Planejamento, ensaio e entrega continuam separados. A consulta também aparece no roteiro da startup.
- O atlas foi atualizado com arte, comparações, capturas reais, acessos públicos e alcance das verificações.

## Verificação

| Rodada | Resultado |
| --- | --- |
| Python, todas as suítes em tools | 219 testes aprovados em 41,521 s |
| Preservação estática | 508 verificações, zero falhas ou alterações a revisar |
| Três percursos completos no Ren’Py | 3 casos, 37 asserções, 7 hooks; chegaram ao epílogo |
| Arte no motor | 3 casos, 3 asserções, 7 hooks; três comparações inspecionadas |
| Artefatos vivos | 6 casos, 46 asserções, 13 hooks |
| Cidade / universidade / rotina | Respectivamente 6/51, 6/21 e 20/92 casos/asserções |
| Atlas offline | Chromium e Firefox; desktop e largura reduzida; 30 comparações carregadas |
| Build canônico 1.4.1-cidade | Lint limpo; ZIP contém executável e roteiro compilado, sem testes, docs ou saves |
| Arquivos do pacote | 909 arquivos de jogo idênticos ao canônico; dois metadados gerados pelo SDK |

Os percursos completos foram executados antes da troca apenas do identificador de versão de 1.4-campus para 1.4.1-cidade. O build posterior usa o runtime integrado. O autopiloto precisou reconhecer as duas novas ações do mapa; a correção ficou no harness. A startup agora verifica explicitamente a passagem pela nova consulta. [Revisão cruzada](revisao-cruzada-nov10.md).

## Abrir

- Fonte canônica: `Jogar.cmd`, na raiz do projeto.
- Apresentação: [atlas integral](../catalogo/integral.html#comparacao-arte).
- Pacote: `X:/dev-tmp/requirements-whisper/entregas/1.4.1-cidade/TheRequirementsWhisperer-1.4.1-cidade-win.zip`.
- Executável extraído: `X:/dev-tmp/requirements-whisper/entregas/1.4.1-cidade/TheRequirementsWhisperer-1.4.1-cidade-win/TheRequirementsWhisperer.exe`.
- SHA-256 do ZIP: `d40f72870771ee2acc95eb1e11b17a2aea7b13cf738c25d5c9ad8499dbbcd2f6`.

Na abertura manual do primeiro pacote, o menu apareceu, mas o título ainda exibia a edição anterior por ter texto fixo. A correção passou a usar `config.version`. O pacote foi refeito, os 909 arquivos foram conferidos novamente e a janela final abriu com o título `The Requirements Whisperer · 1.4.1-cidade`. Essa conferência de abertura não substitui os percursos no SDK descritos acima.

## Limites e preservação

A chuva continua restrita às situações já previstas de Joice; não há meteorologia dinâmica para toda a cidade. Daiana é facilitadora convidada, não uma nova professora permanente. Os percursos usam uma estratégia automática, sem medir duração humana ou cobrir todas as escolhas. O chat remoto e a revisão editorial integral do inglês continuam fora desta validação. Há interiores e objetos interativos nos ambientes documentados; não em cada prédio da cidade.

Os 63 arquivos com mudanças preexistentes do autor foram conferidos por hash antes e depois da integração, sem alteração. O worktree desta tarefa foi removido após confirmar HEAD integrado e status limpo; os doadores e outros trabalhos foram preservados. Não foi usado Docker. A pasta de entrega no X: permanece para teste do usuário.

A limpeza de `X:/dev-tmp/requirements-whisper/cidade-arte-qa` foi rejeitada pela política de execução (`blocked by policy`). Os temporários dessa revisão permanecem nesse caminho, sob responsabilidade do coordenador; não houve tentativa de contornar o bloqueio.
