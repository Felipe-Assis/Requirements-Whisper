# Guia do jogo e blueprint

The Requirements Whisperer é uma visual novel educacional em português brasileiro. Um estudante prepara sua mochila, escolhe um estágio e acompanha oito semanas de trabalho. O percurso combina decisões de engenharia de software, convivência com a equipe, estudo e histórias pela cidade.

A escolha da vaga abre uma das três campanhas: **ByeByeFumo**, no Instituto de Saúde Respiratória da Universidade da Guanabara (**ISR-UG**); **GranaGo**, na Startup; ou **Compasso**, no Grupo Vértice, que trabalha com o legado SGC. Rafa, Joice, a faculdade, os favores e a cidade formam o mundo compartilhado. As campanhas voltam ao mesmo epílogo, com resultados derivados da partida.

Este guia descreve o conteúdo implementado. Os planos e as pesquisas em outras pastas conservam intenções e histórico; não definem o que o jogo oferece. A existência de uma imagem no repositório também não demonstra que ela seja exibida.

## Por onde começar

| Necessidade | Documento |
|---|---|
| Entender a história e acompanhar escolhas | [Roteiros por campanha e história](../roteiros/README.md) |
| Consultar personagens, imagens, cenas e sons visualmente | [Atlas HTML](../catalogo/integral.html) |
| Jogar e compreender as regras | [Mecânicas e estado](mecanicas.md) |
| Conversar pelo celular e reencontrar pessoas pela cidade | [Convivência e celular](../roteiros/convivencia.md) |
| Entender onde se pode ir e quanto custa | [Cidade e navegação](cidade.md) |
| Identificar elenco, figurinos, cenários, objetos e CGs | [Direção de arte](arte.md) |
| Ver todos os personagens, aparições e quantidade de falas | [Fichas do elenco e falantes episódicos](personagens.md) |
| Consultar perguntas, alternativas, gabaritos e bancadas | [Minigames e oficinas](minigames.md) · [gabaritos em dados](minigames-dados.md) |
| Reaproveitar a identidade visual dos projetos | [Produtos e artefatos](produtos-e-artefatos.md) |
| Escolher cores, foco e ações das telas | [Paletas e ações reconhecíveis](paletas-interface.md) |
| Entender a pressão real da energia | [Diagnóstico de energia](energia.md) |
| Entender trilha, ambiência, vozes e efeitos | [Direção de áudio](audio.md) |
| Comparar o detalhamento entre partes | [Cobertura e balanceamento](balanceamento.md) |
| Entender o ranking, os finais e a retrospectiva | [Ranking e finais](ranking-e-finais.md) |
| Expandir uma campanha ou criar uma variação | [Contrato de expansão](expansao.md) |

## Como ler as matrizes

[Recursos por cena](recursos-por-cena.csv) relaciona cada arquivo narrativo com seus labels, falas, alternativas e referências estáticas. [Elenco](elenco.csv), [aparições visuais](aparicoes-visuais.csv), [falas por fonte](falas-por-fonte.csv), [salas](salas.csv), [itens dos favores](itens-favores.csv) e [áudio por fundo](audio-por-fundo.csv) complementam a consulta. Os CSVs usam UTF-8 e `;`, para abrir em planilhas sem perder caminhos que contenham vírgulas.

As referências das cenas são extraídas pelo mesmo inventário do atlas, em [build_full_catalog.py](../../tools/build_full_catalog.py). Elas incluem comandos e aliases resolvidos estaticamente. Música selecionada por contexto, imagens construídas por função e artefatos vivos podem depender de outros arquivos: consulte também a direção de áudio e as fontes de cada sistema. Uma linha da matriz não é uma lista de tudo que uma partida daquela cena necessariamente verá.

Os números são **medidas do código**, não duração, qualidade ou prova de que todas as combinações foram jogadas. Os resultados de execução e os limites da validação ficam em [validacao/](../validacao/); o guia não transforma relatos antigos em novos testes.

## Manter o guia

Execute `python tools/build_game_guide.py` na raiz para atualizar os CSVs, `personagens.md`, `minigames-dados.md` e as duas tabelas marcadas em `balanceamento.md`. O comando reutiliza o extrator do atlas, lê as declarações atuais e não executa nem altera o jogo. A lista de perguntas reutiliza o extrator dos roteiros. `python tools/build_game_guide.py --check` retorna erro se os arquivos gerados estiverem desatualizados, sem escrever. Não depende de ter regenerado o HTML antes.

Depois, revise a interpretação em prosa, os totais citados no texto e as fichas de história: o gerador atualiza dados, não decide se um arco ficou equilibrado. Os blocos HTML `guide:campaign` e `guide:favors` delimitam somente as tabelas automáticas. Para o atlas, execute separadamente `python tools/build_full_catalog.py`. As duas apresentações usam as mesmas regras de referências estáticas, com os limites explicados acima.
