# Presença do elenco — verificação

## Mudança

Quatro consumidores: Saúde semanas 2 e 3, Startup semana 3 e Corporativo semana 3. Cada um oferece uma conversa curta antes da tela livre de contatos. A escolha respeita contato conhecido e disponível, rota e semana; prioriza ação pessoal registrada, evita repetição entre candidatos igualmente pertinentes, considera faixas de afinidade e resolve empate de forma estável. Gênero não entra na seleção.

As dez vozes são Joseph, César, Lucas, Emily, Davi, Otávio, Lorena, Kauã, Jorge e Valéria. As cenas preexistentes de Emily e as demais mensagens da equipe permanecem; Joice não foi alterada. Uma frase sobre encontro anterior só aparece quando conversar/ajudar/mentoria constam em `im_feitas` naquela semana. Agenda, observação ambiental ou possibilidade de encontro não comprovam participação.

Aceitar grava somente a memória da rota/semana. Recusar não grava memória, não reduz amizade e não consome tempo ou energia. O conteúdo ocupa o período de revisão já narrado, sem alterar o relógio nem os custos do mapa. Não concede conquistas, contatos, recompensas ou progresso pedagógico.

## Evidência e limites

Os dez testes CPU passaram após a falha inicial pela ausência de implementação. O primeiro parser do SDK identificou `if` sem `eval` na nova suite; o teste foi corrigido antes de executar o produto. A primeira execução funcional passou com 23 casos/88 asserções; a extensão para consulta pura, registro único e quatro consumidores reais passou com 28 casos/102 asserções.

A inspeção das 24 capturas mostrou que o retrato preexistente de Lorena tinha resolução maior. O novo label passou a conter qualquer retrato em 420×420 antes do transform remoto existente, preservando proporção; nenhum arquivo de arte ou transform compartilhado mudou. A execução final após esse ajuste será registrada no manifesto desta etapa, sem reaproveitar captura anterior como atual.

Os quatro consumidores reais foram percorridos até seus convites e, recusando-os, até `contacts_screen`. O fixture oferece todos os candidatos da rota e usa afinidade válida para César, Joseph, Davi ou Kauã, sem critério de gênero; casos independentes verificam também mulheres elegíveis. As vinte combinações das dez vozes em texto normal/ampliado percorrem a conversa aceita até o retorno e conferem custos e amizade. Save/load e rollback voltam ao convite e removem o aceite; repetição da gravação não altera a memória novamente.

Áudio executado com driver dummy: não é audição artística. Testes dirigidos não equivalem à campanha inteira, à versão web ou a todos os estados de saves publicados. A validação dos hooks usa a leitura das quatro cenas e comparação com seu baseline, não supõe que regex comprove execução.

## Retratos dos favores

Dora, Iara, Lia, Guto, Nair, Nina e Ademar são uma entrega separada ainda dependente do manifesto do artista. Não estão integrados ou aprovados por esta suite. Guto permanece distinto de `npc_roommate`; Ademar é participante/pessoa filmada, não funcionário do cinema. Não foram criadas falas vazias para justificar retratos.

## Entrega seletiva

`manifesto-presenca-elenco.json` registra fontes atuais, quatro baselines antes dos hooks e evidências desta janela. A lista desta etapa não substitui ou regenera a lista congelada de mainquests/favores/fachadas. Não houve commit pelo worker, mudança no áudio, alteração de arte ou atualização de catálogos anteriores.

## Ajuste compartilhado solicitado pelo usuário

O feedback sobre Jorge flutuando no quarto mudou o destino visual: `retrato_remoto` agora conserva o show no estado da cena com alpha zero e a screen `say` renderiza a imagem dentro de sua moldura. A consulta verifica o transform aplicado e os atributos reais, escolhe a identidade de quem fala e ignora CG ativa; não altera SideImage, sprites em tela cheia ou os arquivos de arte.

A coluna do retrato ocupa 220×220, com proporção preservada; nome e texto começam em x340. Sem retrato, x180 e largura 1480 continuam iguais ao baseline. Texto normal/ampliado, fala longa de Jorge, 1920×1080 e janela 1280×720 foram capturados. O antes está separado do depois; o primeiro normalizador de tamanho acima descrito foi supersedido por esse encaixe compartilhado.

## Resultado final desta janela

32 casos / 146 asserções de presença passaram; a regressão de CGs passou em 10 casos / 41 asserções (total 42 / 187). Lint limpo de 13/11/2026 04:35 e dez testes CPU passaram. Foram inspecionadas 32 capturas finais em folha de contato, com leitura ampliada de Jorge longo em janela menor. As duas capturas anteriores ficam identificadas como antes. SDK liberado ao terminar; retratos novos de favores continuam fora deste aceite, aguardando arte.

Limpeza: a remocao da pasta propria `X:/dev-tmp/requirements-whisper/presenca-elenco` foi rejeitada pela politica automatica, mesmo com verificacao do caminho absoluto e LiteralPath; nao houve nova tentativa. Evidencias permanentes foram copiadas para esta pasta documental; o coordenador deve tratar a sobra indicada.
