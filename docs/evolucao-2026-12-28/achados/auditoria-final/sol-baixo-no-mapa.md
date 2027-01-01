# Sol baixo no mapa

Worker ctx_494413a757d1 · GPT-6.3-Astra High conforme configuração do Orca · evo/cobertura · base 9f1a6114c · entrega 9cf7ab8425f7fc0bbf1f8d7ca3e50566a44f1140

- [Folha de contato dos 16 enquadramentos que mudaram](contato.jpg)
- [Galeria completa com 450 capturas do Ren’Py](contato.html) · [Tabela comparativa](tabela.tsv) · [Recibos](recibos/)

## O que mudou

A praça da Saúde e a chegada ao prédio agora usam a mesma luz de fim de tarde. A mudança cobre também o instituto, a torre, a orla, a praia, a academia, a aceleradora, o bandejão, o café da esquina, o cineclube, a galeria e o mercado. O mapa troca o fundo mesmo quando o relógio avança durante uma visita. A câmera, as marcações do chão e o detalhe fotográfico na orla acompanham o nome do novo plano.

Usei o intervalo de sol_baixo(), o mesmo da ladeira e do terraço. Às 15h fica a arte de dia. Às 17h30 começa o poente e às 19h entra a noite. Às 18h50 a base ainda é a de sol baixo. A divisão narrativa das 18h45 não tem uma terceira arte nem uma mudança de relógio específica neste mecanismo.

Apliquei a troca de cor do casarão em tools/cenarios/poente.py aos 12 fundos e às 22 camadas de céu e fundo atrás das folhas. A comparação refez cada cor nas coordenadas de origem e conferiu as dimensões e os bytes dos 34 WebP. A água da orla reaproveita a máscara original, copiada sem alteração para o nome que o carregador espera. A praia mantém MarVivo, o sistema próprio de ondas e de nuvens. Os outros onze lugares usam RW_AMBIENTES_FUNDOS, que agora também inclui empresa_exterior_tarde.

## Leitura das fotos

As colunas da galeria comparam 15h, 18h e 18h50 nas duas versões. Revi os pares individualmente. Os pontos do mapa e as chegadas usam a seleção da hora. A linha de Mateus usa a pose de pensamento na praça. Os quadros de viagem mostram a arte indicada, sem depender de um sorteio de percurso. Em nove linhas suplementares sem edição, as duas tomadas são de controle na mesma versão. O nome da arte aparece sob cada foto.

- Nas viagens ficaram com luz de dia cidade_predio_tarde_gente, cidade_republica_tarde_gente, cidade_aceleradora_gente, cidade_bandejao_gente, cidade_campus_manha e transicao_campus. Os dois últimos cobrem o campus à tarde. As viagens ficaram só no levantamento.
- O casarão, a república, o jardim seco, a praça do campus, a feira, a ladeira, o terraço e os trechos da rua do Pontes já mostram luz quente. Na fachada do Aterro o céu ainda é azul, com sombras longas. A copa também mostra céu de dia. O Aterro pertence a outra frente. Chuva preservada.
- O passeio de sábado na orla começa às 16h50. As artes do campeonato de dia e os dois recortes noturnos do terraço são controles com o horário forçado. Mantive os horários de roteiro.

## Verificação

Ren’Py 8.5.3 em cópia exclusiva, sem os saves do jogador. Os 52 arquivos de game no commit coincidem com os usados na cópia ao final da verificação.

- evo_luz_mapa, evo_luz, evo_luz_lugares, conferir_fundos e lint passaram. O lint final está em recibos/lint.2.txt.
- mapa_vivo mediu 174 casos nas três rotas às 9h, 14h, 17h45 e 20h. As quatro listas de parados ficaram vazias. Duas transições da praça falharam porque o teste herdou Corporativo. Depois de selecionar Saúde no teste, os oito casos de mapa_vivo::troca_de_luz passaram. Recibos mapa_vivo.1.txt e mapa_vivo_troca_de_luz.1.txt.
- A seleção padrão de vida_lugares só lê interiores. Na cópia, usei a mesma medição nos 12 novos fundos e em empresa_exterior_tarde, com e sem câmera. Passaram 13 casos. Nos 12 ambientes de vento a medição por máscara encontrou movimento de copa e céu. Recibo vida_poente.1.txt.
- Na orla às 18h a medição de evo_abertos detectou movimento de água, céu e folhas após a chegada, segunda visita, carregamento e uso da câmera. Recibo pw_orla.1.txt. Os 22 casos de evo_mar passaram, incluindo as ondas, as nuvens e a estabilidade do morro ao poente.
- Passaram 85 testes Python de áudio, vínculos, lugares, cidade aberta, rotina e exploração. Recibo python.1.txt. A comparação das artes está em geometria.txt.
- git diff --cached --check e git show --check limpos.

## Entrega e limpeza

Sem push. A integração, a revisão independente e a remoção posterior do worktree evo/cobertura ficam com a coordenação. Não usei Docker. Espaço livre no fim da conferência de 62,98 GiB em C e 105,23 GiB em X.

Retirei os roteiros temporários de captura e medição da cópia, as folhas intermediárias e os seis PNG substituídos da orla. A política bloqueou o comando de limpeza da cópia de teste de 2,23 GiB e de seu executor. A coordenação pode remover X:/dev-tmp/requirements-whisper/evolucao/poente-mapa/projeto e X:/dev-tmp/requirements-whisper/evolucao/poente-mapa/rodar.py após a conferência em 01/01/2027. Não há testes ativos nesta cópia. Preservar os recibos com os PNG (892 MiB) até a revisão da galeria pela coordenação. Os links em contato.html dependem desses arquivos.