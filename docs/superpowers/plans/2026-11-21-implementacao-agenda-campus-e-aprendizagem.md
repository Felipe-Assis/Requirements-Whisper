# Implementação da evolução da agenda, do campus e das missões

> Use a skill de execução por subagentes. Cada frente entrega código no fluxo normal do jogo, verificação reproduzível e um commit com escopo próprio.

**Objetivo** — Fazer a semana ter ritmo, dar utilidade às aulas e fazer cidades e campanhas lembrarem do que o jogador fez.

**Base** — [Plano de evolução da agenda, do campus e da aprendizagem](2026-11-20-evolucao-agenda-campus-e-aprendizagem.md), revisão `7cb69f6f`. Ren’Py 8.5.3, Python 3.12, PT-BR. A implementação reaproveita o relógio, o caderno, o mapa, os minijogos e o estado que os saves já conhecem.

## Regras das entregas

- Use `default` para estado de partida. Preserve rótulos e variáveis existentes, salve e carregue com dados novos e antigos e confira o comportamento com rollback.
- Nas missões, a situação apresenta o conceito, a escolha dá algo para experimentar e a devolutiva diz o que mudou. A retomada posterior lê a ação efetiva.
- Aponte um ganho ou uma perda que o jogador consiga perceber. Preserve o ritmo de uma novel. Um favor curto pode fechar com um gesto ou uma fala, e uma aula pode avançar com uma comparação jogável.
- Previna duplo prêmio, dupla cobrança de tempo, spoilers, recursos inacessíveis por toque e avanço involuntário de dia. Use texto e sinais visuais existentes para orientar escolhas. Preserve a operação offline nas novas interações.
- Mantenha a tradução extraível onde aplicável e use nomes canônicos do elenco. Reserve orientação de tom e conferência de textos na integração.

## Orquestração no Orca

A–D abrem em paralelo. F, G e os três lotes de H seguem no mesmo run, `run_40acc4afef69`. E espera os contratos de B e C. I revisa as entregas jogáveis. A integração e a verificação da main local fecham J. Registre o modelo efetivo de cada worker no resultado.

| Frente | Worker e esforço | Arquivos e aceite | Dependência |
| --- | --- | --- | --- |
| A · Agenda e mentoria | Claude Opus 5.5 · alto | `agenda_semanal.rpy` da lógica e das mecânicas e testes próprios. Mostrar compromisso, reserva ou presença conforme o estado. Guiar viradas da semana e tornar clara a opção de quinta da Startup. Usar a lista real de tópicos. | — |
| B · Aula jogável | Claude Opus 5.5 · alto | Os três arquivos `universidade.rpy` e testes próprios. Manter os três conteúdos existentes e acrescentar experimentos de Algoritmos e IA, com previsão, resultado e registro. Dar acesso posterior à ementa. | — |
| C · Reencontros | Claude Sonnet 5.5 · alto | Arquivos `convivencia.rpy` e testes próprios. Pilotar Sérgio, Nair e Danilo com lugares e reações que leem o que realmente ocorreu. Conferir escolha diferente, silêncio do histórico, retorno ao local e save/load. | — |
| D · Startup | Claude Sonnet 5.5 · alto | Cerca do novo exercício, `st_16_codificacao.rpy`, oficina e testes próprios. Testar o cancelamento de uma mudança sob duas condições e dar devolutiva sobre a reserva. Acesso também a quem faltou à aula. | — |
| E · Campus e circulação | Claude Opus 5.5 · alto | `mundo_rotina.rpy` da lógica e das mecânicas e testes próprios. Dar utilidade a “o que tem de novo”, variar objetivos de visita e explicitar o tempo gasto. | B e C para a integração |
| F · Saúde | Claude Sonnet 5.5 · alto | Cenas da Saúde e testes próprios. Mostrar condição testada, consequência e retomada na semana 8. Verificar o que a equipe sabe conforme escolhas e prática da jogadora ou do jogador. | — |
| G · Corporativo | Claude Sonnet 5.5 · alto | Cenas do Corporativo e testes próprios. Exercitar dependência e recuperação, revelar o efeito da estratégia e retomar a evidência na semana 8. | — |
| H1–H3 · Favores | Claude Sonnet 5.5 · alto | Cenas 01–05, 06–10 e 11–14/16 de `game/story/favores/`, com testes próprios. Mapear os 15 efeitos e trazer para a cena o que estava só no resumo. Respeitar publicação e privacidade. | — |
| H4 · Mais reencontros | Claude Sonnet 5.5 · alto | Reusar aparições com estado comprovado. Cobrir os três lotes de favores e guarda única da despedida contextual. | C e H1–H3 |
| I0 · Primeira leitura de ritmo e textos | Claude Opus 5.5 · médio | Conferir o que já foi integrado de A, B, F e G em fonte e capturas. Resolver ambiguidade da virada, termos e prioridade visual. | A, B, F e G |
| I · Revisão jogável e editorial | Claude Opus 5.5 · alto | Revisar mapa, aulas, dias, avisos, vozes e transições. Comparar percursos simulados e legibilidade mobile. Dar devolutiva sobre vontade de jogar, ritmo e texto. | A–H3 e E. H4 passa pela verificação integrada |
| J0 · Piloto automático | Claude Sonnet 5.5 · médio | Ligar o avanço de semana e o ensaio da reserva ao piloto de testes. Exercitar as três campanhas e a saída opcional. | Controles publicados por A e D |
| J1 · Preparação da matriz | Claude Sonnet 5.5 · médio | Conseguir referências de execução, isolamento e baseline de lint, campanhas e testes. | — |
| J2 · Testes integrados | Claude Sonnet 5.5 · alto e coordenação | Matriz em Ren’Py 8.5.3, saves, rollback, produção, transições e teclado no navegador. Integrar na main local, conferir os commits e registrar pendências observáveis. | I e J1 |

A coordenação liga a ementa ao notebook, alinha o rótulo da aula no mapa ao catálogo e faz os ajustes de integração. Cada arquivo compartilhado tem um responsável por vez. As outras frentes encaminham os ajustes a ele ou aguardam a entrega da interface.

## O que dá para jogar

| Frente | Mudança observável | Commits de referência |
| --- | --- | --- |
| Dias, agenda e mentoria | O fim da semana apresenta o próximo compromisso e o que a mentora sabe sobre a semana anterior. A quinta diferencia pedido, autorização, reserva, acordo e presença. O botão de avanço identifica a semana de destino. A revisão antecipou o botão do grupo e enxugou os avisos. | `bc4f7296`, `0202e930` |
| Aula e tempo livre | A fila muda com o desempate. A triagem coloca lado a lado duas sugestões com os mesmos acertos e custos diferentes. O curso guarda o que a pessoa fez e viu. O notebook abre a ementa gratuitamente. **O que tem de novo** mostra opções que cabem no tempo restante e inclui trajeto e energia. | `f177c4ae`, `3108f112`, `c1f2f9b6` |
| Saúde | Na bancada, a pessoa prevê o efeito da recusa e compara duas fichas fictícias. A sessão distingue cadastro intacto, mudança indevida e correção reconferida. Na apresentação, a equipe identifica evidência, pendência e quem vai acompanhar. | `9459a6f0` |
| Startup | O caso da sala de teste pergunta o que fica ao desistir da troca com e sem reserva anterior. Davi e Lorena podem retomar o que foi ensaiado. Ao provar que a remoção de um lançamento preserva outra compra de mesmo valor, a folha de identidade preparada recebe a primeira aplicação. | `cc0e5d41`, `69096971` |
| Corporativo | A estratégia de reversão afeta o que a equipe encontra na implantação. O quadro final dá dono às pendências. Comparar os desempates e a triagem pode aplicar as ideias preparadas no curso, conforme o que a pessoa fez. | `08d331b4`, `d7cb46b1`, `495bbffd` |
| Capacidade nas três rotas | O quadro da semana 5 abre a mesma conversa sobre um cartão adiado para quem preparou a ideia de renegociar. Seguir com o combinado encerra a conversa em uma passagem. | `51202c6a`, `495bbffd` |
| Favor 1–5 | A mostra muda o que o público entende e como credita o trabalho. A prova devolve a anotação e compara as versões. O concurso distingue observação de relato. A troca da feira nomeia os dois objetos. O jantar retoma a tarefa e permite devolver a panela. | `6f8b18d9` |
| Favor 6–10 | Sessão anunciada e sessão assistida deixam rastros distintos. O varal exibe o que foi montado e o que espera confirmação. As imagens do campus aparecem só no destino autorizado. Joice recupera o destino da foto em particular. A galeria mostra o texto que Nara pode aprovar. | `89b53821` |
| Favor 11–15 | O catálogo distingue rascunho da página pública. Na academia, a recepção distingue pedido, visita e presença. O mural do voluntariado mostra manhã realizada e tarde adiada. A ficha situa a tutela temporária de Jujuba. O campeonato conserva a regra de espera que já aparecia no retorno, coberta por teste. | `912e932a` |
| Reencontros | 13 encontros de 10 pessoas podem lembrar o que ocorreu. Começa com Sérgio, Nair e Danilo e inclui Nina, Guto, Lia, Celina, Nara, Antônio e Bento. Uma visita neutra deixa espaço para novidade posterior. Quando Danilo abre uma segunda conversa, ele vai direto ao que mudou na copa. | `7bf2c66b`, `ee2a2af6` |

### Revisão em cima do jogo

O Opus encontrou a devolutiva das duas folhas abaixo da área visível. A fila e a triagem passaram a mostrar o primeiro resultado numa faixa fixa ao lado dos comandos, com detalhes roláveis. Na reserva, o aviso do app e o estado de cada amostra ficam juntos. A leitura de **O que tem de novo** ganhou tamanho, e o fechamento de vários favores perdeu confirmações repetidas. [Aula](../../../game/scripts/mechanics/universidade.rpy) · [Reserva](../../../game/scripts/mechanics/transferencia_reserva.rpy) · [Rotina](../../../game/scripts/mechanics/mundo_rotina.rpy)

O roteiro técnico verifica ação, retorno e persistência. A compreensão da semana por alguém que acabou de começar, a vontade de voltar ao campus e a transferência da ideia sem ajuda precisam de observação com jogadores. O ensaio de ensino pode comparar quem preparou uma folha, quem só a leu e quem encontrou o conceito direto no estágio, conforme o protocolo do plano de evolução.

Redes e Privacidade continuam como folhas de expansão. A Saúde já aplica critério observável à bancada das fichas e recupera capacidade no planejamento. Uma aplicação de fila ou triagem na rota Saúde ainda teria de usar um caso administrativo próprio. O acesso negado da semana 7 continua com o tratamento que a rota já tinha.

## Verificação

- [x] A abertura mostra o próximo compromisso, inclusive quando a semana não tem encontro. A suíte de cronologia verificou 17 casos, e a de agenda 60 casos após a revisão dos textos.
- [x] Saves da revisão `76dda90` foram retomados na Saúde e na Startup. Casos dirigidos verificaram o autosave, a lembrança no reencontro e o estado das fotos no varal após carregar e voltar.
- [x] Fila e IA têm caminhos com hipóteses e consequências distintas. A faixa de resultado fica na tela em dois tamanhos de texto. A Startup e o Corporativo voltam às ideias que o jogador preparou e demonstrou.
- [x] As três campanhas chegaram ao epílogo com e sem tempo livre em `e39486aa`. Os oito casos de ponta a ponta também incluem a noite virada na Saúde e o retorno do chat. Os comparativos e os fechamentos das rotas têm suites próprias.
- [x] Os 15 favores estão mapeados. Os testes dos reencontros verificaram visita anterior neutra, participação, ausência, variante por escolha e retomada sem custo adicional de conversa.
- [x] O pacote Web do commit `ee2a2af6` passou em Chromium com Pixel 7 e iPhone 13 emulados. Os três percursos usaram currículo, rotação durante a digitação, candidatura, escrita, chamado, agenda e consulta da ementa. O percurso Startup também tocou os comandos de Fila e IA e mostrou o resultado em paisagem com texto normal e maior.
- [x] O lint da produção em Ren’Py 8.5.3 saiu limpo. A suíte Python selecionou 701 testes, com 700 aprovados e um pulado por falta de FFmpeg para o codificador de áudio experimental. A revisão e o código estão em commits da main local.

### Execução e limites da verificação

- Verificação do SDK com arquivos de teste isolados. O teste de ponta a ponta em `e39486aa` aprovou 8 casos e 58 asserções. No mesmo checkout, cronologia aprovou 17 casos e autosave aprovou 4. As duas partidas históricas foram geradas em `76dda90` e carregadas com o mesmo diretório exclusivo de saves.
- Verificação da correção editorial. As suites de Saúde, Corporativo e dos três lotes de favores aprovaram 21, 25, 43, 49 e 9 casos, respectivamente. A mudança de contato antes do convite passou em 31 casos. O varal passou em 44, incluindo save, load e rollback.
- Verificação do código final em `ee2a2af6`. Universidade, reserva, rotina, reencontros e oficina somam 130 casos e 549 asserções aprovados. Os dois casos históricos, com quatro asserções, passaram em duas repetições com o perfil original. A espera pela tela da Saúde também oscilou com perfil vazio em `e39486aa`. O teste usa um limite de cinco segundos. A hipótese de efeito da confiança do save é compatível com os resultados, e o diagnóstico não isolou seu mecanismo.
- Pacote HTML5 local da produção `ee2a2af6aa6cd5dae5f61d57150732094af20822`. A exportação validada no navegador tem 395.185.264 bytes no ZIP, com SHA-256 `3e40fbe69ba3d261650a1e9a92fa5d2b4c0dc3a7a3e27cc8a466b8062075f09c`. O teste foi feito em iframe local, em 390 × 844 e 844 × 390. [Verificador de toque](../../../tools/verificar-toque-web.cjs)
- Safari/iOS, Android físico, conforto de leitura e aprendizagem por estreantes ficam para uma rodada em aparelho e com jogadores. A sessão em Chromium cobre tamanhos, toque, teclado do jogo e rotação.

### Fechamento local

A execução usou a main local, snapshots isolados em X: e o SDK já instalado. Os cinco worktrees preexistentes foram preservados. Os processos de teste terminaram e os workers removeram seus snapshots descartáveis, incluindo os três do reteste final. Nenhum recurso Docker foi usado.

A política do ambiente rejeitou o comando de remoção recursiva de pastas temporárias. Em `X:\dev-tmp\requirements-whisper\` ficaram `evolucao-run_40acc4afef69` (inclui o ZIP verificado), `frente-a`, `B2-faixa`, `revisao-inicial-abfg`, `revisao-I-task_895c`, `qa-matriz-20261121`, `j2-regressao-e39486aa` e apenas logs do `j3-focal-ee2a2af6`. Os snapshots de preparação usam junctions para os assets da main, que devem ser tratados como links independentes em qualquer limpeza posterior.

