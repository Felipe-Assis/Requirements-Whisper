# E8 — sentinelas e fixture do catálogo, somente passo 2

Data: 2026-11-15. Task `task_5d7eb7a56345`. Código: `4f2ec95`.

Checkpoint `checkpoint-sol-sentinelas-20261115` em `7817d66`. A árvore estava limpa; `git merge --no-edit main` incorporou `4947797` e produziu a base local `21a9c54523d1dc264df027d5c65806ad85166ed4`. A auditoria original de `47d37af` permanece intacta no commit `7817d66`. Nenhum merge desta branch na main, push ou integração direta de Sonnet foi feito.

## Escopo implementado

Três arquivos de código/configuração, conforme autorização:

- `tools/check_catalog_preservation.py`: caminhos com placeholders de formatação `{...}` ou `%s`/`%02d` e variantes convencionais não são classificados como arquivos literais existentes. Não resolve expressões, não executa Ren'Py e não inventa nomes concretos. Um caminho literal com percentagem sem especificador, como `100%.png`, continua sendo conferido.
- `docs/catalogo/preservation-contract.json`: mudou somente `patterns` de `contacts.flags`. As atribuições de `_contato` e `_disponivel` precisam usar seus donos reais; as duas guardas também precisam ser linhas efetivas. Getter/helper solto em variável ignorada ou guarda antiga deixada em comentário não satisfaz a sentinela. A exigência de `Call("chat_amigo")` permanece.
- `tools/test_catalog_preservation.py`: a fixture passou a ser um contrato sintético canônico, com fontes mínimas, dois assets de bytes sintéticos, par original/revisado, evidência e arquivamento próprios. Usa as regras relevantes do produto para testar o checker, sem depender de arte/revisões ainda pendentes na main. Não copia o catálogo corrente nem recalcula seus hashes como baseline de teste.

Os testes de fixture tratam de existência e integridade estática; seus bytes de mídia não são demonstração de imagem válida ou qualidade de arte. A validação dos 15 PNGs reais de emotes continua separada e foi executada nesta rodada.

## Regressões e resultados

### RED antes da correção

Depois de preparar somente a fixture e os cobridores, `python -m unittest tools.test_catalog_preservation` executou 21 casos, com quatro falhas esperadas: os três casos de baseline/revisão encontraram a sentinela antiga de contatos, e o caso de templates recebeu quatro falsas ausências (`{}`, `{tipo}`, `%s`, `%02d`). [Saída compartilhada: `e8-catalogo-sentinelas-red.txt`.]

O teste de revisão explícita agora altera uma fonte sintética, exige `REVIEW`, registra sua revisão somente na fixture e exige ausência de findings, preservando o manifesto histórico sintético. O teste de alteração posterior exige novamente `REVIEW`. Nenhum desses passos toca o contrato real.

Uma segunda regressão mostrou dois bypasses que os padrões antigos de guarda aceitavam: `if True: # if _contato:` e `if True: # if _disponivel:`. Ambos falharam no teste negativo antes de ancorar as guardas em linhas efetivas. [Saída: `e8-catalogo-sentinelas-red-guardas.txt`.]

O caso negativo final cobre nove variantes: helper substituído por `True`, helper chamado mas ignorado, contato conhecido substituído por `True`, getter chamado mas ignorado, cada guarda removida ou deixada em comentário e `Call` trocado por `Jump`. O caminho literal ausente vizinho e o literal `100%.png` continuam produzindo `source.reference_missing` mesmo com os templates ao lado.

### GREEN e checker real

Pasta exclusiva de execução: `X:/dev-tmp/Requirements-Whisper/sol-e8-sentinelas-20261115a`. Python 3.10.5 do ambiente existente. `RW_CATALOG_TEST_DIR=<execução>/fixtures`, `PYTHONIOENCODING=utf-8`; stdout/stderr capturados pelo subprocesso, com seu código de saída preservado.

```text
python -m unittest tools.test_catalog_preservation tools.test_chat_roteiro tools.test_emotes.EmoteRegistryTests.test_catalog_has_reviewed_art_with_alpha_and_anchor_canvas
```

**Saída 0: 41 testes passaram**, sendo 21 de preservação, 19 de chat roteirizado e um caso com os 15 PNGs reais dos emotes. O módulo de chat cobre contato indisponível, presença em agenda real de Saúde/Startup, flag antiga de save, mudança de local e bloqueio de presença dinâmica. As sentinelas continuam sendo checagens estáticas; não interpretam arbitrariamente o fluxo do helper. Não houve alteração em `test_chat_roteiro.py` ou no runtime.

```text
python tools/check_catalog_preservation.py --repo . --report <execução>/checker-before.json
python tools/check_catalog_preservation.py --repo . --report <execução>/checker-after.json
```

| Momento | Saída | Resultado |
| --- | ---: | --- |
| Antes das duas correções | 1 | FAIL, 544 verificações, dois erros e 30 ocorrências de revisão |
| Depois | 2 | **REVIEW, 543 verificações, zero erros e as mesmas 30 ocorrências de revisão** |

A verificação adicional comparou integralmente os findings de revisão de antes/depois: paths, códigos, mensagens e severidades são iguais. Não houve conversão de drift para PASS, nem filtragem dos arquivos não reconciliados. A contagem caiu uma verificação porque o template deixou de ser tratado como um arquivo literal; a regra de contatos continua sendo conferida.

Também comparei os JSONs do contrato antes/depois: ao repor somente `patterns` de `contacts.flags`, o documento volta a ser integralmente igual. Portanto baseline, hashes originais/revisados de fontes/assets/documentos, `previous_reviews`, justificativas, evidências e referências arquivadas não mudaram. A árvore Git confirma ausência de alterações em `game/`, manifestos históricos, índices e matrizes geradas. `git diff --check 21a9c54 HEAD` passou.

Nenhuma suíte global, geração de índice, SDK/lint do jogo, rede, backend, Docker, navegador, captura, audição ou save real foi executado. Este lote altera ferramentas estáticas e seus testes, sem arquivos `.rpy`.

## Evidências para revisão independente

No diretório compartilhado `X:/dev-tmp/Requirements-Whisper/evolucao-jogabilidade-20261114-coordenacao/`:

- `e8-catalogo-sentinelas-red.txt` e `e8-catalogo-sentinelas-red-guardas.txt`: falhas esperadas de TDD.
- `e8-catalogo-sentinelas-tests.txt`: saída completa dos 41 testes finais.
- `e8-catalogo-sentinelas-checker-before.json`, `e8-catalogo-sentinelas-checker-after.json` e `e8-catalogo-sentinelas-checker-after.txt`: resultado real, incluindo todas as revisões pendentes.
- `e8-catalogo-sentinelas-preservacao.json`: confirmação da diferença restrita no contrato e dos 30 findings preservados.
- `e8-catalogo-sentinelas-diff.patch`: diff dos três arquivos contra `21a9c54`.
- `e8-catalogo-sentinelas-fixtures.json` e `e8-catalogo-sentinelas-limpeza.json`: cleanup e retenção.

## Limites e passos não autorizados

O checker permanece REVIEW. O passo 3 não foi executado: nenhum hash recebeu aceite por esta correção, nem os quatro arquivos com parecer anterior favorável. A coordenação informou e o parecer `e8-fontes-protegidas-review-report.md` confirma que a mentoria Saúde está reprovada pela oferta de contato de Sônia após afastamento para o corredor. A fonte precisa de correção por Sonnet, teste de cena e nova revisão; o hash `95fd…` anterior não deve ser aceito após o fix. O parecer favorável estático das 16 artes também não substitui o ensaio de cena pendente.

O passo 5 não foi executado: índices e provas antigas continuam como estavam. Não rehashar capturas/provas anteriores nem gerar o catálogo antes do fechamento das fontes de Sonnet/Terra. A revisão independente deste lote deve examinar somente o diff autorizado a partir de `21a9c54`.

## Limpeza

Cada caso registrou `TemporaryDirectory.cleanup` antes de escrever a fixture. As fixtures foram removidas pelo cleanup normal do unittest, inclusive nas execuções RED; o diretório exclusivo de fixtures não existe ao final. Não houve hardlink, cópia de assets reais ou ambiente grande.

Os logs e JSONs pequenos da execução, 125.912 bytes no inventário de retenção, ficam para a coordenação revisar no fechamento E8, junto às cópias solicitadas no diretório compartilhado. Não toquei pastas bloqueadas anteriores nem tentei contornar limpeza. Branch, checkpoint e worktree permanecem para integração/limpeza pela coordenação.
