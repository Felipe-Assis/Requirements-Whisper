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
