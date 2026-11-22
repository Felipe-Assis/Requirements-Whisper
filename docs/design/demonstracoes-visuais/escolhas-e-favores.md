# Escolhas e favores: olhar, mexer e reencontrar

Este documento detalha a parte de escolhas e favores do plano [Demonstrações visuais nas campanhas e nos favores](../2026-11-22-demonstracoes-visuais-em-cena.md). Ele parte da seção [Escolher entre duas imagens](../2026-11-22-demonstracoes-visuais-em-cena.md#escolher-entre-duas-imagens), da tabela [Favores e reencontros](../2026-11-22-demonstracoes-visuais-em-cena.md#favores-e-reencontros) e do item 2 de [Ordem de trabalho e como avaliar](../2026-11-22-demonstracoes-visuais-em-cena.md#ordem-de-trabalho-e-como-avaliar). O cinema fica em outro documento.

A referência é o checkout em `1fb00535`. Os números de linha nos links valem para esse commit. Nada aqui foi implementado: são propostas com custo, estado envolvido e forma de validar.

## O problema em uma frase

Quase toda escolha dos favores chega como uma folha com três propostas escritas e um botão **Confirmar escolha**. O formato é honesto e acessível, mas depois do quinto favor ele soa como prova de múltipla escolha, mesmo quando nenhuma resposta é errada. A proposta é trocar parte dessas folhas por gestos que o próprio personagem faria: virar a página, pôr a foto na mesa, tirar um guarda-chuva do suporte, atender o telefone. A escrita de estado continua a mesma.

## O que já existe e deve ser preservado

### Mecanismos

| Peça | Onde está | O que faz hoje | Preservar |
| --- | --- | --- | --- |
| Folha de favor | [`screen favor_folha`](../../../game/story/favores/00_comum.rpy#L15) | Modal 1760×1000. À esquerda, cartões e imagem; à direita, propostas. Selecionar mostra a prévia; só **Confirmar escolha** devolve o valor. Esc e **Voltar à conversa** devolvem `False`. | A regra “selecionar não aplica, confirmar aplica”. O texto “Ao carregar um save, selecione novamente”. O retorno `False` como desistência sem efeito. |
| Questão da prova | [`screen prova_questao`](../../../game/story/favores/02_prova.rpy#L138) | Usa a folha com `solucao` e `orientacao`. **Ver uma orientação** destaca uma solução possível sem escolher por você. | A ajuda que explica sem selecionar. Os testes de [`prova_confirmacao`](../../../game/tests/prova_confirmacao.rpy#L13) cobrem isso. |
| Convite, presente e acesso | [`favor_historia_convite`](../../../game/story/favores/00_comum.rpy#L150), [`favor_historia_presente`](../../../game/story/favores/00_comum.rpy#L167), [`favor_historia_acesso`](../../../game/story/favores/00_comum.rpy#L178) | Menus fixos de autorização: aceitar, adiar ou recusar; aceitar a lembrança ou deixá-la; pedir ou não a visita extra. | Todos os três. São registros de consentimento, não perguntas de conteúdo. |
| Escrita de estado | [`favor_escolher`, `favor_retornar`, `favor_concluir`](../../../game/logic/favores.rpy#L107) | Grava cópias de `favores_dados` para que o rollback restaure escolha, etapa e item juntos. | Toda nova interação termina chamando os mesmos helpers, com as mesmas chaves e valores. |
| Objetos das salas | [`FAVORES_OBJETOS`](../../../game/logic/favores_mundo.rpy#L261) e [`screen favor_explorar`](../../../game/scripts/mechanics/favores_interacao.rpy#L146) | Cada sala do bairro mostra objetos condicionados ao estado do favor. Examinar não gasta tempo nem muda nada. | É o lugar certo para “voltar ao bairro e encontrar o efeito”. Só leitura. |
| Quarto | [`FAVORES_QUARTO_TIPO`](../../../game/data/favores_mundo.rpy#L294) e [`FAVORES_QUARTO_SLOTS`](../../../game/data/favores_mundo.rpy#L305) | Presentes aceitos podem ficar à vista na mesa ou na parede. | Posse única e destino escolhido pelo jogador. |
| Folhas compostas | [`FAVORES_ASSET_COMPOSTOS`](../../../game/data/favores_mundo.rpy#L335) e [`favor_asset_composto`](../../../game/logic/favores_mundo.rpy#L410) | Junta peças reais lado a lado, sem imagem nova. | O princípio “peças reais, nunca composto inventado”. |
| CGs dos favores | [`CGS.update`](../../../game/data/cgs.rpy#L44) e [`cg_mostrar`](../../../game/scripts/mechanics/cgs.rpy#L36) | Ilustração de tela cheia na camada `cg`, com retirada e preferência de transição. | Momento e retirada atuais. |
| Acessibilidade | [`texto_maior_ativo`](../../../game/screens.rpy#L19), preferência de movimento em [`reacoes_visuais.rpy`](../../../game/scripts/mechanics/reacoes_visuais.rpy#L148) | Texto maior por `persistent.texto_maior`; movimento só com `persistent.vida_movimento` e transições ligadas. | Mesma informação com movimento reduzido. |

### Arte pronta que o jogo ainda não usa

Uma busca por nome em `game/`, `docs/` e `tools/` não encontrou uso para estes arquivos. Eles resolvem boa parte dos pilotos sem gerar imagem.

| Arquivo | O que mostra | Uso proposto |
| --- | --- | --- |
| [`sergio_expositor_catalogo.png`](../../../game/images/favores/objetos/sergio_expositor_catalogo.png) | Expositor de madeira com dois compartimentos. À esquerda, três cartões em pilha; à direita, dois. | Balcão de Sérgio depois do retorno, quando a abertura escolhida foi `catalogo`. |
| [`sergio_expositor_vitrine.png`](../../../game/images/favores/objetos/sergio_expositor_vitrine.png) | O mesmo expositor com um cartão largo e uma tira estreita em cada compartimento: peça e história lado a lado. | Balcão depois do retorno, com abertura `vitrine`. |
| [`folha_prova_em_branco.png`](../../../game/images/favores/artefatos/folha_prova_em_branco.png) | Folha pautada sem marcas. | Prova durante as questões. |
| [`folha_prova_respostas.png`](../../../game/images/favores/artefatos/folha_prova_respostas.png) | A mesma folha com três linhas de resposta a lápis, sem correção. | Prova logo depois da entrega. |
| [`jantar_mesa_aberta.png`](../../../game/images/favores/objetos/jantar_mesa_aberta.png) e [`jantar_mesa_recolhida.png`](../../../game/images/favores/objetos/jantar_mesa_recolhida.png) | Mesa extensível aberta e recolhida, recortadas em RGBA. | Expansão do Jantar e retorno à cozinha. |

As duas folhas usadas hoje são [`folha_prova_corrigida.png`](../../../game/images/favores/artefatos/folha_prova_corrigida.png), com círculos e marcas de correção, e [`folha_prova_revisada.png`](../../../game/images/favores/artefatos/folha_prova_revisada.png), que o item mostra quando existe `nota_revisada` ([`favor_item_imagem`](../../../game/logic/favores_mundo.rpy#L425)).

### Onde a repetição pesa

| Padrão | Ocorrências | Leitura |
| --- | --- | --- |
| Convite com três saídas | 14 chamadas; a Copa tem um menu próprio com as mesmas três saídas | Necessário. Fica. |
| Presente aceitar/deixar | 13 chamadas | Necessário como registro. A forma pode mudar: o objeto aparece e o jogador o pega ou devolve. |
| Acesso pedir/não pedir | 11 chamadas | Necessário. Fica como está. |
| Folha com duas ou três propostas escritas | 2 a 5 por favor | É aqui que mora o “quiz”. Nem toda folha deve mudar. Mudar só onde olhar, mexer ou ouvir faz parte da escolha. |

## Repertório de interações

Cada tipo abaixo tem um objetivo narrativo, um retorno que o jogador vê e um custo estimado. O custo considera uma pessoa que já conhece o projeto: **baixo** é até meio dia com tela e teste, **médio** é um a dois dias, **alto** pede arte nova ou mexe em mais de uma cena.

| Interação | Objetivo narrativo | Retorno observável | Custo |
| --- | --- | --- | --- |
| **Duas miniaturas com consequência** | O personagem mostra duas versões reais e pede que você escolha qual abre primeiro. | A versão escolhida reaparece depois no mundo, igual à miniatura. | Baixo a médio |
| **Ensaio sem punição** | Testar a escolha com um caso fictício antes de confirmar: um telefonema, uma leitura em voz alta, alguém passando. | Um destaque mostra onde o caso encontra a resposta em cada versão. Nada é gravado. | Baixo |
| **Mexer diretamente** | Fazer a ação que a pergunta descrevia: tirar um guarda-chuva, recolher a mesa. | O objeto muda na hora e a ficha ao lado também muda, ou não. | Médio |
| **Ordenar na mesa** | Montar uma sequência com peças que você mesmo produziu. | A legenda se reescreve a cada troca; o personagem reage à primeira e à última peça. | Médio |
| **Clicar numa parte da imagem** | Apontar o que fez você parar, em vez de ler três descrições. | A parte escolhida ganha moldura e vira o ponto de partida da cena seguinte. | Médio, com hotspots medidos |
| **Observar ou pular** | Deixar um momento acontecer sem pedir decisão. | O jogador pode seguir; quem olha encontra um detalhe que outra fala confirma. | Baixo |
| **Pegar ou devolver o objeto** | Substituir o menu de presente pelo gesto. | O objeto vai para a mochila ou fica na mão de quem ofereceu. | Baixo, uma tela comum |

## Classificação das propostas

**Piloto** entra na primeira leva e tem detalhamento completo abaixo. **Expansão** reaproveita o que o piloto provar. **Descarte** foi avaliado e não deve voltar sem motivo novo.

| Proposta | Favor | Interação | Classe | Motivo |
| --- | --- | --- | --- | --- |
| Duas páginas clicáveis, ligação de teste e expositor na volta | Catálogo | Miniaturas, ensaio, reencontro | **Piloto** | Toda a arte existe. A escolha fica entre duas prioridades legítimas. O retorno já fala da escolha, mas ainda não a mostra. |
| Folha que acompanha a prova | Prova | Observar | **Piloto** | Correção de coerência: a questão 1 mostra a folha já corrigida antes da entrega. As quatro folhas existem. |
| Questão 1 com suporte manipulável | Prova | Mexer diretamente | **Piloto** | É a pergunta que Helena repete na devolutiva (“Tira um guarda-chuva do desenho”). Troca o quiz por ação sem mudar a nota. |
| Mesa de montagem com cartões dos quadros reais | Campus Avesso | Ordenar na mesa | **Piloto** | Corrige a série fixa e permite as seis ordens, não só três. Usa a mesa vazia da CG. |
| Primeira borda como pontos de um lugar | Campus Avesso | Clicar numa parte | **Expansão** | Depende de uma imagem do corredor com banco, placa e janelas no mesmo quadro. A folha atual funciona até lá. |
| Fotos que faltam na série | Campus Avesso | Arte nova | **Expansão** | Oito dos nove quadros não têm foto. O cartão de lugar resolve o piloto; as fotos melhoram depois. |
| Duas vistas da mesa e o caminho da panela | Jantar | Miniaturas, mexer | **Expansão** | As duas mesas existem. A cena já funciona; vale fazer depois do Catálogo provar o formato. |
| Duas aberturas da vitrine | Portfólio | Miniaturas | **Expansão** | As placas `nara_placa_tema` e `nara_placa_processo` já aparecem no corredor. Falta a prévia antes da escolha. |
| Aviso antigo e novo no celular de Renato | Copa | Miniaturas, ensaio | **Expansão** | O formato já é escolhido em [`copa_site`](../../../game/scripts/mechanics/campeonato.rpy#L148) por texto. A leitura em voz alta para quem está sem internet já existe no retorno. |
| Ordem dos três cartões arrastável | Mostra | Ordenar | **Expansão** | Hoje são três ordens prontas. Reusa a mesa do Campus Avesso. |
| Presente como objeto na mão | 13 favores | Pegar ou devolver | **Expansão** | Reduz o menu repetido sem tirar o consentimento. Uma tela comum resolve todos. |
| Arrastar como único gesto | Todos | — | **Descarte** | Exclui teclado e parte do toque. Arrastar só como atalho de um botão **Mover**. |
| Pontuar a ordem das fotos ou o formato da loja | Campus, Catálogo | — | **Descarte** | Inventaria um certo e um errado onde a história trata as opções como escolhas de gosto e prioridade. |
| Nova votação sobre a peça de Joice | Concurso | — | **Descarte** | A decisão é de Joice. O plano base já pede só a comparação dos dois croquis. |
| Moldura de câmera na Foto da Joice | Foto da Joice | — | **Descarte** | A prévia é privada. Um visor reforça a sensação de vigiar quem pediu para ser lembrada. |
| Cronômetro na prova | Prova | — | **Descarte** | Pune leitura lenta e texto maior. A prova já tem limite narrativo. |

## Piloto 1 · Catálogo do Sérgio

### O que existe

A preparação mostra três cartões com a condição de cada peça ([folha de objetos](../../../game/story/favores/11_catalogo.rpy#L20)). Em seguida, uma folha com duas propostas escritas pergunta como abrir a loja ([escolha atual](../../../game/story/favores/11_catalogo.rpy#L22)). A escolha grava `favor_escolher("catalogo", "formato", "catalogo" | "vitrine")` ([linha 25](../../../game/story/favores/11_catalogo.rpy#L25)). No retorno, Sérgio diz onde a luminária foi parar conforme o formato ([retorno](../../../game/story/favores/11_catalogo.rpy#L50)), mas o balcão do bairro continua mostrando luminária, caixa e vaso soltos, iguais para as duas escolhas ([`favor_galeria_balcao`](../../../game/logic/favores_mundo.rpy#L275)). A folha anotada que ele entrega lê as escolhas e não as usa ([texto do documento](../../../game/logic/favores_mundo.rpy#L489)).

As duas opções são legítimas. **Catálogo** põe primeiro o que pode ser consultado agora e manda a luminária para Reservados. **Vitrine** mantém peças e histórias juntas, com o estado ao lado de cada uma. Nenhuma é a resposta certa, e o piloto não deve sugerir uma.

### Batidas

| Batida | O que acontece | Estado |
| --- | --- | --- |
| Entrada | O telefone toca, como no começo da cena. Sérgio ignora: “Deixa tocar. Primeiro decide o que essa pessoa vai achar quando abrir a página.” Ele vira o caderno de prévias para o jogador. | Nada muda. |
| Ação 1 | Duas miniaturas lado a lado: **Abrir pelo que pode ser consultado** e **Peças e histórias juntas**. Tocar ou focar uma miniatura a amplia um pouco e mostra a leitura equivalente embaixo. | Variável local da tela. |
| Ação 2, opcional | Botão **Atender a ligação de teste**. Uma pessoa fictícia pergunta pela luminária verde. Nas duas miniaturas, o ponto onde ela encontra a resposta ganha moldura e número de passos. | Variável local. Nada gravado. |
| Resposta | Com uma miniatura selecionada, aparece “Página inicial: …” e **Confirmar esta abertura**. Sérgio comenta a escolha com a fala que já existe. | `favor_escolher("catalogo", "formato", valor)`. |
| Saída | A cena segue para a manutenção (lista ou cartão), sem mudança. | Igual a hoje. |
| Reencontro | No balcão da galeria, depois do retorno, o expositor mostra o arranjo escolhido. Examinar a caixa mostra o texto do risco escolhido no retorno. | Só leitura de `formato`, `risco` e da etapa `retorno`. |

### Texto exemplo

Sérgio, abrindo a prévia:

> Sérgio: Duas páginas. As duas dizem a verdade. Só não dizem na mesma ordem.

Ligação de teste, igual nas duas versões:

> Voz no telefone: Oi, a luminária verde ainda está aí?
>
> Sérgio: Procura com ela. Onde a pessoa acha a resposta?

Leitura do ensaio na miniatura **Catálogo**:

> Primeira tela: Caixa de costura · Disponível para consulta. A luminária aparece em **Reservados**, no segundo bloco: “Reservada até sexta”.
>
> Sérgio: Achou em dois passos. Não viu a história do fio.

Leitura do ensaio na miniatura **Vitrine**:

> Primeira tela: três peças com as histórias. No cartão da luminária: “Reservada até sexta”, ao lado do fio trocado por Rosa.
>
> Sérgio: Leu a história antes. Chegou no “reservada” do mesmo jeito.

Uma segunda ligação, com um botão **Outra ligação**, pergunta pelo vaso azul. Em **Catálogo**, a resposta está em “Arquivo de reparos · exemplo já entregue”. Em **Vitrine**, ela fica no próprio cartão do vaso, com “Já entregue”. As falas de Sérgio continuam descrevendo o caminho, sem nota nem medalha. Depois de confirmar, valem as falas atuais das [linhas 27 e 29](../../../game/story/favores/11_catalogo.rpy#L27).

### Tela em 1920×1080

```
┌──────────────────────────────────────────────────────────────────────────────┐
│ Duas maneiras de abrir a loja                     Página local · sem compra │
│ ┌──────────────────────────────┐   ┌──────────────────────────────┐          │
│ │ A · Pelo que pode ser        │   │ B · Peças e histórias juntas │          │
│ │     consultado agora         │   │                              │          │
│ │ ┌────────┐                   │   │ ┌────────┐ ┌────────┐ ┌────┐ │          │
│ │ │ Caixa  │ Disponível        │   │ │Lumin.  │ │ Caixa  │ │Vaso│ │          │
│ │ └────────┘ para consulta     │   │ │Reserv. │ │Consulta│ │Entr│ │          │
│ │ Reservados: Luminária ·      │   │ │até sex │ │        │ │egue│ │          │
│ │   até sexta                  │   │ └────────┘ └────────┘ └────┘ │          │
│ │ Arquivo de reparos: Vaso     │   │ “Fio trocado por Rosa…”      │          │
│ └──────────────────────────────┘   └──────────────────────────────┘          │
│ Leitura: Caixa primeiro. Luminária em Reservados. Vaso no arquivo, sem compra.│
│ [Atender a ligação de teste]  [Outra ligação]                                │
│ Página inicial: A · Pelo que pode ser consultado      [Confirmar esta abertura]│
│                                    [Desfazer seleção]  [Voltar à conversa]   │
└──────────────────────────────────────────────────────────────────────────────┘
```

- Painel no mesmo estilo `nb_painel`, 1760×1000, centralizado. Cada miniatura tem 800×470. O conteúdo é desenhado no Ren’Py com os textos dos cartões atuais; os cartões podem usar os recortes de [`sergio_cartao_*`](../../../game/images/favores/artefatos/sergio_cartao_caixa.png) como imagem pequena.
- A leitura equivalente fica sob as miniaturas, em uma linha por estado, com o mesmo texto da prévia atual.
- A moldura do ensaio é um contorno de 4 px mais o texto “Resposta aqui · 2º bloco”. A cor nunca é o único sinal.

### Variante `small`

```
┌───────────────────────────────────────┐
│ Duas maneiras de abrir a loja         │
│ [ A · Consultável ] [ B · Histórias ] │  ← abas, uma miniatura por vez
│ ┌───────────────────────────────────┐ │
│ │ miniatura escolhida, largura total│ │
│ └───────────────────────────────────┘ │
│ Leitura equivalente em texto           │
│ [Ligação de teste]                     │
│ [Confirmar esta abertura] [Voltar]     │
└───────────────────────────────────────┘
```

As abas trocam a miniatura sem selecioná-la. Selecionar continua sendo um botão próprio dentro da miniatura (**Escolher A**), para que trocar de aba não pareça confirmar.

### Toque, teclado e foco

- Cada miniatura inteira é um `button` com `alt` igual à leitura equivalente. Clique ou toque seleciona. Setas esquerda e direita trocam o foco entre as duas; Enter seleciona.
- Ordem de foco: miniatura A, miniatura B, **Atender a ligação de teste**, **Outra ligação**, **Confirmar esta abertura**, **Desfazer seleção**, **Voltar à conversa**.
- O foco inicial fica na miniatura A, sem selecioná-la. **Confirmar** fica insensível até haver seleção, como hoje.
- Esc, botão direito e **Voltar à conversa** devolvem `False`, e a cena trata como hoje ([linha 23](../../../game/story/favores/11_catalogo.rpy#L23)).

### Texto maior e movimento reduzido

- Com texto maior, os textos internos passam de 24 a 30 e as miniaturas ganham altura. Com 1920×1080, as duas ainda cabem lado a lado. Na variante `small`, ficam as abas.
- Com movimento ligado, a moldura do ensaio pisca uma vez (0,3 s) e a miniatura focada cresce 3 %. Com movimento reduzido, a moldura aparece fixa e a miniatura não cresce. O texto “Resposta aqui” existe nos dois casos.
- O som do telefone ([`phone_rining.ogg`](../../../game/audio/effects/phone_rining.ogg)) toca só ao pedir o ensaio e passa pela regra de áudio da interface. A legenda “O telefone toca” aparece mesmo sem som.

### Voltar, pular e rollback

- A tela é um `call screen`; o avanço rápido para nela, como na folha atual.
- Antes de confirmar, nada é gravado. Desfazer volta para a fala anterior sem efeito.
- Depois de confirmar, `favor_escolher` grava uma cópia; o rollback restaura o registro anterior junto com a fala.
- O ensaio usa só variáveis da tela. Repetir, carregar ou voltar não registra telefonema.

### Estado e saves

| Item | Leitura ou escrita | Muda? |
| --- | --- | --- |
| `favores_dados["catalogo"]["escolhas"]["formato"]` | Escrita na confirmação | Não. Mesmos valores `catalogo` e `vitrine`. |
| `escolhas["risco"]`, `escolhas["manutencao"]` | Leitura no expositor e na caixa | Não |
| `etapas["retorno"]` | Leitura para mostrar o expositor | Não |
| Ensaio do telefone | Variável de tela | Novo, transitório, fora do save |

Saves antigos com o favor concluído passam a ver o expositor na próxima visita ao balcão, porque a regra lê o estado existente. Se `formato` não existir, nenhum expositor aparece e os objetos antigos continuam.

### O que precisa mudar

1. Uma tela nova, por exemplo `favor_comparar_paginas(titulo, previas, origem)`, que devolve o mesmo valor da folha atual. A folha de três objetos continua antes dela.
2. Na [linha 22](../../../game/story/favores/11_catalogo.rpy#L22), trocar a folha de propostas pela tela nova. As linhas 23 a 29 seguem iguais.
3. Em [`FAVORES_OBJETOS["favor_galeria_balcao"]`](../../../game/logic/favores_mundo.rpy#L275), acrescentar dois objetos `expositor`, um por formato, visíveis com `_fetapa("catalogo", "retorno")`. Como a luminária some nessa mesma etapa, o expositor usa a área dela: centro em (650, 945), tamanho (360, 240). Conferir por captura para não cobrir a caixa em (960, 960).
4. Trocar o texto fixo da caixa por um que leia `risco`: “Risco visível na tampa; ver foto” ou “Foto de detalhe pendente”.
5. No texto de [`sergio_folha_catalogo`](../../../game/logic/favores_mundo.rpy#L489), incluir a abertura escolhida. A variável `e` já está lá.

Textos sugeridos ao examinar o expositor:

- `catalogo`: “Na frente, os cartões do que dá para consultar hoje. No outro compartimento, Reservados e Peças que passaram por aqui. Sérgio troca um cartão de lugar quando a peça muda.”
- `vitrine`: “Cada peça tem o cartão grande e uma tira com a história e o estado. ‘Já entregue’ fica escrito, não escondido.”

### Validação

- Teste de tela: as duas miniaturas recebem foco, **Confirmar** fica insensível sem seleção, o ensaio não altera `favores_dados`, Esc devolve `False`.
- Teste de estado: depois da etapa `retorno`, `favor_objetos_visiveis("favor_galeria_balcao")` contém o expositor certo para cada formato e não contém a luminária.
- O teste existente [`catalogo_rascunho_nao_muda_a_pagina_publica`](../../../game/tests/evolucao_favores_11_15.rpy#L115) precisa continuar passando.
- Captura em 1920×1080 com texto normal e maior, e na variante `small`.
- Sessão com uma pessoa estreante: ela consegue dizer qual página abre primeiro e reconhece o arranjo no balcão na visita seguinte?

## Piloto 2 · Prova: a folha que acompanha a prova

### O que existe

A questão 1 passa `favor_historia_asset("folha_prova", "artefatos")` ([linha 40](../../../game/story/favores/02_prova.rpy#L40)). Esse composto aponta para `folha_prova_corrigida` ([composto](../../../game/data/favores_mundo.rpy#L342)). Ou seja: a pessoa vê uma folha com marcas de correção antes de responder. A devolutiva usa a mesma imagem ([folha devolvida](../../../game/story/favores/02_prova.rpy#L87)). As folhas em branco e com respostas existem e não são usadas.

### Correção de coerência

| Momento | Folha hoje | Folha proposta |
| --- | --- | --- |
| Questões 1 e 2, antes de entregar | Corrigida | `folha_prova_em_branco` |
| Depois de **Entregar estas respostas**, enquanto Helena recebe | Nenhuma | `folha_prova_respostas`, com a fala “Recebi. Vou devolver com os comentários ao lado” |
| Devolutiva, primeira abertura | Corrigida | `folha_prova_corrigida` |
| Devolutiva, depois de completar a revisão | Corrigida | Corrigida e `folha_prova_revisada` lado a lado, como a narração já descreve na [linha 99](../../../game/story/favores/02_prova.rpy#L99) |
| Item na mochila | Corrigida ou revisada | Sem mudança |

Implementação: três nomes novos no composto, por exemplo `folha_prova_branco`, `folha_prova_entregue` e `folha_prova_par`, e cada chamada passa o nome do momento. Nenhum estado novo; a revisão já é lida por `nota_revisada`.

### Questão 1 com o suporte na mão

A devolutiva de Helena pede exatamente uma ação: “Tira um guarda-chuva do desenho. Qual número a próxima pessoa encontra? E como você confere?” ([linha 79](../../../game/story/favores/02_prova.rpy#L79)). A proposta é fazer a questão 1 assim, mantendo a questão 2 como escrita, porque ela é sobre uma dúvida, não sobre um objeto.

| Batida | O que acontece | Estado |
| --- | --- | --- |
| Entrada | O caso aparece como hoje. Ao lado, um suporte com quatro guarda-chuvas e uma ficha que diz **Disponíveis: 4**. | Nada. |
| Ação | Três controles: **Retirar um guarda-chuva**, **Atualizar a ficha** e **Comparar ficha e suporte**. Um quarto controle, **Destacar o título**, deixa o título mais legível. Retirar tira um do suporte; a ficha continua 4 até ser atualizada. Comparar mostra “Suporte: 3 · Ficha: 3 · conferem” ou “Suporte: 3 · Ficha: 4 · não conferem”. | Variáveis de tela. |
| Resposta | Uma linha de rascunho resume o que você fez: “Retirada registrada; ficha atualizada para 3; comparação feita.” | Variáveis de tela. |
| Saída | **Usar como resposta** devolve a chave antiga: retirar + atualizar + comparar → `registro_verificacao`; retirar + atualizar → `registro`; só destacar o título, sem atualizar → `aparencia`. | `favor_escolher("prova", "resposta_1", chave)`, como hoje. |

Casos de borda, todos com retorno sem penalidade:

- Comparar sem atualizar mostra a diferença e não grava nada. O rascunho diz “a ficha ainda anuncia 4”.
- Atualizar sem retirar não muda o número: “Ninguém retirou ainda. A ficha continua 4.”
- **Recomeçar o caso** devolve o suporte a quatro.
- Qualquer combinação que não caiba nas três chaves (por exemplo, retirar e não fazer mais nada) é resumida no rascunho e só pode ser usada depois de escolher uma das três respostas no texto. Assim, `favor_prova_nota` ([linha 186](../../../game/data/favores_historias.rpy#L186)) e `favor_prova_anotacao` continuam iguais.
- **Ver uma orientação** continua existindo e explica o critério sem fazer os movimentos por você.

Texto exemplo:

> Helena: Faz no suporte o que você escreveria. Eu leio o que ficou na ficha.
>
> Rascunho: Retirada feita. Suporte: 3. Ficha: 4.
>
> Helena, só se você pedir orientação: A próxima pessoa vai ler a ficha, não o suporte.

### Tela em 1920×1080

```
┌──────────────────────────────────────────────────────────────────────────────┐
│ Questão 1 · o que muda?                      Rascunho · pode ser revisto     │
│ ┌───────────────────────────────┐  ┌────────────────────────────────────┐    │
│ │ Caso fictício (texto atual)   │  │  suporte        ficha              │    │
│ │                               │  │  ▮ ▮ ▮ ▯        Disponíveis: 3     │    │
│ │ folha em branco (pequena)     │  │                                    │    │
│ └───────────────────────────────┘  │ [Retirar] [Atualizar] [Comparar]   │    │
│                                    │ [Destacar o título] [Recomeçar]    │    │
│                                    │ Rascunho: Retirada registrada; …   │    │
│                                    └────────────────────────────────────┘    │
│ [Ver uma orientação]   [Usar como resposta]   [Voltar à conversa]             │
└──────────────────────────────────────────────────────────────────────────────┘
```

- Variante `small`: o suporte vai para cima, a ficha logo abaixo, e os botões em duas linhas de largura total. O caso fica numa área com rolagem.
- Foco: botões de ação na ordem de leitura; o suporte não é focável, porque o estado aparece em texto na ficha e no rascunho.
- Texto maior: números da ficha em 44, rascunho no tamanho da folha.
- Movimento: o guarda-chuva sai do suporte em 0,2 s; com movimento reduzido, a vaga só aparece vazia.
- Voltar e carregar: o rascunho é de tela. Carregar um save no meio da questão reabre o suporte com quatro, como o texto atual já avisa na folha.

### Arte

O piloto pode começar com formas nativas: quatro retângulos arredondados com rótulo, e uma vaga vazia tracejada. A versão ilustrada é opcional e tem prompt na seção de arte.

### Estado, saves e validação

- Chaves iguais: `resposta_1`, `resposta_2`, `entregue`, `nota_original`, `revisao`, `nota_revisada`, `interrompida`.
- Saves antigos com a prova entregue não reabrem a questão. Os que estão no meio da questão voltam ao suporte inicial.
- Os testes de [`prova_confirmacao`](../../../game/tests/prova_confirmacao.rpy#L38) precisam ser ajustados para usar os controles e continuar verificando que a orientação não seleciona, que Esc não entrega e que o [rollback](../../../game/tests/prova_confirmacao.rpy#L128) reabre a questão sem reaplicar a resposta.
- Novo teste: cada combinação de controles gera a chave esperada, e a nota calculada é igual à de hoje para a mesma chave.

## Piloto 3 · Campus Avesso: a mesa de montagem

### O que existe

- A primeira folha diz “Prévia, ainda sem foto”, mas mostra três fotografias prontas ([linha 27](../../../game/story/favores/08_campus_avesso.rpy#L27)).
- O segundo passeio grava três quadros conforme a direção: `banco/corrimao/sala`, `silencio/cadeiras/cartaz` ou `janelas/sombra/reflexo` ([linha 51](../../../game/story/favores/08_campus_avesso.rpy#L51)). Os nomes e descrições estão em [`FAVOR_CAMPUS_QUADROS`](../../../game/data/favores_historias.rpy#L141).
- A seleção sempre mostra o mesmo composto `campus_fotos_serie`, que junta banco, corredor e bebedouro ([composto](../../../game/data/favores_mundo.rpy#L338)). Bebedouro e corredor não são quadros da história. A foto do banco não mostra a emenda descrita.
- A seleção oferece só três das seis ordens possíveis ([linha 73](../../../game/story/favores/08_campus_avesso.rpy#L73)).
- A CG da seleção mostra Joice segurando três cartões em branco sobre uma mesa grande e vazia ([CG](../../../game/images/cgs/favor_campus_avesso.png)). A metade de baixo da imagem é tampo livre.

### Proposta

1. **Cartão de lugar.** Cada quadro aparece como um cartão: a foto real quando existe e casa com o quadro, ou um cartão de papel com o título e a descrição curta de `FAVOR_CAMPUS_QUADROS`. No piloto, só `banco` usa foto. Na primeira folha, os três lugares aparecem como cartões sem foto, coerentes com “ainda sem foto”.
2. **Mesa de montagem.** Na etapa `selecionar`, a CG continua na tela. Os três cartões entram no tampo, em três vagas numeradas. O jogador escolhe um cartão e depois a vaga, ou usa **Para a esquerda** e **Para a direita** no cartão focado. A legenda embaixo se reescreve a cada troca. Todas as seis ordens são possíveis.
3. **Reação de Joice.** Ao confirmar, Joice comenta a primeira e a última imagem com uma frase por quadro. A fala troca, a escolha não é avaliada.
4. **Destino como hoje.** Concurso, mural, álbum privado ou descarte seguem no menu atual, porque são autorizações.
5. **Efeito depois.** No retorno com mural, a fala existente “Vi alguém voltar para olhar a última” passa a nomear a última imagem da ordem.

### Batidas

| Batida | O que acontece | Estado |
| --- | --- | --- |
| Entrada | Joice: “Põe na mesa. A ordem conta outra coisa.” A CG fica; os cartões deslizam para as vagas na ordem em que foram fotografados. | Leitura de `quadros`. |
| Ação | Trocar cartões de vaga. A legenda acompanha: “Banco reparado → Sala aberta → Corrimão”. | Variável de tela. |
| Resposta | Joice reage à primeira e à última. | Nenhum. |
| Saída | **Fechar a série nesta ordem** grava a ordem e segue para o destino. **Voltar à conversa** devolve `False`, como hoje. | `favor_escolher("campus_avesso", "ordem", tupla)`. |
| Reencontro | O retorno nomeia a última imagem quando o destino é mural. O suporte de papel continua levando só os títulos, como já faz. | Leitura de `ordem` e `destino`. |

### Falas de reação

Exemplos para a primeira e a última posição. As frases não comparam as ordens entre si.

| Quadro | Quando abre a série | Quando fecha a série |
| --- | --- | --- |
| Banco reparado | “Começa com alguém que já cuidou do lugar.” | “Termina sentado. Gosto.” |
| Corrimão | “Abre pela mão de quem passa.” | “Fecha com um caminho que continua.” |
| Sala aberta | “Começa convidando.” | “A porta aberta no fim fica parecendo pergunta.” |
| Silêncio | “Começar pela placa é quase uma piada.” | “Termina pedindo silêncio. Quem olhar vai rir baixo.” |
| Cadeiras | “Abre com uma plateia sem palco.” | “Fecha olhando para uma parede vazia. Corajoso.” |
| Cartaz | “Começa torto de propósito.” | “O torto no fim fica parecendo assinatura.” |
| Janelas | “Abre pela repetição.” | “A persiana no fim quebra tudo de um jeito bom.” |
| Sombra | “Começa pela hora do dia.” | “Termina quando a luz muda.” |
| Reflexo | “Abre pelo lado de dentro do vidro.” | “Fecha com o corredor olhando de volta.” |

### Tela em 1920×1080

```
┌──────────────────────────────────────────────────────────────────────────────┐
│ (CG: Joice à mesa, metade de cima)                                           │
│                                                                              │
│ ─────────────────────────── tampo livre, y 560–940 ───────────────────────── │
│   ┌─ 1 ─────────┐      ┌─ 2 ─────────┐      ┌─ 3 ─────────┐                  │
│   │ foto ou     │      │ cartão de   │      │ cartão de   │                  │
│   │ cartão      │      │ lugar       │      │ lugar       │                  │
│   │ Banco rep.  │      │ Corrimão    │      │ Sala aberta │                  │
│   └─────────────┘      └─────────────┘      └─────────────┘                  │
│   [◀] [▶]              [◀] [▶]              [◀] [▶]                          │
│ Legenda: Banco reparado → Corrimão → Sala aberta                             │
│                 [Fechar a série nesta ordem]   [Voltar à conversa]           │
└──────────────────────────────────────────────────────────────────────────────┘
```

- Cartões de 440×300, centros em x 420, 960 e 1500, y 740. A área de 560 a 940 de altura é tampo de mesa na CG. Os botões ficam abaixo dos cartões; a legenda e as ações em uma faixa escura em y 960 a 1060.
- Variante `small`: cartões em 520×340 com sobreposição zero, um por vaga, legenda acima das ações. Se faltar altura, a CG é escurecida a 60 % e os cartões ocupam a tela.
- Toque: tocar num cartão o seleciona; tocar em outra vaga troca os dois. Arrastar é atalho opcional para o mesmo efeito.
- Teclado: foco em cada cartão com `alt` “Posição 1 de 3: Banco reparado. Uma emenda mantém o assento inteiro.”; setas esquerda e direita movem o cartão focado; Enter confirma a série.
- Texto maior: títulos em 34, descrições em 28; o cartão de lugar troca a descrição longa pela primeira frase.
- Movimento reduzido: a troca é imediata; com movimento, 0,25 s.
- Voltar e pular: nada é gravado antes de **Fechar a série**. O rollback depois disso restaura a ordem anterior e a CG.

### Estado e saves

| Item | Leitura ou escrita | Muda? |
| --- | --- | --- |
| `escolhas["quadros"]` | Leitura | Não |
| `escolhas["ordem"]` | Escrita | Aceita as seis permutações em vez de três. Saves antigos têm uma das três e continuam válidos. |
| `escolhas["destino"]`, `exposta` | Escrita pelos menus atuais | Não |
| `campus_fotos_serie` | Deixa de ser usado na seleção | Substituído por cartões montados a partir de `quadros`. |

### O que precisa mudar

1. Um mapa `quadro → foto` com só `"banco": "campus_foto_banco"` no piloto. Os demais usam cartão de lugar.
2. Na [linha 27](../../../game/story/favores/08_campus_avesso.rpy#L27), trocar `imagem=` por cartões de lugar dos três quadros possíveis da primeira borda (banco, silêncio, janelas).
3. Substituir as linhas [73 e 74](../../../game/story/favores/08_campus_avesso.rpy#L73) por uma tela de montagem, por exemplo `campus_mesa_montagem(quadros)`, que devolve a tupla ou `False`. Ela é mostrada enquanto `cg_ativa` ainda é `favor_campus_avesso`; o `cg_retirar` da [linha 72](../../../game/story/favores/08_campus_avesso.rpy#L72) passa para depois da tela.
4. A fala de retorno do mural passa a usar `FAVOR_CAMPUS_QUADROS[ordem[-1]][0]`.
5. As fotos que faltam ficam para a expansão (prompts abaixo). Quando cada uma chegar, basta incluí-la no mapa.

### Validação

- Os testes de [`campus_selecionar_so_mostra_a_serie_no_destino_autorizado`](../../../game/tests/evolucao_favores_06_10.rpy#L264) e os seguintes continuam valendo; eles definem `quadros` e escolhem o destino.
- Novo teste: as seis ordens podem ser confirmadas; `ordem` grava a tupla; `False` não grava nada.
- Captura da mesa com as três direções, com texto maior e na variante `small`. Conferir que nenhum cartão cobre o rosto de Joice.
- Pergunta para a sessão de teste: “Qual foto abre a sua série?” A pessoa responde sem voltar à tela?

## Expansões

### Jantar · a mesa e o caminho da panela

Hoje a folha da cozinha descreve a mesa: “Aberta, bloqueia a passagem até a pia” ([linha 48](../../../game/story/favores/05_jantar.rpy#L48)). Depois do cardápio, o jogador escolhe entre pôr a mesa ou lavar ([linha 74](../../../game/story/favores/05_jantar.rpy#L74)).

- **Interação:** duas vistas da mesma cozinha, com `jantar_mesa_aberta` e `jantar_mesa_recolhida` sobre o fundo [`republica_cozinha_tarde`](../../../game/images/favores/bg/republica_cozinha_tarde.png). Um botão **Passar com a panela** desenha o caminho de quem cozinha até a pia. Com a mesa aberta, o caminho para numa linha tracejada e aparece “Passagem bloqueada”. Recolhida, chega à pia. É um ensaio: não grava nada.
- **Escolha:** a tarefa `mesa` passa a confirmar a vista recolhida. A tarefa `lavar` continua como está.
- **Reencontro:** em [`FAVORES_OBJETOS["favor_republica_cozinha"]`](../../../game/logic/favores_mundo.rpy#L335), a mesa recolhida aparece quando `tarefa == "mesa"`. Com `turnos`, a fala do colega sobre as cadeiras guardadas já existe.
- **Custo:** médio. Precisa medir onde a mesa recortada cabe no fundo sem cobrir Lia, Guto e o colega, posicionados por [`favor_colega_cozinha`](../../../game/story/favores/05_jantar.rpy#L3).

### Portfólio · duas aberturas da vitrine

A escolha `tema` ou `processo` é feita por texto ([linha 22](../../../game/story/favores/10_portfolio.rpy#L22)), e as placas correspondentes já aparecem no corredor depois ([objetos](../../../game/logic/favores_mundo.rpy#L268)). A expansão usa a mesma tela do Catálogo: duas miniaturas com as três obras de [`nara_obras`](../../../game/data/favores_mundo.rpy#L345) em ordens diferentes e a placa correspondente. O ensaio é um visitante fictício que para na primeira imagem; a miniatura mostra o que ele lê primeiro. A escolha grava `abertura`, como hoje. Custo baixo depois do Catálogo.

### Copa · o aviso no celular de Renato

O formato do aviso é escolhido por dois botões de texto dentro de [`copa_site`](../../../game/scripts/mechanics/campeonato.rpy#L148) e gravado com `copa_alterar("formato", …)` ([cena](../../../game/story/favores/16_campeonato.rpy#L239)). A expansão mostra as duas versões no celular de Renato, lado a lado: `comparacao_curta` com “v1 → v2” na primeira linha, e `contexto_resumo` com o motivo antes e o resumo no fim. O ensaio é **Ler em voz alta**: Renato lê a mensagem para alguém sem internet, e o jogo marca até onde ele precisou ler para dizer o horário novo. A frase de retorno sobre isso já existe. O estado continua no `copa_estado()`; nenhum campo novo. Custo médio, porque a tela da Copa já tem abas e testes próprios em [`tests/campeonato.rpy`](../../../game/tests/campeonato.rpy).

### Mostra · ordenar os três cartões

A ordem dos cartões é uma de três prontas ([linha 27](../../../game/story/favores/01_mostra.rpy#L27)). Os três cartões coloridos existem como objetos. A mesa do Campus Avesso pode ser reaproveitada com três vagas. Diferente do campus, aqui cada começo tem uma consequência já escrita (a pergunta “Duas de quantas?” no começo pelo resultado). As três ordens extras precisam de texto de consequência antes de entrar. Custo médio.

### Presente como objeto na mão

Uma tela comum para [`favor_historia_presente`](../../../game/story/favores/00_comum.rpy#L167): a imagem do item (via `favor_item_imagem`) aparece na mão de quem oferece, com a descrição atual e dois botões grandes, **Pegar** e **Deixar com quem ofereceu**. A escrita fica igual (`favor_entregar` e `favor_escolher(…, "presente_" + item_id, …)`). Itens sem arte usam o cartão de texto atual. Custo baixo e efeito em 13 cenas.

### Voltar ao bairro

| Sala | O que acrescentar | Condição |
| --- | --- | --- |
| Balcão da galeria | Expositor do Sérgio | Piloto 1 |
| Cozinha da república | Mesa recolhida | `jantar.tarefa == "mesa"` |
| Corredor da galeria | A placa já muda; acrescentar a legenda escolhida ao texto | `portfolio.legenda` |
| Mesa da Copa | Cartão com o horário publicado, não o proposto | `copa_estado()["publica"]` |
| Quarto | O suporte do campus já vai para a parede; nenhum acréscimo | — |

Tudo isso é leitura. Nenhum objeto entrega, empresta ou conclui algo.

## Mapa dos 15 favores

O plano base já diz o que pode ficar visível depois. Esta tabela acrescenta a interação que dá agência e o efeito que o jogador reconhece.

| Favor | Momento de escolha real | Interação sugerida | Efeito que o jogador reencontra | Classe |
| --- | --- | --- | --- | --- |
| Copa do Aterro | Formato do aviso; horário dentro da reserva | Duas versões no celular, leitura em voz alta | Na mesa da Copa, o cartão mostra o horário publicado | Expansão |
| Mostra | Ordem dos cartões; formato da participação | Ordenar na mesa | Mural da Maré com o formato apresentado, que `favor_historia_recordacao` já descreve; a ordem ainda não aparece | Expansão |
| Prova | Questão 1 e devolutiva | Folha que acompanha; suporte manipulável | Folha corrigida ou revisada na mochila | Piloto |
| Concurso da Joice | Modalidade sugerida (a decisão é dela) | Observar os dois croquis; sem votação | Peça simplificada no manequim do ateliê | Manter, com close do plano base |
| Feira | O que trocar ou pegar emprestado | Pegar o objeto da mesa, que deixa a vaga vazia | A mesa da praça já perde o objeto levado | Manter; reusa “Pegar” |
| Jantar | Cardápio e tarefa | Duas vistas da mesa e o caminho da panela | Mesa recolhida na cozinha | Expansão |
| Cineclube | Formato da sessão | Fica com o documento do cinema | Cartaz coerente com o formato | Fora desta frente |
| Varal de chuva | Composição do abrigo | Observar a rajada, com versão estática | O lugar vazio no varal conta o resultado | Manter |
| Campus Avesso | Direção, ordem e destino | Cartão de lugar e mesa de montagem | Retorno nomeia a última imagem; suporte com os títulos | Piloto |
| Foto da Joice | Qual versão guardar ou descartar | Nenhuma moldura nova; prévia privada | Moldura ou bilhete no quarto, se aceitos | Manter |
| Portfólio | Abertura, amostra e legenda | Duas miniaturas da vitrine | Placa e legenda no corredor | Expansão |
| Catálogo | Abertura da loja; risco da caixa | Duas páginas, ligação de teste | Expositor e texto da caixa no balcão | Piloto |
| Academia | Formato da página de visita | Comparar a ordem das informações no celular de Antônio | Recepção com o banco fora da passagem | Próxima leva do plano base |
| Voluntariado | Plano do sábado; mesa | Faixa dobrada e estendida já existem como objetos | Gancho com ou sem chave | Próxima leva do plano base |
| Animais | Formato da apresentação; legenda | Observar a rotina no cartaz | Cartaz com a situação provisória explícita | Manter |

## Arte e tarefas para o Codex

### Inventário de reuso

| Necessidade | Arte existente | Expressão ou pose real | Ajuste |
| --- | --- | --- | --- |
| Sérgio abrindo as prévias | Sprite `sergio` | `thinking` na entrada, `positive` depois de confirmar; `retorno_neutral` e `retorno_thinking` no retorno | Nenhum. O caderno de prévias é a própria tela. |
| Cartões das três peças | `sergio_cartao_luminaria`, `sergio_cartao_caixa`, `sergio_cartao_vaso` | — | Recorte pequeno dentro das miniaturas. |
| Expositor na volta | `sergio_expositor_catalogo`, `sergio_expositor_vitrine` | — | Posição no balcão, sem redesenho. |
| Helena durante a prova | Sprite `helena` | `neutral`, `positive`; `retorno_thinking` na devolutiva | Nenhum. |
| Folhas da prova | Quatro folhas `folha_prova_*` | — | Composto por momento. |
| Joice na mesa de montagem | CG `favor_campus_avesso` | Joice já segura três cartões em branco | Nenhum. Os cartões do jogo entram no tampo. |
| Joice fora da CG | `joice campus_*` | `campus_neutral`, `campus_thinking`, `campus_laugh` | Nenhum. |
| Mesa do jantar | `jantar_mesa_aberta`, `jantar_mesa_recolhida` | Lia `explicando`, `reacao`; Guto `explicando`, `reacao` | Escala e posição medidas no fundo. |

### Tarefa para o Codex · ligar a arte já existente (sem gerar imagem)

```
Projeto: Requirements-Whisper (Ren'Py 8.5.3). Não gere imagens.

Objetivo: usar arte que já existe e está sem uso, nos favores Catálogo, Prova e Campus Avesso.

1. Em game/data/favores_mundo.rpy, FAVORES_ASSET_COMPOSTOS, acrescente:
   "folha_prova_branco": ("artefatos", ["folha_prova_em_branco"]),
   "folha_prova_entregue": ("artefatos", ["folha_prova_respostas"]),
   "folha_prova_par": ("artefatos", ["folha_prova_corrigida", "folha_prova_revisada"]).
   Não altere "folha_prova" nem FAVORES_ITEM_ARTE.
2. Em game/story/favores/02_prova.rpy, use folha_prova_branco nas duas questões,
   mostre folha_prova_entregue numa folha curta logo após "Entregar estas respostas",
   e use folha_prova_par na folha devolvida somente quando nota_revisada existir.
3. Em game/logic/favores_mundo.rpy, FAVORES_OBJETOS["favor_galeria_balcao"], acrescente
   dois objetos "expositor" (sergio_expositor_catalogo / sergio_expositor_vitrine), pasta
   "objetos", pos (650, 945), tam (360, 240), visíveis só com _fetapa("catalogo", "retorno")
   e o formato correspondente. Textos de exame: os do documento escolhas-e-favores.md.
   O texto da caixa passa a ler _fe("catalogo", "risco").
4. Não mude chaves de estado, valores gravados, labels, nomes de arquivo nem a ordem dos
   call. Não apague arquivos. Não faça commit.

Verificação: lint 100% limpo; testes evolucao_favores_06_10, evolucao_favores_11_15,
prova_confirmacao e favores_integracao passando; capturas 1920x1080 do balcão com cada
formato e da prova nos três momentos, salvas em X:\dev-tmp\requirements-whisper\<tarefa>\.
Conferir na captura que o expositor não cobre a caixa nem o vaso.
```

### Prompt para ImageGen · fotos que faltam no Campus Avesso (expansão)

Necessária para a série completa; o piloto funciona com cartões de lugar. Gerar uma imagem por quadro: `corrimao`, `sala`, `silencio`, `cadeiras`, `cartaz`, `janelas`, `sombra`, `reflexo`. Opcional: `banco` com a emenda visível, como variante de `campus_foto_banco`.

```
Use o skill imagegen. Gere UMA imagem por chamada, 1536x1024, opaca, PNG.

Referências locais anexadas:
- game/images/favores/artefatos/campus_foto_banco.png  (enquadramento, borda branca fina, luz)
- game/images/favores/artefatos/campus_foto_corredor.png (arquitetura do campus)
- docs/arte/referencias/estilo-c-escritorio.png (estilo C de fundos)

Estilo: o mesmo das duas fotos de referência — ilustração com leve textura de papel,
contorno escuro fino, cores suaves, perspectiva precisa, luz de fim de manhã. Moldura de
foto impressa: borda branca fina e uniforme, como nas referências. Campus universitário
tropical com arcos, telhas, palmeiras e vegetação de folhas vermelhas e verdes.

Assunto (troque por quadro):
- corrimao: corrimão de metal numa rampa externa, com o brilho gasto onde as mãos passam.
- sala: porta de sala de aula aberta, uma cadeira livre visível por dentro, luz do dia.
- silencio: placa grande de silêncio só com pictograma (dedo nos lábios), um carrinho de
  limpeza refletido no vidro ao lado, sem pessoa.
- cadeiras: fileira de cadeiras azuis voltadas para uma parede vazia.
- cartaz: um cartaz torto entre linhas retas de azulejo; o papel sem letras legíveis.
- janelas: fachada com janelas iguais; uma persiana abaixada pela metade.
- sombra: sombra curva de uma palmeira sobre uma parede clara.
- reflexo: corredor de arcos refletido no vidro de uma porta, sem pessoas.
- banco (variante opcional): o banco da referência com uma tábua do assento emendada,
  emenda visível e cuidadosa.

Proibido: texto, letras, números, logotipos, interface, molduras de celular, pessoas
identificáveis. Figurantes, se houver, de costas, pequenos e sem rosto.
Reserve nada: a imagem inteira é a foto.

Saída: game/images/favores/artefatos/campus_foto_<quadro>.png (não sobrescrever
campus_foto_banco.png; a variante vai como campus_foto_banco_emenda.png).

Inspeção antes de entregar: tamanho 1536x1024; borda branca presente nos quatro lados;
sem texto nem letras; nenhum rosto reconhecível; assunto lido em miniatura de 440x300;
comparar lado a lado com campus_foto_banco.png e descartar se a paleta ou o traço destoar.
Registrar prompt e semente em docs/arte/ conforme o README da pasta.
```

### Prompt para ImageGen · suporte de guarda-chuvas (opcional, Prova)

```
Use o skill imagegen. Duas imagens RGBA, fundo transparente, 1024x1024 cada.

Referências locais: game/images/favores/objetos/cartoes_mostra_petroleo.png (objeto
recortado com halo suave do jogo) e docs/arte/referencias/estilo-c-escritorio.png.

1. suporte_guarda_chuva_vazio: suporte de metal escuro e madeira clara, vista frontal
   levemente de cima, com QUATRO vagas verticais iguais e vazias, espaçadas de modo
   regular. Ocupa 80% da largura, centralizado, base apoiada a 8% da borda de baixo.
2. guarda_chuva_fechado: um guarda-chuva fechado, cabo curvo, tecido azul-petróleo,
   vertical, com a altura de uma vaga do suporte. Centralizado.

Estilo: contorno escuro fino com textura de lápis, cores suaves, sombra mínima, halo
quente e suave como nos objetos de referência. Sem texto, números, etiquetas ou mãos.

Saída: game/images/favores/objetos/prova_suporte_vazio.png e
game/images/favores/objetos/prova_guarda_chuva.png.

Inspeção: fundo realmente transparente; as quatro vagas alinhadas na mesma altura, para
que o Ren'Py posicione o guarda-chuva por coordenada; o guarda-chuva cabe numa vaga sem
redimensionar à mão; nenhuma marca de texto.
```

## Ordem sugerida e como avaliar

1. **Prova, folha que acompanha.** Menor custo, só arte existente. Corrige uma incoerência visível.
2. **Catálogo.** Cria a tela de miniaturas e o ensaio. Prova o formato de reencontro no balcão.
3. **Campus Avesso.** Cria a mesa de montagem, que depois serve à Mostra.
4. **Prova, questão 1 manipulável.** Só depois de o item 1 estar estável, porque mexe nos testes de confirmação.
5. Expansões na ordem Presente, Portfólio, Jantar, Copa, Mostra, conforme o tempo.

Em cada piloto, jogar a versão atual e a nova até o reencontro. Perguntar a uma pessoa estreante:

- O que você escolheu e onde viu isso de novo?
- Alguma opção pareceu errada? Por quê?
- Em algum momento você procurou um botão ou quis voltar à conversa e não conseguiu?

Verificar toque, teclado, texto maior, variante `small`, movimento reduzido, avanço rápido, save antigo e rollback em cada tela nova. Rodar lint e a suíte de testes antes de qualquer commit.

## Processo

Feito por um worker Claude Code sob o Orca, com a skill de brainstorming aplicada ao plano já validado. Modelo informado nos metadados da sessão: Claude Opus 5.5 (`claude-opus-5-5`). Esforço informado pelo ambiente: `CLAUDE_EFFORT=high`. Não foi possível conferir esses valores num registro do provedor; a confirmação vem só dos metadados locais da sessão. Foram lidos os arquivos de favores, a lógica de estado e de mundo, as telas, os testes citados e as imagens usadas como evidência. Nenhum arquivo do jogo foi alterado.
