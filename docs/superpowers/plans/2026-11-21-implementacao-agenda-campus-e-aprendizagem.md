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

A–D abrem em paralelo. E, F, G e H podem começar conforme houver capacidade e os respectivos arquivos estiverem disponíveis. I revisa as entregas jogáveis. A integração e a verificação na main local fecham J. Registre o modelo efetivo de cada worker no resultado.

| Frente | Worker e esforço | Arquivos e aceite | Dependência |
| --- | --- | --- | --- |
| A · Agenda e mentoria | Claude Opus 5.5 · alto | `agenda_semanal.rpy` da lógica e das mecânicas e testes próprios. Mostrar compromisso, reserva ou presença conforme o estado. Guiar viradas da semana e tornar clara a opção de quinta da Startup. Usar a lista real de tópicos. | — |
| B · Aula jogável | Claude Opus 5.5 · alto | Os três arquivos `universidade.rpy` e testes próprios. Manter os três conteúdos existentes e acrescentar experimentos de Algoritmos e IA, com previsão, resultado e registro. Dar acesso posterior à ementa. | — |
| C · Reencontros | Claude Sonnet 5.5 · alto | Arquivos `convivencia.rpy` e testes próprios. Pilotar Sérgio, Nair e Danilo com lugares e reações que leem o que realmente ocorreu. Conferir escolha diferente, silêncio do histórico, retorno ao local e save/load. | — |
| D · Startup | Claude Sonnet 5.5 · alto | Cerca do novo exercício, `st_16_codificacao.rpy`, oficina e testes próprios. Testar o cancelamento de uma mudança sob duas condições e dar devolutiva sobre a reserva. Acesso também a quem faltou à aula. | — |
| E · Campus e circulação | Claude Opus 5.5 · alto | `mundo_rotina.rpy` da lógica e das mecânicas e testes próprios. Dar utilidade a “o que tem de novo”, variar objetivos de visita e explicitar o tempo gasto. | B e C para a integração |
| F · Saúde | Claude Sonnet 5.5 · alto | Cenas da Saúde e testes próprios. Mostrar condição testada, consequência e retomada na semana 8. Verificar o que a equipe sabe conforme escolhas e prática da jogadora ou do jogador. | — |
| G · Corporativo | Claude Sonnet 5.5 · alto | Cenas do Corporativo e testes próprios. Exercitar dependência e recuperação, revelar o efeito da estratégia e retomar a evidência na semana 8. | — |
| H · Favores e retornos | Claude Sonnet 5.5 · alto | Dividir as cenas dos 15 favores em lotes independentes. Mapear cada efeito, fortalecer os que só aparecem no resumo e usar estado existente para retorno, quando couber. Respeitar publicação e privacidade. | Contrato de C para reencontros adicionais |
| I · Revisão jogável e editorial | Claude Opus 5.5 · alto | Revisar mapa, aulas, dias, avisos, vozes e transições. Comparar percursos simulados e legibilidade mobile. Dar devolutiva sobre vontade de jogar, ritmo e texto. | A–H |
| J · Testes e integração | Claude Sonnet 5.5 · alto e coordenação | Matriz em Ren’Py 8.5.3, lint, transições e teclado no browser quando disponível. Integrar na main local, conferir os commits e registrar pendências observáveis. | A–I |

Há capacidade para subdividir H por cenário e para rodar verificações independentes em J. Cada arquivo compartilhado tem um responsável por vez. As outras frentes encaminham a ele os ajustes ou aguardam a entrega da interface.

## Verificação

- [ ] Abertura explica o que está combinado. A virada de dia ou semana fica compreensível em três campanhas e nas exceções sem encontro.
- [ ] Cadastros antigos recuperam agenda, caderno e eventos sem inventar histórico. Save, load e rollback mantêm ação, retorno, tempo e conquista coerentes.
- [ ] A mesma aula cabe em um percurso curto. Duas tentativas com escolhas distintas tornam o resultado observável. Uma situação posterior retoma o que ocorreu.
- [ ] Cada uma das três campanhas mantém os oito marcos da semana, com prática transferível e devolutiva baseada em evidência até o fechamento.
- [ ] Mapear os 15 favores. Onde houver reencontro, confirmar falas para quem ajudou, tomou outro rumo ou passou por ali antes de conhecer a pessoa.
- [ ] No computador e em viewport móvel, seguir para a atividade, reabrir o caderno e concluir a digitação. Registrar separadamente testes em aparelho físico e com estreantes quando houver acesso.
- [ ] Rodar lint de produção e suíte, conferir as mudanças na main local e atualizar aqui com evidências e limites.

