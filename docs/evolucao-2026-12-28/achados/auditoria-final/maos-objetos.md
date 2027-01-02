# Mãos e objetos na 2.0.3

Revisão visual de 01/01/2027. Os caminhos de arte abaixo partem de `game/images/` e os de roteiro de `game/story/rota_corporativo/`.

## Correções

| Gravidade | Arquivo | Onde aparece | O que se via e o que mudou |
|---|---|---|---|
| Alta | `characters/co_legado/serious.png` | Preparação com Valéria, café, arquitetura, comemoração, codificação e implantação | Jorge parecia sustentar a caneca inclinada por um dedo dentro da borda. Agora fecha a mão na asa e apoia a caneca de faixa azul, em pé, sobre o antebraço. |
| Média | `evolucao/quarto/caneca_noite.webp` | Criado-mudo no fim do dia, nas três rotas | O ícone frontal do portfólio parecia flutuar perto do relógio. A nova pintura mostra o interior da caneca, as duas luzes do quarto e a sombra no tampo. |
| Baixa | `evolucao/quarto/bilhete_noite.webp` | Parede à direita da janela, na mesma tela | O retângulo de cor uniforme parecia um botão. O papel tem escrita, uma dobra e sombra junto à parede. |
| Baixa | `docs/catalogo/guia/{cenas,minis}/corporativo-*.webp` e `tools/guia/quadros.json` | Preparação (5 e 6), comemoração (4 e 5) e implantação (3 e 4) | Seis quadros do guia ainda mostravam a mão antiga. As novas capturas acompanham os horários e o elenco atuais. Na escolha da implantação, só Ingrid permanece em cena. |

## Continuidade a decidir

| Gravidade | Arquivo e momento | Observação |
|---|---|---|
| Baixa | `co_04_preparacao.rpy:122,142`, sala de arquivo | A narração descreve Jorge puxando e segurando uma pasta. A pose `thinking` mostra os óculos na mão e `serious` mostra os braços cruzados com a caneca. Para exibir a pasta nas mãos seria preciso outra pose ou um plano de detalhe. |
| Baixa | `co_14_comemoracao.rpy:62–71`, antes do anúncio da aposentadoria | A narração diz que Jorge tira os óculos. Em `neutral` eles já pendem do pescoço e continuam ali em `serious`. Mostrar o gesto exigiria uma pose de transição. |

Preservei o texto e as poses desses dois momentos. Nenhum outro caso claro de mão sobrando ou faltando, dedo atravessando objeto, objeto solto ou mudança de escala entre poses apareceu nas folhas.

## Cobertura

- As folhas reuniram 622 arquivos de personagens, incluindo retratos, figurinos e figurantes, com todas as 548 entradas de `game/data/rostos.json`. Usei as pastas de `tools/sombra_solas.py` e `evolucao/gente`. Comparei também 118 ilustrações de `cgs`, 602 quadros do guia, 244 imagens de objetos e 726 fundos, planos e componentes de cenário. As contagens incluem variantes e camadas, que podem aparecer em mais de uma folha.
- Em ampliação, conferi as mãos de Jorge nas poses `neutral`, `thinking`, `mesa_serious`, `ilha_serious`, `chegada`, `apoiado` e nas três `jorge_arquivo_*`. Conferi também a asa junto à perna de Rafa, a caneca escura de Joseph de braços cruzados e a caneca de Otávio na mureta e com o figurino de retorno. Os dedos envolvem as asas. A diferença aparente de tamanho acompanha o enquadramento.
- Nos cenários clicáveis, conferi o apoio de objetos nas mesas e balcões, incluindo o notebook e os itens da feira. A caneca de `evolucao/portfolio` continua na página da Joice e no detalhe de `ultima_imagem.rpy`. Esse detalhe ocupa o primeiro plano sobre fundo desfocado e não é um objeto clicável no tampo.

## Verificação

Comparei os quatro canais do PNG entre `f424cd21d` e `7961cc554`. Dos 1024 × 1536 pixels, 27.012 mudaram dentro da região da mão e da caneca (x de 551 a 718, y de 416 a 655, inclusive). **Zero pixels mudaram fora dela.** Os limites da área visível permaneceram iguais. Só o resumo do arquivo mudou em `game/data/sombra_solas.rpy`. Máscaras faciais, retratos e coordenadas das solas permaneceram iguais.

Reproduzi os enquadramentos no Ren’Py 8.5.3 com os comandos das cenas em uma cópia isolada. Valéria aparece nos dois pontos de `co_04_preparacao` (55 e 136). Mantive o elenco do roteiro em `co_07_cafe` (98), `co_13_arquitetura` (119), `co_16_codificacao` (53) e `co_18_implantacao_avaliacao` (108). Em 04:55 e 16:53 o monitor em primeiro plano cobre parte da base da caneca. A conferência foi por quadros selecionados, sem nova partida completa.

Em `game/scripts/mechanics/quarto_objetos.rpy`, os dois objetos acompanham a câmera parada, em deslocamento e com aproximação. De manhã, ambos ficam ausentes. As áreas de toque de 92 × 88 e as descrições foram preservadas. O teste de apoio em `tools/test_tampos.py` mede a base pela transparência da nova pintura.

Lint limpo e 31 testes Python de arte aprovados. As duas execuções locais do Ren’Py passaram com 8 e 21 casos (125 verificações ao todo), incluindo H08, `quarto_interativo`, `quarto_progresso` e as capturas. As seis imagens do guia medem 1280 × 720 e as miniaturas 256 × 144. Conferi os doze caminhos no HTML versionado e no gerado em memória.
