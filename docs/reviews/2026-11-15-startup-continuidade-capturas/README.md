# Capturas de continuidade

Capturas do Ren'Py 8.5.3 em snapshot de fontes no X:, base 79a4db4 com o diff deste commit. O helper de celular usado no snapshot era a versão ainda não commitada SHA-256 `3d7cf355a584e8fc3ccf14a927962d33c94628e99248463491261bb0dc2dc6d8`; a integração deve ser repetida contra o commit definitivo do helper. Assets foram lidos por searchpath do worktree desta tarefa; não foram alterados. Os PNGs de saída do motor foram convertidos para JPEG qualidade 90, sem redimensionar.

`consulta-dupla` é uma montagem de teste no próprio motor usando fundo, poses, posições e fala da cena real de Tainá com Davi; não é uma partida completa. `sabado-cena` e `retorno-animado` foram obtidas da execução de `retornos_continuidade::startup_incidente_e_outro_dia`, iniciando com câmera aproximada; o fixture com instruções adicionais de captura está em `fixture-retorno.rpy.txt`. `chegada-fachada`, `resumo-casa`, `dia-sabado` e `dia-terca` foram obtidas pelo fixture `fixture-capturas.rpy.txt`, que também documenta a montagem da consulta.

| Arquivo JPEG | SHA-256 |
| --- | --- |
| chegada-fachada.jpg | 4ef7431a4edfddb7c743c1d061da6f3249b7e4486a477ef8ec8c505b5b9a899b |
| consulta-dupla.jpg | 3a7990f21c72be24e378ccff6cc712d824f42bf265b15bcaed0a74f5a6c71157 |
| dia-sabado.jpg | b8e3ef415b37438ae1ce2763869387f061e0a40a69b7a8f557604518fddd7a79 |
| dia-terca.jpg | 3cdc545eb8472423f3b04cfa1791bd12f4a39acd82cf0259644f54ae8cd3892f |
| resumo-casa.jpg | bd630a050028a0d10b24bc1b1a9d0af52293aa71ac9daf5fcb1e41079a3a0919 |
| retorno-animado.jpg | 5f858f7f22a3a44296a1af2c033d30ab222e4102c3a5f6d01988abebedb25c27 |
| sabado-cena.jpg | 8a3a24c0badf03798070bc5ab26d2dc7f237eba6b3ae0bbdcdb688333a0588fe |

As capturas `cena-startup-2.jpg`, `cena-corporativo-3.jpg`, `cena-corporativo-7.jpg` e `cena-saude-2.jpg` foram geradas no mesmo snapshot com o fixture `fixture-virada.rpy.txt`, após o diff de contextualização da virada. As capturas antigas `dia-sabado` e `dia-terca` mostram uma versão anterior do cartão e permanecem somente como registro histórico.

| Arquivo JPEG | SHA-256 |
| --- | --- |
| cena-startup-2.jpg | 9021e7a44d16a20eecc652c39c88f75841479330ae264efc00af8de6d2a54727 |
| cena-corporativo-3.jpg | 3c0481ed602189a3e132c362f621086d3039c3e75a21bbd13398622478334bd2 |
| cena-corporativo-7.jpg | 4d99532faa9b6b06dd812f99927841e942351c39001fa6b4a1e2cfbefa16f348 |
| cena-saude-2.jpg | bb6df728fa1b169b5db15ad0a1f43b5b09bd77698d2e51ddc4b0cbe5a38bfb07 |

A validação posterior da combinação com o helper commitado `6a408f7` está em [validacao-6a408f7](validacao-6a408f7/); as capturas históricas acima conservam sua procedência original.
