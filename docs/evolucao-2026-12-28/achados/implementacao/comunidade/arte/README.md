# Rua da Ladeira

Arte original gerada com `image_gen` do Codex em 30/12/2026 com refer?ncias do projeto. Os [pedidos de gera??o](prompts.json) seguem o formato de `tools/arte/gerar_codex.py`. O recorte depende do desenho. Ao gerar outra pintura, confira os contornos antes de substituir as pe?as.

## Yasmin

A [pose A](../estudos/yasmin-a.png) ? a refer?ncia das [seis poses e do retrato](../../../../../../game/images/characters/yasmin/). Use fundo transparente. A sa?da `apontando_giz` substitui `apontando` e fornece as marcas do bolso e dos t?nis aplicadas nas demais poses. O enquadramento segue `tools/arte/posproc.py` com escala de 0,653 para a pose agachada e ajuste de 78 px ? direita para alinhar os p?s ao apontar. O retrato parte do recorte (191, 0, 833, 531) da pose desconfiada para incluir os coques.

## Na porta de casa

O [B2 escolhido](../estudos/largo-b2.png) ganhou a chegada da escada ? laje e mais fios no poste. As duas ?reas respondem pelos 27.015 pixels diferentes em 1.572.864. O restante da pintura ? id?ntico ao estudo.

Os [planos](../../../../../../game/images/planos_g2/ladeira/) t?m 1536 ? 1024 e usam WebP sem perda. A encosta preenche o que fica atr?s das fachadas. A pintura sem moradores cobre a ?rea ocupada por cada grupo e sua sombra. As pe?as foram recortadas sobre essa base, preservando os pixels da pintura na composi??o alfa. S?o pe?as para aparecer ou sair no lugar de origem. Mover o recorte sozinho pode levar detalhes da parede ou do ch?o.

A [montagem](../../../../../../game/data/planos_ladeira.rpy) recorta a arte em 16?9. Use `topo=0` para ver a pipa ou `topo=160` para ver o ch?o junto aos p?s. Para a c?mera em profundidade, use `cam25_foco` com `prof=0.0` e `desfoque=0.0`. C?u, morro e casas j? t?m recuos pr?prios. A janela, o muro, a escada, o ch?o e os grupos andam juntos. `ocultar=("pipa",)` retira a pessoa, a linha e a pipa. `ocultar=LADEIRA_PESSOAS` deixa o largo vazio.

? noite, ficam a atendente e a dupla do domin?. Para conferir a composi??o fora do jogo, sobreponha os WebPs em RGBA na ordem abaixo. O sufixo `_noite` entra antes de `.webp`. Os hashes s?o dos bytes RGB resultantes, da esquerda para a direita e de cima para baixo.

| Luz | Planos, do fundo para a frente | SHA-256 dos pixels |
| --- | --- | --- |
| Tarde | ceu, morro, casas, chao, muro, moto, tranca, birosca, domino, subida, pipa | `6485262f5f396a6152cdb3dedafb5a0729e9cae3f481f0b336c4a50a8d99999c` |
| Noite | ceu, morro, casas, chao, muro, birosca, domino | `41c624b5ebf5f90b68f7c1448647deb20ee61b29e1575b724d018dcbd8d89a14` |

Para repetir as gera??es, use uma pasta de revis?o `staging` na raiz de uma c?pia completa. Gere primeiro `noite`. A encosta noturna e os planos pr?ximos noturnos usam `staging/noite/out.png` como segunda refer?ncia de ilumina??o.

## Janela e balc?o

Os quatro planos pr?ximos foram recortados para 1920 ? 1080, com a janela centralizada e o corte do balc?o a 65% da folga vertical para incluir o freezer. Os nomes s?o `bg ladeira_janela` e `bg ladeira_balcao`, com o mesmo sufixo noturno do largo.

## Samuel

O [estudo C](../estudos/samuel-c.png) fornece a pose com a tampinha. Os p?s das [poses](../../../../../../game/images/characters/samuel/) terminam na mesma linha de Yasmin. O desenho agachado tem 873 px de altura. O retrato usa o recorte (222, 0, 833, 505) da pose com a tampinha.

## Sol baixo

O sufixo de `ladeira_luz()` vale para todos os cortes da mesma visita. Use `ladeira_luz(passeio=True)` nos passeios. A ilumina??o dourada acompanha `sol_baixo()`, das 17h30 at? antes das 19h. Para obter `staging/vazio.png` na gera??o, monte os cinco planos fixos da tarde sem moradores. A luz no largo passa por cima das casas e as sombras se alongam em dire??o ? c?mera.

## A dupla na mureta

Os dois usam `costas.png` ou `costas_apontando.png`. Aline fica fora do quadro para n?o encobrir a Torre ou a curva. Os p?s mant?m a mesma base das poses de frente. A camiseta de Samuel ? verde s?lvia e a bermuda de Yasmin ? verde petr?leo.
