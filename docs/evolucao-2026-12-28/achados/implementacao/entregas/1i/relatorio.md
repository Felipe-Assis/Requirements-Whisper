# Frente 1I: letreiro com o nome do lugar (M09)

Modelo e esforço: Claude Opus 5.6, High. Ramo `evo/1i`, commit `f7ba71ea`.

## O que mudou

Na primeira visita da partida, o nome do lugar surge no alto do cenário, fica por 3,6 s e some sozinho.
Uma linha basta para quem mostra a chegada: `$ lugar_titulo_chegar("mercado")`.

- **Letra escolhida:** Young Serif, com a onda da calçada portuguesa correndo do meio para as pontas (estudo A). Lê bem de dia, de noite e na chuva sem caixa, e a onda já está pintada na calçada das fachadas do jogo.
- **Descartadas:** a placa azul de rua (B) lê bem, mas é uma caixa que esconde a fachada. O letreiro pintado (C) fecha as letras e perde leitura, principalmente no Casarão e na República.
- **Licença:** SIL OFL 1.1. Fonte e licença em `game/fonts/lugares/`. O arquivo já estava nesta máquina; nada foi baixado.
- **Som:** nenhum. A chegada já tem o som do ambiente, e os efeitos curtos do jogo soam como recompensa ou aviso.
- **Esboço aprovado:** M09 não tem protótipo, só o texto em `decisoes.md`. Comparei com o cartão de hoje (`cartao-antes-depois.jpg`).
- **Avançar:** Enter tira o nome. Se a câmera da 1A estiver na primeira viagem, ela termina antes do cartão, como a 1A combinou.

## Arquivos

`game/scripts/mechanics/lugar_titulo.rpy`, `game/tests/evo_lugar_titulo.rpy`, `game/fonts/lugares/`, `game/gui/lugares/onda.svg`.

## Provas

Tudo rodou na cópia do X:, pela fila. O componente foi testado sozinho; os encaixes, só na cópia.

| Suíte | Resultado | Estado da cópia |
|---|---|---|
| `evo_lugar_titulo` (primeira visita, repetição e outro horário, salvar e carregar, voltar, avançar, movimento desligado, avanço rápido, voz, Texto maior, inglês, fonte no pacote, todos os nomes) | 17 de 17 | meus encaixes |
| `evo_lugar_titulo_capturas` | 17 de 17 lugares | meus encaixes |
| `cenarios_novos`, `cenarios_ambientes`, `fachadas_progresso`, `retornos_continuidade`, `fachadas_transporte`, `mundo_rotina`, `intermissoes`, `cidade_compasso`, `localidades_finais`, `direcao_cena`, `cidade_viva` | 440 de 440 | meus encaixes |
| `evo_lugar_chegada` (ordem câmera, nome, cartão) | 12 de 12 | com a 1A em `c4db80aa` |
| `evo_mercado` e `evo_lugares`, da 1A | 31 de 31 e 28 de 28 | com a 1A em `c4db80aa` |
| `lint` | limpo | meus encaixes |
| `cenarios_novos`, `fachadas_transporte`, `evo_lugar_titulo` e `lint` de novo | 15, 144 e 17, todos passaram; lint limpo | com a 1A em `c4db80aa` |

- **Antes:** não havia letreiro; a chegada ia direto ao cartão no alto à esquerda (`cartao-antes-depois.jpg`).
- **Falhas que apareceram:** duas em `evo_lugar_titulo`, porque o `advance` do teste repete a tecla e dispensava o letreiro. Corrigi o teste, com um Enter só.
- **Não verificado:** `compatibilidade_continuidade` deu 4 falhas porque carrega saves que `compatibilidade_base` precisa gravar antes, e o perfil era novo. O inglês foi testado com traduções injetadas em um nome, não com o lote real. Tela pequena usa os mesmos tamanhos do Texto maior, mas não rodei a variante `small`. Não gerei pacote: a prova é que fonte, licença e onda estão dentro de `game/`.

Imagens: `estudos.jpg` (três estudos nos quatro lugares), `todos-os-lugares.jpg`, `letreiro-mercado.webp` (clipe com a câmera da 1A), `letreiro-sequencia.jpg`, `cartao-antes-depois.jpg`.

## Encaixes para outras frentes

Nada disto está no ramo. **Sem estes patches o letreiro não aparece no jogo.**

| Arquivo | Frente | Patch | O que faz |
|---|---|---|---|
| `story/interiores/cenarios_novos.rpy` | 1C e 1A | `encaixe-1c-cartao.patch`, por cima do `encaixe-1c-chegada.patch` da 1A | Letreiro na chegada e cartão discreto embaixo, na mesma letra |
| `scripts/mechanics/intermissao_fluxo.rpy` | 2A | `encaixe-visitas.patch` | Praça, orla, Aterro e casa da Joice, que hoje não têm fachada. Se a 1A der fachada a eles, a linha não repete nada |
| `scripts/mechanics/favores_interacao.rpy` | 3E | `encaixe-visitas.patch` | Os mesmos lugares, quando a visita é um favor |
| `scripts/mechanics/cidade_viva.rpy` | dono do arquivo | `encaixe-visitas.patch` | Fachadas mostradas pela história |
| `story/act2_levantamento/scene_5_preparacao_entrevista.rpy` | 1C | `encaixe-visitas.patch` | Primeira ida ao Instituto |
| `game/tests/evo_lugar_chegada.rpy` | 1A ou coordenação | arquivo na pasta de provas | Testes do conjunto; entra junto com os patches |

## Pendências

- **1A, `RW_AMBIENTES[...]["aves"]`:** o primeiro bando nasce atrás do painel antigo, no alto à esquerda. O painel sai dali, então o bando precisa começar fora da tela.
- **Joice (`encontro_lugar`, em `22_um_convite.rpy`) e `joice_projetos.rpy`:** a pessoa já entra no mesmo quadro que o lugar. Deixei sem letreiro para não cobrir rosto; o nome aparece na primeira ida pelo mapa.
- **Avisos na lateral:** com Texto maior, "Instituto de Saúde Respiratória" chega a 1.622 px e pode encostar na coluna de avisos se um surgir naqueles segundos.
- **Mapa:** continua com "Prédio da equipe (Polo de Tecnologia)", "Casa de Joice" e outros nomes antigos. O letreiro usa os novos; trocar o mapa é decisão da coordenação.
- **Tradução:** textos em `nomes.md`. Não rodei `translate`.

- **1A avançou para `9cdc924e`** depois da minha rodada conjunta em `c4db80aa`. O patch dela é o mesmo que usei, mas vale repetir `evo_lugar_chegada` e `evo_mercado` na junção.
- **Limpeza:** a cópia de teste `X:\dev-tmp\requirements-whisper\evolucao\1i` foi apagada.
