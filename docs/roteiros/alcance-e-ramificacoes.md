# Alcance das histórias e orçamento de uma campanha

Os favores são opcionais e competem pelo tempo livre. **Não é possível concluir os 15 numa mesma campanha**, mesmo escolhendo caminhos curtos e deixando de lado continuidades opcionais. A cidade permite outras partidas e outras prioridades; não promete que uma única agenda contenha todo o conteúdo.

Aceitar, iniciar uma etapa, concluir a história, visitar seu retorno e esgotar todas as variantes são medidas diferentes. A impossibilidade abaixo se refere a **concluir as 15 histórias** numa campanha nova, pelo mapa e pelo calendário normais. Não afirma que todos os convites sejam mutuamente exclusivos. Escolhas alternativas como descartar uma foto e conservá-la também não podem ser resultados simultâneos da mesma lembrança.

## Tempo disponível

Favores usam os blocos `principal` e `legado`; as noites de terça e quinta não oferecem suas etapas. Em uma campanha nova, as oportunidades vão da semana 3 à 8. Energia baixa e horas extras podem reduzir o bloco. Um início atrasado em bloco do mesmo dia conserva um mínimo de 90 minutos, mas não aumenta estes tetos nominais.

| Rota | S3 | S4 | S5 | S6 | S7 | S8 | Teto nas seis semanas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Saúde | 210 | 210 | 210 | 210 | 210 | 210 | 1.260 min |
| Startup | 210 | 210 | 210 | 180 | 180 | 210 | 1.200 min |
| Corporativo | 180 | 180 | 180 | 180 | 180 | 180 | 1.080 min |

Fontes: [dados Saúde](../../game/data/intermissoes_saude.rpy), [Startup](../../game/data/intermissoes_startup.rpy), [Corporativo](../../game/data/intermissoes_corporativo.rpy), [início e descontos de bloco](../../game/logic/intermissao.rpy), [bloqueios de favores](../../game/logic/favores_mundo.rpy).

## Mínimo de atividade para as 15 conclusões

Contam somente etapas necessárias à conclusão. Viagens, presentes, retornos posteriores à conclusão, visitas reservadas, filmes alternativos, jardim e outras atividades não entram nesta soma.

| História | Etapas necessárias | Minutos |
|---|---|---:|
| Copa do Aterro | Combinar, conferir, remarcar e retorno | 105 |
| Mostra | Preparar e evento | 90 |
| Prova | Preparar, prova e devolutiva | 105 |
| Concurso de Joice | Preparar, confirmar, relato e retorno | 90 |
| Feira | Visita e escolha | 60 |
| Jantar | Refeição e tarefa | 60 |
| Cineclube | Preparar e sessão | 105 |
| Varal | Montagem | 45 |
| Campus pelo avesso | Dois passeios e seleção | 75 |
| Retrato de Joice | Saída curta | 30 |
| Portfólio de Nara | Revisão recebida | 45 |
| Catálogo de Sérgio | Revisão e primeira atualização | 60 |
| Academia | Página e quadro conferidos | 45 |
| Voluntariado | Calendário e devolutiva | 75 |
| Animais | Apresentação e devolutiva | 60 |
| **Total** | | **1.050** |

O concurso usa aqui a alternativa mais barata: receber o relato na semana 8 custa 15 minutos em vez de comparecer ao evento de 60 minutos na semana 7. O retorno pode seguir esse relato na própria semana 8. O retrato usa a saída de 30 minutos em vez de 45. Mesmo essas alternativas não tornam o conjunto viável. Os outros cinco favores (Final, agora vai; A conta que não fecha; Dois camisas 10; A plaquinha do Pingo; Uma página para os desenhos) pedem até 605 minutos a mais, somando todas as etapas.

Confirmar o concurso exige que o encontro semanal com Joice na **semana 6** tenha acontecido. Esse encontro é a ação `conversar`, de 30 minutos, e não é executado pela etapa de outro favor. Logo, há pelo menos **1.080 minutos de atividade** nas semanas 3–8. Os dois encontros exigidos para o retrato podem ser feitos antes, nas semanas 1–2; seus custos são deliberadamente ignorados neste limite inferior. Outros encontros e o deslocamento até Joice também são ignorados, favorecendo a hipótese de que tudo coubesse.

Fontes: [etapas e custos](../../game/data/favores_historias.rpy), [alternativas e ordem](../../game/data/favores_mundo.rpy), [gate do concurso e retrato](../../game/logic/favores_mundo.rpy), [custo de conversar](../../game/logic/intermissao.rpy), [registro do encontro](../../game/story/joice.rpy).

## Viagens obrigatórias e prova do limite

Os lugares iniciais são o prédio da equipe na Saúde, o casarão na Startup e a torre no Corporativo. Os quatro encontros da Copa ocupam semanas distintas: combinar na 3 ou 4; conferir em semana posterior, até a 5; remarcar na 6; retorno na 7 ou 8. Esses deslocamentos não podem ser todos fundidos numa única visita.

| Rota | Limite inferior adicional de viagem | Soma mínima | Teto | Resultado |
|---|---|---:|---:|---|
| Saúde | 4 visitas ao Aterro ×35; ao menos uma República ×15, Mercado ×10, Maré ×10 e Praça ×10 | 1.080 +185 = **1.265** | 1.260 | Excede por pelo menos 5 min |
| Startup | 4 visitas ao Aterro ×15; campus em três semanas distintas ×30; ao menos uma República ×10 | 1.080 +160 = **1.240** | 1.200 | Excede por pelo menos 40 min |
| Corporativo | Qualquer deslocamento obrigatório para fora da torre já custa mais que zero | **Maior que 1.080** | 1.080 | Sem margem sequer para a primeira viagem |

Os coeficientes são **limites inferiores de uma rota com vários destinos**, não o preço cobrado para cada viagem isolada. Para a Saúde, por exemplo, ir da equipe ao Aterro custa 35; incluir Mercado no mesmo passeio exige pelo menos mais 10. Somar o valor integral de todas as idas a partir da empresa contaria alguns trajetos duas vezes e não seria uma prova válida.

A desigualdade da Saúde foi conferida sobre os 31 subconjuntos não vazios desses cinco destinos, calculando o menor caminho aberto a partir do prédio e permitindo a melhor ordem e atalhos pela rede. Para cada subconjunto, o custo mínimo é pelo menos a soma dos coeficientes 35/15/10/10/10. Assim os coeficientes podem ser somados ao longo das semanas, mesmo agrupando atividades. As visitas extras exigidas são jantar na República, preparação do concurso no Mercado, evento da mostra na Maré e feira na Praça. Para a Startup, as três semanas de campus são 3 (preparações), 6 (confirmação do concurso e segundo passeio) e 7 (feira); combinar destinos com o Aterro não elimina o limite usado.

A conta não precisa impor todos os outros prazos ou gastos de energia: ela já excede os tetos em um cenário mais favorável que o jogo real. Portanto, não há agenda normal que conclua as 15 histórias. A conclusão decorre dos limites de tempo e viagem, independentemente da ordem escolhida.

Somar todas as etapas principais e continuidades declaradas dá **1.575 minutos**, antes de viagens. A soma ainda não inclui o jardim, os filmes alternativos ou o custo dos encontros de Joice. Essa medida descreve conteúdo disponível para distribuir entre partidas; não uma agenda única.

Fontes de viagem: [lugares, bairros e tempos](../../game/data/mapa_cidade.rpy), [salas dos favores](../../game/data/favores_mundo.rpy), [cálculo de trajeto](../../game/logic/intermissao.rpy).

## O que significa acessar todas as localidades

O cadastro contém 18 lugares do mapa. Isso não significa 18 interiores públicos. A **Subestação Caju é área restrita**, sem POI de visita para o protagonista; o mapa pode indicar Edson em campo, sem tornar o marcador uma entrada. Os outros 17 lugares têm acesso por salas, encontros ou espaços públicos, conforme rota e agenda.

Dentro de um mesmo lugar, salas podem ter permissões diferentes. Café público não abre escritório privado de outra rota. Casa de Joice exige convite e presença. Cabine do cineclube, estúdio da Passo Livre, mesa de artistas, bancada de reparos e sala de fazer exigem continuidade combinada. O quarto com lembranças depende de objetos próprios e destino escolhido. Biblioteca, areia e laboratório possuem horários próprios.

A validação de acesso precisa passar por `im_visitar` ou `im_executar`, incluindo seu trajeto e a sala mostrada. Testar que um PNG existe não demonstra acesso. Da mesma forma, uma sala restrita permanecer fechada nas condições contrárias é parte da validação correta.

## Evidências de execução

A suíte [revisao_percursos.rpy](../../game/tests/revisao_percursos.rpy) joga a campanha desde `Start`, escolhe a vaga, usa o mapa e recebe as mesmas respostas das telas. Ela não cria aceites, conclusões ou reservas por atribuição. O diagnóstico registra oferta, motivo de bloqueio, relógio, custo, sala visitada, versões da Copa e resultado final em JSON. Os grupos distribuem o conteúdo entre campanhas em vez de prometer uma sessão com tudo.

Os resultados executados e limites observados pertencem ao relatório de validação da entrega. Este guia mantém as regras e a prova de orçamento; não transforma a existência do teste em evidência de que cada percurso já passou.

## Ao ampliar o conteúdo

Recalcule o orçamento quando mudar etapas, duração, trajeto, janela ou bloco semanal. Aumentar um bloco noturno não disponibiliza favores por si só: o gate de bloco também participa do acesso. Uma nova sala precisa de uma oportunidade de visita compatível com a campanha e com a presença de quem acompanha. O teste consolidado compara os lugares e favores cadastrados aos percursos executados, para que um novo registro ainda sem cobertura produza uma lacuna visível.

[Roteiros](README.md) · [Favores](favores/README.md) · [Cidade e campus](atividades-comuns.md)
