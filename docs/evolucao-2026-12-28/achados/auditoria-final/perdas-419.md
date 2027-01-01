# 419 · Perdas visuais que permanecem em 4cceffd12

Duas perdas na missão do robô ao chegar às 19h, ambas introduzidas pela troca de luz em `efec98601`. A comparação usa o mesmo horário, com movimento e transições ligados, antes da mudança (`0051b0b1a`) e depois. O roteiro e as imagens da Ladeira são idênticos nos dois commits. Esta conferência não altera o jogo.

Em `0051b0b1a`, `game/scripts/mechanics/favores_interacao.rpy:17` ativava `ladeira_missao` durante a visita. Em `game/logic/ladeira.rpy:34` isso selecionava a luz dourada. Hoje [ladeira_luz](../../../../game/logic/ladeira.rpy#L28) seleciona a noite às 19h. A mudança de horário da luz é intencional. Os dois efeitos abaixo dependiam da variante anterior.

## Correção para a 2.0.3

Os dois [testes da Ladeira](../../../../game/tests/ar_ladeira.rpy) reproduziram as perdas em `4cceffd12` e passaram após a correção no Ren’Py 8.5.3. A medição da luz usa câmera fixa e começa no primeiro quadro da janela. A sombra segue as casas e cobre também a faixa inferior do vidro na camada do muro.

| Teste | Antes | Com a correção |
|---|---|---|
| `cortina_no_aceno` | 0 de 1.464 pontos mudaram | 1.366 pontos mudaram em pelo menos 4 níveis de um canal RGB entre 0 e 1,8 s de rajada, acima da mão. O pano usa a máscara neutra com o filtro da noite. |
| `luz_da_despedida` | Média RGB de 147,72 desde o início | Nos 25 pontos centrais da janela, 29,24 no início e aos 0,5 s, 88,76 aos 0,925 s e 147,72 aos 1,35 e 2 s. Com movimento desligado, 147,72 nas cinco leituras. |

Para repetir a filmagem, execute `ar_ladeira_capturas` com `RW_AR_CENAS=aceno_noite,despedida_noite` e `RW_INSPECAO_DIR` apontando para a saída isolada. O segundo filme começa após o corte da cena, quando a câmera já pode recuar.

## A cortina da avó durante os dois acenos em 4cceffd12

Em [favor_robo_largo](../../../../game/story/favores/23_robo.rpy#L135) e [favor_robo_largo_jogo](../../../../game/story/favores/23_robo.rpy#L159), a mão ainda se move, mas o pano da esquerda que fica à frente dela perdeu o balanço.

- Antes, `ladeira_janela` usava `RwAr` com `cortina_dourada` sobre a mão. Em `4cceffd12`, com `aceno=True`, `game/data/planos_ladeira.rpy:47–56` põe `cortina.webp` com filtro fixo sobre a mão e sobre o fundo. A [máscara noturna](../../../../tools/movimento/ladeira.py#L720) já anima as duas cortinas no fundo.
- Medi **69.829 pixels** em que a camada fixa opaca cobre uma área de vento comum aos dois planos. Para reproduzir em `game/images/planos_g2/ladeira/`, use a interseção onde `cortina.webp` e `cortina_dourada.webp` têm alfa 255. Compare `ar/janela_noite` na posição original e `ar/cortina_dourada` com origem (480, 60). Em ambas exija vermelho acima de 127 em `_recorte.webp` e acima de 10 em `_vento.webp`, dividindo as coordenadas locais por dois com arredondamento para baixo nesta última máscara. A medida é da sobreposição das camadas. Uma captura parada não mede o deslocamento.

## A luz da janela no fim do jogo em 4cceffd12

Em [favor_robo_largo_jogo, linhas 161–166](../../../../game/story/favores/23_robo.rpy#L161), depois de concluir o tabuleiro, a câmera abre por quatro segundos. O roteiro pede que uma janela acenda nesse intervalo.

- Antes, `fim=True` acrescentava `acesa.webp` com a mesma paralaxe das casas. [ladeira_acende](../../../../game/data/planos_ladeira.rpy#L14) esperava 0,5 s e aumentava a opacidade de zero a um em 0,85 s.
- Em `4cceffd12`, `game/data/planos_ladeira.rpy:144–146` exige `not noite`. A janela já está iluminada em `casas_noite.webp`. Na área de `acesa.webp` com alfa 255 (2.346 pixels), a média da maior diferença absoluta por pixel entre canais RGB da sobreposição e da casa é 9,44 na arte noturna e 125,28 na dourada. A variação aleatória das lâmpadas do morro não reproduz o acendimento marcado para a despedida.

## Alcance da conferência

Cruzei os 19 registros de [perdas](visual/perdas.tsv), os 427 planos da [matriz](planos-visual/matriz.tsv) (Ladeira nas linhas 243–244 e 326–327), as [resoluções de junções](juncoes/resolucoes.diff) e as [voltas a versões antigas](juncoes/voltas.txt) com o histórico de `23a2d4975` até `4cceffd12`. A busca percorreu 2.080 versões distintas de arquivos de roteiro em `game/story`, agrupando as chamadas pelos 917 labels principais atuais, e consultou os diffs combinados das junções. Para os candidatos, conferi planos, paralaxe, reflexo, luz, filtro, transições e pequenos movimentos nas chamadas e nas funções que montam o quadro. Excluí efeitos recuperados, mudanças de direção documentadas e efeitos sem prova de que já estiveram na cena. É uma comparação de fontes, arte e medições disponíveis, sem reexecutar cada versão histórica no motor.
