# Revisão independente — fixtures de figurinos e interiores

Escopo `7da77b6..047fbb7355aa1c2c3a69d49e30a48fa079c84c39` (`1078633`, `047fbb7`), branch Terra. Somente os quatro arquivos de teste abaixo foram alterados no intervalo; `git diff --check` não apresentou problemas. Revisão somente leitura, sem executar as fixtures legadas que escrevem em caminhos compartilhados.

## Veredictos

- **SPEC: aprovado.** O extrator reconhece a família de sublabels e a fixture do motor fecha o documento correto antes dos contatos, mantendo a verificação do encontro.
- **QUALIDADE: aprovado**, com o limite menor de análise estática abaixo.

## Achados

- **Critical:** nenhum.
- **Important:** nenhum.
- **Minor — `tools/test_figurinos.py::scene_block`:** o parser é textual e reúne sublabels da família para procurar expressões; sozinho não prova alcançabilidade de qualquer expressão após qualquer menu. A regressão adicional verifica os saltos concretos do despachante e chegada do colega, e o teste de motor percorre as três expressões desse caso. Não interpretar o parser como análise geral do fluxo Ren'Py.

## Alvos e hashes

SHA-256 dos bytes físicos do checkout em `047fbb7`; os identificadores de blob Git do commit são apresentados separadamente e não substituem esses hashes:

| Arquivo | SHA-256 físico | Blob Git |
| --- | --- | --- |
| `tools/test_figurinos.py` | `2ae7369f3f14e5b81d60ad8f2d5332eddec25731008b24c42cd5f2e8e819bab1` | `4b5be02d4c182aa4073e89227fd01860346b46e7` |
| `tools/test_figurinos_expressoes.py` | `f54d7f2f2cfe194c976a481230c78405878914422907c7ff76a80db42e836e8b` | `756ccd54cc96e63218e24abbac14e9d2094c6ea0` |
| `tools/test_interiores_exploracao.py` | `c1edec353f803be21fdadbe3842c7c35ceddfcf0a04cfa77655d9c0e6670b829` | `89e5b8e606f7794587bbc38c9e5e1a069d97b744` |
| `game/tests/figurinos.rpy` | `cedda2069e18a62f524a7d5c4ff9e595d16d83b3705fb000b6864348598eb694` | `58738e784710d70c1a5f81c015f3d98ed4e1afcf` |

## Evidência examinada

- O extrator retém labels locais e qualificados pertencentes à cena e interrompe antes de label independente. O caso sintético verifica também que uma roupa do label vizinho não vaza. A regressão específica verifica os dois ramos de entrada, o salto legado até sábado, o salto de sábado até `.chegou` e o `show` do colega sem `jump`/`return` anterior no mesmo bloco. Os testes existentes de identidade e expressões passam a usar essa mesma extração.
- A fixture de interiores carrega o `init python` real de `inventory.rpy` antes de `objetos_uso.rpy`. A regressão observa eventos de empréstimo e devolução, um feedback por evento e ausência de emissões adicionais em repetições; não introduz fallback de produção. O callback de áudio é substituído no teste para observar eventos, portanto isso não constitui audição.
- Ambos os casos de índice 19 em `game/tests/figurinos.rpy` esperam `av_documento_tela`, conferem ID, título e conteúdo (MVP e Kanban), fecham via Esc e comparam aprendizagem/registros antes de seguir à tela de contatos. As asserções anteriores do figurino permanecem; o caso da suíte principal ainda recusa a troca e confirma as expressões `retorno_thinking` e `retorno_positive`. O diff não amplia timeout; prosseguir até contatos após Esc confirma, no teste relatado, o fechamento efetivo do modal.
- Consultei os logs em `X:/dev-tmp/Requirements-Whisper/terra-fixtures-20261115/`: `green-final.txt` registra 36 testes Python OK; `sdk-figurinos-final.txt`, 31 casos/39 asserções; `sdk-inspecao_figurinos-roupa_composta_no_contexto-final.txt`, 4/5; `lint-final.txt`, sem diagnósticos. O relatório também informa RED dos casos antes da correção e execução Python 3.10/3.12. Os números são casos e asserções, não frações de aprovação.

## Limites

Não repeti as suítes nem inspecionei visualmente as capturas geradas. Os resultados dos logs são execução do autor; não demonstram campanha integral, aceitação visual humana, áudio percebido ou teste de todos os saves. A integração e sua validação permanecem com a coordenação; arquivos e evidências de outros trabalhos foram preservados.
