# E8 — auditoria preparatória do catálogo

Data: 2026-11-15. Task `task_8ebdbef98e4c`. **Auditoria somente leitura; não é aceite de fontes ou de arte.**

Base efetivamente lida: `47d37af`. A branch estava limpa em `6905d7b`; `git merge --no-edit main` fez fast-forward até essa base, incorporando a integração do fixture de Preferências e o audiovisual. Nenhuma branch Sonnet/Terra foi integrada por mim. Produção, ferramentas, contrato, assets e índices não foram alterados. O único arquivo permanente desta entrega é este relatório.

## Diagnóstico resumido

`python tools/check_catalog_preservation.py --repo . --report <execução>/check-preservacao.json` retorna **FAIL, saída 1: 544 verificações, dois erros e 30 ocorrências de revisão**. “30 fontes pendentes” não descreve o resultado atual:

| Código | Ocorrências | Significado |
| --- | ---: | --- |
| `source.review_drift` | 8 | Cinco fontes `.rpy` e três PNGs já possuem revisão, mas seus bytes atuais não correspondem ao par registrado. O nome do código também é usado para assets revisados. |
| `asset.drift` | 13 | Outros treze PNGs protegidos foram substituídos sem par de revisão corrente registrado. |
| `manifest.reference_drift` | 9 | Nove desses treze PNGs também são citados pelo manifesto histórico. São alertas duplicados de caminho, não nove substituições adicionais. |
| `source.reference_missing` | 1 erro | O extrator interpreta `images/evolucao/jogabilidade/emotes/{}.png` como caminho literal. |
| `contacts.flags` | 1 erro | A sentinela procura o getter antigo de disponibilidade diretamente no tile, que agora usa `chat_contato_disponivel(cid)`. |

As 30 ocorrências de revisão representam **21 arquivos distintos: cinco fontes e 16 PNGs**. Somados os caminhos dos dois erros, são 23 caminhos no relatório. O contrato acompanha 37 fontes e tem 13 revisões de fonte e 28 de asset; não fixa um hash corrente para cada `.rpy`. Comparando o conteúdo das 37 fontes com o último commit que alterou o contrato (`ff3b687`), há 15 fontes diferentes. Dez delas não têm `source.review_drift`; isso não demonstra que suas mudanças funcionais tenham sido aprovadas pelo verificador.

### Os três testes solicitados

Solicitei somente:

```text
tools.test_catalog_preservation.CatalogPreservationTests.test_baseline_passes
tools.test_catalog_preservation.CatalogPreservationTests.test_future_source_change_still_requires_review
tools.test_catalog_preservation.CatalogPreservationTests.test_reviewed_source_pair_passes_without_rewriting_history
```

Na main atual eles **não chegam às asserções**: `setUpClass` chama o mesmo extrator e tenta copiar `emotes/{}.png`, produzindo `FileNotFoundError`, zero testes executados e um erro de setup. Não criei um PNG fictício, não filtrei o resultado do checker e não alterei a fixture para obter um resultado aparente.

Mesmo após corrigir esse setup, os testes de baseline e do par revisado continuarão vermelhos enquanto existirem os desvios não aceitos: ambos exigem `findings == []`, e a fixture copia o contrato e as fontes reais. O teste de drift futuro exige `REVIEW`; os dois erros reais atuais tornam o resultado `FAIL`, que tem precedência sobre revisão. A causa das falhas anteriores era a dependência da fixture em um checkout já reconciliado; o extrator passou a bloquear o setup antes delas após a integração audiovisual. Não reexecutei uma base antiga nesta tarefa.

O runner `testes-direcionados.py` usa `unittest` e redireciona somente o construtor do caminho fixo de temporários do módulo de testes para `<execução>/fixtures`; o checker e suas fontes não são substituídos. Cleanup do próprio unittest executou após o erro, e essa pasta exclusiva deixou de existir. Não utilizou o diretório compartilhado `atlas-original/preservation-tests` nem saves reais.

Comando executado: `python X:/dev-tmp/Requirements-Whisper/sol-e8-catalogo-20261115a/testes-direcionados.py`, saída 1. A evidência compartilhada com prefixo permite repetir o mesmo runner a partir da raiz do checkout. Os comandos `build_full_catalog.py --check` e `check_locality_catalog.py` descritos abaixo também foram executados somente em leitura, ambos com saída 1. Não houve suíte global.

## Revisões das cinco fontes

Hashes abaixo são prefixos SHA-256 dos **bytes físicos**, como exige o checker; os hashes completos, base histórica `d6b9403`, estado em `ff3b687`, pares de revisão e commits encontrados estão na evidência JSON. Não usar hash de texto normalizado do gerador integral para preencher esse contrato.

| Fonte | Original do contrato | Revisao anterior | Atual | Base encontrada da revisao | Dono proposto |
| --- | --- | --- | --- | --- | --- |
| `game/data/friends_data.rpy` | `4d68643bc4fc` | `8eba19bc00b5` | `1c36924634f2` | 162a33d (CRLF) | Sonnet/coordenacao |
| `game/data/mapa_cidade.rpy` | `1b7a84c59f84` | `97acf1bf767f` | `7b33c7aa1fb1` | 162a33d (CRLF) | Terra |
| `game/logic/intermissao.rpy` | `a4fdddee212a` | `4d108b5bca19` | `a168ad5fa777` | snapshot; sem blob localizado | Terra + Opus + Sonnet |
| `game/story/intermissoes/saude/mentoria_encontros.rpy` | `94a549bb587e` | `e55e21389cbc` | `95fd1da9c985` | cb9d801 (CRLF) | Sonnet |
| `game/story/intermissoes/startup/mentoria.rpy` | `f200dc6000f4` | `adc287353559` | `dff48b47552b` | cb9d801 (CRLF) | Sonnet |

- **`friends_data.rpy`:** contra `162a33d`, só comentários foram trocados para descrever chat roteirizado e dados de compatibilidade. Os valores não mudaram nessa fonte. Revisão documental de Sonnet/coordenação basta para esse arquivo; os efeitos do chat estão em outros arquivos e exigem sua revisão própria.
- **`mapa_cidade.rpy`:** os quatro limites de `MAPA_TEMPO_TRANSICAO` passaram de 1,0–2,0 s a 2,5 s. É alteração real da apresentação/tempo de trajeto, de Terra; conferir transições desligadas, avanço, interrupção e cobrança única contra o lote final.
- **`intermissao.rpy`:** inclui encontros de convivência, bloqueio de presença, marcador de retorno já apresentado, seleção idempotente de arte de ônibus/metrô e devolução de música ao dono de áudio. Revisão conjunta Terra/Opus, com Sonnet para convivência. O hash revisado corrente consta no snapshot referenciado, mas não encontrei um blob correspondente no histórico alcançável por `HEAD`, nem ao materializar CRLF; não inventei um commit de base. Comparação funcional foi feita contra `ff3b687`, explicitamente diferente de afirmar que esse blob é o hash revisado.
- **Duas mentorias:** contra `cb9d801`, acrescentam chamadas `convivencia_trocar_contato` em pontos de encontro, sem remover as falas. Passam a liberar contato após encontros elegíveis. Sonnet/coordenação deve conferir consentimento, presença local, repetição, retorno e save/load antes do novo registro de revisão.

O baseline global do contrato é `d6b9403b341b700b5cc899c1b53a4928ea640cfa`. Os hashes originais são históricos e devem permanecer; a revisão anterior não deve ser apagada ao apontar para o arquivo atual.

## Assets: procedência encontrada, aceite ainda separado

Quinze dos 16 PNGs têm seu hash atual em `docs/arte/convivencia-2026-11-14/procedencia.json` e `verificacao-estrutural.json`, commit de substituição `89fe81c`. O retrato de Rafa (`amigo/portrait.png`) é de `6b76f1d`, com hash atual em `docs/arte/retratos-contatos-2026-11-14/inventario-final.json` e `lote-a/procedencia.json`. Os documentos desses lotes relatam produção, prompts, QA visual e preservação dos originais no Git. Eu conferi correspondência textual dos hashes e o histórico; **não inspecionei as imagens nem revalidei sua aprovação visual**.

Os três PNGs de `co_supervisora` já têm revisão anterior de `dd59dc3` no contrato; os outros treze precisam de novas entradas ou encaminhamento explícito equivalente. Os quatro figurinos não aparecem entre os nove alertas duplicados do manifesto, mas continuam protegidos por `assets`. Todos precisam de revisão de arte/procedência pela coordenação responsável por esses lotes anteriores, não da simples execução de um gerador.

| PNG | Base protegida | Revisao anterior | Atual | Alertas |
| --- | --- | --- | --- | --- |
| `game/images/characters/amigo/base.png` | `382553345869` | - | `c059c44d42db` | A/M |
| `game/images/characters/amigo/portrait.png` | `1f91edb63201` | - | `d22d1af1e70d` | A/M |
| `game/images/characters/co_qualidade/neutral.png` | `9449efe9da51` | - | `7a877fc84ed9` | A/M |
| `game/images/characters/co_qualidade/portrait.png` | `fb4a2fa03b47` | - | `8340e09c17ce` | A/M |
| `game/images/characters/co_qualidade/serious.png` | `0ea1d7dab4ab` | - | `5486856b7c67` | A/M |
| `game/images/characters/co_qualidade/thinking.png` | `9037aefd9212` | - | `f9cc405117ce` | A/M |
| `game/images/characters/co_supervisora/neutral.png` | `b96f3e565398` | `123491b09633` | `5d54ea809b40` | R |
| `game/images/characters/co_supervisora/portrait.png` | `dcbd4f080452` | `b1d7067985e6` | `75090aa41297` | R |
| `game/images/characters/co_supervisora/thinking.png` | `1bf650b141e0` | `6baf2540d6a6` | `25bc732b2af9` | R |
| `game/images/characters/st_ceo/neutral.png` | `7bc2d586d773` | - | `9bdb73b375ac` | A/M |
| `game/images/characters/st_ceo/portrait.png` | `9beafc61370b` | - | `cb11e74c62b9` | A/M |
| `game/images/characters/st_ceo/thinking.png` | `3e1390f9ce99` | - | `ea2d4c5b1064` | A/M |
| `game/images/evolucao/figurinos/co_qualidade_retorno.png` | `a670310a6422` | - | `bd2b5f2f8664` | A |
| `game/images/evolucao/figurinos/co_supervisora_retorno.png` | `a19294ea2e98` | - | `5bfbf20415b2` | A |
| `game/images/evolucao/figurinos/npc_roommate_retorno.png` | `41fb72e1ffcf` | - | `8f693941c3fc` | A |
| `game/images/evolucao/figurinos/st_ceo_retorno.png` | `74c6041d459d` | - | `3496e23301ed` | A |

Legenda: `R` = par de revisão anterior divergente; `A` = `asset.drift`; `M` = também há `manifest.reference_drift`. Coluna “base protegida” mantém o original do contrato; “revisão anterior” se aplica aos três pares existentes. Hashes completos e documentos que contêm os valores estão no JSON compartilhado.

## Duas sentinelas precisam acompanhar o contrato real

### Contatos — forma antiga de implementação

Só um dos cinco padrões de `contacts.flags` falha: `getattr(store, "disponivel_" + cid)` dentro de `screen contact_tile`. Conhecimento do contato, `if _contato`, `if _disponivel` e `Call("chat_amigo")` continuam presentes. O tile passou a chamar `chat_contato_disponivel` em `game/logic/chat_roteiro.rpy`.

O helper recusa a flag falsa e também pessoas presentes em favores/encontros no local atual, inclusive após restauração de save. Portanto aceitar qualquer contato ou remover a proteção para satisfazer a expressão antiga seria regressão. O contrato deve reconhecer esse dono de disponibilidade, mantendo a exigência de contato conhecido e retorno por `Call`. A alteração da sentinela precisa de caso negativo e dos cobridores reais já existentes em `tools/test_chat_roteiro.py`, especialmente presença com flag antiga e participantes das mentorias. Esta auditoria apenas leu esses testes; não os executou.

### Emotes — template não é nome de arquivo

`VN_EMOTE_ARTE` é `"images/evolucao/jogabilidade/emotes/{}.png"`, consumido por `.format(tipo)` em `vn_emote_desenho` e `vn_emote_icone`. As 15 chaves de `game/data/emotes.json` têm seus 15 PNGs concretos presentes. O helper `_source_file_references` afirma cobrir caminhos literais e excluir nomes montados em runtime, mas sua regex captura o template como arquivo.

Menor correção proposta ao owner do checker: distinguir strings de caminho concretas de templates não resolvidos, sem desativar `source.reference_missing` e sem criar `{}` no disco. Manter o teste negativo de caminho literal ausente; acrescentar template com `.format` e um caminho concreto vizinho ausente. Os 15 emotes concretos devem continuar cobertos pelo manifesto/teste de Opus (`tools/test_emotes.py`). Se quiser expandir o checker para resolver esses templates, isso exige um contrato explícito adicional; não é necessário para corrigir esta falsa interpretação literal.

## Índices derivados e evidência de execução são camadas diferentes

- `python tools/build_full_catalog.py --check`: saída 1, inventário desatualizado. A comparação somente em memória de `build_data` mostra **1.895 → 2.011 mídias: 116 entradas novas, zero remoções e zero hashes alterados nas entradas comuns**. São 82 WAVs, 12 OGGs e 22 PNGs. O índice já contém os PNGs de convivência/retratos; a preservação histórica continua pendente apesar disso. O `sourceRevision` armazenado é `6b76f1d`; o calculado nesta base é `c442b54`. Esse campo é o último commit sob `game/`, inclusive testes, e não substitui `sourceDigest`.
- `python tools/check_locality_catalog.py`: saída 1, **88 “Hash mudou”** em `docs/arte/catalogo-final-elenco-copa-2026-11-13/matriz-uso.json`. Esses hashes são o inventário corrente de localidades, diferente da referência histórica congelada. O gerador correspondente é `tools/build_locality_catalog.py`; escreve a matriz JSON/Markdown e `docs/catalogo/localidades-data.js`.
- `tools/catalog_occurrences.py::verified_evidence` exige o mesmo hash de asset, fontes, teste e capturas. Regenerar a matriz pode corretamente rebaixar uma execução antiga a referência estática. **Não trocar hashes de provas antigas para manter `execucao_confirmada`.** Se o nível de confirmação for requisito, repetir o teste/captura pertinente e acrescentar prova nova, preservando a antiga.
- `docs/catalogo/visual-manifest.json` e `map-manifest.json` continuam com os hashes históricos esperados pelo contrato. `data.js` é o espelho histórico e também não deve ser regenerado para retratar o runtime atual. `timeline-data.js` e o texto de `integral.html`, `navegacao.html`, `sidequests.html` são índices/interpretação editoriais, não produtos automaticamente atualizados pelos dois geradores.

## Matriz de donos das 15 fontes diferentes desde o último contrato

O dono indicado é uma proposta de encaminhamento por responsabilidade funcional; coordenação confirma quando houver arquivo compartilhado. “Sem alerta de hash” é limitação do checker, não aceite.

| Fonte | Atual SHA | Ultimo commit | Dono proposto | Mudanca a revisar |
| --- | --- | --- | --- | --- |
| `game/data/friends_data.rpy` | `1c36924634f2` | `32933da` | Sonnet/coordenacao | Comentarios descrevem o chat local; valores preservados. **Alerta de hash.** |
| `game/data/mapa_cidade.rpy` | `7b33c7aa1fb1` | `bfbb804` | Terra | Duracao e protecao da transicao de trajeto. **Alerta de hash.** |
| `game/logic/chat_contexto.rpy` | `e56a089aaa83` | `32933da` | Sonnet | Contexto de conversa e reencontros. Sem alerta de hash. |
| `game/logic/intermissao.rpy` | `a168ad5fa777` | `9d662c3` | Terra + Opus + Sonnet | Retornos, convivio, variantes de arte e dono de audio. **Alerta de hash.** |
| `game/logic/learning.rpy` | `0a7db1f55f51` | `d8d8238` | Sol | Apoio, autonomia, adequacao e submissao explicita. Sem alerta de hash. |
| `game/python/chat_backend.rpy` | `bf14fac0468c` | `32933da` | Sonnet | Chat local e rede opt-in; retorno de estado. Sem alerta de hash. |
| `game/scripts/mechanics/chat_screen.rpy` | `e5cd8f6ad52f` | `6b76f1d` | Sonnet | Fluxo de conversa e retratos. Sem alerta de hash. |
| `game/scripts/mechanics/contacts_screen.rpy` | `3d9f72b1087d` | `6b76f1d` | Sonnet | Conhecimento, disponibilidade via helper e Call. Sem alerta de hash. |
| `game/scripts/mechanics/intermissao_fluxo.rpy` | `7d087a91cec4` | `9d662c3` | Terra + Opus | Apresentacao do trajeto e feedback de retorno. Sem alerta de hash. |
| `game/scripts/mechanics/inventory_screen.rpy` | `aab69fd3e8a1` | `b5a28d9` | Sonnet + Opus | Tocador de recompensa na Mochila. Sem alerta de hash. |
| `game/scripts/mechanics/mapa_screen.rpy` | `45d1c2d99869` | `9d662c3` | Terra | Foco, trajetos e interrupcao segura. Sem alerta de hash. |
| `game/scripts/mechanics/reacoes_visuais.rpy` | `6f17b26df54e` | `e6d4b95` | Opus | Emotes, modais, cabecas e camera. Sem alerta de hash. |
| `game/story/intermissoes/saude/mentoria_encontros.rpy` | `95fd1da9c985` | `32933da` | Sonnet | Liberacao de contatos em encontros elegiveis. **Alerta de hash.** |
| `game/story/intermissoes/startup/mentoria.rpy` | `dff48b47552b` | `32933da` | Sonnet | Liberacao de contatos em encontros elegiveis. **Alerta de hash.** |
| `game/story/rota_startup/estado_startup.rpy` | `93a13cd69806` | `420e947` | Sol + Terra | Autonomia da conquista e marcador de retorno. Sem alerta de hash. |

O inventário completo das 37 fontes, inclusive as 22 sem diferença de conteúdo desde `ff3b687`, está no JSON. Arquivos novos/fora de `source_files`, como o guia futuro, não entram automaticamente na garantia histórica; não recomendo expandir todos os hashes só para tratar os alertas existentes.

## Procedimento mínimo proposto, sujeito à autorização da coordenação

1. **Fixar a revisão final após Sonnet/Terra.** Integrar os lotes pelos donos, exigir árvore limpa e anotar HEAD. Reexecutar o checker e recalcular a matriz. Não aplicar os hashes desta auditoria se o arquivo final mudar. Guardar os hashes de `visual-manifest.json`, `map-manifest.json`, `data.js` e do contrato antes da edição.
2. **Corrigir apenas compatibilidade das sentinelas/fixture.** Autorizar lote separado em `tools/check_catalog_preservation.py`, `tools/test_catalog_preservation.py` e na regra de contatos de `preservation-contract.json`. Reconhecer o helper de disponibilidade e excluir templates não resolvidos da lista literal, com regressões negativas. Nenhum hash de fonte/asset é aprovado nesse passo. Repetir os três testes; os alertas de revisão restantes devem continuar visíveis.
3. **Revisar/registrar os cinco pares de fonte e os 16 PNGs.** Reutilizar a evidência existente somente se a coordenação confirmar que cobre os bytes finais. Para cada par alterado: copiar a entrada atual para `previous_reviews`, incluindo justificativa, documento e evidências; conservar `original_sha256`; registrar novo `reviewed_sha256` só depois do aceite específico. Para os treze PNGs sem par: adicionar `reviewed_asset_changes` cujo original seja exatamente `assets[path]`/manifesto histórico, com documento e proveniência aceitos. Preservar os registros anteriores e os originais. Não reescrever `baseline_commit`, hashes históricos, arquivos arquivados ou seus manifestos.
4. **Atenção a evidências vinculadas:** `intermissao.rpy` e as duas mentorias têm `evidence` cujo hash e texto precisam conter o novo `reviewed_sha256`. Apontar para a evidência antiga após atualizar só esse campo gera `contract.review_invalid`. Conservar a prova anterior em `previous_reviews` e acrescentar prova/revisão nova. **Este relatório/matriz não pode ser promovido a aceite pelo fato de conter hashes atuais.**
5. **Regenerar somente os índices correntes, depois do congelamento de fontes.** Comandos abaixo. Revisar diff de inventário, roteiros, documentos e estados de ocorrência; confirmar que os hashes históricos continuam intactos. Atualização editorial de timeline/HTML só quando a mudança funcional de janela, custo, roteiro ou consequência exigir, com dono e revisão próprios.
6. **Verificar e devolver para revisão independente.** Checker deve ficar PASS por reconciliação real e sentinelas corretas; não por atualizar a baseline da fixture. Conferir testes direcionados, índices e `git diff --check`. Lint e percursos/saves de cada lote continuam pertencendo à validação dos donos; o catálogo não os certifica.

Comandos reais disponíveis para esse futuro lote autorizado, a partir da raiz:

```text
git status --porcelain
git rev-parse HEAD
python tools/check_catalog_preservation.py --repo . --report X:/dev-tmp/Requirements-Whisper/<execucao>/preservacao-antes.json
python -m unittest tools.test_catalog_preservation
python tools/check_catalog_preservation.py --repo . --report X:/dev-tmp/Requirements-Whisper/<execucao>/preservacao-depois.json
python tools/build_full_catalog.py
python tools/build_full_catalog.py --check
python tools/build_locality_catalog.py
python tools/check_locality_catalog.py
python -m unittest tools.test_catalog_occurrences tools.test_full_catalog
git diff --exit-code <HEAD-congelado> -- docs/catalogo/visual-manifest.json docs/catalogo/map-manifest.json docs/catalogo/data.js
git diff --check <HEAD-congelado>
```

Os testes de catálogo usam raízes temporárias fixas em seus runners existentes; isolar esses diretórios no X: como neste ensaio e registrar cleanup antes de rodar. Esses comandos são proposta, **não foram executados em modo de escrita nesta auditoria**. Se uma checagem falhar, registrar sua causa; não atualizar prova/contrato para forçar aprovação.

## Evidências, execução e limpeza

Execução exclusiva: `X:/dev-tmp/Requirements-Whisper/sol-e8-catalogo-20261115a`. Evidências pequenas copiadas para o diretório compartilhado de coordenação, com prefixo `e8-catalogo-auditoria-`:

- `check-preservacao.json`: resultado integral e paths dos 32 achados.
- `fontes-assets.json`: hashes completos atuais, originais, revisão anterior, base histórica, commit do contrato, commits encontrados e documentos de procedência; 53 linhas (37 fontes + 16 PNGs).
- `sentinelas.json`: padrões de contatos, template capturado e presença dos 15 arquivos concretos.
- `indices.json`, `integral-check.txt`, `localidades-check.txt`: diferenças dos inventários e saídas sem geração.
- `historicos.json`: hashes dos dois manifestos e do espelho; ambos os manifestos conferem com o contrato.
- `testes.txt` e `testes-direcionados.py`: comando reproduzível e erro de setup real, sem omitir o resultado vermelho.
- `limpeza.json`: estado da pasta e evidências preservadas.

Python dos comandos estáticos: 3.10.5 do ambiente existente; não iniciou SDK, rede, backend, Docker, navegador ou outro worker. Nenhuma captura/inspeção visual, audição, campanha ou save real foi executado. Nenhum arquivo de produção, contrato ou índice foi gravado.

Não toquei resíduos bloqueados de rodadas anteriores. A fixture exclusiva do unittest foi removida pelo cleanup já existente, inclusive após falha de setup. Logs/JSON/runner pequenos desta auditoria são evidência solicitada, com retenção para a coordenação até a revisão E8. Não há ensaio de produção, asset copiado ou ambiente grande a limpar; não é necessária nova tentativa de exclusão bloqueada. Branch e worktree permanecem sob integração/limpeza da coordenação.

**Proposta de autorização:** permitir os passos 2 e 3 somente com os donos/revisões acima e, após finais de Sonnet/Terra, o passo 5 nos quatro arquivos derivados correntes (`integral-data.js`, `localidades-data.js`, `matriz-uso.json` e `matriz-uso.md`). Não autorizar alteração de manifestos históricos, autoaceite de hashes ou alteração de assets. A auditoria está entregue; o catálogo permanece FAIL até o lote autorizado e sua revisão independente.
