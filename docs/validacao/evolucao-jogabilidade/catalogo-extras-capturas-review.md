# Revisão independente — capturas extras

Alvo: `6afb020..1685a9823bee78f57776b9307721ac2d470ed49c`, branch `Felipe-Assis/catalogo-extras-capturas`. Produto de referência `6afb020302804bcd3940bf2408fffcb08bd9799b`, instrumento `6752d3891d7fb4c209a82169ad011af636447f20`.

## SPEC do lote: aprovado com ressalvas documentais

A amostra visual das cinco famílias representa as telas e os estados descritos: opções de Prova selecionadas com confirmação desabilitada, folha de Mostra com prévia e confirmação, universidade em Saúde aberta diretamente, campeonato com formulário e resultado de conferência, cinema com quadros e retorno. A Prova registra um defeito de produto, não um sucesso: há correção separada em andamento. A imagem da aula de Saúde não demonstra acesso pelo mapa nem cobrança de tempo; a investigação separada continua necessária. Os resultados com texto de fim são pontos de instrumentação, e os fatos de estado devem ser lidos no manifesto. A fixture usa estados preparados e não demonstra campanha integral.

## QUALIDADE do lote: aprovado com dois achados Minor

- **Minor — metadados de dimensões ambíguos:** `docs/catalogo/capturas-interacoes-extras/README.md:3` e `manifest.json:2` apresentam as capturas como 1920×1080, mas todos os 72 PNGs originais verificados medem 2880×1620, conforme também registram os metadados individuais do manifesto. A fixture solicita tamanho físico 1920×1080; distinguir essa configuração das dimensões reais dos arquivos evita descrição falsa da evidência.
- **Minor — tabela promete variantes ausentes:** `docs/catalogo/capturas-interacoes-extras/README.md:29` e `:63` rotulam os itens como disponíveis em normal e maior, mas `cinema_abertura_recusada`, `universidade_capacidade_corporativo`, `universidade_criterio_defeito_startup` e `universidade_criterio_testado_startup` existem apenas em normal. A tabela deve explicitar as exceções; não inferir capturas maiores que não existem.

Nenhum achado Critical ou Important documental identificado. Os defeitos reais de Prova e do acesso em Saúde estão identificados nas legendas e não reprovam a documentação.

## Evidências e limites

Conferi os hashes, tamanhos e dimensões dos 72 PNGs em `X:/dev-tmp/Requirements-Whisper/catalogo-extras-20261115/originais-png/` e dos 66 JPEGs publicados. Os seis `igual_a` têm PNGs idênticos aos destinos declarados; os seis estados sem imagem estão separados no manifesto. Comparei cada JPEG com seu PNG reduzido: a maior diferença média observada foi 3,13 níveis RGB, compatível com a compressão declarada, sem troca aparente de conteúdo. Abri amostras representativas de cada família, incluindo texto maior, Prova e Mostra; essa amostragem visual não equivale à inspeção individual de todas as 66 imagens.

O hash da cópia física da fixture é `839ad4a0d12aa2d8c712348673b1e069db79cc17df56dbed79ce125aa91ed365`, igual ao manifesto; o blob Git LF tem SHA-256 `5a6e10ef4eb522f7c7058b4d921f7665cc3a008aca685ff5d0b2bb13a2ea93c8`, e seus bytes coincidem após normalização de CRLF para LF. O manifesto não distingue esses dois hashes, portanto a reconciliação depende da cópia física e da normalização constatadas nesta revisão; isso não comprova por si só o byte exato executado. O diff de produto é limitado à fixture opt-in e aos arquivos de documentação e captura.

O log existente relata 21 casos aprovados e **zero asserções**: os testes automatizam a navegação e anotam estados, mas não estabelecem por si uma suíte de verificações de resultados. O lint é relatado pelo autor; não executei SDK nem audição, foco de teclado ou aprovação humana. Imagens históricas devem permanecer identificadas após as correções, com novas capturas separadas; a integração ao HTML Luna ainda está pendente. O worktree e os originais ficam retidos para coordenação, sem remoção forçada.
