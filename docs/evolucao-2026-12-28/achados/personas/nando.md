# Simulação: Nando

Simulação feita por IA (Claude Sonnet 5.6); não é pesquisa com jogadores e não aprova entregas.

**Objetivo:** aproveitar uma anotação da aula, redigir requisito e critério e rever a autoavaliação.
**Percurso:** Startup, semanas 2 e 3 (st_09, st_11, st_12), aula aberta e planejamento.
**Evidências:** capturas da versão 1.8.2 (commit 23a2d497), telas de teste, uma captura da universidade de 24/12 e leitura do código. Nada foi jogado ao vivo.

## Conseguiu o objetivo?

Em parte. Dá para escrever, revisar e guardar. A anotação da aula não aparece na hora de escrever. Hesitações: campo vazio, "Ver uma sugestão" antes de tentar e o que significa marcar "PENDENTE".

## Diário

1. `capturas/startup/00566.png` — "Checklist de quatro perguntas. Curto, gostei."
2. `capturas/startup/00576.png` — A caixa mostra só "Qual é o defeito do RF05?"; a frase do RF05 saiu da tela. "Espera, o que o RF05 dizia mesmo?"
3. Mesmo quadro — "A primeira opção é a mais comprida e já explica o porquê. Nem precisei pensar."
4. `telas/inspecao/atual/escrita_campo1_vazio.png` — "Parece um documento de verdade. Mas o cursor piscando... O pedido lá em cima já diz quase tudo. Copio?"
5. `telas/inspecao/atual/escrita_revisao_curta.png` — "Quatro 'PENDENTE' em texto solto. Isso é botão?"
6. `capturas/startup/00601.png` — "Tainá vai levar meu texto para a Bia. Quero ver a reação."
7. `folhas/startup/st_12_casa_sem3-1.jpg` — "Meu texto voltou! Mas a dúvida do mês fechado viria com qualquer coisa que eu escrevesse. E a Bia?"
8. `telas/inspecao/atual/plano_resultado.png` — "Aqui sim: diz o que ficou de fora e me deixa revisar."

## Achados

| Achado | Evidência | Efeito na pessoa (hipótese) | Gravidade | Como conferir em partida |
|---|---|---|---|---|
| Promessa sem retorno: "eu levo o seu texto e a gente vê se ela se reconhece nele". Depois da st_12 nada usa o texto na história; ele só fica no notebook e nas contagens. | `st_11_inspecao.rpy:176`; busca por `st_escrita` sem uso em st_13 a st_18 | Sente que escreveu para a gaveta | Alta | Escrever algo marcante e seguir até a semana 8 |
| Na maioria das decisões da Startup a opção adequada é a primeira: 20 de 23 menus, por contagem automática no código. O menu não embaralha. Na st_11 são as três, e também são as mais explicadas. | `st_11_inspecao.rpy:42,76,109`; `screens.rpy`, tela `choice` | Aprende a clicar em cima sem ler | Alta | Jogar escolhendo sempre a primeira e ver o resumo |
| O requisito em análise some quando o menu abre. | `capturas/startup/00576.png`; `st_11_inspecao.rpy:69-76` | Depende da memória ou do histórico | Média | Chegar ao menu do RF05 |
| Depois de um erro, "Releio... e corrijo a frase" é um menu de uma só opção; quem joga não corrige nada. | `st_11_inspecao.rpy:53-55` | A revisão vira um clique | Média | Errar o RF03 |
| O retorno sobre o texto só confirma: com os dois campos preenchidos e quatro marcas, vale qualquer conteúdo. "Associar critérios e evidências" só procura o trecho copiado. O jogo avisa que não julga o significado (decisão mantida), mas ninguém da equipe comenta nada. | `learning_activities.rpy` (`escrita_revisao`, `escrita_conferir_associacao`) | Não sabe se melhorou | Média | Escrever "a" nos dois campos e confirmar |
| A sugestão adotada inteira conta como "texto seu confirmado", sem distinção. | `escrita_adotar_sugestao`; `finais_tela.rpy:104` | Confunde o que escreveu com o que aceitou | Média | Adotar nos dois campos e ver o resumo |
| A escrita não mostra a nota da aula "Como outra pessoa confere isso?", justamente a que ajudaria. As ideias guardadas se aplicam a operações como planejamento e bancada. | `universidade.rpy:678-729`; `learning_activities.rpy` sem referência à universidade | Acha que a aula não serviu para escrever | Média | Guardar a ideia e chegar à st_11 |
| A origem já vem resumida como quase um requisito ("maior que zero... lista e total"); o caso vivo (R$ 45 no lugar de R$ 4,50) fica só nas falas. | `estado_startup.rpy` (`ST_ESCRITA_PEDIDO`) | Parafraseia o pedido | Média | Comparar pedido e sugestão |
| Itens do checklist sem caixa de marcação parecem texto. O destaque de foco é mais forte que o de "CONFERIDO". | `escrita_revisao_curta.png`, `escrita_revisao_longa_maior.png` | Dúvida sobre o que está marcado | Baixa | Passar o mouse nos itens |
| "R$ 100" quebra entre "R" e "$ 100" na opção. | `capturas/startup/00494.png` | Parece descuido de composição | Baixa | Abrir o menu do cancelamento na st_09 |

## O que não quer perder

- A caça à ambiguidade: marcar trechos, ter "iscas" já definidas e ver a frase reescrita (`telas/catalogo_interacoes_capturas/atual/catalogo_ambiguidade_resultado.png`; presente na st_09).
- A tela de escrita como documento, com o rascunho retomável e a frase honesta de que a equipe ainda precisa validar.
- O "muito" que vira a bolsa da Bia e o RF05 que vira o almoço sumindo.

## Três oportunidades

1. **(Ousada) Davi constrói exatamente o que Nando especificou.** Depois do texto livre, um cartão opcional com campos que quem joga preenche: valor antes, valor novo, total esperado, o que é recusado. A bancada do GranaGo executa esses campos. Sem "recusar zero", o ensaio aceita um gasto de R$ 0 e Lorena mostra a lista. O texto livre continua sem julgamento; quem responde são os campos.
2. **Bia lê o texto na segunda.** O requisito aparece citado numa cena curta. Bia pergunta "e se o mês já fechou?" e Nando escolhe: ajustar o critério, anotar como pergunta aberta ou deixar fora da 1.0. Se ajustar, o notebook mostra v1 e v2 lado a lado, com o que veio de sugestão marcado.
3. **Post-it da aula na margem do documento.** Na escrita, a ideia guardada aparece como um bilhete colado ("Comparar os dados antes e depois"), junto de um botão para reler a frase do pedido com os números de Bia. Quem não foi à aula vê só o checklist.
