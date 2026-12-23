# Rostos vivos e cenários com profundidade: como aplicar a uma cena

Piloto de 22/12/2026 em `scene_2_escritorio`. Desenho: `docs/superpowers/specs/2026-12-22-rostos-e-cenarios-design.md`.

## Rostos

O jogo troca sozinho toda imagem declarada cujo arquivo esteja em `game/data/rostos.json`
(`game/ui/styles/rostos_vivos.rpy`). Nenhuma cena muda.

```
python tools/rostos/folha.py <staging> images/characters/<pasta>/<pose>.png ...
python tools/arte/gerar_codex.py <staging>/tarefas.json <staging> 2
python tools/rostos/recortar.py <staging>
```

- Uma folha leva seis cabeças: uma imagem gerada atende seis poses. O pedido é o mesmo para boca aberta
  ou fechada; o gerador inverte a que encontra, então não é preciso classificar as poses.
- O recorte acha olhos e boca pela diferença depois de alinhar a cabeça. **Olhe todas as
  `<staging>/conferencia-NN.png`** (original, olhos, boca, os dois). "Alinhamento fraco" é aviso para olhar,
  não erro: as duas poses de Lucas avisaram e ficaram boas.
- Se a caixa sair errada, use `--ajustes` com a caixa certa em pixels do sprite. Pose sem os dois
  recortes fica fora do registro e continua parada.
- Quem mostra o arquivo sem imagem declarada (`favor_historia_pessoa`) precisa chamar
  `rosto_vivo(arquivo, "<id de quem fala>")` no lugar de `Image(arquivo)`.
- Teste que compara fotos byte a byte deve mostrar o sprite com `what=Image(...)`, que não pisca.

## Cenário e primeiro plano

1. Gere o fundo novo a partir do original (prompt em `prompts/escritorio_interior_tarde.json`), pedindo na
   mesma posição tudo que tem coordenada no código. Grave em `game/images/bg/profundidade/`.
2. Gere a folha de peças sobre magenta e monte: `python tools/cenarios/frente.py <folha> <montagem.json>
   game/images/frente/<fundo>.webp previa.png`. A prévia já traz dois personagens.
3. Troque o arquivo em `backgrounds.rpy` e, se houver, em `CENA_OLHAR`; registre em `CENARIO_FRENTE`
   (`game/ui/styles/cenario_frente.rpy`).

Espaço livre nas laterais, em 1920 px: Emily entusiasmada em `left_zoom` começa em x=72 (mão, y 370 a 420) e
quem está em `right_zoom` termina perto de x=1820. Objetos altos cabem nessas margens; os mais largos começam
abaixo de y=510.

A camada `frente` some com CG e com qualquer imagem em `artefato_tela`. O que é desenhado sobre o fundo
numa imagem do tamanho da tela entra em `CAM25_NO_FUNDO` (`camera25d.rpy`); senão, desliza com os personagens
quando a câmera anda.

## Conferir

`python tools/evolucao25d/capturar.py <pasta>` fotografa a cena antes e depois; com `--anima`, grava a fala de
Emily. Testes: `rostos_vivos`, `camera25d`, `cena_olhar`, `cgs` e `python -m unittest tools.test_cena_olhar`.

## Todos os cenários da história

Lote de 22/12/2026. O registro de `CENARIO_FRENTE` lista cada fundo com camada; a mesma camada serve a
vários fundos e o `tom` a escurece ou esquenta conforme a hora.

- **Recompostos** (`images/bg/profundidade/`): sala da Saúde (8), coworking (3) e Compasso (7). Os PNG
  originais continuam em `images/bg/`; para voltar atrás, reverta o commit da família, que também devolve
  as coordenadas.
- **Só com primeiro plano**: quarto, cozinha, salas de reunião, copas, cafés, refeitórios, trânsito e
  auditórios. O fundo não mudou, então nenhuma coordenada mudou.
- **Sem camada**: arquivo, servidores, terraço, central de atendimento, consultório, sala de estudo do campus
  e cinema já têm mesa, poltrona ou estante perto da câmera. Conquistas e créditos não têm profundidade.
  `escritorio_interior_vazio` só aparece no mapa. Os locais dos favores (praça, Pontes, academia, mercado,
  orla, república, galeria) ficaram como estão: servem a atividades e pontos clicáveis próprios, e uma peça
  na lateral pode cobri-los. Cada um precisa ser conferido com a atividade aberta antes de receber camada.
- **Tentado e descartado**: a sala de reuniões da Saúde foi recomposta, mas a mesa encolheu; ficou a original,
  com a camada.

`scene expression "bg x" as bg` não deixa atributo no `bg`; a camada acha o nome pela referência da imagem
(teste `cenario_frente.fundo_por_expressao`).

### Variações de hora sem gerar de novo

O gerador mantém o alinhamento de pixels do original. Então basta gerar uma variação: a diferença entre a
arte nova e a original da mesma hora dá a máscara do que mudou; fora dela vale a original de cada hora, e
dentro entra a arte nova com a cor ajustada por mínimos quadrados entre os dois originais, região por região
(piso, parede, móveis). Faixas de sol precisam sair à parte na versão da noite. Compare sempre lado a lado:
cor extrapolada para fora das amostras deu piso preto.

### Conferir a sobreposição

Antes de fechar a montagem, componha a camada sobre todas as poses que a história usa naquele fundo e conte os
pixels cobertos acima de y=650. As mãos abertas de Vinícius (`right_zoom`) e Emily (`left_zoom`) são as que
chegam mais perto da borda.

### Custo do lote

Treze imagens, uma tentativa cada, 494.478 tokens no log do Codex; uma foi descartada. As variações derivadas
não gastaram geração. Os prompts estão em `prompts/` e as montagens das camadas nos arquivos `*-frente.json`.

## Casa e rua em planos separados (segunda rodada)

A primeira rodada só pôs peças nas laterais do mesmo desenho e o dono não viu diferença. Aqui o ângulo é novo e
cada plano é uma imagem: fundo, meio e primeiro plano desfocado. Piloto em `quarto_manha` e `transito_noite`;
os outros horários continuam com a arte anterior. Registro em `game/data/cenario_casa_rua.rpy`.

1. Gere o fundo com a câmera descrita (altura, horizonte em % da tela, ponto de fuga), sem pessoas.
2. Gere as folhas em magenta do meio e da frente, com o fundo como referência. Para um móvel do próprio fundo
   virar plano do meio, gere o fundo sem ele: o gerador mantém os pixels e a diferença dá o recorte.
3. Monte: `python tools/cenarios/planos_casa.py docs/evolucao25d/casa-rua/<cena>.json <staging> previa.png`.
4. Fotografe: `python tools/evolucao25d/capturar.py <pasta> --casa-rua`.

**Escala de quem está no cenário.** Meça a altura da câmera por um objeto conhecido (o ônibus tem 3,1 m). Uma
pessoa com os pés em `y` tem `(y - horizonte) / altura_da_câmera` pixels por metro. Na avenida, com o horizonte
em 540 e a câmera a 1,03 m: 405, 486 e 594 px para os três passageiros.

O quarto da manhã tem coordenadas próprias (objetos, mural e lembranças em `QUARTO_MANHA_SLOTS`); a noite usa
as antigas. Ao recompor a noite, junte as duas.

**A caixa de fala corta os móveis.** Na primeira versão, a caixa escondia o meio da cama e o encosto do pé parecia
uma segunda cama; o tampo do criado-mudo também sumia e o celular parecia solto. O que liga as partes de um móvel
e o apoio dos objetos precisam aparecer acima de `y = 648`. Confira sempre com a caixa na tela.

Custo: oito imagens, 294.528 tokens. Seis da primeira versão (217.890) e duas para refazer a cama e subir o
criado-mudo (76.638).

## Custo do piloto

Quatro imagens, nenhuma refeita, 149.322 tokens no log do Codex: duas folhas de rosto (12 poses), um fundo e
uma folha de peças. As peças pesam 240 KB (rostos), 391 KB (fundo) e cerca de 60 KB (frente).

## Situação em 22/12/2026

Todos os desenhos usados na história têm rosto vivo: 308 poses (incluídas as do piloto). Em 16 delas
os olhos já estão fechados no desenho e só a boca mexe (`SEM_PISCAR` em `tools/rostos/recortar.py`).
Três ficam paradas por serem bocejo ou gargalhada (`PARADOS`): `amigo/base.png`, `joice/campus_laugh.png`
e `npc_roommate_retorno.png`. Retratos do telefone e os originais sem uso de `st_qualidade` e
`st_estudante` (substituídos pelos de `evolucao/harmonizacao`) ficam fora.

Custo desta leva: 50 folhas geradas (6 cabeças cada), 1,65 milhão de tokens, nenhuma refação de imagem.

Cabeça inclinada ou olhos quase fechados fazem o detector falhar ou errar a região: confira a folha e
passe as caixas com `--ajustes`.

## Cenas recompostas em planos (piloto: sala de estudo e chegada na Saúde)

A primeira rodada mexia só na câmera e na frente de um fundo desenhado de frente, e o dono achou o ganho
pequeno. Aqui o fundo é outro enquadramento, em três quartos, e a pessoa tem a escala da distância dela.

**Nem toda cena leva um móvel na frente.** Foi o segundo retorno do dono. O padrão é o plano aberto: sem
nada na frente, profundidade pela perspectiva, pessoas em distâncias diferentes e a câmera andando. O móvel
só entra quando a conversa se junta em volta dele.

- Sala de estudo: Joice sentada à mesa; mesa (camada `meio`) e estante desfocada (camada `frente`).
- Chegada na Saúde: plano aberto do começo ao fim das apresentações; corte para o plano próximo, no balcão,
  quando Emily fala do sistema e dos formulários; volta ao aberto quando ela aponta o quadro e a estante. O
  próximo é um recorte do mesmo fundo com o balcão na frente, sem arte nova.

Como fazer:

1. Gere uma arte completa da cena, com a pessoa dentro. É ela que decide ângulo, horizonte e escala.
2. Com essa arte como referência, gere no mesmo enquadramento o fundo sem ninguém e, se a cena pedir, a
   pessoa, o móvel e o primeiro plano sobre magenta.
3. Recorte com `python tools/cenarios/planos.py <montagem.json>`. `sobe` levanta o móvel até ele aparecer
   acima da caixa de diálogo, que cobre a tela a partir de y=728.
4. Uma folha de rostos traz o piscar, a fala e as outras expressões da pose. `tools/rostos/expressoes.py`
   troca só o rosto, então o corpo não muda entre as falas.
5. Registre em `CENARIO_FRENTE` só se houver móvel ou primeiro plano.

Escala: ache o horizonte do fundo e ponha nele os olhos de quem está de pé; o tamanho sai da distância
(`chegada_a(x, zoom)`). Confira com a cadeira ao lado: o assento bate no joelho e o encosto, na cintura. Os
desenhos de corpo inteiro servem a qualquer distância; os pés ficam atrás da caixa de diálogo.

A sala do campus à noite continua com a arte e o enquadramento antigos. Capturas:
`python tools/evolucao25d/capturar_profundidade.py <pasta> [--anima]`.

Custo: 11 imagens, 402.242 tokens no log do Codex. Uma, o primeiro plano do escritório, saiu depois do
retorno do dono. Prompts e montagens em `prompts/planos-*.json`.

## Chegada nos escritórios em dois planos (startup e corporativo)

Segunda rodada, 22/12/2026, só nas cenas `st_01` e `co_01`, de dia. Os outros horários e cenas continuam com o
fundo da primeira rodada. Registro, posições e fundos em `game/data/escritorios_profundidade.rpy`.

O dono gostou da arte original e da versão à mesa, e lembrou que nem todo cenário precisa de barreira na frente.
As duas viraram planos do mesmo lugar, com dois cortes por cena:

| Cena | Aberto (`_aberto`) | Próximo (`_chegada`) | Aberto de novo |
|---|---|---|---|
| `st_01` | chegada, Tainá e Otávio | dos três celulares do Davi até o convite para dar uma volta | a volta pela sala e o fim |
| `co_01` | o andar e as apresentações | da cadeira puxada por Valéria até a mesa e o manual | o resto da manhã e o almoço |

O plano aberto é a arte original, com gente de corpo inteiro, sombra nos pés e nada na frente; a profundidade vem
da câmera. O plano em uso é o nome do `bg`: posições, móvel, sombra, tela do notebook e adereços saem dele, então save
e rollback não precisam de variável. Antes do corte, tire de cena quem reaparece no outro plano: na fusão a pessoa
fica duplicada. Peça desfocada grande e escura na borda vira mancha; fique com a que ainda se reconhece (luminária, folha).

O plano próximo é montado assim:

1. Arte-chave com a personagem no lugar, para acertar escala, pose e luz. O móvel da frente precisa cruzar a
   tela em diagonal; reto, parece balcão de loja e achata a cena.
2. Da mesma arte-chave saem, por edição, o fundo sem móvel nem pessoa e o móvel sobre magenta. Eles ficam
   alinhados pixel a pixel.
3. `python tools/cenarios/planos_escritorios.py docs/evolucao25d/prompts/<nome>_chegada-planos.json <staging> previa.png`
   monta tudo em `game/images/planos/`. `sobe` levanta o móvel: a caixa de fala começa em y=730, e a borda dele
   precisa aparecer acima dela.
4. `planos_posicao(left_zoom)` põe a pessoa na perspectiva do fundo: quem está mais longe fica menor e pisa mais alto.
5. O que é desenhado sobre o móvel (tela do notebook, plaquinha) usa `NO_MEIO_ZORDER`.

Fotos da sequência: `python tools/evolucao25d/capturar_escritorios.py <pasta> [--anima]`. Teste: `escritorios_profundidade`.
Custo: 15 imagens (2 artes-chave refeitas por causa do móvel reto), 498.223 tokens no log do Codex. Juntar os
dois planos não gerou imagem nova.
