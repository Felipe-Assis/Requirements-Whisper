# Revisão das pendências · 0259c5aa

**Ajustar antes de integrar.** A retomada contradiz o roteiro em alguns pontos e perde a ação da agenda ao virar a semana. Dois dos 12 encaixes precisam de correção. O bilhete da Startup muda o tipo do retorno e “Abrir a Mesa” pode reabrir outra aba.

Revisei `git diff evo/junta...0259c5aa -- game tools` (base comum `1e1973ac`, 23 arquivos, 240 inclusões), o [relatório da frente](../pendencias/relatorio.md), os registros e 12 capturas. Usei Python em memória com estados sintéticos para as funções de retomada e a lista do notebook. Simulei [encaixes.py](../pendencias/encaixes.py) sem escrever no projeto, tanto em `0259c5aa` quanto em `evo/junta` na revisão `c2a77492`. Os caminhos abaixo partem de `game/`, exceto quando indicado. Revisão configurada no Orca com `gpt-6.3-astra`, esforço `high`. Não iniciei partida, não rodei suítes nem alterei o código.

## 1. Onde eu parei

**Agenda pendente nas três rotas.** Em `logic/retomada.rpy:30–33,42–50,58–59`, “Conferir a agenda com a mentoria.” é sobrescrito ao fechar a semana e durante o tempo livre. Em `scripts/mechanics/retomada_resumo.rpy:54–56`, o painel mostra a pendência, mas copia esse próximo passo já substituído. Simulei o fim da semana 2 com alteração editável na 3. “Vem agora” mostrou “casos de uso e especificação” na Saúde e “histórias e critérios” nas demais. O teste em `tests/evo_retomada.rpy:63–76` só confere a pendência. Na 121 o teste injeta “Conferir.” à mão.

- Na linha 50, usar `if not pendencia:` antes de atribuir `proximo = __(trabalho[proxima])`. Manter o cálculo de `proxima` em todos os casos. Na 58, usar `if store.im_semana_atual and not pendencia:`. Assim também se preserva a revisão do rascunho da Startup.
- Para os marcos já gravados, em `retomada_resumo.rpy:55`, dentro de `if c["pendencia"]:`, usar `meio = c["pendencia"]` e `vem = __("Conferir a agenda com a mentoria.") if c["proxima_semana"] else r["proximo"]`. Só a agenda pode ficar pendente no marco. Na linha 76 do teste, conferir também `"mentoria" in evo_marco["proximo"]` e a terceira linha ao reabrir o espaço.

### Saúde

| Semana que começa | Local em `logic/retomada.rpy` | Conferência e texto sugerido |
|---|---|---|
| 1 | 69, 108–111 | A fala da recepção só aparece depois da escolha no telefonema. A equipe já se apresentou antes da reunião (`scene_2_escritorio.rpy:23–108,147–149`). Trocar “Conhecer a equipe na reunião.” por “Participar da reunião de abertura do projeto.” |
| 2 | 70, 92 | O roteiro está em branco no fecho da 1, mas já foi preparado na primeira fala da 2 (`scene_5_preparacao_entrevista.rpy:18,83` e `logic/caderno_continuar.rpy:184–187`). Remover `2: "_scene_5_preparacao_entrevista"` do mapa. Manter a frase no marco. Se quiser as três linhas dentro da cena, usar “O roteiro está pronto. Falta entrevistar as médicas.” |
| 3 | 71–72 | A perda e a anotação aparecem nas escolhas da entrevista (`scene_6_entrevista_stakeholders.rpy:64–80,114`). “Ainda não está em nenhum documento” é uma afirmação mais ampla do que a história confirma. Sugiro “Você anotou que o sistema precisa salvar o histórico enquanto a médica preenche a ficha.” |
| 4 | 73–74 | O documento ficou pronto. Para evitar atribuir à equipe algo que “ainda ninguém fez”, usar o caso realmente inspecionado em `scene_13_retorno_casa_sem3.rpy:77` e retomado em `scene_19_testes_seguranca.rpy:32`. Sugestão para o meio — “Falta testar se o sistema recusa 11 na escala de Fagerström.” |
| 5 | 75 | “O que entra primeiro ainda não foi combinado” contradiz **os dois** acordos. Em `scene_14_discussao_arquitetura.rpy:197–224`, a investigação pode ser agora ou depois e os dois itens ficam protegidos. Usar “A equipe combinou como tratar a integração com o Adeus Cigarro. Falta fechar o cronograma.” |
| 6 | 76 | As duas vagas são o salvamento do histórico e o cálculo da HAD, inclusive depois da revisão (`scene_16_reuniao_gerenciamento.rpy:130–153`). A tarefa do cadastro chega em `scene_18_codificacao_implementacao.rpy:37`. Trocar “O cadastro está no plano. Ainda não tem código.” por “A primeira entrega inclui salvar o histórico automaticamente e calcular a escala HAD.” Para “Vem agora”, usar “Começar a programação com a equipe.” |
| 7 | 77 | O cadastro tem código nos dois finais da 6 (`scene_18_codificacao_implementacao.rpy:220` e `scene_18_2_codificacao_final.rpy:190`). A médica só testa depois do registro de testes. Para não adiantar o resultado da recuperação, sugiro “Falta conferir o que acontece com a ficha se a rede cair.” |
| 8 | 78–79, 107–111 | Na rota atual todos passam por `scene_19_testes_seguranca.rpy:293`. Os três cortes de rede têm esse desfecho. Porém, o resumo afirma que houve o teste mesmo com `saude_ficha_corte == 0`, estado que o próprio teste de `tests/evo_retomada.rpy:82–94` monta sem ter passado pela cena. Para um save sem esse episódio, após a 110 usar `if semana == 8 and not store.saude_ficha_corte:` e `aconteceu = _("A equipe terminou a semana de testes e segurança.")`. No caso positivo do teste, preparar o corte 2, 3 ou 4. Para zero, conferir que a fala da médica não aparece. |

As semanas 3 e 4 acima trazem sugestões de precisão. Na 7, o resultado já está previsto como requisito, mas o teste ainda não aconteceu. Na 8, o risco é para estados sem o episódio, não para as escolhas de corte no fluxo atual.

### Startup e Corporativo

| Semana que começa | Startup | Corporativo |
|---|---|---|
| 1 | Sem relato antecipado. | Sem relato antecipado. |
| 2 | O lanche de R$ 7 acontece na sexta ou no sábado. Não fixa o dia. | Jorge conta os catorze meses em `co_02_ciclo_legado.rpy:58–60`. |
| 3 | O episódio do almoço e os três dias aparecem em todos os caminhos da entrevista. | As três ligações e o custo desconhecido do aviso já apareceram. |
| 4 | O fecho da 3 deixa a busca de Otávio em aberto. Na cena de arquitetura a frase sai. | Rosângela decide a exceção. A proposta de Kauã só é revelada na cena seguinte. |
| 5 | A causa do duplicado foi demonstrada. As duas escolhas deixam a importação para investigação. | A aposentadoria e as rotinas sem documento foram reveladas. O resumo não atribui ao jogador a escolha da arquitetura. |
| 6 | Os slides valem nas três respostas. O anúncio da programação pode continuar depois dos testes. | O ensaio acontece mesmo para quem foi descansar. A orientação sobre o código pode induzir a mudar a tela errada e persiste depois da tarefa. |
| 7 | O café aparece uma vez nos dois caminhos. O erro de cancelamento da candidata A é outro problema (`st_16_codificacao.rpy:310–316`). | A descrição padrão e a validação estão em `co_16_codificacao.rpy:108`. |
| 8 | O prazo de 15 dias aparece também depois da resposta orientada. A loja ainda não aprovou. | A troca da senha e a aprovação do CAB independem de quem recebeu o aviso. A janela ainda não aconteceu. |

**Ajuste da semana 6 nas duas rotas.** `logic/retomada.rpy:94–95,103–106` procura uma entrada na pilha inteira e um registro daquela semana. Não há registro da 6 nessas duas rotas (`logic/chat_contexto.rpy:42–44`). Ao salvar em `_st_16b_duas_noites` ou `_co_16b_incidente`, a chamada da cena 16 continua na pilha. A pessoa ainda recebe a instrução de começar a tarefa que já fez. Remover `6: "_st_16_codificacao"` e `6: "_co_16_codificacao"` do mapa, preservando os marcos de fim da 5. Para manter o texto no início da cena, a alternativa é encerrá-lo assim que `st_d16_abordagem` ou `co_ok_abordagem` entrar em `store.aprendizagem`. Em `logic/retomada.rpy:87`, trocar “Corrigir o código antigo do SGC.” por “Testar a regra atual e ajustar a validação na camada entre o Compasso e o SGC.” Jorge explica a distinção em `co_16_codificacao.rpy:28–29,51–62`.

## 2. Bilhete da mesa

**Preservar o retorno da Startup.** `story/rota_startup/st_bastao.rpy:103–104` retornava `False` para “Sem papel” e `True` para colar. Com `encaixes.py:21–25`, `scripts/mechanics/bilhete_mesa.rpy:55` devolve uma lista ao colar. O `if _return` da linha 49 aceita ambos e esconde a mudança. Usar `action Return(True if sem_papel else list(escolhidos))`. A tecla de menu e “Sem papel” continuam com `False`. Na Saúde e no Corporativo a lista passa na ordem marcada, como os dois consumidores exigem. Os IDs de aviso, de colar e de saída, o rascunho e o retorno após carregar foram mantidos. As três capturas com Texto maior mostram a ordem legível no papel.

## 3. Aplicativos do notebook

**Aprovado.** Comparei o filtro anterior com o novo sobre `rw_apps("notebook", rota, semana)`, as telas existentes e `CEL_APPS`. Em 8.704 combinações sintéticas de eventos, semanas e rotas, incluindo ausência de rota, as listas e a ordem coincidiram. Vagas já existe antes da escolha. O aplicativo da empresa depende da chegada. O Corporativo acrescenta SGC na chegada e Wiki a partir da 2. Copa e Página da Joice dependem dos eventos a partir da 3, Contas e Portal a partir da 4. Papo mantém aba própria. Tocador e Joguinhos não ganham tela no notebook. As capturas com Texto maior mostram seis, seis e oito aplicativos. Wiki e Portal usam o mesmo livro, com nomes diferentes.

## 4. Joice, Guto e caderno

**Aprovado.** As 27 mudanças de artigo nos textos do jogo e a atualização da expectativa em `tests/evo_celular.rpy:798` fazem sentido. As nove trocas adicionais nos cinco arquivos de história mantêm a autoria “desenho de [NOME_JOICE]” na linha 220 de `story/favores/21_pagina_joice.rpy`. Conferi as 24 citações de `logic/caderno.rpy:13–38` contra as falas do respectivo personagem, pelo critério de `tests/evo_notebook.rpy:118–128`. Nenhuma ficou sem fonte. Nenhuma das trocas simuladas altera essas falas.

## 5. Partículas

**Aprovado.** Em `ui/styles/movimento_interiores.rpy:324–327`, só a variante web perde a terceira camada de chuva, passa de nove para seis iterações no efeito de confete e usa células de poeira de 200 em vez de 142. O encaixe de `ui/styles/movimento_ambientes.rpy:349–350` usa metade das folhas, arredondando para cima, apenas na web. O desktop conserva `regra[3]` e os shaders originais. O SDK 8.5.3 inclui a variante web no ramo Emscripten de `renpy/main.py:246–251`. O teste novo protege os trechos de origem no desktop. Ele não executa a verificação das substituições no navegador.

## 6. Aviso de laço

**Não encontrei laço sem saída no trecho revisado.** `tests/evo_notebook.rpy:166–175,254–257,935–936` volta ao menu uma vez e espera pela tela. A mudança de fonte só compara as faixas durante a visita aos elementos. A listagem de aplicativos percorre um conjunto finito. O aviso do SDK é temporal. `renpy/execution.py:49–74` verifica o prazo a cada 101 instruções e `renpy/display/core.py:2779` renova o prazo na interação. O aviso sozinho não comprova repetição. O [log preservado](../pendencias/logs/evo_notebook.txt) registra 67 casos e 301 asserções aprovadas em 318,133 s. A primeira pilha não está nos logs da frente. Sem ela, não dá para atribuir o aviso a uma causa específica.

## 7. Encaixes e decisões

**Dez arquivos aprovados e dois com ajuste.** Os 12 alvos foram encontrados nas duas revisões simuladas. Para a Startup, aplicar o ajuste do retorno no componente compartilhado. Para o epílogo, corrigir a ação abaixo.

**“Abrir a Mesa” precisa abrir a aba Mesa.** Em `encaixes.py:28–31`, na inserção em `scripts/mechanics/epilogo_vivo.rpy:498`, a nota permanece e o botão tem o ID correto. Porém, `Show("notebook_registros")` sozinho restaura a última aba (`scripts/mechanics/notebook_screen.rpy:255–261`). Quem saiu no Papo volta ao Papo. A [captura da Mesa](../pendencias/capturas/depois/epilogo_mesa.png) mostra uma partida com zero registros, sem provar a volta a partir de outra aba. A linha 31 do programa pode ficar assim

```renpy
                        action [SetDict(rw_notebook_lugar, "aba", "mesa"), Show("notebook_registros")]
```

Manter a nota, a demonstração, o resumo e o álbum. Conferir o botão depois de fechar o notebook em Documentos e voltar ao painel do epílogo.

Os dez arquivos aprovados são o bilhete da Saúde, as folhas de `movimento_ambientes.rpy`, as cenas 4, 5 e 6 (linhas 84, 31 e 16) e os cinco arquivos de artigo — `encontros_semana7.rpy:202`, `favores/03_concurso_joice.rpy:32,86`, `favores/17_versoes_joice.rpy:144`, `favores/21_pagina_joice.rpy:126` e `joice.rpy:8,10,513,609`. Os IDs explícitos das cenas 4 e 5 permanecem. O programa recorta a tela da Startup até o fim do arquivo. Hoje ela é o último bloco nas duas revisões verificadas.

**Voz ao voltar da pausa.** Nenhum dos 12 encaixes muda os joguinhos. Em `scripts/mechanics/joguinhos.rpy:571–582`, a volta pede uma frase curta ou a situação atual no modo Sem pressa do Pombo (`xo_pombo.rpy:399–400`). A lista completa de regras aparece na capa, linhas 1607–1612. A leitura automática do quadro e dos comandos, linhas 813–816 e 1613–1625, é um caminho separado. Para verificar a decisão sem confundir as duas leituras, conferir no coletor de voz de `tests/evo_jogos.rpy` que, ao acionar “Continuar”, a fala de retorno não é seguida pela coluna de instruções. Não houve reprodução de áudio nesta revisão.

## Segunda conferência · 65bc661e em 996c51bd · 01/01/2027

**Ajustar “Onde eu parei”.** Os demais pontos da frente estão aprovados, inclusive a mudança extra nos joguinhos. Os caminhos abaixo partem de `game/` na integração `996c51bd`.

### Pendências reproduzidas

1. **Semana 5, Startup e Corporativo.** Em `logic/retomada.rpy:95–96,104–107`, a cena de abertura continua na pilha depois do planejamento. Na Startup, salve na fala de Vinícius às 11h20 (`story/rota_startup/st_15_gestao.rpy:157–164`). O plano foi fechado na linha 114, mas o registro só entra na 233. O painel ainda pede “Combinar o que entra primeiro.” No Corporativo, salve na sexta às 15h, quando a RFC volta comentada, ou no texto sobre a imagem da RFC (`story/rota_corporativo/co_15_gestao.rpy:211–217,223–226`). O painel pede “Planejar a mudança que vai ao comitê.” mesmo com o ensaio feito. Não há registro da semana 5 nessa rota (`logic/chat_contexto.rpy:44`). Retirar as duas entradas da semana 5 como já foi feito na 6 preserva as frases no marco da 4.
2. **Fala depois de 72 horas.** `scripts/mechanics/retomada_resumo.rpy:72–77` chama a abertura mesmo quando a tarefa já passou. Na Startup às 11h20, a mentora volta a perguntar o que pegar primeiro (`logic/agenda_semanal.rpy:38`). No marco da 5 e dentro da 6 do Corporativo, a linha 47 diz “Vamos mexer no código do legado.” A terceira linha do painel já orienta a ajustar a camada entre os sistemas, como em `story/rota_corporativo/co_16_codificacao.rpy:28,54`. Corrigir também essas falas, preservando o convite da mentoria com texto válido durante a semana. Conferir a voz associada porque o ID depende do texto. Remover a cena do mapa só corrige as três linhas.
3. **Saúde, semana 7, depois do teste da manhã.** A sugestão anterior que fiz para `logic/retomada.rpy:78,94` ainda deixa ambíguo qual teste falta. Sem pular, salve ao abrir o checklist às 9h10. A equipe já derrubou a rede e viu os campos voltarem (`story/act5_implementacao/scene_19_testes_seguranca.rpy:51–67`). Até o registro na linha 152, lê-se “Falta conferir o que acontece com a ficha se a rede cair.” O teste com a médica vem na 293. Sugiro “Falta testar com a médica o que acontece com a ficha se a rede cair.”
4. **Agenda em save antigo de tempo livre.** Em `scripts/mechanics/retomada_resumo.rpy:54–56`, a correção retroativa só alcança os marcos. Nas três rotas, reserve a aula de quinta sem confirmar e salve na terça da semana 3 durante o tempo livre em `0259c5aa` (`scripts/mechanics/agenda_semanal.rpy:230–237`). Ao ler esse JSON na versão integrada, a mudança está pendente e “Vem agora” diz “Voltar ao tempo livre.” A semana seguinte é nula e `scripts/mechanics/partidas.rpy:132` copia o valor antigo. Ao montar o painel depois da carga, conferir a agenda pendente e editável da partida restaurada para recuperar a ação de mentoria também nesse caso. Preservar o rascunho da Startup. Saves novos e marcos antigos passaram.

### Pontos resolvidos e verificação

- Conferi as oito frases da Saúde, os dois acordos, a ausência de teste com a médica, o retorno de `st_16b` e `co_16b` e os marcos das semanas 5 a 7. Os horários dos exemplos apareceram nos títulos. `scripts/mechanics/ultima_imagem.rpy:226–235` exibe a imagem antes do marco. Só depois a passagem de semana prepara o resumo em `scripts/mechanics/intermissao_fluxo.rpy:307–323`. A distinção de semana funcionou.
- O bilhete devolve booleano na Startup e lista ordenada nas demais (`scripts/mechanics/bilhete_mesa.rpy:55`). “Abrir a Mesa” seleciona a aba mesmo depois de Documentos (`scripts/mechanics/epilogo_vivo.rpy:498–501`). As nove trocas de artigo e as três narrações preservam os IDs. Mantidos os pareceres sobre aplicativos, citações, laço e partículas. As folhas em `ui/styles/movimento_ambientes.rpy:349` ainda estão a cargo da coordenação.
- **Joguinhos aprovado.** A frente reproduziu a leitura duplicada nos seis casos. Em `scripts/mechanics/joguinhos.rpy:484,571–582,813–819`, a fala curta continua e a leitura automática termina antes da coluna de regras. Nova pausa volta a ler o foco e nova partida restaura as instruções. Conferi `tests/evo_jogos.rpy:556–587`, o [registro dos seis casos](../pendencias/logs/evo_jogos__voltar_da_pausa_nao_repete_as_regras.txt) e os 39 casos da [suíte](../pendencias/logs/evo_jogos.txt).

Li o [segundo relatório](../pendencias/relatorio-2.md) e isolei os 19 arquivos próprios de `0259c5aa...65bc661e` usando `a59f1bfa..65bc661e`, após a entrada de `evo/junta`. Executei em memória as funções de agenda, gravação e leitura do JSON e montagem do painel com estados sintéticos, inclusive após 72 horas. Consultei os logs da frente de [retomada](../pendencias/logs/evo_retomada.txt) e [epílogo](../pendencias/logs/depois-epilogo_vivo.txt). Não abri saves no motor, não reproduzi áudio nem rodei novas suítes. Configuração do Orca nesta revisão `gpt-6.3-astra`, esforço `high`.
