# Voz, rodada 7

29/12/2026. O dono escolheu o caminho F (Higgs Audio v3) e pediu menos pausa, frases ligadas e a entonação da Bia. Pediu também para ler as diretrizes do modelo e melhorar o roteiro. As falas novas estão em [falas-para-falar.md](falas-para-falar.md).

## O que o fabricante recomenda

| Assunto | Diretriz | Como usei |
|---|---|---|
| Onde pôr a direção | Emoção, estilo, velocidade, tom e expressividade no começo do trecho | Um grupo no começo da fala |
| Mudar no meio | O grupo novo **substitui o anterior inteiro**; `<\|reset\|>` volta ao neutro | Repito velocidade e expressividade no segundo grupo |
| Pausa | `pause` vale de 400 a 700 ms; `long_pause`, de 700 a 1500 ms | Nenhuma marca de pausa. A pausa de cena se faz na montagem |
| Velocidade | `speed_fast` é cerca de 1,2 vez; `speed_very_fast`, 1,4; `speed_slow`, 0,85 | `speed_fast` nas quatro falas da Saúde e em mais cinco |
| Expressividade | `expressive_high` e `expressive_low` | `expressive_high` em todas |
| Sons | A marca vem junto do som escrito, como `<\|sfx:laughter\|>Haha` | Não usei nesta rodada |
| Números e siglas | O modelo aberto não converte; só o serviço pago | Por extenso no texto da gravação |
| Tamanho | Cerca de 225 caracteres por trecho com boa qualidade | Nenhuma fala passa disso |
| Ajustes | `temperature 0.8`, `top_k 50` | Iguais |
| Referência | A transcrição da referência melhora a cópia da voz | Sempre enviada |

O português está no grupo de melhor resultado do fabricante, com erro abaixo de 5%.

**O que não achei escrito:** tamanho e emoção ideais da gravação de referência e regras de pontuação. Os arquivos `PROMPTING.md` e `AGENTS.md` do Hugging Face recusaram a leitura duas vezes por excesso de pedidos, e não insisti.

Fontes: [marcas](https://docs.boson.ai/models/higgs-tts/tags), [página do modelo](https://huggingface.co/bosonai/higgs-tts-3-4b), [guia da LMSYS](https://www.lmsys.org/blog/2026-06-04-higgs-audio-v3-tts/), [anúncio](https://www.boson.ai/blog/higgs-tts-3), [versão 3.1](https://www.boson.ai/blog/higgs-tts-3-1), [marcas no TTS-Audio-Suite](https://github.com/diodiogod/TTS-Audio-Suite/blob/main/docs/HIGGS_AUDIO_V3_INLINE_TAGS.md).

## O que estava errado na F

1. Havia marca de pausa entre quase todas as frases, somada ao ponto final.
2. A segunda marca de emoção apagava a velocidade e a expressividade da primeira.
3. O texto tinha frases curtas cortadas por ponto, boas de ler e ruins de dizer.

## As duas versões

- **G:** texto novo, frases ligadas, referência aprovada do elenco.
- **H:** igual à G, mas a referência é uma tomada mais viva da própria pessoa, escolhida na primeira leva desta rodada. A referência é uma gravação gerada pelo computador. Não há voz de pessoa real.

## Medidas

Mesmo cálculo nos três, sobre os áudios prontos. Cada célula traz F, G e H.

| Fala | Quem | Sílabas por segundo | Maior silêncio, em segundos | Variação de tom |
|---|---|---|---|---|
| s1 | Dra. Nathalia | 4,2 / 4,3 / 4,6 | 0,38 / 0,45 / 0,38 | 3,6 / 5,1 / 3,6 |
| s2 | Dra. Nathalia | 4,3 / 5,1 / 5,1 | 0,83 / 0,42 / 0,42 | 3,7 / 2,7 / 2,2 |
| s3 | Dra. Michelle | 4,2 / 5,4 / 5,3 | 0,70 / 0,42 / 0,42 | 5,0 / 3,8 / 3,1 |
| t3 | Bia | 5,1 / 5,5 / 5,0 | 0,54 / 0,29 / 0,26 | 3,4 / 4,0 / 4,0 |
| t4 | Vinícius | 4,1 / 4,8 / 4,8 | 0,58 / 0,42 / 0,32 | 3,0 / 2,8 / 2,7 |
| t5 | Tainá | 4,2 / 4,6 / 5,3 | 0,58 / 0,38 / 0,32 | 4,1 / 3,0 / 4,2 |
| t6 | Vinícius | 4,3 / 4,0 / 4,5 | 0,86 / 0,51 / 0,42 | 2,4 / 3,5 / 5,7 |
| c2 | Rosângela | 4,2 / 4,5 / 4,8 | 0,86 / 0,45 / 0,22 | 2,1 / 4,7 / 4,9 |
| c3 | Edson | 5,0 / 5,1 / 5,6 | 0,67 / 0,38 / 0,29 | 4,7 / 6,3 / 6,2 |
| c4 | Rosângela | 4,1 / 4,6 / 4,2 | 0,80 / 0,29 / 0,35 | 3,2 / 3,3 / 3,5 |
| c6 | Rosângela | 3,8 / 5,3 / 5,2 | 0,83 / 0,29 / 0,35 | 2,6 / 3,7 / 3,1 |
| **Média** |  | 4,3 / 4,8 / 4,9 | 0,69 / 0,39 / 0,34 | 3,4 / 3,9 / 3,9 |

O transcritor ouviu todas as palavras em 15 das 17 falas de cada versão. Em t7 ele escreveu "40%" e, na H, "está"; em c4, "para os" no lugar de "pros". Pode ser o jeito dele de escrever ou a palavra que saiu na voz. Vale ouvir essas duas com atenção. A montagem encurta silêncio acima de 0,6 segundo, mas nenhuma das falas escolhidas chegou a isso.

## A voz da Vó

Três vozes criadas a partir de uma descrição por escrito, no VoxCPM2, sem imitar ninguém. O Higgs usa cada uma como referência para dizer o áudio da semana 2 e o começo da ligação. O trecho da ligação passa por um filtro de telefone.

## Limites

- Quem coordena não ouve. A escolha entre as tomadas é por medida: palavras certas, semelhança com o elenco, ritmo, silêncio e variação de tom. Medida não diz se soa humano nem de onde é o sotaque.
- O transcritor pode aceitar uma palavra mal pronunciada.
- A versão 3.1 não tem arquivo aberto, então não foi testada.
- Licença: pesquisa e uso sem fim comercial, com crédito visível: "This audio was created with Boson AI's Higgs Audio — https://www.boson.ai/higgs-audio". Venda exige confirmar com a empresa.

## Como refazer

Os scripts estão em `ferramentas/`: `falas7.py` (falas e direção), `hig.py` (geração em lote), `vovoz.py` (voz da Vó), `mede7.py` (transcrição e medidas), `monta7.py` (escolha, volume e MP3), `compara.py` (medidas dos arquivos prontos) e `voz7.py` (seção da página). Os caminhos temporários em `X:/dev-tmp` precisam ser recriados. A revisão do modelo está fixada no script.
