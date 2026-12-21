# Guia visual do jogo

**Pedido.** Quem abre o HTML deve acompanhar o jogo e a narrativa pelo próprio guia: ver personagens, lugares, objetos de cada cena e prints reais. Hoje `integral.html` tem 19 mil palavras em 64 mil px de altura, e história, linha do tempo, rotas, cidade, mecânicas e favores não têm imagem.

## Caminhos considerados

| Caminho | O que troca |
| --- | --- |
| A. Só acrescentar imagens ao atlas | Rápido, mas continua sendo um inventário |
| **B. Guia ilustrado novo, atlas e interações ilustrados** | Mais trabalho; separa ler o jogo de consultar o projeto. **Escolhido** |
| C. Embutir a versão web | É o próprio jogo, não um guia; pesa 400 MB |

Decisão tomada pela regra do usuário de seguir a opção recomendada.

## O que será entregue

1. `docs/catalogo/guia.html`, a porta de entrada. Capítulos: capa, o quarto e a vaga, a campanha em oito semanas (três rotas), a cidade, o elenco, os quinze favores, os objetos, as atividades, o álbum e o epílogo.
2. Cada cena é um palco: print do motor, quadros para avançar, hora e lugar, quem está em cena, objetos e a decisão com o que ela provoca. A luz da faixa segue a hora da cena.
3. `integral.html`: títulos legíveis no lugar dos nomes de label e imagens nos capítulos que não têm. `interacoes.html`: um print grande por atividade. `docs/README.md` e o relatório de dezembro: imagens que mostram do que o texto fala.
4. `tools/guia/`: captura pelo autopiloto, curadoria em JSON e montagem.

## Regras

- Print é captura do motor. Arte solta (cenário, sprite, CG) é apresentada como arte.
- Texto vem do roteiro e da documentação; nada inventado sobre o jogo.
- Funciona por `file://`, sem rede. Imagens em WebP próprias do guia; o jogo não muda.
- HTML gerado estático: sem JavaScript o conteúdo continua legível. Teclado, foco visível, 390 px e movimento reduzido.
- Finais e conquistas ficam atrás de um aviso de spoiler.
- Âncoras e contratos existentes do atlas são preservados.

## Fora do escopo

Mudar o jogo, regravar os relatórios históricos, refazer navegação, favores e audioteca, publicar no itch.io.

## Como verificar

`tools/guia/montar.py --check` (arquivos, âncoras e cobertura das cenas), os testes de catálogo existentes e capturas no Chromium em 1440 e 390 px.
