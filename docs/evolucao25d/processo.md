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
3. Monte: `python tools/cenarios/planos.py docs/evolucao25d/casa-rua/<cena>.json <staging> previa.png`.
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
