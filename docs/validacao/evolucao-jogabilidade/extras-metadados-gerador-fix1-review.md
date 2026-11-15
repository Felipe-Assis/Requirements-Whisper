# Re-revisão independente — gerador de metadados das capturas extras

Alvo `8c7ce84..0ed0474`, branch efetiva `Felipe-Assis/extras-docs-metadata`. O único arquivo alterado é `docs/catalogo/capturas-interacoes-extras/build_manifest.py`.

## I1 anterior: ADDRESSED no caso histórico

A evidência durável mostra que a regeneração isolada dos mesmos 72 PNGs e notas produziu manifesto idêntico em bytes ao blob de `8c7ce84`, 66 JPEGs idênticos aos publicados e resultados iguais em duas gerações. As dimensões, os quatro IDs somente em normal e as medições históricas reaparecem; o modo sem manifesto anterior rotula a medição física como feita na regeneração e não inventa bytes executados. Isso resolve a perda anterior para a entrada e o ambiente testados. O RED mostra que o gerador anterior realmente perdia esses campos.

## SPEC: não aprovado integralmente; QUALIDADE: não aprovada

- **Important — commit informado pode ser atribuído a instrumento histórico incompatível.** Em `build_manifest.py:87`–`:92`, quando existe manifesto anterior, `instrumento` confere o commit guardado nele, ignorando o argumento `commit`; em `:153`, o manifesto novo registra esse argumento como `head_do_codigo`. Com chamada direta somente de leitura à função, pedi `6afb020`, commit anterior que nem contém a fixture, e ela retornou sem erro a proveniência do instrumento de `6752d38`; `blob_git(6afb020, fixture)` devolveu `None`. Uma geração com esses argumentos produziria uma identificação de código inconsistente e conservaria medições de outra captura. Além disso, `:90` deixa prosseguir quando Git não consegue verificar o blob, embora não haja verificação positiva. Validar a identidade do commit solicitado e do instrumento antes de reutilizar proveniência histórica e sinalizar explicitamente falha ou impossibilidade de verificação; cobrir commit incompatível e Git/blob indisponível em saída isolada.
- **Important — `--comparar` sem `--saida` sobrescreve o objeto da comparação.** Em `build_manifest.py:187`–`:195`, o destino padrão é a pasta publicada, e `montar` grava JPEGs e manifesto antes de `comparar`; esta função compara os JPEGs do destino com os da mesma pasta (`:168`–`:173`). Assim, o comando de comparação sem uma saída separada pode modificar os arquivos publicados antes de informar diferença, e a comparação dos JPEGs com eles mesmos não detecta essa mudança. Rejeitar essa combinação ou comparar sempre uma geração isolada antes de qualquer substituição; testar com entrada que altera um JPEG e garantir que os bytes publicados permaneçam intactos.

Não encontrei outro achado Critical ou Minor no diff. Os dois achados são de cenários distintos da reprodução histórica bem-sucedida e não invalidam seus números.

## Limites

Não executei SDK nem regenerei capturas. Analisei o código, li RED/GREEN duráveis e fiz apenas a chamada isolada da função de proveniência, sem gravar arquivos. A igualdade de JPEGs foi relatada no mesmo ambiente Windows/Pillow 11; versões diferentes podem gerar bytes diferentes. Hardlinks e originais foram preservados, sem escrita ou limpeza.
