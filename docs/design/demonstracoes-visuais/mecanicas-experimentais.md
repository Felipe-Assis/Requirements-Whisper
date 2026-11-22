# Mecânicas experimentais · Varal de chuva

Pacote NOV da [leva 3](execucao-demais-levas.md). O pedido era comparar gestos novos e encaixar um protótipo curto no [Varal](../../../game/story/favores/07_varal.rpy), sem mudar autorizações, destinos ou regras do favor.

## Três ideias

| Gesto | O que a pessoa faz | O que aprende | Por que ficou ou não |
| --- | --- | --- | --- |
| **Ensaio na corda** | Pendura as três impressões de Iara nos pregadores, troca a ordem e deixa o vento passar. | Ver um protótipo antes de decidir. A ordem muda a leitura: “manhã, tarde, noite” conta um dia; fora de ordem, são três janelas. Com vento, ninguém lê etiqueta, então a ordem precisa se explicar sozinha. | **Escolhido.** Usa o fundo do abrigo, o pregador e as fotos que já existem, e responde na hora. |
| Conferir a passagem | Empurra um carrinho pelo abrigo para ver se a passagem central continua livre com cada montagem. | Testar uma restrição que não é sobre a obra (acessibilidade do lugar). | Exige arte nova do carrinho e colisão com a montagem. A folha “O que cabe no abrigo” já registra a regra. |
| Refazer a etiqueta molhada | Compara a etiqueta borrada com o registro e com o que Iara diz, e escolhe o que vai no cartão. | Corrigir um dado consultando a fonte, não o palpite. | Repete a mecânica da questão da Prova (atualizar o registro e conferir). Melhor não duplicar. |

## Duas formas do ensaio

- **Arrastar e soltar** as fotos na corda. Natural no mouse, frágil com teclado, toque pequeno e texto maior.
- **Tocar na foto e depois no pregador** (escolhida). Funciona igual com toque, teclado e controle; cada toque já mostra o resultado.

## Como entrou

- **Onde o jogador encontra:** na primeira visita ao Varal, depois de aceitar o favor e de a ilustração da chuva sair. Quando Dora diz que as molhadas vão para secagem, aparece sobre a corda o botão “Pendurar as três para testar”. Ele fica disponível enquanto Iara fala em comparar as três e some antes da folha “O que cabe no abrigo”.
- **O que a tela mostra:** um close-up da corda do próprio abrigo (o mesmo recorte do fundo, de dia ou de noite), três pregadores nas mesmas posições da série em cena e o envelope com as três impressões. Iara comenta a ordem montada; “Deixar o vento passar” balança as fotos presas.
- **Saída:** “Voltar à conversa”, Esc ou clique direito. A fala continua de onde estava.
- **Movimento reduzido:** com transições desligadas ou movimento desligado nas preferências, a rajada vira uma inclinação fixa por 2 segundos, com a mesma frase.
- **Texto maior:** fontes do painel e dos botões aumentam; o comentário quebra em mais linhas sem cortar.
- **O que não muda:** nada é gravado no favor, não há pontos nem prazo. A composição continua sendo decidida na folha “O que aparece hoje”, e o retorno mostra só o que foi combinado. Avançar rápido passa pelas falas sem abrir o ensaio.

Código em [varal_ensaio.rpy](../../../game/scripts/mechanics/varal_ensaio.rpy); regressão em [tests/varal_ensaio.rpy](../../../game/tests/varal_ensaio.rpy), rodada pelo nome.

## Para o playtest

Perguntar se a pessoa notou o botão sem ajuda, o que esperava ao tocar no pregador e se a ordem montada mudou algo na escolha seguinte. Se ninguém abre o ensaio, testar o convite como opção de menu depois de “Quero comparar as três”; hoje ele não é menu para não interromper quem só quer seguir a conversa.
