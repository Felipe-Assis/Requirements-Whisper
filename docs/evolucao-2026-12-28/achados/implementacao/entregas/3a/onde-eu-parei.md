# "Onde eu parei" na Startup

Uma linha por semana em que a partida foi salva. Cada frase fala só do que a pessoa já viu ao entrar naquela semana.
As opcionais dependem do estado indicado; sem ele, vale a frase comum.

| Salvou na semana | Você acabou de | Ficou no meio | Vem agora |
|---|---|---|---|
| 1 | chegar à GranaGo. A Tainá te deu o celular com o rascunho do aplicativo. | A Lorena estava lendo as avaliações de quem usa. | Conhecer a equipe e o jeito dela de trabalhar. |
| 2 | terminar a semana 1. No sábado, um lanche de R$ 7 apareceu duas vezes depois do túnel. | Você anotou a hora e o lugar, mas ninguém sabe ainda por que repetiu. | Preparar as perguntas e ouvir a Bia. |
| 3 | terminar a semana 2. Na sexta, a Bia mandou a foto do caderno em que ela confere os gastos. | O Otávio ficou de cruzar o horário do gasto repetido com os registros do servidor. | Escrever com a equipe o que o app tem que fazer. |
| 4 | terminar a semana 3. A equipe revisou os requisitos e a Lorena colou a lista no monitor. | O Otávio procurou o seu lanche nos registros. Ainda não disse o que achou. | Abrir a arquitetura do app e achar de onde vem a repetição. |
| 5 | terminar a semana 4. O beta passou de mil estudantes, com pizza no terraço. | A Lorena perguntou quantos desses mil voltam. | Escolher o que cabe na 1.0. |
| 6 | terminar a semana 5. O plano fechou com dois cartões, e a medida é quem volta ao app. | "Excluir gasto com confirmação" está no quadro com o seu nome. | Escrever os primeiros testes e o seu primeiro PR. |
| 7 | terminar a semana 6. O seu PR passou pela revisão do Davi e pelos testes da Lorena. | O aviso às 212 pessoas foi enviado. Dois dos onze acessos ainda não têm dono. | Planejar os testes antes de mandar a 1.0 para as lojas. |
| 8 | terminar a semana 7. A 1.0 foi enviada para as lojas na quinta. | Falta a resposta das lojas. | Decidir como liberar a versão e chegar ao demo day. |

## Quando houver estado

- Semana 4, `st_escrita_concluida` falso: "Ficou no meio" vira "O seu requisito sobre corrigir gasto ficou em rascunho." (já é a pendência de `logic/retomada.rpy:35`).
- Semana 5, `st_sabado` com `ficou` verdadeiro e `escolha` igual a `danilo` ou `guto`: "Você acabou de" pode ser "terminar a semana 4. No sábado, você ajudou o Danilo com a página da copa." ou "No sábado, você cozinhou com o Guto e a Lia." Quem saiu antes da hora fica com a frase comum.
- Semana 7, `st_candidata_efetiva() == "A"`: "Ficou no meio" pode ser "A Lorena escreveu no relatório que quem cancela ainda perde o gasto."
- Semana 7, `st_rafa_resultado == "conserto"`: "Você acabou de" pode ser "terminar a semana 6. O problema que apareceu na cozinha foi consertado com o Davi."

## Encaixe pedido

`game/logic/retomada.rpy`, função `retomada_contexto()`, ou `game/scripts/mechanics/retomada_resumo.rpy`, função `retomada_feito()`. O dono é quem juntar os textos das três rotas.
