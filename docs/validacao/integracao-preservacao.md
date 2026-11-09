# Revisão das fontes e da preservação

Esta revisão mantém os manifestos de `d6b9403b341b700b5cc899c1b53a4928ea640cfa` como referência histórica. `visual-manifest.json`, `map-manifest.json` e `data.js` não foram regenerados para tratar a integração como se fosse o original.

## Critério

O contrato acrescenta `reviewed_source_changes`: cada fonte tem um hash original, um hash revisado, uma justificativa e este documento. A revisão foi feita sobre os diffs; registrar o par não substitui lint, percurso no motor, acessibilidade ou avaliação da arte. Uma mudança posterior que não corresponda a nenhum dos dois hashes continua exigindo revisão e retorna saída 2.

Os hashes originais correspondem aos bytes CRLF do checkout original do autor. Para as cinco fontes abaixo, foi conferido que esses bytes são idênticos ao conteúdo de `git show d6b9403:<caminho>` convertido de LF para CRLF. Em particular, o original de `backgrounds.rpy` corresponde ao hash `5425d8e92f16abf28206dfe4a5e54e3a9829e38ec558decc9204f3f1b0d7039c` já registrado no manifesto visual. Nenhum hash histórico foi reescrito.

## Mudanças examinadas

| Fonte | Mudança e motivo |
|---|---|
| `game/data/backgrounds.rpy` | Os aliases do quarto passam às bases dia/noite com apoios livres para os objetos existentes. O consultório mantém seu alias; a central Farol mantém manhã/tarde, com imagem noturna própria. A sala de vidro Trocado recebe aliases próprios para preservar a sala de reuniões compartilhada. As novas bases usam as dimensões reais 1672×941; os PNGs antigos continuam disponíveis. |
| `game/data/intermissoes_saude.rpy` | O POI `ambulatorio` recebe `bg_noite`, mantendo lugar, abertura na semana 2 e ação de observar. |
| `game/data/intermissoes_startup.rpy` | O POI `sala_vidro` passa a usar sua própria sala no segundo andar do casarão, com variante noturna. Lugar, semana de abertura e ação de estudar permanecem. |
| `game/data/intermissoes_corporativo.rpy` | O POI `central` recebe variante noturna da mesma central do terceiro andar; abertura e ações permanecem. |
| `game/logic/intermissao.rpy` | `im_poi_bg` escolhe a variante noturna entre 18h e 6h quando ela existe. O relógio atual fornece a hora; o fallback por semana e fundo-base continua. Não cria agenda, deslocamento, energia ou custo de tempo paralelo. |

As justificativas de composição e proveniência estão em [quarto](../arte/integracao-quarto.md) e [interiores](../arte/integracao-interiores.md). O catálogo de evolução apresenta os arquivos novos separadamente.

## Verificação

Os testes novos começaram falhando com o verificador anterior e passaram após a implementação: aceitação do par sem alterar o manifesto, detecção de uma terceira versão, recusa de hash original divergente do manifesto, exigência de documento e detecção de nova imagem ausente. As fixtures usam arquivos isolados no X: e são removidas ao terminar.

O coordenador confirmou o fechamento dessas cinco fontes em 09/11/2026. Seus pares foram registrados em `preservation-contract.json`, sem modificar os hashes históricos dos manifestos. Resultados:

- `python -m unittest tools.test_catalog_preservation`: **13 testes passaram**, em 13,787 s.
- `python tools/check_catalog_preservation.py --report <relatório no X:>`: **PASS, 359 verificações, zero falhas e zero divergências**. O relatório desta rodada ficou em `X:/dev-tmp/Requirements-Whisper/integracao-original/qa/notebook-worker/preservation-final.json` para conferência do coordenador.
- `git diff --exit-code -- docs/catalogo/visual-manifest.json docs/catalogo/map-manifest.json docs/catalogo/data.js`: saída 0; os três arquivos históricos continuam intactos.
- `git diff --check` dos arquivos desta revisão: saída 0.

O resultado anterior era `REVIEW`, com 217 verificações e uma divergência em `backgrounds.rpy`. As verificações adicionais correspondem aos cinco pares e à existência de 137 referências literais de mídia. Nenhum comando desta revisão importou o Ren'Py, abriu o navegador ou iniciou o backend.

## Extensão de observações no notebook

Foi lida a chamada `documentos.extend(interior_documentos(rota))` em `game/logic/correspondencia.rpy`, junto com `game/logic/interiores_integracao.rpy` e os três hooks de observação em Saúde semana 4, Startup semana 2 e Corporativo semana 1. A extensão acrescenta material consultado opcionalmente; não substitui os oito registros, os rascunhos ou os relatórios das oficinas.

`interior_documentos` só inclui uma evidência que pertença à rota pedida e já esteja em `interior_inspecoes`. `interior_anotar` recusa IDs desconhecidos, evidências de outra rota e anotações repetidas. O novo estado usa `default`, e a leitura não concede amizade, aprendizagem ou registro pedagógico. Os textos são dados fixos da observação, sem campos de paciente ou chamadas ao chat.

Uma execução Python isolada extraiu os blocos `init python` dessas fontes e da correspondência: **seis casos passaram**. O caso adicional comprovou ausência antes de anotar, recusa de outra rota e ID inválido, anotação única, presença no notebook da Startup, ausência na Saúde e preservação de registros, aprendizagem e amizade. Isso verifica a lógica real sem o motor; a composição do objeto, o retorno da interação e save/load seguem na verificação Ren'Py coordenada em separado.

## Fechamento da arte integrada

Após inspeção dos PNGs e das composições no motor, os 19 arquivos de `game/images/evolucao/` foram adicionados à lista `assets` do contrato. Nenhum hash dos manifestos históricos foi alterado. As fontes dos figurinos e das camadas do quarto/interiores também passaram a fazer parte de `source_files`. Assim, a remoção ou substituição futura dessas artes gera um alerta, além das verificações do original.

Nova execução: **389 verificações estáticas, zero falhas e zero divergências**. Os **13 testes do verificador passaram em 19,803 s**. As cinco justificativas de revisão foram corrigidas para UTF-8; seus pares de hashes permaneceram os mesmos. Isso não substitui as capturas e testes do motor descritos nos outros relatórios.
