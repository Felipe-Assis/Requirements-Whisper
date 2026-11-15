# Celular, reações, dias e garrafa

Complemento aprovado pelo autor em 15/11/2026. Capturas em `2026-11-15-feedback-celular-reacoes/`.

- [x] Registrar feedback e preservar quatro capturas.
- [x] Investigar notificações de amizade repetidas e avisos de mensagem recebida. `6a408f7` e evidências `16cc89e` integrados: reprodução demonstrou fila NoRollback retendo aviso abandonado, sem ganho real duplicado. Limpeza visual no rollback preserva dois ganhos legítimos. Entrada visual/sonora antes da mensagem em 28 pontos de 20 cenas; st03 aguarda integração da frente de continuidade.
- [x] Concluir integração de continuidade e impedir avisos sobre o título do resumo, preservando a fila. `c982a3b` integrado; ensaio conjunto final sobre `6437eb1` passou 12 casos/58 asserções e lint. Árvore game idêntica à main na incorporação das evidências `883d967`; fila e local antigo ocultos no resumo, avisos retomados após Continuar e rollback sem duplicação. Worktree/branch `celular-feedback-fix` removidos após conferir integração, árvore limpa e ausência de saves/reparse points.
- [x] Acrescentar cerca de um segundo de “digitando…” no chat roteirizado, com histórico maior e menor espaço vazio nas opções. Resposta pendente por contato preservada em save/load; histórico ganhou 90px, opções limitam altura sem reservar espaço vazio. 67 testes Python passaram novamente na main. SDK registrou 64 casos distintos aprovados em rodadas/retestes documentados, com falhas iniciais preservadas; transporte remoto real e escuta humana não foram exercitados.
- [x] Ampliar curadoria de emotes, variedade e presença; conferir âncoras sobre a cabeça com sprites e câmera reais. De 41 para 79 momentos nas três rotas, mantendo os 15 tipos. Commits `c9f2816`, `68277ea` e evidências `858ed68` integrados. Seis capturas novas conferidas pela coordenação; sete testes Python de emotes e personagens passaram na main. Os logs do SDK registram 27 casos/120 verificações de emotes e oito casos/16 verificações da nova curadoria. Timeout anterior não reproduzido, causa desconhecida e preservada como ressalva; não representa reprovação nas execuções finais.
- [x] Tornar mudanças de dia explícitas e reconhecíveis nas passagens datadas auditadas. Frente `82e6c69` integrada até `3037d47`: cartões com dia, semana, horário e cenário da próxima cena nas três rotas, respeitando movimento/skip. Roteiro Saúde sem dia definido mantém lacunas explícitas em vez de inventar uma data; tabela completa no relatório de continuidade. Mudanças dentro de toda cena da campanha não foram ensaiadas exaustivamente.
- [x] Gerar sprite de garrafa vazia e usar conforme quantidade real de água. `a2d8c80` integrado na main: painel, miniatura e hover consultam `garrafinha_cheia`. A mecânica existente é binária, sem nível parcial. Captura vazia conferida; logs/capturas antes, depois e reabastecimento preservados no relatório de arte.
- [x] Registrar aprovação da proposta 2 de Edson.
- [x] Gerar poses e retratos de Edson conforme proposta aprovada, revisar e integrar. Sete PNGs em `a2d8c80`; 16 testes Python repetidos na main passaram. SDK isolado reportou 42 casos/68 asserções de personagens e 12 casos/67 asserções de objetos, com logs permanentes. As amostras não representam revisão de todos os enquadramentos da campanha.

Limpeza: worktree `otavio-barba-cheia` e branch removidos pelo Orca após conferir árvore limpa, commits integrados e ausência de saves/reparse points. Fontes originais imagegen permanecem na biblioteca. Nenhum Docker usado.

Emotes: worktree limpo, commits integrados e ausência de saves/reparse points conferidos antes da remoção pelo Orca. Temporário `X:/dev-tmp/requirements-whisper/emotes-curadoria-worker-20261115` preservado porque a revisão automática bloqueou a exclusão; não houve contorno. Responsável: coordenação; revisão no fechamento. Capturas/logs úteis estão no Git, em `docs/arte/emotes-curadoria-20261115/`.

## Comportamento esperado

Mensagem roteirizada de personagem remoto deve ter sinal breve do celular antes da fala, com som e vibração visual coerentes e respeitando preferências. Avisos de amizade devem corresponder a ganhos reais: investigar antes de deduplicar; a captura mostra duas entradas iguais com total 2/10. A digitação local não deve bloquear indefinidamente, vazar resposta para outro contato nem conceder pontos duplicados após fechar, carregar ou retornar no histórico. Preservar o backend remoto e seu tratamento assíncrono.

Emotes podem combinar sinais, faces estilizadas e balões de pensamento. `!`, `?` e `...` continuam válidos e são exemplos, sem limitar a iconografia. Ampliar reações com intenção narrativa, sem inferência cega por pontuação. Conferir densidade por rota e âncoras nos enquadramentos mais comuns; não confundir silêncio visual com falta de emoção em toda fala.

A garrafa permanece na mochila quando vazia, mas sua imagem deve mostrar ausência de água. Reabastecer restaura o sprite correspondente; estado parcial também deve ser coerente com a barra.

Edson aprovado conforme `../reviews/2026-11-15-feedback-paralelo-startup/proposta-npcs-02.png`: aparência perto de 35 anos, pele um pouco mais escura, olhos/sobrancelhas maduros, hairline mais baixa e camiseta sob colete. Otávio segue a primeira proposta aprovada, com barba cheia. Não alterar Joseph.
