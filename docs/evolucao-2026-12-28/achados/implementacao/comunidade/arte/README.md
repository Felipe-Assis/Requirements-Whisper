# Rua da Ladeira

Arte original gerada com `image_gen` do Codex em 30/12/2026 com referências do projeto. Os [pedidos de geração](prompts.json) seguem o formato de `tools/arte/gerar_codex.py`. O recorte depende do desenho. Ao gerar outra pintura, confira os contornos antes de substituir as peças.

## Na porta de casa

O [B2 escolhido](../estudos/largo-b2.png) ganhou a chegada da escada à laje e mais fios no poste. As duas áreas respondem pelos 27.015 pixels diferentes em 1.572.864. O restante da pintura é idêntico ao estudo.

Os [planos](../../../../../../game/images/planos_g2/ladeira/) têm 1536 × 1024 e usam WebP sem perda. A encosta preenche o que fica atrás das fachadas. A pintura sem moradores cobre a área ocupada por cada grupo e sua sombra. As peças foram recortadas sobre essa base, preservando os pixels da pintura na composição alfa. São peças para aparecer ou sair no lugar de origem. Mover o recorte sozinho pode levar detalhes da parede ou do chão.

A [montagem](../../../../../../game/data/planos_ladeira.rpy) recorta a arte em 16∶9. Use `topo=0` para ver a pipa ou `topo=160` para ver o chão junto aos pés. Para a câmera em profundidade, use `cam25_foco` com `prof=0.0` e `desfoque=0.0`. Céu, morro e casas já têm recuos próprios. A janela, o muro, a escada, o chão e os grupos andam juntos. `ocultar=("pipa",)` retira a pessoa, a linha e a pipa. `ocultar=LADEIRA_PESSOAS` deixa o largo vazio.

À noite, ficam a atendente e a dupla do dominó. Para conferir a composição fora do jogo, sobreponha os WebPs em RGBA na ordem abaixo. O sufixo `_dourada` ou `_noite` entra antes de `.webp`. Os hashes são da montagem sem giz, calculados sobre os bytes RGB resultantes, da esquerda para a direita e de cima para baixo.

| Luz | Planos, do fundo para a frente | SHA-256 dos pixels |
| --- | --- | --- |
| Tarde | ceu, morro, casas, chao, sombra, muro, varal, linha, moto, tranca, birosca, domino, subida, pipa | `6485262f5f396a6152cdb3dedafb5a0729e9cae3f481f0b336c4a50a8d99999c` |
| Dourada | Mesma ordem da tarde | `53a2925d188cc378849ff4bc05d71b315a2fdac5ffbf134270e5e0f16405acd9` |
| Noite | ceu, morro, casas, chao, muro, birosca, domino | `41c624b5ebf5f90b68f7c1448647deb20ee61b29e1575b724d018dcbd8d89a14` |

Para repetir as gerações, use uma pasta de revisão `staging` na raiz de uma cópia completa. Gere primeiro `noite`. A encosta noturna e os planos próximos noturnos usam `staging/noite/out.png` como segunda referência de iluminação.

## Yasmin

A [pose A](../estudos/yasmin-a.png) é a referência das [seis poses e do retrato](../../../../../../game/images/characters/yasmin/). Use fundo transparente. A saída `apontando_giz` substitui `apontando` e fornece as marcas do bolso e dos tênis aplicadas nas demais poses. O enquadramento segue `tools/arte/posproc.py` com escala de 0,653 para a pose agachada e ajuste de 78 px à direita para alinhar os pés ao apontar. O retrato parte do recorte (191, 0, 833, 531) da pose desconfiada para incluir os coques.

## Janela e balcão

Os quatro planos próximos foram recortados para 1920 × 1080, com a janela centralizada e o corte do balcão a 65% da folga vertical para incluir o freezer. Os nomes são `bg ladeira_janela` e `bg ladeira_balcao`, com o mesmo sufixo noturno do largo.

## Sol baixo

O sufixo de `ladeira_luz()` vale para todos os cortes da mesma visita. Passeios e missões usam `ladeira_luz()` sem argumentos. A partir das 19h, ambos usam a luz noturna. A iluminação dourada acompanha `sol_baixo()`, das 17h30 até antes das 19h. Para obter `staging/vazio.png` na geração, monte os sete planos da tarde até o varal sem moradores. A luz no largo passa por cima das casas e as sombras se alongam em direção à câmera.

## Samuel

O [estudo C](../estudos/samuel-c.png) fornece a pose com a tampinha. Os pés das [poses](../../../../../../game/images/characters/samuel/) terminam na mesma linha de Yasmin. O desenho agachado tem 873 px de altura. O retrato usa o recorte (222, 0, 833, 505) da pose com a tampinha.

## A dupla na mureta

Os dois usam `costas.png` ou `costas_apontando.png`. Aline fica fora do quadro para não encobrir a Torre ou a curva. Os pés mantêm a mesma base das poses de frente. A camiseta de Samuel é verde sálvia e a bermuda de Yasmin é verde petróleo.

## E · Rente ao chão

Use `ladeira_rente(luz, cair=True)` na largada e `ladeira_rente(luz, pingo=True)` quando o cachorro deita. A orelha fica fora de foco. As sombras da tampinha entram no contato com o piso. Há espaço para o tênis à esquerda. À noite, a laje e o plano do chão usam a arte neutra com o filtro de `ladeira_anoitecer()`.

O tabuleiro usa Pingo deitado, com a orelha levantada ou de pé. A pose `robo_pingo_sentado.webp` ficou como estudo, fora das jogadas de `robo_tiras.rpy`.

## Brisa e despedida

Use `ladeira_quadro(animar=True)` para a pipa com a linha, o varal e a sombra das folhas. Em `ladeira_janela(luz, aceno=True)`, a mão aparece atrás da cortina. À noite a janela só recebe a mão e a cortina quando há aceno. A referência da janela nos pedidos `janela_limpa` e `mao` é o arquivo de antes do recorte da cortina, no commit `1c9758f5`.

Use `ladeira_quadro(dourada=True, topo=160, fim=True, animar=True, ocultar=("pipa",))` na despedida. O recorte abre espaço para as duas tampinhas. A janela do morro acende e os demais planos ficam parados. Com o movimento desligado, a janela já entra acesa.

## F · A curva

A [vista B](../estudos/laje-b.png) recomposta na luz dourada é idêntica ao estudo. Sobreponha céu, baía, reflexo (só no dourado), barco, cidade, copas, curva, Pontes, rabiola e mureta. A [montagem da laje](../../../../../../game/data/planos_ladeira_laje.rpy) usa sete distâncias, recorta 78 px no alto e mantém as crianças no mesmo plano que a mureta.

Use `ladeira_laje(luz, aponta="samuel")` ou `aponta="yasmin"` para erguer um braço. Sem `aponta`, os dois ficam de costas com os braços baixos. Use `curva=True` para mostrar Bento com Pingo, ou `dupla=False` para retirar as crianças. O barco, o reflexo e a rabiola têm movimento independente. Bento e Pingo formam uma única peça de fundo. A câmera parte de (0,45, 0,49) e termina em (0,51, 0,49), com ampliação de 1,09.

## Prova de câmera

Rode [prova_ladeira](../../../../../../game/tests/ladeira_planos.rpy) com `test prova_ladeira` numa cópia sem saves, conforme o guia do projeto. Aponte `RW_INSPECAO_DIR` para uma pasta existente para receber 19 capturas. O teste compara o quadro inicial com a volta e com o corte imediato durante o movimento. Também mostra a vista e o fim com movimento desligado e uma fala em Texto maior. A taxa no console mede desenhos internos do SDK durante a vista e pode exceder a frequência do monitor.

## Retoques de 31/12/2026

A variante `orelha_dourada` de Pingo usa o mesmo recorte de 750 × 500 da tarde, com contraluz no alto da orelha e sombra no corpo. As duas recebem o mesmo desfoque no jogo. A referência é a peça da tarde em PNG.

Para os rostos de Yasmin e Samuel, use [folha.py](../../../../../../tools/rostos/folha.py) e [recortar.py](../../../../../../tools/rostos/recortar.py) com uma folha por personagem, poses em ordem alfabética sem as costas, e os dois retratos na terceira folha. Os olhos fechados e as bocas vieram da edição das folhas com `image_gen`. Em `yasmin/positive` e `samuel/rindo`, os olhos já estão fechados. Só a boca troca. Na conferência, veja as sobrancelhas, os dedos e o queixo. Em `locutor`, alinhe a boca separadamente para que o queixo da folha não entre no recorte.

Para repetir o preenchimento dos fundos, monte as referências com as peças de `caa20a2e` em largura integral. Em `staging/largo.png`, empilhe os primeiros 256 px dos céus da tarde, do sol baixo e da noite. Em `staging/laje.png`, empilhe os primeiros 320 px de cada céu e depois as linhas 275 a 466 de cada baía, sempre tarde antes de dourada. O fundo das áreas transparentes da baía é magenta. Use as novas pinturas só sob os recortes. Confira os galhos e a antena em movimento e a igualdade dos pixels da montagem parada.

Para `staging/copas-atlas.png`, recorte a área (260, 0, 1028, 173) das montagens do largo de `caa20a2e`. Amplie os recortes em 2× e empilhe tarde, dourada e noite nessa ordem (1536 × 1038). Use a pintura nova apenas atrás das folhas do primeiro plano. Mantenha o galho na camada do muro e as copas distantes na do morro.

Para corrigir a luz dourada, use `staging/retoques.png` com os recortes da laje (copa e antena) e da pipa de `e8fe89e4` em faixas de 780 × 480, 780 × 310 e 780 × 380. A referência gerada com `image_gen` completa o céu e a água atrás das peças. A linha preserva o traço original com a borda azul retirada.

## Giz no largo

Em 31/12/2026, `image_gen` extraiu o giz de `robo_largo.webp` da equipe do tabuleiro. Use a grade transparente de seis colunas e cinco linhas em perspectiva sobre o cimento, entre `chao` e `sombra`. Na chegada, `giz_metade` mostra os primeiros riscos. No fim, `giz_inteiro` inclui o xis em A5 e a amarelinha de D4 a E4. As duas primeiras tampinhas ficam em E3, a 1 à direita e a 2 à esquerda, como no tabuleiro antes do desvio. Cada peça tem a versão da tarde e a de sufixo `_dourada`. O passeio à noite não usa essas camadas.
