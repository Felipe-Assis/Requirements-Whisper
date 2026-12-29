# Voz: o que foi testado na rodada 6

Onze falas da rodada 5, das três rotas, com a direção de cada frase em `ferramentas/direcao.py`. Tudo local, em uma RTX 5070 Ti, com as vozes de referência sintéticas já aprovadas do elenco. **Ninguém ouviu ainda: a escolha é do dono.**

| Versão | Programa | Como recebe a direção | Tomadas |
|---|---|---|---|
| C | VoxCPM2 | Voz de referência com a transcrição | 3 por fala |
| D | VoxCPM2 em dois passos | A emoção escrita gera uma interpretação, que vira a guia | 3 por fala, mais as guias |
| E | MOSS-TTS Local v1.5 | Pausas em segundos dentro do texto | 3 por fala |
| F | Higgs Audio v3 | Marcas de emoção, pausa e suspiro dentro do texto | 3 por fala |

## O que se aprendeu

- **Frase curta sai errada com facilidade.** "Retenção" virou "Atenção" gravada à parte, e às vezes também na fala inteira. As falas 01 e 07 precisaram de mais tomadas em C e D. A transcrição automática precisa bater com o texto antes de olhar qualquer outra medida.
- **MOSS e Higgs às vezes não param.** Três tomadas de 33 em cada um foram até o limite de tempo. A seleção descarta tomada bem mais longa que as outras da mesma fala.
- **O Higgs exagera em alguma pausa.** Uma chegou a 4,6 segundos. A montagem encurta silêncio acima de 1,1 segundo para 0,9.
- **As interjeições do jogo encaixam antes da fala** em C, D e E, com volume menor que o da voz.
- **As medidas só eliminam erro.** Semelhança, palavras certas e variação de tom não dizem se a voz soa carioca ou humana.

## Licenças

- VoxCPM2 e MOSS-TTS: Apache 2.0.
- Higgs Audio v3: gratuito para pesquisa e uso não comercial. Permite publicar conteúdo criativo com crédito visível: "This audio was created with Boson AI's Higgs Audio — https://www.boson.ai/higgs-audio". Não permite distribuir o modelo dentro de um produto, treinar outros modelos de voz com as saídas nem clonar pessoa real sem consentimento. Jogos não são citados. Se o jogo for vendido, confirmar com a empresa antes.

## Para refazer

Os scripts estão em `ferramentas/`, e os caminhos no topo de cada um apontam para uma pasta temporária: `direcao.py` (falas e direção), `v6.py`, `moss.py` e `higgs.py` (geração), `mede.py` (medidas), `monta6.py` (escolha e montagem), `voz6.py` (seção da página). Os ambientes e modelos ficam em `X:/audio-local`. Medidas de todas as tomadas em `medidas6.json` e escolhas em `vozes/rodada-6/escolhas.json`.
