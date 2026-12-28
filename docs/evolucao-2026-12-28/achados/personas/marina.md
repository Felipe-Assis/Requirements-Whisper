# Simulação: Marina

Simulação feita por IA (Claude Sonnet 5.6); não é pesquisa com jogadores e não aprova entregas.

**Objetivo.** Saber o que um aluno demonstrou (caso ensaiado e entrega publicada), o que fez sozinho ou com apoio, e decidir se usa o jogo com 40 alunos.

**Percurso visto.** Saúde da entrevista ao epílogo, demo day da Startup e telas das oficinas, da escrita e do resumo; do Corporativo, só a oficina. As campanhas são do piloto automático, que não publica revisão na bancada: o "aluno" visto é o que não demonstrou nada.

## Conseguiu o objetivo?

Em parte. O painel "Demonstração da entrega" responde bem: separa comportamentos, aprendizagem e relações e declara o escopo. Marina hesita em três pontos: os totais de apoio não batem, não se vê quais decisões precisaram de ajuda e a letra final mistura competência com convivência.

**Uso em aula:** sim, como tarefa em casa de uma rota e discussão em sala. Não como nota, e ainda não como atividade fechada de 50 minutos.

## Diário

1. `capturas/saude/00209.png`: "Três jeitos de abrir uma entrevista. Dá para discutir em sala."
2. `capturas/saude/00505.png`: "'Casos não executados'. Ótimo: escrever o critério não é testar."
3. `capturas/saude/00527.png`: "Agora o aluno escreve. É o que eu quero ler depois."
4. `telas/catalogo_interacoes_capturas/atual/catalogo_saude_resultado.png`: "A recusa veio depois da gravação e a ficha ficou. Projeto isso na aula."
5. `capturas/saude/01532.png`: "Sem avaliação. Honesto. E 8 sem apoio, 10 com orientação."
6. `capturas/saude/01566.png`: "Agora são 8 de 21? Qual conto?"
7. `folhas/saude/desfecho.txt`, quadros 1543-1544: "'Os 0 casos de cadastro'. Isso vira piada no grupo."
8. `capturas/startup/01550.png`: "A Bia disse que já apagou um lançamento, e a prévia diz que não há revisão incorporada. Quem está certo?"

## Achados

| Achado | Evidência | Efeito na pessoa (hipótese) | Gravidade | Como conferir em partida |
|---|---|---|---|---|
| Painel e desfecho contam decisões diferentes na Saúde: o painel filtra só o prefixo `saude` e perde as `sa_ia_*` | `game/logic/avaliacao_projeto.rpy:80`, `game/logic/finais.rpy:33`; quadros 1532 (18) e 1566 (21) | Desconfia de todos os números | alta | Passar pela cena 17b e comparar painel e desfecho |
| "Os 0 casos de cadastro" quando nada foi incorporado | `game/logic/evolucao_saude.rpy:120-121`; `folhas/saude/desfecho.txt` 1543-1544 | Parece erro do relatório | alta | Terminar a Saúde sem publicar |
| A letra D a S+ soma até 30 pontos de convivência (amizades 15, vida 10, extras 5) aos 70 de trabalho | `game/data/finais.rpy:18-26`; `docs/guia/ranking-e-finais.md` | Não aceita a letra como evidência; um aluno sociável sobe de faixa | média (para aula) | Comparar duas partidas com a mesma entrega |
| O professor não vê quais decisões tiveram apoio: só totais e um exemplo | `game/scripts/mechanics/entrega_projeto.rpy:69-73`; `finais_citacoes` | Não sabe o que retomar em sala | média | Abrir painel e resumo no quarto |
| Não há exportação. O requisito escrito aparece no notebook ("Meu requisito e critério"), e o resto em telas separadas | `game/logic/correspondencia.rpy:181-190`; não achei gravação de relatório em `game/` | 40 alunos enviariam capturas soltas | média | Tentar entregar o resultado de uma partida |
| A história confirma sucesso sem demonstração: "oficialmente no ar, com monitoramento ativo"; na Startup, a Bia relata que já apagou um lançamento | quadros 1429 e 1534 (Saúde); 1545-1550 (Startup) | Aluno conclui que a bancada não importa | média | Terminar sem publicar |
| Testes da semana 7 são escolhidos, não executados: o nome do teste já traz o achado, e sai "maturidade 83%" | `scene_19_testes_seguranca.rpy:60-200` | Percentual passa impressão de medida | média | Jogar a cena escolhendo só nomes |
| Decisões valem as melhores até a meta (15 na Saúde). Com 21 respondidas, dá para errar 6 e ter 25/25 | `finais.rpy:54-57` | "25 de 25" não significa acerto total | baixa | Calcular com 15 certas e 6 revistas |
| "Vou mostrar para a Dra. Nathalia" não tem retorno | `scene_12_especificacao_requisitos.rpy:257`; busca por `saude_escrita` não acha outra cena | Falta a validação com quem pediu | média | Confirmar a escrita e seguir até o fim |
| Não há entrada para um trecho. Até o fim da inspeção e escrita (cena 12) são cerca de 6.500 palavras no caminho capturado | `folhas/saude/`, cenas 1 a 12 | Não cabe com segurança em 50 minutos (hipótese) | média | Cronometrar três estreantes |

**Praticado:** entrevista, classificação e inspeção (por escolha), escrita de requisito e critério (autoavaliada), priorização e ensaio na oficina.

**Mais contado que praticado:** validação com quem pediu, testes da semana 7, implantação e monitoramento.

O jogo declara, no painel e no resultado, que não certifica domínio.

## O que Marina adorou e não quer perder

- A evidência que fica desatualizada quando a solução muda, e o primeiro ensaio preservado.
- O aviso "autoavaliação não substitui um teste" e o texto livre sem julgamento automático.
- A orientação que o aluno pede, registrada sem ser tratada como falha.

## Três oportunidades

1. **"Folha para a aula"**: um botão no quarto gera um arquivo único com casos e resultados, revisão publicada, cada decisão (escolha e se houve apoio), requisito, critério e o que ficou fora do plano. Sem amizade nem letra. Ex.: "Duplicata aprovada na revisão 2; entrevista com apoio".
2. **"Aula de 50 minutos"**: no menu inicial, três pontos de partida com contexto em uma tela (Entrevista, Inspeção e escrita, Oficina), terminando na folha acima. Ex.: "Na GranaGo, um almoço apareceu duas vezes. Teste e publique".
3. **Ousada, "Seu critério volta para te cobrar"**: semanas depois, a Dra. Nathalia chega com um caso concreto ("a pessoa remarcou às 17h e o alerta já tinha saído"). O jogo mostra o critério que o aluno escreveu, e o aluno marca: "meu texto cobre", "contradiz" ou "não diz", podendo reescrever. As duas versões vão para a folha. O jogo não julga o significado.
