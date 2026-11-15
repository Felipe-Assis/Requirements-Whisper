# Re-revisão independente — guardas do gerador de capturas extras

Alvo: `0ed0474..65999a200b6c5b0637fda96a37329ffcf0681196`, branch `Felipe-Assis/extras-docs-metadata`. O commit tem como pai `0ed0474` e altera somente o gerador e seu novo teste.

## Vereditos

**I1 — ADDRESSED.** O argumento de commit é resolvido para SHA completo, o blob da fixture é exigido e sua identidade e hash são confrontados com a proveniência anterior antes de gerar arquivos. Falta de Git ou blob termina em erro em vez de reutilizar silenciosamente uma identidade anterior. Os negativos registrados incluem o commit sem fixture, outro commit e Git indisponível.

**I2 — ADDRESSED para a sobrescrita reportada**, com a ressalva abaixo. `--comparar` exige `--saida` e rejeita o próprio diretório publicado, inclusive caminhos equivalentes resolvidos, antes de carregar a entrada ou gerar arquivos. A evidência mostra uma entrada modificada sendo recusada sem alterar os bytes publicados.

**SPEC: aprovado com ressalva Minor. QUALIDADE: aprovada com ressalva Minor.** Não há achados Critical ou Important no escopo.

- **Minor — a saída de comparação ainda pode ficar dentro da pasta publicada.** `docs/catalogo/capturas-interacoes-extras/build_manifest.py:212` compara apenas igualdade entre os caminhos resolvidos. Um destino como `docs/catalogo/capturas-interacoes-extras/subpasta` resolve para caminho distinto, mas continua sendo descendente do diretório publicado; passa no preflight e recebe manifesto e JPEGs dentro da árvore publicada. Isso não reproduz a sobrescrita dos arquivos do nível superior do I2, mas não cumpre literalmente a condição de saída fora da pasta publicada e pode criar arquivos adicionais ali. Rejeitar também descendentes resolvidos e incluir esse caso no teste de preflight; não é preciso executar o SDK.

## Evidências e limites

O GREEN arquivado registra 8 testes de caixa-preta aprovados; os negativos reais registram saída 1 e nenhuma pasta de saída criada. A regeneração histórica registrada, em diretórios separados, compara 72 PNGs e 66 JPEGs: manifesto idêntico em bytes ao publicado e duas gerações idênticas. O diff desde `8c7ce84` não altera README, manifesto publicado ou JPEGs. A preservação de proveniência, dimensões e variantes no caso histórico está demonstrada por essa igualdade e pelo código.

Confirmei sem escrita que o caminho descendente resolve para valor diferente da pasta publicada, embora tenha essa pasta entre seus ancestrais; não executei o gerador sobre a árvore publicada. Não reexecutei as suítes nem SDK. A igualdade binária dos JPEGs é demonstrada no Windows com Pillow 11, não entre versões arbitrárias. Os hardlinks e demais saídas retidas permanecem sob coordenação.
