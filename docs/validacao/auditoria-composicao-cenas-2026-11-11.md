# Auditoria de composição das cenas — 11/11/2026

Base canônica: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`. Leitura em 11/11/2026, aproximadamente22h07 de Brasília (12/11/2026,01h07UTC). Nenhuma arte, captura, configuração ou lógica foi modificada; não houve geração de imagem nem uso do SDK.

## Parecer

| Contexto | O que está comprovado | O que falta reproduzir |
| --- | --- | --- |
| Emily por mensagem, quarto | A captura mostra o retrato atrás da caixa. A cena usa um PNG de busto com `left_zoom`, ancorado no rodapé como um sprite de corpo inteiro. Essa combinação coloca todo o rosto na faixa do diálogo. | Conferir a correção em310/390px e no pacote, inclusive retorno de save. |
| Notebook aberto, quarto | O objeto usa a peça genérica440×440 com zoom0,60. A margem transparente participa da âncora; o ponto612 não é a base visível do laptop. A captura confirma a composição rejeitada pelo usuário. | Calibrar escala, base visível e contato no tampo. A imagem isolada não prova uma distância física de levitação nem uma perspectiva impossível. |
| Pessoas na sala de estudo | O BG já contém mesa/objetos em primeiro plano. Joice, colega e convidada entram como sprites inteiros sobre o BG, sem uma camada da mesa à frente nem recorte contextual. O risco de desenhar corpo sobre a mesa está no código. | Identificar o ramo e o instante exatos do relato do usuário e capturá-los. Não há, nesta auditoria, captura da sala interior com o NPC apontado pelo usuário. |

A solução deve distinguir **pessoa presente no espaço**, **retrato de comunicação remota** e **objeto apoiado**. Alterar o acabamento do fundo ou um zorder global não resolve as três situações.

## Evidência principal e coordenadas

Captura examinada: [imagem enviada pelo usuário](X:/dev-tmp/_sys/orca-paste-1794442144544-72435e21-764e-4f50-8f45-af473239e9d8.png), janela identificada como1.7.0-cenas. O conteúdo do diálogo corresponde a [scene_4_retorno_casa.rpy:44](../../game/story/act1_descoberta/scene_4_retorno_casa.rpy#L44): mensagem de Emily após o primeiro dia.

As contas abaixo usam o canvas lógico1920×1080, não os pixels externos da janela do Windows:

- [gui.rpy:100–104](../../game/gui.rpy#L100): caixa normal310px, alinhada embaixo.
- [screens.rpy:112–140](../../game/screens.rpy#L112): largura1840, centralizada, deslocamento vertical−42; caixa ampliada390; nome/texto deslocados180px para a direita dentro dela.
- Logo, o retângulo do diálogo é **x40–1880,y728–1038** no modo normal e **x40–1880,y648–1038** no ampliado. O início vertical muda80px.
- Esses180px não criam sozinhos uma coluna para retrato: a moldura/fundo continua ocupando a largura toda.
- A moldura é composta por uma cor quase opaca `#192c32f5` e a arte do frame em [arte_objetos.rpy:3–7](../../game/scripts/mechanics/arte_objetos.rpy#L3). Por isso a pessoa atrás fica escura/quase invisível, como na captura.

A captura não foi usada como prova de qual build/arquivo compilado está instalado. A cadeia do checkout atual explica o resultado observado; a entrega empacotada ainda deve ser conferida após a correção.

## 1. Retrato de Emily: causa direta

Cadeia:

1. [scene_4_retorno_casa.rpy:43–46](../../game/story/act1_descoberta/scene_4_retorno_casa.rpy#L43) faz `show developer_requirements portrait at left_zoom`, dá a fala pelo app e esconde a tag depois.
2. [characters.rpy:90](../../game/data/characters.rpy#L90) aponta `developer_requirements portrait` para `images/characters/developer_requirements/portrait.png`.
3. Esse PNG tem **520×430**, busto sem corpo inteiro. [sprite_transforms.rpy:12–15](../../game/ui/styles/sprite_transforms.rpy#L12) aplica xalign0,yalign1,zoom0,6.
4. O canvas transformado mede312×258 e começa em **y822**. O contorno visível, medido com alpha≥128, começa aproximadamente em **x56,y830** e termina no rodapé1080. Portanto o rosto começa abaixo tanto de728 quanto de648: está dentro da área ocupada pela caixa.
5. O wrapper de [fala_destaque.rpy:79–89](../../game/ui/styles/fala_destaque.rpy#L79) adiciona foco/respiração e repassa layer/zorder; não reconhece que `portrait` precisa de enquadramento diferente.

**Não é um defeito da chamada `SideImage()`.** [screens.rpy:143–146](../../game/screens.rpy#L143) conserva essa chamada, mas [characters.rpy:7–9](../../game/data/characters.rpy#L7) e a busca pelas declarações confirmam que não há imagens `side <id>` no jogo. Nesta cena o retrato é um `show` na cena, não um elemento inserido no `say`.

Para a ordem das camadas, foi lido o código do runtime incluído na entrega1.7.0: `X:/dev-tmp/requirements-whisper/entregas/1.7.0-cenas/TheRequirementsWhisperer-1.7.0-cenas-win/renpy/config.py:152` define `master,transient,screens,overlay`. A cena não especifica uma camada de UI para esse retrato. Um zorder grande dentro de `master` não transforma o busto em parte legível do diálogo.

### Correção mínima proposta

- Dar aos retratos de mensagem uma posição própria, acima da caixa e abaixo da HUD. Usar o topo **real** da caixa: a base visível do retrato deve ficar pelo menos16–24px acima de648 no modo ampliado, ou acompanhar a altura atual. O rosto precisa continuar inteiro com ambas as fontes.
- Para comunicação pelo app, um cartão compacto de contato/retrato comunica melhor a presença remota. O padrão já existe em [joice.rpy:3–21](../../game/scripts/mechanics/joice.rpy#L3): retrato dentro de uma screen, identificação de mensagem e transcrição no diálogo. Reaproveitar a apresentação necessária ao contexto, sem criar outro sistema de mensagens.
- Se for usado apenas um transform para o busto, posicioná-lo na área livre da cena. Não colocar um PNG flutuando por cima das palavras nem simplesmente subir toda a caixa.
- Manter a imagem apenas durante a fala remota e limpar ao terminar, no mesmo ponto onde a cena já esconde a tag.

**Raio de revisão:** a busca no diretório `game/story` encontrou29 chamadas de `portrait at left_zoom/right_zoom/right_zoom2/center_zoom`, nas três rotas. Exemplos: [retorno Saúde semana3:49](../../game/story/act3_especificacao/scene_13_retorno_casa_sem3.rpy#L49), [casa Startup semana1:45](../../game/story/rota_startup/st_03_casa_sem1.rpy#L45), [casa Corporativo semana1:54](../../game/story/rota_corporativo/co_03_casa_sem1.rpy#L54). São pontos a revisar, **não29 defeitos visuais comprovados**. Não alterar os transforms globais de corpo inteiro para corrigir bustos.

## 2. Notebook: escala e âncora diferentes do objeto de coleta

A peça da captura é:

- [items.rpy:66](../../game/data/items.rpy#L66): `notebook_aberto` usa `images/evolucao/objetos/notebook.png`, contido em440×440.
- [arte_objetos.rpy:17–23](../../game/scripts/mechanics/arte_objetos.rpy#L17): centro horizontal1695, âncora inferior612 e zoom0,60.
- [scene_4_retorno_casa.rpy:25](../../game/story/act1_descoberta/scene_4_retorno_casa.rpy#L25) mostra essa peça. Não é a tela de coleta do início.

O PNG genérico é1254×1254. Seu contorno visível alpha≥128 fica em aproximadamente `(21,111)–(1236,1127)`. Depois dos dois transforms:

| Grandeza | Resultado aproximado no canvas1920×1080 |
| --- | --- |
| Caixa total do prop |264×264 |
| Origem da caixa |1563,348 |
| Contorno visível |x1567–1823,y371–585 |
| Largura visível |256px |
| Margem inferior entre contorno e âncora612 |27px |

Esses27px **não provam um vão no ar de27px**: o tampo tem profundidade. Provam que a âncora da caixa transparente não é o contato físico. O contato deve ser escolhido na borda real da base e observado contra a superfície, não inferido do comentário “apoia no tampo”.

Há uma referência contextual diferente em [quarto_objetos.rpy:4–17](../../game/scripts/mechanics/quarto_objetos.rpy#L4): notebook fechado recortado,210×39 em1574,558, e celular no criado-mudo. A largura visível do aberto é cerca de22% maior que os210px da coleta. Isso quantifica o salto entre apresentações; não determina sozinho uma medida física correta. O arquivo aberto também possui vista própria, diferente do objeto fechado alinhado ao BG.

### Correção mínima proposta

1. Calibrar **somente `notebook_na_mesa`** e seu recorte/apoio no quarto. Começar a revisão visual numa largura visível próxima de190–210px, usando a peça de coleta como referência de escala, e escolher o tamanho final na captura.
2. Medir o ponto real de apoio da base sobre a madeira. Se remover margens via displayable/crop, preservar a borda antialias e ajustar a âncora ao contorno resultante. Não usar o limiar alpha128 desta medição como recorte de produção.
3. Conferir o ângulo da base, a distribuição sobre o tampo e a sensação de contato nos dois horários. A captura não basta para afirmar uma transformação de perspectiva fisicamente impossível; não deformar a imagem por tentativa sem essa conferência.
4. Manter distância da cadeira e margem em relação à borda frontal. Não mover a mesa/BG/hotspots para acomodar o prop. Se um contato/sombra discreto for necessário, deve ficar restrito ao apoio, sem halo.
5. Não diminuir globalmente o alias440×440: `objeto_detalhe`, inventário e outras apresentações têm enquadramentos próprios. Tampouco substituir a peça fechada da coleta por esse aberto.

Os aliases genéricos `notebook`, `notebook_aberto` e `notebook_fechado` apontam ao mesmo PNG em [items.rpy:59–76](../../game/data/items.rpy#L59); essa nomenclatura não garante perspectiva/estado diferentes.

## 3. Campus: fundo de primeiro plano e personagem no mesmo palco

O alias ativo está em [campus_rotina.rpy:19–20](../../game/data/campus_rotina.rpy#L19): `campus_mesa.png`/`campus_noite_mesa.png`, cada um desenhado como uma única imagem cobrindo a tela.

O BG examinado contém:
- mesa grande em primeiro plano, ocupando aproximadamente a faixa nativa y590 até941, cerca dey677 até1080 na tela;
- garrafa, livros, estojo, canetas, caderno e mochila já pintados sobre/ao lado da mesa;
- piso livre no centro e outras mesas/cadeiras ao fundo.

Entradas concretas:

| Contexto | Código de apresentação | Implicação |
| --- | --- | --- |
| Encontro com Joice | [story/joice.rpy:40,46](../../game/story/joice.rpy#L40), `center_zoom` | Corpo inteiro em primeiro plano; o texto fala em sentar/abrir espaço na mesa. |
| Grupo de estudos | [mundo_rotina.rpy:10–18](../../game/scripts/mechanics/mundo_rotina.rpy#L10), `right_zoom` | Colega aparece sobre o BG; a troca de expressão conserva o transform anterior. |
| Convidada da aula aberta | [universidade.rpy:1–8](../../game/scripts/mechanics/universidade.rpy#L1), `right_zoom` | Mesma ausência de tratamento espacial durante a fala anterior à folha. |
| Preparação de “Campus pelo avesso” | [08_campus_avesso.rpy:15–19](../../game/story/favores/08_campus_avesso.rpy#L15), `right_zoom` | Só a etapa evento troca para a praça; outras etapas podem manter o interior e precisam ser vistas no contexto. |

Os transforms de [sprite_transforms.rpy:12–36](../../game/ui/styles/sprite_transforms.rpy#L12) ancoram todos os pés em1080, com zoom0,6. Para Joice1024×1536, isso dá um sprite614×922, começando por volta de158. Não há ali posição no piso, recorte da mesa ou oclusão por mobília. Como a mesa está no BG inteiro, o sprite desenhado depois fica visualmente à frente dela em toda região de interseção. Uma caixa de diálogo pode esconder a parte inferior, mas não estabelece o plano da pessoa nem corrige a interseção acima da caixa.

**Diagnóstico comprovado:** os planos não são tratados por contexto. **Diagnóstico ainda não comprovado por captura interior:** qual NPC/ramo do relato produziu a aparência de “sobre a mesa”, com qual expressão, altura de texto e estado da interface.

### Correção mínima proposta por situação

- **Pessoa de pé na sala:** colocar o sprite numa zona real de piso livre ao fundo/centro, com escala e base correspondentes à profundidade. O pé deve terminar no piso antes da mesa próxima; não levitar na borda do tampo. Não herdar o mesmo posicionamento de uma conversa em praça.
- **Pessoa sentada atrás da mesa:** usar enquadramento de busto/cintura e limite de visibilidade alinhado ao tampo. Se o corpo precisar continuar atrás de elementos da mesa, uma oclusão local deve preservar o primeiro plano original. Não basta elevar o sprite inteiro até seus pés aparecerem em cima da madeira.
- **Conversa de primeiro plano em linguagem de VN:** se essa for a intenção da direção, escolher um enquadramento/área que não pareça ocupar fisicamente os objetos pintados. É uma decisão de apresentação, não uma autorização para redesenhar a sala.
- Aplicar o tratamento no ponto de entrada do encontro/grupo/aula apropriado. Preservar as trocas de expressão sem `at`, o foco/respiração e a limpeza ao sair.
- Conservar o BG e os objetos narrativos. Uma eventual oclusão de primeiro plano deve corresponder ao mesmo BG/horário, ficar abaixo das interfaces e não esconder os objetos clicáveis. O alcance deve ser local à sala; não alterar `right_zoom`/`center_zoom` globalmente.

## Capturas existentes: o que elas demonstram

Foram abertas:
- `X:/dev-tmp/requirements-whisper/preparacao-visual-cgs/atual/campus_segundo_passeio_h15.png` e `h19.png`: apesar do nome, são **a praça externa**. O próprio [teste:318–334](../../game/tests/preparacao_visual_cgs.rpy#L318) confirma a troca para `favor_praca`. Não demonstram encaixe dentro da sala.
- `X:/dev-tmp/requirements-whisper/continuidade-qa/capturas/ciclo14/joice_campus_neutral_maior.png`: mostra Joice na **casa dela**. O nome identifica roupa, não o BG. Não demonstra encaixe no campus.

Há ganchos de inspeção úteis, mas a cobertura atual não prova os três problemas:
- [arte_objetos.rpy de testes:1–6,30–40](../../game/tests/arte_objetos.rpy#L1) mostra o notebook e captura310/390, porém **não mostra o portrait** de Emily. As asserções verificam a presença do notebook, não contato/escala.
- [arte_objetos.rpy de testes:59–68](../../game/tests/arte_objetos.rpy#L59) captura a UI do interior, sem convocar os NPCs dos encontros.
- [revisao_arte_nov10.rpy:2–6,16–20](../../game/tests/revisao_arte_nov10.rpy#L2) coloca corpos inteiros no BG do campus para comparação de elenco. É ponto de partida para inspeção, mas não substitui percorrer o encontro/grupo real nem valida a oclusão por asserção.

## Plano de validação para o integrador

| Passo | Contextos mínimos | Critério visual |
| --- | --- | --- |
|1 · mensagem | Retorno Saúde semana1 e semana3; uma mensagem equivalente Startup/Corporativo;310/390 | Rosto inteiro fora da moldura/palavras, identificação remota clara, sem reaparecer após a mensagem. |
|2 · prop | Quarto manhã/noite; objeto aberto durante fala e com interface escondida | Mesmo tamanho doméstico plausível, base visível apoiada na madeira, sem colisão com cadeira/borda; coleta fechada inalterada. |
|3 · campus | Apresentação/encontro de Joice, grupo, convidada da aula e preparação do favor; dia/noite;310/390 e uma captura sem diálogo | Pessoas ocupam piso/assento/plano escolhido; corpo não atravessa tampo/garrafa/livros. Mãos de atuação e rosto livres. |
|4 · transições | Entrar, trocar expressão, abrir/fechar folha, voltar ao mapa/contatos e carregar save representativo | Transform/oclusão não vaza para outros BGs; não sobra retrato ou prop. |
|5 · pacote | Repetir o caso da captura na entrega final | Arquivos do pacote correspondem à revisão validada; não encerrar apenas com lint ou presença de tags. |

HUD ocupa a faixa superior; o topo da caixa ampliada é648. Essa faixa intermediária é o espaço de trabalho dos rostos/mãos e dos cartões remotos. Não reduzir a legibilidade do texto para abrir espaço à arte. Se for criada uma oclusão, validar também clique/foco dos objetos do interior e11zonas do quarto, que continuam independentes desta auditoria.

## Fixação das fontes lidas

| Fonte | SHA-256 |
| --- | --- |
| Captura do usuário | `c5c70f732582f307c573fd2d1484661b8f3995d5ef83b624b72aaf48cb6941ab` |
| Notebook genérico | `05f0beec4709b704b215385297e69187b79df795e47b26cadea9dd19916d7edd` |
| Portrait Emily520×430 | `5846f5a36350c76a8e517ea6d522d8e1e95ba94c72de575b0c1d3f28b65c6b25` |
| Quarto noite ativo | `f6af891b1d8aa51d87e011950c5a580590897a72c8420c7edce3eaf807faa150` |
| Campus mesa ativo | `a7b67b597395edecf0678c8be2fa7e8e7c5515a2d8e8042c297c1d722d27cd25` |
| Transform do notebook | `ae2c0989c797347bba0cecaffea0169bc9d561f76bc0b8398547e85cdf012959` |
| Transforms dos personagens | `1fe64c211d8e8948fc924a027dc3d2feb153f304c7ce378e3cfc7b6857c6e8c8` |
| Screen say | `0b258862a85a5747c09225151bdb9f4fc985dc99aef0f3b4dd19bed6d4e0b402` |
| Cena da captura, checkout | `3af26574c4e29e542ca2680e143c4c9ed5064b0e8a6cfb7c9ee0097ffad64672` |

O código pode mudar em paralelo depois desta leitura. Os hashes fixam a evidência desta auditoria; nenhuma correção foi aplicada por esta frente.
