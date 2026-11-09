# Revisão de atuação dos figurinos existentes

Data: 2026-11-09. Escopo: as 23 identidades que já tinham sprites antes dos seis novos personagens.

Foram geradas 51 imagens com o gerador integrado `image_gen`: 43 estados nas roupas alternativas e oito nas roupas originais. Cada chamada editou uma referência de personagem previamente inspecionada. Os arquivos finais preservam o alpha gerado, sem recorte, recoloração ou edição posterior por script.

## Cobertura e uso

As vinte alternativas com uma pose receberam `retorno_thinking` e `retorno_positive`. As outras três receberam `campo_positive`, `pesquisa_positive` e `arquivo_positive`. Os atributos antigos continuam disponíveis. As trocas nas cenas reais sempre incluem a roupa alternativa no atributo; os dois ramos dos menus mantêm esse figurino até a despedida.

Os estados têm intenções específicas nos prompts: dúvida técnica, receio de perder confiança, reflexão sobre um acordo, humor contido ou satisfação com uma solução. As mudanças aparecem em momentos escolhidos do diálogo, sem troca obrigatória a cada fala.

A auditoria das roupas originais contou imagens distintas por hash, excluindo retratos e aliases da mesma imagem. Faltavam oito estados: um para cada um de `developer_management`, `developer_security`, `st_ceo`, `st_estudante`, `co_supervisora` e `co_solicitante`, além de dois para `npc_roommate`. Esses estados foram gerados como `base_positive` e, para o colega, também `base_thinking`. Os aliases históricos foram preservados. Cada estado novo tem uso em uma fala já existente.

## Registros

- `figurinos-matriz-atuacao.json`: personagem, roupa, estados, cena, arquivos e hashes. Guarda também o déficit observado antes desta produção.
- `figurinos-expressoes-proveniencia.json`: as 43 alternativas, com referência, prompt integral, arquivo gerado, destino, formato, alpha, hashes e chamadas no roteiro.
- `figurinos-originais-proveniencia.json`: os mesmos dados para os oito estados das roupas originais.

Os PNGs finais estão em `game/images/evolucao/figurinos/`. As declarações adicionais estão em `game/data/figurinos_expressoes.rpy`.

## Verificação

Foi feita inspeção visual das 51 imagens sobre fundo claro: rosto, cabelo, cor da pele, roupa, acessórios, mãos, pés e corpo inteiro. Os quatro testes de `tools.test_figurinos_expressoes` passaram: integridade das 43 alternativas, continuidade da roupa nas 23 cenas, três imagens distintas em cada roupa original e geração/uso dos oito estados originais.

A verificação no SDK é coordenada separadamente. A suíte opt-in `figurinos_expressoes` percorre as 23 cenas com os dois ramos de escolha, texto maior e transições desligadas, salvando e carregando após alcançar a expressão positiva. A suíte `inspecao_expressoes_figurinos` prepara 108 capturas sobre fundos claro e escuro: 92 das alternativas e 16 dos estados originais adicionais. Esses casos preparados não são evidência de aprovação no motor até serem executados e revisados.
