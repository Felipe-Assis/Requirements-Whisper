# Produção do elenco — 14/11/2026

Arte concluída: **84 arquivos ativos substituídos** — 66 sprites, oito retratos, nove CGs e uma fotografia narrativa. Nenhuma identidade antiga permanece nos consumidores inventariados. Todos os caminhos, dimensões e canais anteriores foram preservados.

## Etapas

1. Inventário, hashes anteriores e inspeção das 40 CGs: concluídos.
2. Onze bases geradas e inspecionadas antes das variantes: concluídas.
3. Todas as expressões, roupas alternativas e oito retratos: concluídos.
4. Nove CGs confirmadas e fotografia narrativa de Ademar: concluídas.
5. QA visual, procedência, verificação estrutural e testes: concluídos.
6. Limpeza: arquivos úteis arquivados; exclusões de C: e X: bloqueadas pela política da ferramenta, conforme registro abaixo.

## Direção e revisão

Nina conserva corpo e roupas e agora possui pele retinta mais escura que a fotografia, brincos e cabelo crespo preto grande e muito volumoso. A fotografia serve exclusivamente ao cabelo. A coordenação também inspecionou e confirmou a base de Nina.

Iara tem pele clara; Ademar mantém velhice com rosto simples; Nair mantém velhice, cabelo grisalho cacheado, pele clara, olhos azuis e expressão meiga. Rosângela e Dora têm olhos verdes; Vinícius e Helena, cinza; Ingrid, azuis. Rafa tem cabelo preto solto/despenteado e Ítalo, cachos curtos com laterais baixas. Figurinos, corpo, idade, acessórios e poses dos alvos foram preservados.

As primeiras bases de Ademar e Nair foram rejeitadas por rejuvenescerem os rostos; as segundas preservam a leitura de idosos sem micro-rugas. São 84 gerações aprovadas e duas rejeitadas. A produção usou `image_gen` embutida através do runner Codex autenticado, sem API de imagens nem chave. Sessões são identificadas individualmente; o segundo runner antecipou trinta tarefas e o primeiro confirmou que já existiam, sem geração duplicada dessas tarefas.

As CGs afetadas são `u2`, `c2`, `c3`, `favor_mostra`, `favor_prova`, feira dia/noite e varal dia/noite. A inspeção de todas as 40 CGs confirmou que `t1` está vazio, `j3` mostra apenas Joice, cineclube apenas Celina e jantar apenas Lia/Guto. Não foram criadas CGs adicionais. A fotografia `cine_foto_ademar.png` também tinha o rosto antigo e foi atualizada, conservando papel sépia, cenário, obra e pose.

## Verificações

- 84 PNGs: hashes finais exatos e únicos, todos diferentes dos anteriores; dimensões e canais originais preservados.
- 66 sprites: RGBA 1024×1536, transparência utilizável, pixels opacos suficientes e margem mínima de dois pixels. Normalização com figura de até 1490 px e pés a 22 px da base.
- Oito retratos: geração própria com crop e dimensão originais; prova visual circular em 96 e 144 px.
- Nove CGs: composição, pessoas, objetos, luz e variantes de horário preservadas; canais opacos e dimensões originais.
- Todos os 84 arquivos anteriores foram conferidos contra o commit `597abdb50f3e8cad8f9e8460113688692c06b4ac`: originais preservados no Git.
- Fotografia original de Nina e cópia durável: hashes idênticos; original compartilhado preservado.
- Sintaxe dos dois scripts de produção, 84 IDs únicos e mapeamento exato dos 84 arquivos modificados: conferidos.
- Sete módulos de testes de arte: **32 casos passaram, sem falhas e sem skips**, com `RW_CGS_FINAL=1`.

Os módulos são `tools.test_cgs`, `tools.test_corpos_favores`, `tools.test_avatares_favores`, `tools.test_figurinos`, `tools.test_figurinos_expressoes`, `tools.test_revisao_rayane_italo` e `tools.test_harmonizacao`.

O primeiro teste de Ítalo comparava os PNGs ativos ao snapshot do cabelo antigo de 10/11 e apresentou seis falhas de hash. A coordenação atualizou o teste para validar a cadeia aprovada: hash anterior igual ao manifesto histórico e hash final igual ao PNG atual, preservando as verificações anteriores de referências, declarações, dimensões e alpha. O histórico não foi reescrito. As seis cadeias constam de `supersessoes.json` e do campo `supersede` na procedência. O rerun final está em `verificacao-testes-final.txt` e `verificacao-testes-final.json`.

Esta frente não executou motor/lint durante a edição paralela. A coordenação recebeu o freeze final dos assets antes da sua rodada SDK. Nenhuma lógica, tela, história ou regra foi alterada por esta frente; nenhum stage, commit, branch, worktree ou recurso Docker foi criado por ela. Commit e integração na main pertencem à coordenação.

## Procedência e provas

`procedencia.json` lista exatamente os 84 caminhos ativos, hashes anterior/gerado/final, dimensões, canais e sessões. `referencias-entradas.json` registra as imagens efetivamente fornecidas e seus hashes, com equivalentes atuais das bases. Prompts completos e mapeamentos estão em `sprites-tarefas.json`, `sprites-saidas.json`, `cgs-tarefas.json` e `cgs-saidas.json`.

As quinze folhas em `qa/` cobrem todos os sprites, rostos, retratos, CGs/fotografia e os avatares circulares. `verificacao-estrutural.json` documenta a conferência integral. `referencia-nina.json` e `referencias/nina-cabelo-referencia-usuario.png` preservam a referência durável. `rejeicoes.json` registra as duas tentativas rejeitadas.

## Limpeza e retenções

O plano de limpeza foi registrado antes da primeira geração e preservado em `limpeza-plano.txt`. Após preservar finais, prompts, hashes, sessões, rejeições, testes e provas, as duas exclusões foram bloqueadas pela ferramenta:

- **C:** 86 pastas próprias em `C:/Users/Felipe/.codex/generated_images/<session>/`, somando **135.100.865 bytes**. Todos os caminhos e hashes estão em `limpeza-fontes-geradas.json`.
- **X:** `X:/dev-tmp/requirements-whisper/convivencia-20261114/arte/`, **428 arquivos / 243.917.847 bytes**, mantidos em `limpeza-staging.json`.

Texto disponível da rejeição: `exec_command failed: CreateProcess { message: "Rejected(... rejected: blocked by policy)" }`. A ferramenta não forneceu motivo mais específico. Nenhuma exclusão chegou a iniciar, nenhum alvo foi repetido e não houve tentativa de contorno por outra ferramenta. Responsável pelas sobras: coordenação da entrega; revisão em 14/11/2026. Total preservado por bloqueio: **379.018.712 bytes**. A fotografia original enviada pelo usuário e o histórico normal de sessões Codex permanecem preservados.

Nenhum Docker, worktree ou branch foi criado/removido por esta frente. Espaço livre no fechamento: **C: 99.61 GiB; X: 327.36 GiB**. A arte está pronta para integração; a única pendência desta frente é a limpeza bloqueada.

## Relação exata de arquivos substituídos

- `game/images/cgs/c2.png`
- `game/images/cgs/c3.png`
- `game/images/cgs/favor_feira.png`
- `game/images/cgs/favor_feira_noite.png`
- `game/images/cgs/favor_mostra.png`
- `game/images/cgs/favor_prova.png`
- `game/images/cgs/favor_varal_chuva.png`
- `game/images/cgs/favor_varal_chuva_noite.png`
- `game/images/cgs/u2.png`
- `game/images/characters/amigo/base.png`
- `game/images/characters/co_qualidade/neutral.png`
- `game/images/characters/co_qualidade/portrait.png`
- `game/images/characters/co_qualidade/serious.png`
- `game/images/characters/co_qualidade/thinking.png`
- `game/images/characters/co_supervisora/neutral.png`
- `game/images/characters/co_supervisora/portrait.png`
- `game/images/characters/co_supervisora/thinking.png`
- `game/images/characters/favor_ademar/alternativo_explicando.png`
- `game/images/characters/favor_ademar/alternativo_neutral.png`
- `game/images/characters/favor_ademar/alternativo_reacao.png`
- `game/images/characters/favor_ademar/explicando.png`
- `game/images/characters/favor_ademar/neutral.png`
- `game/images/characters/favor_ademar/portrait.png`
- `game/images/characters/favor_ademar/reacao.png`
- `game/images/characters/favor_dora/alternativo_explicando.png`
- `game/images/characters/favor_dora/alternativo_neutral.png`
- `game/images/characters/favor_dora/alternativo_reacao.png`
- `game/images/characters/favor_dora/explicando.png`
- `game/images/characters/favor_dora/neutral.png`
- `game/images/characters/favor_dora/portrait.png`
- `game/images/characters/favor_dora/reacao.png`
- `game/images/characters/favor_iara/alternativo_explicando.png`
- `game/images/characters/favor_iara/alternativo_neutral.png`
- `game/images/characters/favor_iara/alternativo_reacao.png`
- `game/images/characters/favor_iara/explicando.png`
- `game/images/characters/favor_iara/neutral.png`
- `game/images/characters/favor_iara/portrait.png`
- `game/images/characters/favor_iara/reacao.png`
- `game/images/characters/favor_nair/alternativo_explicando.png`
- `game/images/characters/favor_nair/alternativo_neutral.png`
- `game/images/characters/favor_nair/alternativo_reacao.png`
- `game/images/characters/favor_nair/explicando.png`
- `game/images/characters/favor_nair/neutral.png`
- `game/images/characters/favor_nair/portrait.png`
- `game/images/characters/favor_nair/reacao.png`
- `game/images/characters/favor_nina/alternativo_explicando.png`
- `game/images/characters/favor_nina/alternativo_neutral.png`
- `game/images/characters/favor_nina/alternativo_reacao.png`
- `game/images/characters/favor_nina/explicando.png`
- `game/images/characters/favor_nina/neutral.png`
- `game/images/characters/favor_nina/portrait.png`
- `game/images/characters/favor_nina/reacao.png`
- `game/images/characters/helena/neutral.png`
- `game/images/characters/helena/positive.png`
- `game/images/characters/helena/retorno_neutral.png`
- `game/images/characters/helena/retorno_positive.png`
- `game/images/characters/helena/retorno_thinking.png`
- `game/images/characters/helena/thinking.png`
- `game/images/characters/st_ceo/neutral.png`
- `game/images/characters/st_ceo/portrait.png`
- `game/images/characters/st_ceo/thinking.png`
- `game/images/characters/st_npc_italo/neutral.png`
- `game/images/characters/st_npc_italo/positive.png`
- `game/images/characters/st_npc_italo/retorno_neutral.png`
- `game/images/characters/st_npc_italo/retorno_positive.png`
- `game/images/characters/st_npc_italo/retorno_thinking.png`
- `game/images/characters/st_npc_italo/thinking.png`
- `game/images/evolucao/figurinos/co_qualidade_retorno.png`
- `game/images/evolucao/figurinos/co_qualidade_retorno_positive.png`
- `game/images/evolucao/figurinos/co_qualidade_retorno_thinking.png`
- `game/images/evolucao/figurinos/co_supervisora_base_positive.png`
- `game/images/evolucao/figurinos/co_supervisora_retorno.png`
- `game/images/evolucao/figurinos/co_supervisora_retorno_positive.png`
- `game/images/evolucao/figurinos/co_supervisora_retorno_thinking.png`
- `game/images/evolucao/figurinos/npc_roommate_base_positive.png`
- `game/images/evolucao/figurinos/npc_roommate_base_thinking.png`
- `game/images/evolucao/figurinos/npc_roommate_retorno.png`
- `game/images/evolucao/figurinos/npc_roommate_retorno_positive.png`
- `game/images/evolucao/figurinos/npc_roommate_retorno_thinking.png`
- `game/images/evolucao/figurinos/st_ceo_base_positive.png`
- `game/images/evolucao/figurinos/st_ceo_retorno.png`
- `game/images/evolucao/figurinos/st_ceo_retorno_positive.png`
- `game/images/evolucao/figurinos/st_ceo_retorno_thinking.png`
- `game/images/favores/artefatos/cine_foto_ademar.png`
