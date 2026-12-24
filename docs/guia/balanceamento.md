# Cobertura e balanceamento da história

O jogo tem três campanhas de oito semanas e conteúdo opcional compartilhado. Comparar só o total de arquivos esconde diferenças de estrutura: a Saúde divide momentos que as outras rotas agrupam; a Copa possui bancada própria; Joice tem variantes de roupa, local e clima. O objetivo desta matriz é localizar desequilíbrios para leitura e playtest.

## Unidade de comparação

As medidas abaixo usam o inventário estático de [build_full_catalog.py](../../tools/build_full_catalog.py), que alimenta o [atlas](../catalogo/integral.html) e [recursos-por-cena.csv](recursos-por-cena.csv). “Falas” são blocos textuais reconhecidos no arquivo, incluindo narração e alternativas mutuamente exclusivas. “Alternativas” são entradas reconhecidas nos menus, não quantidade de menus ou caminhos completos. Os mesmos textos não serão todos vistos em uma partida.

As contagens não incluem todo texto de telas, tabelas de dados ou funções auxiliares. Somar alternativas não calcula o produto de ramificações. Um helper compartilhado pode ampliar a experiência de vários arquivos sem ser contado em cada um. Não há medição de duração humana nessas métricas.

## Campanha e intervalos separados

<!-- guide:campaign:start -->
| Conjunto | Arquivos | Falas estáticas | Alternativas estáticas |
| --- | --- | --- | --- |
| Saúde · campanha própria | 24 | 907 | 160 |
| Startup · campanha própria | 20 | 1132 | 124 |
| Corporativo · campanha própria | 21 | 1097 | 141 |
| Saúde · intermissões próprias | 11 | 833 | 88 |
| Startup · intermissões próprias | 10 | 942 | 21 |
| Corporativo · intermissões próprias | 9 | 937 | 5 |
<!-- guide:campaign:end -->

“Campanha própria” exclui abertura e epílogo compartilhados; Saúde inclui chegada ao escritório e o arquivo auxiliar de codificação. As cadeias `rota_startup.rpy` e `rota_corporativo.rpy`, sem falas próprias, não entram. “Intermissões” usa apenas a subpasta daquela rota; Joice, favores, interiores, telas e helpers comuns ficam separados.

Há 113 arquivos narrativos no total, com 6.296 falas e 810 alternativas detectadas. Esses totais descrevem a árvore narrativa inteira, não o percurso obrigatório de uma vaga. A abertura compartilhada tem 40 falas e seis alternativas detectadas; o epílogo, 18 e três.

### O que comparar na leitura

A Startup tem cerca de 16% mais blocos na campanha própria que a Saúde. O Corporativo fica entre elas. A diferença é um sinal para comparar cadência e clareza das oficinas; não demonstra, sozinha, que a Saúde esteja incompleta.

A equipe da Saúde tem oito integrantes; as outras têm quatro. Saúde ainda distribui atenção entre duas médicas e três participantes de campo. O mesmo volume de diálogo, repartido entre mais pessoas, pode deixar vínculos menos identificáveis. Compare apresentação, ação própria e retorno de cada integrante, usando [elenco.csv](elenco.csv) e as fichas de campanha.

As intermissões da Saúde têm mais alternativas declaradas nos arquivos do que as outras rotas. Parte disso vem da organização das conversas no arquivo comum; ações de mapa e escolhas de tela ficam fora dessa medida. Não interprete 84 contra cinco como dezesseis vezes mais liberdade. Confira ações elegíveis, custos e retornos em situações equivalentes.

As três rotas possuem oito registros centrais. As conquistas centrais diferem: Saúde tem 13, Startup dez e Corporativo nove, antes dos conjuntos extras. Quantidade de selos não mede aprendizagem. O resultado atual avalia amostras distintas: cinco casos clínicos, três casos de exclusão e sete casos/operações de chamado e perfil. Compare a capacidade de observar causa e efeito, não apenas o número de testes.

## Histórias opcionais

<!-- guide:favors:start -->
| História | Etapas-base | Minutos-base somados | Falas | Alternativas | Etapa de conclusão |
| --- | --- | --- | --- | --- | --- |
| A tabela também joga | 4 | 105 | 129 | 20 | retorno |
| Mostra dos três minutos | 4 | 125 | 49 | 10 | evento |
| Prova de consulta | 4 | 135 | 44 | 16 | retorno |
| Bonita quando se move | 5 | 165 | 72 | 14 | retorno |
| Feira das coisas que ainda servem | 2 | 75 | 38 | 16 | preparar |
| Jantar para sete, panelas para três | 3 | 90 | 62 | 13 | preparar |
| O filme que termina antes da hora | 4 | 140 | 54 | 10 | evento |
| O varal depois da chuva | 3 | 75 | 48 | 10 | preparar |
| Campus pelo avesso | 5 | 120 | 52 | 26 | selecionar |
| Uma foto só minha | 3 | 75 | 55 | 26 | preparar |
| Uma vitrine, duas histórias | 3 | 90 | 31 | 10 | preparar |
| O catálogo que ficou grande demais | 3 | 90 | 31 | 8 | retorno |
| Tem lugar para mim nessa aula? | 3 | 90 | 29 | 6 | preparar |
| Sábado não tem gente infinita | 3 | 120 | 34 | 8 | retorno |
| Conhecer antes de levar | 3 | 80 | 36 | 15 | retorno |
| Final, agora vai | 3 | 105 | 71 | 11 | retorno |
| Uma página para os desenhos | 7 | 230 | 127 | 32 | robo |
| A conta que não fecha | 3 | 90 | 132 | 47 | retorno |
| Dois camisas 10 | 3 | 90 | 116 | 35 | retorno |
| A plaquinha do Pingo | 3 | 90 | 109 | 35 | retorno |
<!-- guide:favors:end -->

Etapas e minutos vêm de `_FAVOR_ETAPAS_HISTORIAS` em [favores_historias.rpy](../../game/data/favores_historias.rpy). Os minutos somam os custos declarados de todas as etapas-base, incluindo continuidade, e **não** incluem viagens, etapas extras, ações da bancada ou variantes. Não são tempo mínimo até a conclusão nem duração de leitura. Falas e alternativas pertencem ao arquivo principal da história; escolhas de telas e helpers comuns ficam fora.

A Copa concentra 124 falas no arquivo próprio e ainda tem interface de sistema. Sua extensão está acima dos outros favores. A comparação útil é verificar se essa duração corresponde à experiência desejada de construir e testar a tabela, e se as histórias curtas ainda apresentam pessoa, problema, decisão, consequência e retorno reconhecíveis.

“Uma foto só minha” concentra alternativas de consentimento e destino da imagem. Muitas alternativas aqui cumprem uma função concreta; não exigem que outros favores copiem o mesmo número. Em “Bonita quando se move”, poucas alternativas no arquivo coexistem com cinco etapas, figurino, peça e apresentação. A diferença demonstra por que contar menus não substitui acompanhar o arco.

“Jantar” tem mais falas que “Prova”, apesar de menos etapas-base. Compare o espaço de conversa e os retornos, além da tarefa. “Academia” é a história com menos blocos nesse recorte; vale conferir se Antônio, o grupo e o retorno ficam claros sem prolongar artificialmente o favor.

## Distribuição visual e sonora

As campanhas profissionais têm três CGs próprias cada. Joice tem 14 arquivos de CG, incluindo variantes de um mesmo acontecimento; favores e Copa, 16; a abertura, uma. A igualdade entre campanhas não exige a mesma quantidade de variantes para todas as histórias. [arte.md](arte.md) explica os gatilhos e as diferenças entre CG, cenário e pose.

O catálogo reúne imagens ativas, alternativas e arquivos preservados. “Sem referência estática” não significa descartável: seleção por função, nomes montados no runtime, voz e procedência podem explicar a ausência. Use [recursos-por-cena.csv](recursos-por-cena.csv), os aliases do atlas e os seletores reais antes de concluir que uma parte está sem arte ou som.

A direção de áudio possui temas de foco, celebração e tensão para situações profissionais, além dos temas de lugar. Para comparar as rotas, escute momentos equivalentes de descoberta, decisão técnica, crise e despedida. Somar arquivos de casting com os escolhidos para o jogo produz uma comparação falsa.

## Perguntas para um playtest de consistência

| Dimensão | O que observar em partes equivalentes |
|---|---|
| Arco | O jogador entende o problema, a ação, a consequência e o próximo passo? |
| NPC | A pessoa apresenta ponto de vista e ação próprios, além de explicar conceitos? |
| Escolha | A resposta muda estado ou deixa claro por que é apenas uma conversa? |
| Retorno | A história lembra o que foi feito e evita lembrar como realizado o que só foi proposto? |
| Recursos | Roupa, luz, CG, objeto e som pertencem ao contexto e voltam corretamente ao mapa? |
| Ritmo | O intervalo entre tarefa, convivência e reflexão permanece compreensível? |
| Custo | Viagem e atividade cabem na janela sem exigir uma sequência oculta de ações? |
| Resultado | A entrega diferencia caso aprovado, pendência, falha e ausência de avaliação? |

Essas perguntas orientam alterações futuras; não declaram aprovação humana de todas as ramificações. As evidências de execução e os limites permanecem em [validacao/](../validacao/).
