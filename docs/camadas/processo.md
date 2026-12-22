# Rostos vivos e cenário em camadas: processo

Página: `comparacao.html`. Demonstração: `python tools/camadas/capturar.py --demo`.

## Passos

1. Gerar as imagens com `tools/arte/gerar_codex.py` (prompts abaixo).
2. `python tools/camadas/recortar.py <staging>`: recortes do rosto, camada das cadeiras e planta.
3. `python tools/camadas/capturar.py`: grava as variantes (não mexa na janela do jogo).
4. `python tools/camadas/montar_html.py`.

## O que não funcionou

- Separar as cadeiras pela diferença entre o fundo com e sem elas: o gerador repinta o piso de leve
  e o recorte saiu com pedaços e furos. Ficou o contorno traçado à mão.
- Cadeiras como primeiro plano em diálogo: a caixa de fala as esconde. A planta, alta e na lateral, aparece.
- A primeira captura do rosto não piscava: o trecho parado era mais curto que o intervalo do piscar.
- Animações em 15 quadros por segundo passavam de 35 MB.

## Prompts

As referências foram `neutral.png` de Emily (rosto) e o escritório à tarde (fundo e planta).

### rosto

Edite a imagem anexada (sprite de personagem de visual novel, 1024x1536). Mude SOMENTE duas coisas no rosto: os dois olhos fechados naturalmente (palpebras com cilios, como num piscar) e a boca fechada num leve sorriso. Todo o resto identico pixel a pixel: mesmo enquadramento, mesma posicao e tamanho da figura, mesmas cores, mesmo traco, mesma roupa e cabelo. Saida em 1024x1536, mesmo fundo transparente (se nao for possivel, fundo preto liso).

### fundo

Edite a imagem anexada (cenario de visual novel, 1536x1024). Remova SOMENTE as duas cadeiras de escritorio mais proximas da camera: a do canto inferior esquerdo e a do canto inferior direito. Reconstrua o que estava atras delas (piso de madeira, mesas, pernas das mesas, gaveteiro e sombras) no mesmo estilo. Todo o resto identico: mesmo enquadramento, mesma perspectiva, mesmas cores e traco, nenhum objeto novo. Saida em 1536x1024.

### planta

A imagem anexada e apenas referencia de estilo, luz e paleta (cenario de visual novel). Gere em 1024x1536 UMA planta de escritorio alta (folhas grandes, tipo costela-de-adao) em um vaso simples cinza, vista de corpo inteiro, no mesmo traco e com a mesma luz quente de fim de tarde, para ser usada como objeto de primeiro plano. Somente a planta e o vaso, sem piso, sem sombra, sem parede. Fundo magenta puro e liso #FF00FF em toda a area vazia, inclusive entre as folhas.

