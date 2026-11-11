# Entrega 1.7.0-cenas

## Resultado

A evolução foi integrada à base canônica `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`, preservando abertura, mapa, inventário, três rotas e trabalho independente de áudio já presente na main. Esta entrega reúne 17 CGs em 14 momentos, quatro fundos com acabamentos atualizados, os dois looks adicionais de Joice, gestos nas cenas, navegação interna e correções de avisos e catálogo.

Os quatro fundos ativos são consultório dia/noite e quarto manhã/noite. Originais e proveniência estão em `docs/arte/interiores-piloto/`; não houve mudança de arquitetura nem de coordenadas de interação. Os escritórios compartilhados e os novos momentos adicionais de CG permanecem no plano, sem alegação de produção nesta entrega.

## Evidências

- Suíte Python completa: 316 testes executados, sem falhas, um pulado por exigir execução opt-in com arte final. Depois da última correção de limpeza, 42 testes focados passaram, um deles pulado pelo mesmo motivo; o modo com arte final foi executado pelo integrador.
- O primeiro build detectou `init 1000` na instrumentação dos gestos, fora do intervalo aceito. A prioridade foi corrigida para 999, mantendo a ordem posterior a `autopiloto.rpy` pela ordenação dos arquivos. O lint do distribuidor passou e o lint com `RW_GF_MAPA=conversar:0` também passou, conferindo a inicialização da estratégia opcional. Os relatos anteriores de lint não substituem esta conferência do distribuidor.
- SDK Ren'Py 8.5.3: lint limpo; quarto 3, exploração 13, integração de interiores 36, objetos 12, histórias dos favores 13, CGs 10, ganchos 25, percursos finais com CGs 3, capturas de CGs 38 e ponta a ponta 8 casos aprovados. Capturas adicionais dos quatro fundos: 18 casos e 30 asserções aprovados.
- Navegação: 52 casos SDK; avisos e objetos: 10 casos SDK, incluindo pausa e retomada da fila. Cinco hotspots de portas foram mantidos; 13 atalhos genéricos receberam apresentação explícita. Destinos, horários e custos preservados.
- Gestos: inventário de 77 pares personagem/roupa com arquivos usados em jornadas naturais; teste específico e captura confirmam que o positivo do passeio de Joice aparece após a CG. Isso não prova todas as combinações de escolhas.
- Preservação: 515 verificações estáticas aprovadas, com quatro alterações de arte registradas e os originais conferidos por hash. Os 63 arquivos preexistentes do autor continuam com seus hashes intactos.
- Catálogo: gerador corrigido para ordem de inicialização e caminhos declarados dos favores. 44 cartões de elenco, 36 com imagens e oito declarados somente por fala. Testes desktop/celular sem imagens quebradas, erros de console ou rolagem lateral.

## Revisão visual do coordenador

Conferidos os comparativos dos quatro fundos, as pranchas de S4/S6/J3/J5 campus e dos três gestos extras de Joice, a captura do positivo do passeio após a CG, Pingo com localização coerente e os avisos simultâneos com fonte maior. Revisão independente de 11 CGs em `revisao-visual-cgs-saude-joice.md`; seis CGs adicionais têm QA e proveniência de seu produtor. A descrição do decote antigo de J3 como tomara-que-caia foi um falso positivo: o close mostra a mesma ligação ao coração; o refinamento e o histórico foram preservados. A referência narrativa à manga foi corrigida porque o vestido é sem mangas.

As quatro folhas finais do motor estão preservadas em `docs/catalogo/capturas-cenas/`: `consultorio_dia.png`, `consultorio_noite.png`, `quarto_pegar.png` e `quarto_explorar_recompensas.png`. O coordenador conferiu apoios, personagem, coleta, objetos e recompensas nas duas iluminações e com fonte maior. São fixtures com horários e inventário preparados, não novas cenas canônicas nem partidas humanas.

## Limites e pendências futuras

- Não houve teste humano de duração ou diversão nesta rodada. Jornadas automatizadas e capturas não substituem essa avaliação.
- As capturas de histórias têm diferenças documentadas de HUD, relógio, avisos e texto em relação às bases antigas; nenhuma baseline foi atualizada automaticamente.
- As CGs usam transições curtas e acessíveis e mantêm o áudio contextual existente. Não foi produzida uma trilha exclusiva para cada CG.
- O campo `integrado` dos manifestos dos produtores representa o aceite da produção; a aplicação e os testes são registrados separadamente no manifesto de integração e neste relatório.
- Pastas temporárias cuja limpeza foi bloqueada pela revisão automática permanecem identificadas nos manifestos. Não houve nova tentativa por outro método; fontes e referências visuais foram preservadas.
- A limpeza final de `X:/dev-tmp/requirements-whisper/fechamento-visual` também foi bloqueada (`blocked by policy`). Responsável: coordenador desta entrega. Retidos scripts e logs de verificação e a lista explícita do commit; nenhuma nova tentativa. O temporário interno do build já havia sido removido pelo próprio distribuidor.

## Pacote e commits

Commits de implementação na main local: `6b3ded6` (cenas, figurinos e interiores) e `6abab77` (prioridade dos testes). Documentação e inventário final recebem commit posterior. Não há push remoto nesta entrega.

Pacote: `X:/dev-tmp/requirements-whisper/entregas/1.7.0-cenas/TheRequirementsWhisperer-1.7.0-cenas-win.zip`.

SHA-256: `8b1842744fc2903bf989439de3ce50327681f667bc32772fdad2bc027c956b73`.

Executável extraído: `X:/dev-tmp/requirements-whisper/entregas/1.7.0-cenas/TheRequirementsWhisperer-1.7.0-cenas-win/TheRequirementsWhisperer.exe`.

O distribuidor terminou com sucesso. A conferência comparou 2.172 arquivos de `game/` com o checkout: nenhuma diferença. Os únicos arquivos adicionais do motor foram `game/cache/build_info.json` e `game/script_version.txt`. O ZIP foi extraído após verificar que todos os caminhos permanecem dentro da pasta de entrega. Relatório e hash ficam ao lado do pacote (`conferencia.json` e `.sha256`). Os temporários do build foram removidos pelo próprio script; nenhuma imagem, container ou volume Docker foi criado.
