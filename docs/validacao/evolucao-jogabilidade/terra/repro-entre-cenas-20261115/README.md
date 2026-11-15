# Reprodução isolada: saves entre cenas

Esta é uma execução nova, posterior à sobrescrita documentada em `../integridade-saves-legados-20261115.md`. Ela não recupera os JSONs antigos e seus resultados não são atribuídos à execução original.

Foi extraído em `X:/dev-tmp/Requirements-Whisper/terra-legado-entre-cenas-20261115b/snapshot/` o diretório `game` do commit `4a21144`. Somente as cenas 17 e 19 foram temporariamente trocadas pelas fontes de `b6d2a0f` durante a geração e restauradas em `finally` antes das cargas; a cena 18 é idêntica nesses dois commits. O restante é de `4a21144`, portanto a execução reproduz a combinação de fontes anteriormente usada e **não é uma build histórica integral**. A extração no Windows usou finais CRLF: em `metadados.json`, os hashes `4a21144` das duas cenas identificam essas cópias extraídas. `fontes-proveniencia.json` distingue os hashes dos blobs Git e dos arquivos extraídos, e confirma a igualdade após normalização LF.

Somente a cópia da fixture teve seus cinco caminhos absolutos antigos substituídos por `.../evidencias/` na nova pasta exclusiva. O diff dessa instrumentação está codificado como string JSON em `instrumentacao.json`, e `runner-auditoria.txt` registra os comandos e restaurações executados; é registro, não um comando para reexecutar sobre a mesma pasta. Os savedirs `novo` e `antigos` e o diretório local `snapshot/game/saves` ficaram no novo diretório em X. As duas cópias dos saves anteriores foram renomeadas para slots exclusivos `orig_False` e `orig_True`, de modo que o carregamento não pudesse escolher os slots novos homônimos.

O Ren'Py 8.5.3 gerou dois saves sintéticos; em processos separados, `carregar_entre_cenas` passou dois casos e seis asserções originais e `observar_anteriores` passou dois casos e seis asserções. `criado_*`, `carregado_*` e `verificado_*` registram os estados novos; `anterior_carregado_*` e `anterior_verificado_*` registram as cópias anteriores. Em ambos os casos, leitura dos documentos não alterou o estado observado.

| Estado preparado | Aprendizagem / registros / inventário | Hora | Energia / minutos livres | Tópicos / checklist |
|---|---|---|---|---|
| Sem anotações | `{}` / `[]` / `[]` | 09:14 | 5 / 0 | indisponíveis / indisponível |
| Com anotações | `{}` / `[]` / `["anotacoes_tecnicas"]` | 09:14 | 5 / 0 | disponível / indisponível |

`comparacao.json` registra que os dados carregados das cópias anteriores coincidiram com os recém-gerados. Isso não autentica as cópias como idênticas à versão de seu momento de criação: não há hash histórico conhecido. `saves_hashes.json` confirma que as cópias lidas foram iguais, byte a byte, aos arquivos antigos no momento da auditoria, e `metadados.json` registra que os dois saves antigos e os dois JSONs contaminados mantiveram o mesmo hash antes e depois da execução. Os JSONs contaminados continuam invalidados como evidência dos valores originais.

Os três logs, estados, hashes, comandos e patch são evidência pequena desta reprodução. As cópias textuais no repositório foram normalizadas para finais de linha LF; os hashes em `metadados.json` identificam os arquivos brutos em X, enquanto `manifesto.sha256` identifica estas cópias. Os saves sintéticos permanecem no diretório exclusivo em X para revisão; nenhum save real ou arquivo anterior foi alterado. Não houve audição, campanha integral nem alteração de produto ou fixture corrente.

A exclusão do snapshot descartável `X:/dev-tmp/Requirements-Whisper/terra-legado-entre-cenas-20261115b/snapshot` foi rejeitada pela revisão automática com `blocked by policy`, antes da execução. O alvo absoluto havia sido conferido, sem reparse points ou processo Ren'Py identificado em uso; após a rejeição, ele ainda ocupava 1.607.147.776 bytes em 2.786 arquivos. Não houve tentativa de contornar o bloqueio. A coordenação é responsável pela revisão da retenção e pela limpeza quando autorizada; os savedirs e as evidências fora do snapshot não eram alvo de exclusão.
