# Regra de cena

Uma página para o jogo parecer feito por uma equipe só. Vale para as três rotas, os favores e o epílogo.
As peças estão em `game/ui/styles/passagens.rpy`. `tools/test_passagens.py`, `test_fusoes.py` e
`test_transicoes_camera.py` acusam quem foge dela.

## Passagens

| O que acontece | Peça |
|---|---|
| A pessoa troca de expressão ou de pose | `with None`, ou nada |
| Alguém ou um objeto entra ou sai | `with dissolve` |
| Outro ângulo do mesmo lugar | `with corte_de_plano` |
| Outro lugar | `with fade` |
| Passa o tempo no mesmo lugar | `with passa_o_tempo`, se há `scene`; `call tempo_passa(minutos)`, se o fundo é o mesmo |
| Fecha a semana | `call fecha_semana` |
| Acende ou apaga a luz | `with None`, com o som do interruptor |

- Salto de uma hora ou mais, ou que muda a luz da janela, pede passagem. Um salto menor só é contado na fala.
- A hora e a luz mudam com a tela escura, nunca no meio de uma conversa.
- Ninguém some antes do corte. Quem sai junto com a cena sai no próprio corte.
- Troca de pose não entra na fusão de quem chega: separe com `with None`.
- A cena não testa a preferência de transições. O motor já as desliga. "Movimento na tela" governa só câmera, gente
  andando e efeitos.

## Quem chega e quem sai

- Quem chega de pé, com o chão à vista, vem andando da porta em 1,5 s: `corp_chega`, `st_anda`, `torre_chega` ou
  `pessoa_da_porta`. Todas usam o mesmo passo.
- Quem já estava lá, senta ou aparece atrás de mesa ou balcão entra com `dissolve`. O corpo cortado não anda.
- A saída é sempre `dissolve`.
- O pé e a escala vêm da função de lugar do cenário (`corp_pos`, `st_lugar`, `sa_lugar`, `g1_pe`), não de número solto.

## Câmera

- Aproxima em quem fala ou no objeto de que se fala: zoom de 1,08 a 1,20, em 1,4 a 3 s. Acima disso, só para um objeto
  ou um detalhe que a fala aponta.
- `cam25_sai()` vem depois do `with dissolve`, e a câmera está neutra antes de trocar de cenário.
- O diálogo comum fica quase parado. Conversa longa ganha uma aproximação no ponto alto, não uma por fala.

## Luz e hora

- Dia até 17h30, sol baixo das 17h30 às 19h, noite depois. O fundo segue o relógio por `sol_baixo()` e `time_period()`.
- Quando a fala e a luz não combinam, muda a hora do relógio, não a arte.
- Um lugar que aparece no fim da tarde tem a versão de sol baixo. `tools/cenarios/poente.py` faz a que faltar a partir
  de um par do mesmo prédio.

## Som

- A música do lugar é do diretor de áudio. A cena não toca a trilha que o fundo já pede: isso corta a anterior a seco.
- Um som de lugar por vez. Ele entra e sai com a passagem. O som de fim de semana está em `fecha_semana`.

## Chegada, letreiro e cartão

- Na ordem: trajeto, fachada, letreiro (só na primeira visita) e a cena por dentro.
- Outro dia abre com o cartão `im_indicador_dia`, também nas noites do campus.

## Exceções que ficam

`vn_reacao_suave` (reação do rosto, 0,18 s), `surge_g1` e as ilustrações de beijo, a chegada pela alameda (2,4 s), as
corridas para a foto, a entrada na festa e o apagar das luzes na lanterna. São gosto aprovado ou tempo de comédia.
Exceção nova entra em `PROPRIAS`, no teste, com o motivo.
