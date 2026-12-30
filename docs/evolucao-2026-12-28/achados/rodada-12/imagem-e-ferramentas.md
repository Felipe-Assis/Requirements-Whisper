# R12 • Luz do ambiente e nitidez sem refazer a arte

**Recomendação única ao dono — fazer um passe de integração dos personagens com o lugar.** Começar pelas seis cenas abaixo, ajustando a luz da roupa e preservando a leitura dos rostos. Corrigir também o apoio dos pés nas três chegadas. Manter os arquivos de arte, os tamanhos atuais e o modo de desenhar os sprites. Os exemplos mais claros para abrir a página são a camisa clara na Saúde e a manga de Jorge nos servidores. O efeito continua visível quando a imagem é reduzida. Um pacote de fundos ampliados exige mais memória e entrega um ganho menor.

**Ordem de retorno por trabalho** após comparar os dois estudos de 30/12/2026. Base `70583849`, GPT-6.3-Astra com esforço alto confirmado no Orca.

1. **Luz do lugar** nas cenas mais contrastantes. Começar por um tom por cenário e uma luz lateral discreta. Preservar o rosto e o destaque de fala. Guardar o filete de contraluz para o poente e o terraço. Estimo um a dois dias para a primeira prova no motor e mais revisão por pose.
2. **Solas** nos três planos abertos. Ajuste pequeno com resultado inequívoco quando os pés estão visíveis. [Ver antes e depois](solas-tres-rotas.png).
3. **Nitidez opcional só no computador**, se ainda houver queixa depois do passe. Ensaiar Lanczos apenas em fundos com grades ou telas vistas de perto. Evitar um pacote inteiro. Web e celular conservam os arquivos atuais.
4. **Só onde a história pede**, foco breve já disponível na câmera e luz das telas aprovada em M05. Não generalizar névoa, brilho ou contorno. Descartar o ampliador de IA testado, a troca global de filtros e a reconstrução 3D.

## A. Seis cenas em luz diferente

[As seis comparações na ordem da tabela](luz-seis.jpg) • [Parâmetros e medições por pose](luz.json) • [Composição em Python](luz.py)

À esquerda, a arte atual. À direita, a proposta. Os links separados permitem uma divisória móvel. Os detalhes em PNG mostram pixels sem compressão com perdas. As imagens abertas são JPEG de 1920 × 1080. O estudo usa os recortes, posições, móveis e escala da cena em repouso, movimento e destaque de fala desligados, sem interface. Esta seção usa composição em Pillow e NumPy. As capturas reais do motor estão na seção B.

| Fundo e momento | Antes | Proposta | O que observar |
|---|---|---|---|
| Saúde, bancada após as 18h | [Sala](luz-saude-antes.jpg) | [Sala](luz-saude-proposta.jpg) | [Camisa e óculos](luz-saude-detalhe.png). A estampa deixa de parecer acesa. A luz quente vem do teto, um pouco à direita. A parte baixa da roupa recebe menos luz e conserva a cor fria da sala. |
| Startup, terraço às 18h | [Deck](luz-terraco-antes.jpg) | [Deck](luz-terraco-proposta.jpg) | [Rosto e colete](luz-terraco-detalhe.png). O lado da porta recebe a cor das arandelas. O outro braço fica em meia-luz. Um fio dourado acompanha só a borda do cabelo voltada para as lâmpadas. |
| Startup, casarão às 19h | [Sala](luz-casarao-antes.jpg) | [Sala](luz-casarao-proposta.jpg) | [Lorena](luz-casarao-detalhe.png). A luz do pendente acima e à direita alcança as listras. As pernas ficam mais escuras. Preservei o cabelo ruivo e os óculos. |
| Corporativo, poente | [Janela](luz-poente-antes.jpg) | [Janela](luz-poente-proposta.jpg) | [Mentora e janela](luz-poente-detalhe.png). O lado esquerdo do cabelo e do casaco acompanha o sol. A sombra do outro lado é suave porque o teto também está aceso. A folha de verificação continua legível. |
| Corporativo, servidores às 00h05 | [Sala](luz-servidores-antes.jpg) | [Sala](luz-servidores-proposta.jpg) | [Jorge](luz-servidores-detalhe.png). A fonte fria do corredor, no alto à esquerda, aparece na camisa e nos cabelos grisalhos. Reduzi o azul perto dos olhos e da pele. |
| Cena compartilhada, chuva na casa de Joice após a volta da energia | [Sofá](luz-chuva-antes.jpg) | [Sofá](luz-chuva-proposta.jpg) | [Joice](luz-chuva-detalhe.png). O tecido recebe o calor da parede iluminada à esquerda. A jaqueta ainda é azul. O primeiro teste a deixou cinza e foi descartado. Não aplicar contorno dourado geral. |

**Onde conferir.** Em `game/story/`, use `act5_implementacao/scene_18_codificacao_implementacao.rpy:140,173–181`, `rota_startup/st_14_comemoracao.rpy:13–30`, `rota_startup/st_11_inspecao.rpy:181–195`, `rota_corporativo/co_11_inspecao.rpy:172–182`, `rota_corporativo/co_18_implantacao_avaliacao.rpy:41–54` e `joice_noite.rpy:48–54`. As escalas e âncoras vêm de `game/ui/styles/cenas_saude.rpy:196–238`, `game/data/planos_startup.rpy:32–42,204–218`, `game/data/cenarios_corp.rpy:98–134,259–263` e `game/data/cenarios_g1.rpy:148,172–178`. No JSON, y negativo indica topo em vez de base. O terraço já mostra céu escuro, apesar da hora da história. A janela do Compasso mostra o poente. O quarto na madrugada da Saúde mostra a mesa sem uma pessoa fisicamente presente e em outras passagens há retratos de conversa remota. O ponto na rua oferece outra pose da Joice. Preferi o sofá para cobrir a chuva e o contraste com a luz doméstica sem repetir a personagem.

**Quantos fundos.** Recomendo **seis valores iniciais**, exatamente os vistos acima. A busca estática em [fundos.json](fundos.json) encontrou 95 nomes de cenário que antecedem chamadas compatíveis com personagens. Dos 26 com nome de noite, chuva, vela, apagão, poente ou servidores, removi as duas cenas com luz própria de Joice e os dois quartos sujeitos a falsos positivos por ramificação. Restam 22 nomes para triagem. A bancada da Saúde entrou nas seis por inspeção da ramificação que o padrão de busca perdeu, elevando a lista de triagem a **23, incluindo as seis**. Não aplicar o ajuste aos outros 17 sem ver a cena. O levantamento por nome não cobre todas as chamadas dinâmicas. A contagem de arquivos de imagem da seção B é outra medida.

**Como guardar.** Uma tabela constante pequena, indexada por `plano_nome()`, junto dos dados de cenário. Um valor por fundo, por exemplo `"sala_servidores_neide": ((0.82, 0.89, 0.99), -1, (11, 19, 25), 0.11, 0.20)`. Na ordem, multiplicadores RGB do ambiente, fonte à esquerda (−1) ou à direita (+1), acréscimo RGB em níveis de 0 a 255, força da sombra e fração máxima de contraluz. Ausência de entrada mantém a arte. Nenhum estado novo no save. A chave precisa acompanhar a troca de cenário mesmo quando a pose é reaproveitada.

- A parcela uniforme cabe em `matrixcolor` com `TintMatrix`. O gradiente e a borda exigem máscara ou GLSL. A prova usa uma faixa interna de aproximadamente 1,5 pixel, sem dilatar o alfa. A borda foi ensaiada com intensidade menor também no casarão, na chuva e nos servidores. Nesses três, eu manteria só tom e direção se o contorno ficar evidente em movimento.
- Em `game/ui/styles/fala_destaque.rpy:36–64,79–89`, compor o ambiente antes do escurecimento do ouvinte. Quando a pessoa fala, voltar ao tom do lugar. Desligar “Destacar quem fala” só neutraliza a parcela de fala. Aplicar o mesmo tratamento às peças animadas de olhos e boca. Excluir retratos remotos, telas, artefatos e CG. Respeitar `jc_no_escuro` e `jc_na_vela` em `game/scripts/mechanics/jogo_lanterna.rpy:11–14`, que já tratam essas situações.
- Um shader no desenho do sprite pode usar uma leitura vizinha do alfa para contraluz, sem recalcular a sala. Se for necessário achatar rosto e roupa em textura intermediária, medir o custo antes de aceitar. No modo simples, usar só o tom. Provar o caso mais escuro como ouvinte, após retorno e troca de pose. Evitar nova passagem de tela cheia.
- **Medição.** A região dos olhos usa as coordenadas de `game/data/rostos.json`. Nas sete poses, a diferença média de luminosidade nessa região ficou entre −7,7 e +0,3 em 255. O desvio padrão local manteve pelo menos 93% do valor anterior. É uma verificação de contraste local, sem pretensão de certificar legibilidade. Conferi as imagens e a igualdade do alfa em todas as poses. A luz não remodela o rosto.
- **Franja clara.** Procurei pixels semitransparentes quase brancos ao lado de contorno opaco bem mais escuro. Corrigi na prova 99 pixels apenas na pose da Saúde, puxando a cor para a vizinhança sem mudar transparência. Nenhuma das outras seis poses atingiu o critério. Conferir a região em fundo escuro antes de aceitar a correção. Não erodir todo o recorte nem desenhar um halo de compensação.

## B. Nitidez em tela grande

**O fundo perde parte do contraste fino ao ampliar.** Em quatro recortes de cenário, o índice local de detalhe do GL2 ficou, em média, cerca de 23% abaixo do Lanczos em 1920 e 22% abaixo em 2576. Esse percentual descreve um índice de variação dos pixels, não a fração da arte que desapareceu. A diferença é mais fácil de perceber na grade dos servidores. Nos rostos, a versão de IA altera o desenho.

Cada PNG mostra **Ren’Py atual à esquerda, Lanczos no centro e Real-ESRGAN à direita**. Abrir a 100% para evitar que a página aplique mais um redimensionamento. Mantive a mesma região da cena. Nos sprites usei o mesmo fundo sólido para enxergar a borda.

| Amostra | 1920 × 1080 | 2576 × 1449 | O que vi na versão de IA |
|---|---|---|---|
| Bandejão, rosto pequeno e papel na parede | [Comparar](nitidez-bandejao-1920.png) | [Comparar](nitidez-bandejao-2576.png) | Redesenha olhos, touca, concha e comida. Os azulejos perdem o grão. |
| Servidores, grade repetida | [Comparar](nitidez-servidores-1920.png) | [Comparar](nitidez-servidores-2576.png) | Some um trecho da grade. Os pontos de luz viram marcas novas. |
| Terraço, pintura do céu e luzes distantes | [Comparar](nitidez-terraco-1920.png) | [Comparar](nitidez-terraco-2576.png) | Céu alisado e prédios reduzidos a linhas. Contornos novos nos figurantes. |
| Casarão, telas e planta | [Comparar](nitidez-casarao-1920.png) | [Comparar](nitidez-casarao-2576.png) | O gráfico e as linhas das telas mudam. O papel da parede perde textura. |
| Tainá, chegada a 0,48 | [Comparar](nitidez-taina-1920.png) | [Comparar](nitidez-taina-2576.png) | Muda a linha dos dentes e dos olhos, alisa cachos e costuras. |
| Vinícius, terraço a 0,80 | [Comparar](nitidez-vinicius-1920.png) | [Comparar](nitidez-vinicius-2576.png) | Muda o olhar, o queixo, a barba e a linha do cabelo. |

**Verificação dentro do motor a 2576.** Exibi também duas cópias Lanczos prontas no GL2 com o mesmo tamanho virtual de cenário. Os pares [casarão](gl2-casarao-2576.png) e [servidores](gl2-servidores-2576.png) são ambos capturados no motor. O índice passou de 7,81 para 9,87 e de 5,74 para 7,39. Assim, o ganho sobrevive ao desenho nessas condições. Guardar o tamanho virtual, o enquadramento e as âncoras dos objetos. O arquivo 16:9 já cortado não pode passar de novo pelo recorte 3:2 de `bg_cobrir`.

### O que medi

- O recorte central de 1536 × 1024 preserva 1536 × 864. Saem 80 linhas de cada lado vertical, 15,6% da altura, por composição. A ampliação linear é 1,25× ou 1,677×. Cada pixel original cobre em média 1,56 ou 2,81 pixels de saída. O bandejão tem 1672 × 941, com corte para 1672 × 940. O motor desenhou diretamente na resolução física. Não simulei um segundo esticamento de uma captura 1920.
- Usei Ren’Py 8.5.3, GL2, em projeto mínimo com cópias apenas das seis imagens, perfil e saves próprios. Uma instância por vez. [Trecho da prova](prova_gl2.rpy.txt). Com DPI 1,0 e janela 1920 × 1080 obtive PNGs de 1920 × 1080. Com escala do Windows de 150% e janela lógica 1718 × 966 o desenho 16:9 produziu exatamente 2576 × 1449. Descartei tentativas com tamanho diferente. As medições são do desenho da imagem estática, sem câmera ativa ou UI. Os painéis centrais e direitos são saídas externas, salvo os dois retestes GL2 indicados acima.
- [Resultados por imagem](nitidez.json) e [implementação curta](nitidez.py). O índice é o desvio padrão da diferença entre luminosidade e sua cópia suavizada com gaussiana de 1 pixel. O segundo teste reduz cada fundo ao recorte de origem com Lanczos e calcula erro absoluto médio RGB em níveis de 0 a 255. Esse teste favorece filtros compatíveis e não mede resolução verdadeira. Um algoritmo pode aumentar o índice inventando traços.

| Largura | Medida média nos quatro fundos | GL2 | Lanczos | Real-ESRGAN |
|---|---|---:|---:|---:|
| 1920 | Detalhe local | 8,20 | 10,62 | 13,93 |
| 1920 | Erro ao voltar ao tamanho de origem, menor é melhor | 2,59 | 1,35 | 4,23 |
| 2576 | Detalhe local | 5,93 | 7,59 | 12,77 |
| 2576 | Erro ao voltar ao tamanho de origem, menor é melhor | 2,53 | 1,32 | 4,30 |

### Sprites e filtros

O SDK 8.5.3 usa `config.mipmap=True`, `nearest_neighbor=False` e `mesh_oversample=1.0` nesta prova. A posição de `planos_pessoa` usa subpixel. A escala física da Tainá é 0,48 em 1920 e 0,644 em 2576. A de Vinícius chega a 1,073 em 2576. Só o segundo passa levemente de 1. Em 1920, o índice da Tainá no GL2 ficou 9,30 contra 9,03 no Lanczos. Vinícius ficou 7,05 contra 8,24. Em 2576 os pares foram 7,61 contra 8,15 e 5,30 contra 6,70. A suavização depende da escala.

- Em [Tainá 1920](filtro-taina-1920.png), [Tainá 2576](filtro-taina-2576.png), [Vinícius 1920](filtro-vinicius-1920.png) e [Vinícius 2576](filtro-vinicius-2576.png), da esquerda para a direita, padrão, sem mipmap, posição inteira e deslocamento horizontal de meio pixel. A troca de posição move a linha fina. Não vi franja branca contínua nem serrilhado grave nesses dois personagens. Quadro parado não prova estabilidade durante o movimento.
- Repeti com arquivos de nomes distintos a 2576 para evitar confusão de cache. Em [Tainá](gl2-taina-2576.png) e [Vinícius](gl2-vinicius-2576.png), a ordem é padrão, mipmap desligado, ligado e oversample 2 com zoom compensado. [Medições](filtros-gl2.json). Ligar ou desligar mipmap deu diferença média zero nos dois recortes. O oversample compensado mudou no máximo 0,002 nível médio por canal. Ele muda a interpretação do tamanho, sem criar detalhe. Não há evidência para alterar os padrões globais. Fontes do SDK local em `renpy/config.py:644,1143,1583` e `renpy/display/im.py:248–257,596–612,710–724`. Ver também [imagens e oversample](https://www.renpy.org/doc/html/displayables.html), [mipmap](https://www.renpy.org/doc/html/config.html) e [subpixel](https://www.renpy.org/doc/html/transform_properties.html).

### Tamanho, tempo e memória

O [inventário físico](fundos.json) soma **356 arquivos e 539,22 MiB**. Contei cenários RGB versionados de pelo menos 1200 pixels de largura, proporção de 1,33 a 2,0, pelos diretórios do catálogo, declarações literais e planos adicionais de campus, G2, G3 e transições. Excluí sobreposições transparentes, CG, fotos de objetos, UI e minijogos. Inclui variantes físicas e pode incluir imagens fora do percurso atual. Não é uma contagem de locais únicos nem de toda a instalação. [Critério reproduzível](inventario.py).

| Tamanho original | Arquivos | Disco atual |
|---|---:|---:|
| 1536 × 1024 | 143 | 356,46 MiB |
| 1672 × 941 ou 1671 × 941 | 56 | 109,67 MiB |
| 1920 × 1080 | 157 | 73,08 MiB |

**Estimativas para computador.** Comprimir em PNG nível 3 e usar a média das quatro amostras dá a projeção abaixo. A coluna de 199 mantém os 157 arquivos de 1920 originais. A de 356 converte até as variantes já prontas, para dar uma ordem de grandeza. São tamanhos finais substituindo o conjunto local. Se conservar os originais e adicionar uma variante para cada um dos 356, somar 539,22 MiB. Não medi o tamanho de um ZIP de distribuição.

| Método | 199 convertidos mais 157 atuais | 356 convertidos | Tempo estimado para 356 |
|---|---:|---:|---:|
| Lanczos 1920 | 703 MiB | 1.127 MiB | 1–2 min |
| Lanczos 2576 | 1.077 MiB | 1.795 MiB | 2–3 min |
| Real-ESRGAN e redução a 1920 | 579 MiB | 905 MiB | 10–14 min |
| Real-ESRGAN e redução a 2576 | 913 MiB | 1.503 MiB | 11–15 min |

Os tempos projetam a média de redimensionamento e gravação em memória, com margem para os 157 arquivos maiores. Não incluem revisão artística, distribuição ou dispositivos mais lentos. As quatro amostras de fundo mediram 0,21 s e 0,34 s por Lanczos com PNG em 1920 e 2576. A rede levou cerca de 1,16 s por fundo após o primeiro, mais redução e PNG. O teste completo dos seis arquivos para as duas larguras durou 34,35 s, incluindo 12,72 s de preparação e 10,25 s de inferência. RTX 5070 Ti, Torch 2.7.1+cu128, pico alocado pelo Torch de 1,93 GiB e reserva máxima de 3,96 GiB. São valores da preparação externa.

**No jogo**, um fundo RGBA8 de 1536 × 1024 ocupa 6 MiB, cerca de 8 MiB com a cadeia de mipmaps. Em 1920, 7,91 e 10,55 MiB. Em 2576, 14,24 e 18,99 MiB. Duas cenas grandes durante uma transição podem exigir perto de 38 MiB só nessas texturas. Somam-se outros planos, caches e possíveis cópias na CPU. São contas por textura, não medições de memória do processo. Um PNG mais leve em disco não garante textura menor. Evitar o lote 4× em tempo de jogo. **Web e celular mantêm o pacote atual**. O build web já compacta PNG fora de GUI em WebP de qualidade 85 em `tools/build-itch-web.py:41–48`.

### Procedência e limites

Em 30/12/2026, [Real-ESRGAN de Xintao Wang](https://github.com/xinntao/Real-ESRGAN) tinha 38.505 estrelas. O [histórico do ramo master](https://github.com/xinntao/Real-ESRGAN/commits/master.atom) indicava [a4abfb29 de 02/04/2024](https://github.com/xinntao/Real-ESRGAN/commit/a4abfb2979a7bbff3f69f58f58ae324608821e27). O código tem [licença BSD de três cláusulas](https://raw.githubusercontent.com/xinntao/Real-ESRGAN/master/LICENSE). O [catálogo do autor](https://raw.githubusercontent.com/xinntao/Real-ESRGAN/master/docs/model_zoo.md) identifica o modelo de ilustração de seis blocos. Não encontrei uma licença separada explícita dos pesos nessa documentação. Não assumo permissão para redistribuí-los com o jogo.

Baixei só o [peso oficial da versão v0.2.2.4](https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.2.4/RealESRGAN_x4plus_anime_6B.pth), 17.938.799 bytes. SHA-256 `f872d837d3c90ed2e05227bed711af5671a6fd1c9f7d7e91c911a61f155e99da`, igual ao [hash publicado pela AMD](https://huggingface.co/amd/realesrgan-x4plus-anime-6b/blob/main/RealESRGAN_x4plus_anime_6B.pth). É conferência independente, não assinatura do autor. Usei o Python existente, `torch.load(..., weights_only=True)` e uma implementação local de seis blocos em FP16, blocos de 384 com margem de 40 pixels. Não executei código baixado. Os pesos e quadros intermediários são temporários. Para reproduzir, usar o endereço e o hash acima e gerar as capturas GL2 novamente antes de rodar o script. A saída 4× foi reduzida em Lanczos, e nos sprites o alfa veio da imagem original. O descarte vale para este modelo e estas condições.

---

## Estudo anterior • Três chegadas e as ferramentas 3D

**Nas chegadas diurnas, corrigir o ponto em que cada sapato toca o chão.** Nas duas chegadas que já têm sombra, a mancha acompanha o centro da imagem da pessoa. Na Startup, escurece a faixa de sol entre os tênis. No Corporativo, sobra um traço preto à direita da mentora. Na Saúde, a pose aberta que examinei não aciona essa sombra. Dois apoios pequenos, deslocados com a pose, resolvem os três casos na prova. Na Saúde também vale experimentar a luz da janela na roupa. Eu manteria as outras duas salas com as cores atuais.

[Ver os pés nas três salas](solas-tres-rotas.png) • [Dados das imagens](amostras.json) • [16 ferramentas e fontes completas](repositorios.json)

**Na seção das chegadas**, usar o comparativo dos pés. Em cada linha, antes à esquerda, proposta à direita. De cima para baixo, Saúde, Startup e Corporativo. A seguir, mostrar os pares de PNG no mesmo tamanho, com uma divisória móvel ou alternância por botão. Para votar em luz e sombra separadamente, usar os pares isolados abaixo. Não carregar todos os JPEG de uma vez.

| Lugar | Antes | Proposta para testar | Detalhes dos cinco ensaios |
|---|---|---|---|
| Saúde, sala da equipe à tarde | [Original composto](saude-antes.png) | [Solas e luz lateral](saude-proposta.png) | [Ampliar](saude-detalhes.png) |
| Startup, coworking de manhã | [Original composto](startup-antes.png) | [Só solas](startup-proposta.png) | [Ampliar](startup-detalhes.png) |
| Corporativo, escritório de manhã | [Original composto](corporativo-antes.png) | [Só solas](corporativo-proposta.png) | [Ampliar](corporativo-detalhes.png) |

Estudo de 30/12/2026 sobre a base local `70583849`. Modelo solicitado e confirmado pelo despacho Orca, GPT-6.3-Astra, esforço alto. Nenhuma edição no jogo, instalação ou transferência de arte. Tudo abaixo é proposta para avaliação. A página fica com a coordenação.

## Quatro ajustes em ordem de retorno e um descarte

As três folhas de detalhes usam a ordem desta tabela. Cada par de quadro inteiro mede 3840 × 1080. A metade esquerda é a referência comum. A direita muda uma variável por vez.

| Ensaio | Saúde | Startup | Corporativo | O que vi e onde usaria |
|---|---|---|---|---|
| 1. Sombra de contato por sola | [Par](saude-01-solas.jpg) | [Par](startup-01-solas.jpg) | [Par](corporativo-01-solas.jpg) | Melhor ganho. O sapato escuro se assenta na madeira, volta a faixa de sol entre os tênis e o carpete perde a mancha lateral. Aplicar só em pés visíveis. |
| 2. Luz lateral da janela | [Par](saude-02-lateral.jpg) | [Par](startup-02-lateral.jpg) | [Par](corporativo-02-lateral.jpg) | A manga clara da Saúde ganha lado de luz e de sombra. Na Startup a pasta laranja já chama atenção suficiente. No Corporativo o ganho na roupa é pequeno. Testar apenas na Saúde. |
| 3. Menos contraste além dos vidros | [Par](saude-03-distancia.jpg) | [Par](startup-03-distancia.jpg) | [Par](corporativo-03-distancia.jpg) | A copa das árvores compete menos com o rosto na Saúde. No coworking a névoa também apaga folhas próximas e corta o arco da janela. O horizonte do Corporativo já é suave. Guardar para uma janela distante que realmente distraia. Descartar a máscara genérica. |
| 4. Foco de conversa | [Par](saude-04-foco.jpg) | [Par](startup-04-foco.jpg) | [Par](corporativo-04-foco.jpg) | Melhora a leitura dos cachos sobre os quadros da Startup. A sala do Corporativo perde definição demais e as esquadrias na Saúde ficam pastosas. Reservar para um breve foco de fala na Startup, aproveitando a câmera existente. Fora da proposta inicial. |
| 5. Brilho em lâmpadas acesas | [Par](saude-05-lampadas.jpg) | [Par](startup-05-lampadas.jpg) | [Par](corporativo-05-lampadas.jpg) | Descartado nas três. Amarela o pendente, espalha luz sobre o teto e não ajuda a ler a cena. Os arquivos permanecem só como contraprova. A luz frontal de telas aprovada em M05 continua valendo. |

### O que foi composto e medido

Usei [Pillow e NumPy](compor.py) no computador local. São reconstruções estáticas das camadas do jogo em 1920 × 1080, com a câmera neutra, sem respiração, boca animada, destaque dos ouvintes, interface ou transição. São comparáveis entre si. Não são capturas do Ren’Py. A interpolação Lanczos, o arredondamento para pixel inteiro e a rotação das notas de papel podem diferir do motor. Reproduzir na raiz do projeto com `py -3 -B "X:/dev-tmp/requirements-whisper/evolucao/provas/r12-render/compor.py"`.

- **Saúde** usa `game/story/act1_descoberta/scene_2_escritorio.rpy:69–73`. O fundo `escritorio_chegada_fundo.webp` já vem em 1920 × 1080. A pose `developer_project serious` entra com centro x 960, topo y 243 e zoom 0,46, seguindo `game/ui/styles/sprite_transforms.rpy:88–97`. Recompus as notas antes do gesto. O transform `chegada_a(x,z)` não passa pelo detector de pés que espera x, y e z.
- **Startup** usa `game/story/rota_startup/st_01_chegada.rpy:25–36` após a volta da câmera. Fundo `startup_coworking_manha.png`. Tainá em `st_mentora chegada`, centro x 600, base y 1020, zoom 0,48.
- **Corporativo** usa `game/story/rota_corporativo/co_01_chegada.rpy:36–52`, na pausa. Fundo `compasso_escritorio_manha_ocupado.png`, calendário em (871,262), placa antes do gesto. As poses `co_mentora chegada` e `co_legado chegada` têm centros x 580 e 1040, base y 1020, zoom 0,48.
- **Duas últimas salas** seguem `game/data/backgrounds.rpy:8–16` e `game/data/escritorios_profundidade.rpy:18–51,82–133`. Corte central do 1536 × 1024, de y 80 até antes de 944, ampliado em 1,25. Antes, a sombra original `planos/sombra.webp` entra em y 1005 com zoom 0,768. A sombra da Tainá está centrada em x 600 e os tênis perto de 580 e 743. Na mentora do Corporativo, o centro é 580 e as solas estão perto de 506 e 556. O centro da imagem transparente pode cair até fora dos apoios. As notas seguem `game/data/interiores_exploracao.rpy:84–90,114–115,123–131,202–210` e `game/scripts/mechanics/interiores_exploracao.rpy:316–390`.
- **Contagem** antes da compressão, a troca de sombra alterou ao menos quatro níveis em algum canal RGB em 7.229, 16.578 e 26.699 pixels, respectivamente, de 2.073.600 por quadro. São cerca de 0,35%, 0,80% e 1,29% da tela. A contagem mede área, não preferência. Conferi igualdade pixel a pixel da faixa superior que contém os rostos nos PNGs finais, até y 362, 434 e 429, respectivamente. O efeito lateral começa abaixo da cabeça e mantém o alfa. O gradiente da prova também alcança partes de mãos e sapatos. Para aplicar só às roupas e objetos, seria preciso proteger a pele exposta com máscara. Inspecionei os 15 pares em miniatura e os detalhes 1:1. Nenhum teste com jogadores.

### Custo previsto e como provar

Estimativas de trabalho e de desenho por quadro **redesenhado**. Não medi milissegundos, memória real de GPU ou quadros por segundo. Um quadro RGBA8 extra de 1920 × 1080 ocupa cerca de 7,9 MiB antes de outros buffers. A placa de 16 GB do estudo é uma referência para criação de conteúdo. O navegador e o celular de quem joga precisam de medição própria.

| Ajuste | Trabalho inicial e custo provável por quadro | Risco web e celular | Como testar antes de aceitar |
|---|---|---|---|
| Solas | Meio a um dia para quatro poses. Preparar uma pequena imagem por par de pés ou duas manchas reutilizáveis, sem blur ao vivo. Duas peças de 240 × 96 por pessoa cobrem até 46 mil pixels, no lugar da sombra antiga. | Baixo. A troca de pose pode deixar a sombra velha. | Conferir cada apoio a 100%, com e sem caixa de fala. Alternar pose mantendo x e y, entrar, mover câmera e sentar. Garantir que a sombra some atrás da mesa e nunca duplique. |
| Lateral | Um a dois dias para a prova no motor. Um gradiente por sprite no mesmo desenho via GLSL, sem ler o quadro anterior. Na Saúde o retângulo da pose mede cerca de 471 × 707. Pode haver textura intermediária se agrupar camadas. | Médio. Recortes claros, mudança de cor no cabelo e conflito com o destaque de fala. | Comparar orador, ouvinte e narrador. Conferir rosto, contorno, cartões e roupa escura. Desligar o efeito se o renderizador não suportar. |
| Distância | Duas a quatro horas por janela complexa. Máscara azul-clara fixa com até 45/255 de opacidade no ensaio. Uma camada recortada ou uma leitura extra por pixel afetado se usar mapa. | Baixo a médio. Máscara pode deslizar na paralaxe ou cobrir folhas. | Prender ao fundo antes do movimento. Conferir caixilhos no início e fim do zoom, chuva e noite. Rejeitar qualquer corte visível. |
| Foco | Horas para ajustar a câmera existente. Ensaio com desfoque gaussiano de 1,65 px e máscara gradual, protegendo objetos. Uma versão estática extra custa até 7,9 MiB. Blur dinâmico pode exigir várias leituras e passagens. | Médio a alto. Picos no movimento e perda de pistas. | Nunca empilhar com o blur da câmera. Retirar antes de investigar. Comparar símbolos pequenos ao entrar e sair da conversa. |
| Lâmpadas | Horas por sala, três a sete manchas aditivas recortadas no ensaio. Nenhuma passagem de tela inteira seria necessária. | Baixo em carga, alto em distração. | Conferir perda de detalhe e direção física da luz. Já falhou na inspeção diurna. Não levar ao motor. |

**Detalhe importante para implementação.** Em `game/data/escritorios_profundidade.rpy:94–125`, a chave atual da sombra guarda só x e y. Na versão com dois apoios, a pose e a escala precisam participar da atualização, inclusive em um `show` sem posição nova. Guardar as âncoras nas coordenadas do desenho, converter pelo mesmo zoom e usar o ponto inferior do sprite. Testar a entrada da Saúde separadamente. Reusar a sombra atual nas poses ainda sem âncora onde ela já existe. Não procurar sapatos por varredura de pixels a cada quadro. Uma imagem pronta com folga evita o corte seco do desfoque anotado em `docs/APRENDIZADOS.md:143–155`.

**Prova futura no jogo.** Em cópia isolada sem saves reais, repetir a mesma chegada com e sem cada ajuste, renderizador normal e modo seguro, navegador local e celular físico. Separar primeira abertura de cena e repetição já carregada. Registrar tempo de entrada, memória, quadros acima de 16,7 e 33,3 ms e percentil 95 durante o mesmo movimento. Comparar três passagens por caso, com a mesma resolução e limite de quadros. Se a versão atual sustenta 60 ou 30 fps, manter o respectivo orçamento. Recuar primeiro do blur e depois do shader se houver queda ou aquecimento. Emulação de toque não comprova desempenho.

Cobrir `camera25d`, `cenario_frente` e `escritorios_profundidade`, avanço rápido, retorno, salvar e carregar durante a câmera, foto sem interface, movimento e transições desligados, destaque de fala e Texto maior. Nenhum efeito deve cobrir texto, foco do teclado, objeto clicável ou número a comparar. Guardar a tela antes e depois e um trecho em movimento para procurar duplicação de mãos. O teste visual de Lúcia, do catálogo de personas, seria conferir foco e leitura ampliada. Não houve simulação de persona nem execução do motor nesta etapa de luz e sombra.

## O pedido de “render AAA” traduzido para esta arte

O estilo C pede pele simples, sombra contida, traço fino e papel suave nos fundos (`docs/arte/README.md:18–22,41–43`). A luz, a perspectiva e parte das sombras já estão pintadas. Uma imagem plana não informa a inclinação de cada superfície, o que há atrás de uma cadeira ou quanto uma mesa reflete.

| Item | Em 3D | O que há no jogo e o que vale fazer |
|---|---|---|
| HDRI | Uma imagem panorâmica de grande faixa de luminosidade ilumina e aparece nas superfícies. | A hora já seleciona fundos pintados. Representar a janela por direção e cor. Uma matriz de cor uniforme aproxima o tom. Um gradiente dá lado de luz. Nenhum deles recupera luz HDR. |
| Materiais PBR | Um modelo físico calcula resposta à luz conforme material e ângulo. | Mesa, pele e tecido já têm acabamento desenhado. Se preciso, separar só a superfície atingida por uma fonte. Sem malhas e materiais por objeto, aplicar PBR à tela inteira não tem utilidade. |
| Normal e roughness | Um mapa orienta a luz nos detalhes, outro determina a dispersão do reflexo. | Não localizei esses mapas nas cenas. Seria possível desenhá-los e amostrá-los em GLSL, mas o custo por pose é alto. Uma máscara de intensidade basta para este ensaio. Profundidade não mede rugosidade. |
| Contato | A região apoiada bloqueia parte da luz junto ao piso. | Já existem sombras de pessoas e objetos em `escritorios_profundidade.rpy:104–125` e `game/data/objetos_apoio.rpy:66–94`. Melhorar a posição e incluir a chegada da Saúde. |
| Profundidade atmosférica | O ar reduz contraste com a distância. | `game/ui/styles/camera25d.rpy:27–50,105–130` usa perspectiva, zpos, zzoom e blur. `cenario_frente.rpy:35–54,119+` separa planos. O foco desfocado não é névoa. Só tingir o exterior distante com máscara presa ao fundo. |
| Reflexo | O que aparece no vidro ou metal muda conforme a visão. | Há reflexos pintados. A projeção do notebook em `game/scripts/mechanics/coworking_tela.rpy:6–46,85–100` usa GLSL para encaixar conteúdo. Não calcula reflexos. Se uma tela mudar, uma mancha limitada ao tampo pode sugerir luz refletida. Não espelhar o personagem inteiro. |
| Tone mapping | Comprime luz HDR para a faixa da tela. | Os arquivos já são imagens prontas para exibição. Há `TintMatrix` noturna em `objetos_apoio.rpy:58–64` e destaque de fala em `game/ui/styles/fala_destaque.rpy:36–64`. Compor `matrixcolor` com esse destaque, sem esmagar pretos. Correção de cor não recupera luz já recortada. |
| Bloom | A luz de pontos muito claros se espalha ao redor deles. | Uma máscara suave já pronta com `blend "add"` pode sugerir brilho sobre fundo opaco. O SDK 8.5.3 registra o modo em `renpy/config.py:1676`. Não encontrei bloom geral. Descartar o ensaio de lâmpadas. Em telas, preservar o facho **para a frente a 150% do protótipo aprovado**, só quando acesas. |
| TAA | Combina amostras de vários quadros para suavizar serrilhado e cintilação. | A câmera já usa posição subpixel. Conferir escala, borda com alfa pré-multiplicado e estabilidade em movimento. Não encontrei histórico temporal nem vetores para TAA. Misturar quadros pode duplicar bocas e mãos. |
| Motion blur por velocidade | Integra o deslocamento dos pixels durante a exposição. | O blur existente é de foco. Um shader direcional em objeto isolado seria só uma aproximação. Evitar em pessoas, texto e câmera. Usar aceleração e parada suaves, com corte ao avançar. |
| Consistência | A mesma fonte governa sombra, reflexo e exposição. | Partir da arte, da hora e da posição reais. Conferir também poses, troca de plano, CG, chuva e noite. `fala_destaque.rpy:79–89` combina foco e respiração. Não substituir esses transforms. |
| Desempenho | Equilibra custo de iluminação, memória e estabilidade de quadro. | Conservar a composição por camadas. Preferir manchas pequenas, estáticas, sem atualização contínua. Evitar pós-processamento global. Manter a cena atual como alternativa em software e web. |

Referências técnicas consultadas em 30/12/2026, além do SDK local, incluem [palco 3D](https://www.renpy.org/doc/html/3dstage.html), [matrizes de cor e alfa](https://www.renpy.org/doc/html/matrixcolor.html), [shaders](https://www.renpy.org/doc/html/model.html), [mistura aditiva](https://www.renpy.org/doc/html/transform_properties.html), [amostragem temporal](https://dev.epicgames.com/documentation/en-us/unreal-engine/anti-aliasing-and-upscaling-in-unreal-engine) e [desfoque de movimento](https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-motion-blur). No projeto, M05–M07 em `docs/evolucao-2026-12-28/decisoes.md:98–100` e a frente 1A de `docs/plans/2026-12-29-evolucao-implementacao.md:207–214` são decisões e plano. Não confundir a intensidade aprovada do protótipo de telas com uma medição desta cópia do jogo.

### Instrução reescrita

> Preserve o traço, o rosto, as proporções e os enquadramentos do estilo C. Nas três chegadas, alinhe uma sombra curta a cada sola visível e retire a mancha antiga só nas poses corrigidas. Na sala da Saúde, teste uma luz suave vinda das janelas à direita, limitada à roupa e aos objetos carregados. Mantenha a cabeça e a silhueta intactas. Use o foco 2.5D só quando a fala precisar de destaque. Preserve a luz frontal aprovada das telas acesas e deixe legíveis os objetos de investigação. Evite brilho geral, rastro e alteração de cor na interface. Respeite Texto maior, destaque de fala, movimento e transições. Pare o fundo em escolhas, mensagens, atividades e comparações. Ao avançar, encerre o movimento. Mostre pares do mesmo quadro e meça a versão mais simples no computador, na web e no celular antes de ampliar para outras cenas.

## As ferramentas do post

O post anuncia **20 e lista 16**. Conferi os 16 endereços e duas variantes. A API do GitHub indica que nenhum dos 16 repositórios canônicos é um fork. Verifiquei também autor ou organização, finalidade e os arquivos de licença disponíveis. As estrelas e o último commit abaixo são da consulta de **30/12/2026**, no ramo padrão, pela data do committer em UTC. Não usei a data do último envio. Os links levam aos documentos lidos e ao commit. [O JSON](repositorios.json) inclui URLs exatas, SHA completo, hora da consulta e fontes complementares de cada linha.

**Nenhuma instalação agora.** Há três “talvez” para consulta ou trabalho futuro, sem dependência no jogo. Os custos em horas ou dias são estimativas para o primeiro uso. Quando há um piso de memória informado pelo projeto, ele aparece explicitamente. Não executei esses programas na placa de 16 GB.

- [blender-mcp](https://api.github.com/repos/ahujasid/blender-mcp) e [mcp-for-blender](https://api.github.com/repos/ahujasid/mcp-for-blender) retornaram o mesmo nome atual e o mesmo commit. O autor confirma a mudança no README.
- [armorpaint](https://api.github.com/repos/armory3d/armorpaint) redirecionou para [armory](https://api.github.com/repos/armory3d/armory). O endereço do post é válido. [A ferramenta fica em paint](https://raw.githubusercontent.com/armory3d/armory/main/paint/readme.md). O motor para Blender é um projeto separado.
- Blosm usa `info` como padrão. [O código em release](https://api.github.com/repos/vvoovv/blosm/commits/release) tem commit de 08/12/2026, SHA `152cdd27`. O [manifesto](https://raw.githubusercontent.com/vvoovv/blosm/152cdd27128672ed4a6f45a32f25cf7122cc98df/blender_manifest.toml) confirma a versão da GPL. A grafia **Humanoit** está correta.

**Publicação de pesquisa.** Separei licença do programa, pesos treinados e arquivos externos. Usar uma ferramenta internamente, distribuir seu código e publicar uma imagem produzida têm condições diferentes. Preservar avisos exigidos se houver redistribuição. Ser um jogo acadêmico disponível ao público não demonstra, por si só, uso exclusivamente interno ou não comercial. Diante de licença incerta, não incluir o recurso. Essa triagem não certifica direitos de uma versão futura.

### Fichas de consulta

**1. [MCP for Blender](https://raw.githubusercontent.com/ahujasid/mcp-for-blender/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/README.md) • não**  
[ahujasid/mcp-for-blender](https://api.github.com/repos/ahujasid/mcp-for-blender) • 42.593 estrelas • [2026-12-29 · b4b723bb](https://github.com/ahujasid/mcp-for-blender/commit/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9)  
Liga um assistente ao Blender. Daria para montar caixas em perspectiva como guia, mas isso já se faz no Blender sem abrir controle por comandos nem expor a cena. Horas para configurar e conferir cada ação. Uma maquete leve cabe em tese. Serviço externo fora do escopo.  
Código [GPLv3](https://raw.githubusercontent.com/ahujasid/mcp-for-blender/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/LICENSE). Sem pesos próprios necessários. Poly Haven CC0, Poly Pizza varia, inclusive CC BY. Só usar recurso com origem e crédito conferidos.

**2. [Infinigen](https://raw.githubusercontent.com/princeton-vl/infinigen/3a33ea7191a9cece395eb572ee6136643b3c2a80/README.md) • não**  
[princeton-vl/infinigen](https://api.github.com/repos/princeton-vl/infinigen) • 7.929 estrelas • [2026-12-09 · 3a33ea71](https://github.com/princeton-vl/infinigen/commit/3a33ea7191a9cece395eb572ee6136643b3c2a80)  
Gera mundos e interiores procedurais. A profundidade é da sala gerada, não recupera a distância dos objetos pintados. Só ajudaria a estudar outro cenário. Dias ajustando geometria e render. 16 GB sem garantia para salas densas. O realismo destoaria.  
Código [BSD-3-Clause](https://raw.githubusercontent.com/princeton-vl/infinigen/3a33ea7191a9cece395eb572ee6136643b3c2a80/LICENSE). Há trechos CC0 identificados. Sem pesos necessários para a ideia procedural. Não confirmei licença única de todos os materiais externos ou exemplos. Restringir a estudo.

**3. [Blosm](https://raw.githubusercontent.com/vvoovv/blosm/d61f45dba7302141e6cfadefd36f1c9897821364/README.md) • não**  
[vvoovv/blosm](https://api.github.com/repos/vvoovv/blosm) • 2.342 estrelas • [2026-12-02 · d61f45db](https://github.com/vvoovv/blosm/commit/d61f45dba7302141e6cfadefd36f1c9897821364)  
Importa cidades, relevo e mapas no Blender. Serviria para conferir declive e horizonte de uma rua real. Os três escritórios já têm perspectiva definida. Horas a dias para importar e limpar. Memória depende da área. Há edição Pro paga.  
Código [GPL-3.0-or-later no ramo release](https://raw.githubusercontent.com/vvoovv/blosm/152cdd27128672ed4a6f45a32f25cf7122cc98df/LICENSE). Sem pesos. Dados OSM sob ODbL exigem atribuição e condições para bases derivadas. Google 3D tem regras de uso, crédito e armazenamento. Não embutir mapas ou recortes no pacote sem permissão específica. [OSM](https://www.openstreetmap.org/copyright) [Google](https://developers.google.com/maps/documentation/tile/policies)

**4. [TRELLIS.2](https://raw.githubusercontent.com/microsoft/TRELLIS.2/75fbf0183001ed9876c8dbb35de6b68552ee08bd/README.md) • não**  
[microsoft/TRELLIS.2](https://api.github.com/repos/microsoft/TRELLIS.2) • 14.237 estrelas • [2026-06-05 · 75fbf018](https://github.com/microsoft/TRELLIS.2/commit/75fbf0183001ed9876c8dbb35de6b68552ee08bd)  
Infere um objeto 3D com materiais a partir de uma imagem. Poderia estimar o volume de uma caneca. Inventaria a face oculta e não separa fielmente a sala. Linux testado. Mínimo oficial de 24 GB NVIDIA supera 16 GB. Dias de preparação e revisão.  
Código [MIT](https://raw.githubusercontent.com/microsoft/TRELLIS.2/75fbf0183001ed9876c8dbb35de6b68552ee08bd/LICENSE). Modelo 4B MIT. A configuração inclui DINOv3 com licença própria da Meta e RMBG-2.0 sob CC BY-NC 4.0. As licenças consultadas de nvdiffrast e nvdiffrec limitam o uso a pesquisa ou avaliação. Não liberar a cadeia inteira para publicação com base no MIT. [Pesos](https://huggingface.co/api/models/microsoft/TRELLIS.2-4B) [nvdiffrast](https://raw.githubusercontent.com/NVlabs/nvdiffrast/main/LICENSE.txt) [nvdiffrec](https://raw.githubusercontent.com/NVlabs/nvdiffrec/main/LICENSE.txt) [Configuração](https://huggingface.co/microsoft/TRELLIS.2-4B/raw/main/pipeline.json) [DINOv3](https://huggingface.co/api/models/facebook/dinov3-vitl16-pretrain-lvd1689m) [RMBG](https://huggingface.co/briaai/RMBG-2.0)

**5. [TripoSG](https://raw.githubusercontent.com/VAST-AI-Research/TripoSG/a2fce33522cebc080247ad35ab811aeeedc19581/README.md) • não**  
[VAST-AI-Research/TripoSG](https://api.github.com/repos/VAST-AI-Research/TripoSG) • 2.175 estrelas • [2026-12-24 · a2fce335](https://github.com/VAST-AI-Research/TripoSG/commit/a2fce33522cebc080247ad35ab811aeeedc19581)  
Converte imagem ou esboço em forma 3D. Poderia servir como molde de um objeto, ainda sem o acabamento desenhado. Mínimo de 8 GB CUDA para inferência. 16 GB passa esse piso. Horas para limpar a malha e refazer a aparência.  
Código [MIT, partes Apache-2.0](https://raw.githubusercontent.com/VAST-AI-Research/TripoSG/a2fce33522cebc080247ad35ab811aeeedc19581/LICENSE). Pesos principal e scribble MIT. DINOv2 Apache-2.0. Remoção de fundo da demonstração com RMBG-1.4 não comercial. FlashVDM opcional tem licença Tencent e diso CC BY-NC. Evitar esses extras. [Pesos](https://huggingface.co/api/models/VAST-AI/TripoSG) [RMBG](https://huggingface.co/briaai/RMBG-1.4)

**6. [PartCrafter](https://raw.githubusercontent.com/wgsxm/PartCrafter/3d773bf02fad51c7ab31a5615573fec93b287b30/README.md) • não**  
[wgsxm/PartCrafter](https://api.github.com/repos/wgsxm/PartCrafter) • 2.635 estrelas • [2026-04-16 · 3d773bf0](https://github.com/wgsxm/PartCrafter/commit/3d773bf02fad51c7ab31a5615573fec93b287b30)  
Gera malhas por peças. Uma cadeira poderia virar assento e encosto, mas a pintura escondida atrás dela continuaria faltando. Uma máscara 2D basta para cobrir o corpo. Mínimo de 8 GB CUDA. 16 GB supera o piso, consumo cresce com as partes. Dias de correção. Recursos opcionais enviam imagem para fora.  
Código [MIT](https://raw.githubusercontent.com/wgsxm/PartCrafter/3d773bf02fad51c7ab31a5615573fec93b287b30/LICENSE). Pesos PartCrafter e Scene MIT nas fichas. RMBG-1.4 não comercial no fluxo. Serviços opcionais separados. Não usar o fluxo automático com a arte. [Objeto](https://huggingface.co/api/models/wgsxm/PartCrafter) [Cena](https://huggingface.co/api/models/wgsxm/PartCrafter-Scene) [RMBG](https://huggingface.co/briaai/RMBG-1.4)

**7. [Material Maker](https://raw.githubusercontent.com/RodZill4/material-maker/bc8ed144edba4229d50913ad485664b7bc40b6af/README.md) • talvez**  
[RodZill4/material-maker](https://api.github.com/repos/RodZill4/material-maker) • 6.875 estrelas • [2026-12-24 · bc8ed144](https://github.com/RodZill4/material-maker/commit/bc8ed144edba4229d50913ad485664b7bc40b6af)  
Editor de texturas por nós. Só consideraria para produzir fora do jogo uma máscara própria de luz irregular caso o gradiente simples deixe faixas. Exportar uma imagem pequena. Horas para testar, 16 GB provavelmente bastam para uma máscara 2D. Custo no jogo só da imagem. Evitar duplicar o papel da ilustração.  
Código [MIT salvo exceções](https://raw.githubusercontent.com/RodZill4/material-maker/bc8ed144edba4229d50913ad485664b7bc40b6af/LICENSE.md). Sem pesos necessários. Usar grafo e entradas próprios. A licença do editor não confirma a de materiais de terceiros.

**8. [ArmorPaint](https://raw.githubusercontent.com/armory3d/armory/fb47519c0ee6a51547fef886b8deb7031092da2d/readme.md) • não**  
[armory3d/armory](https://api.github.com/repos/armory3d/armorpaint) • 5.651 estrelas • [2026-12-30 · fb47519c](https://github.com/armory3d/armory/commit/fb47519c0ee6a51547fef886b8deb7031092da2d)  
A pasta paint do Armory pinta materiais PBR sobre malhas. Seria útil para riscar uma mesa 3D com coordenadas de textura, inexistente nestes fundos. Binários pagos. Compilar no Windows requer ferramentas de compilação e Vulkan. Horas a dias mesmo com 16 GB, além da modelagem.  
Código [zlib/libpng](https://raw.githubusercontent.com/armory3d/armory/fb47519c0ee6a51547fef886b8deb7031092da2d/license.md). Sem pesos necessários para pintar. Não confirmei uma licença geral de pincéis, bibliotecas e modelos opcionais. Usar somente entradas próprias.

**9. [Dream Textures](https://raw.githubusercontent.com/carson-katri/dream-textures/5895fcb5cb20eab1885276145b4d6ecec3d5a191/README.md) • não**  
[carson-katri/dream-textures](https://api.github.com/repos/carson-katri/dream-textures) • 8.346 estrelas • [2026-09-17 · 5895fcb5](https://github.com/carson-katri/dream-textures/commit/5895fcb5cb20eab1885276145b4d6ecec3d5a191)  
Extensão do Blender para gerar e projetar texturas por difusão. A projeção usa profundidade e muda a ilustração. Não entrega a profundidade do desenho existente. Recomenda mais de 4 GB. 16 GB supera a indicação, mas depende do modelo. Horas de testes e revisão de identidade.  
Código [GPLv3](https://raw.githubusercontent.com/carson-katri/dream-textures/5895fcb5cb20eab1885276145b4d6ecec3d5a191/LICENSE). O modelo é escolhido à parte. Sem checkpoint definido, licença dos pesos e condições da saída ficam indeterminadas. Não publicar derivação com base na GPL do complemento.

**10. [Three Geospatial](https://raw.githubusercontent.com/takram-design-engineering/three-geospatial/b012ad06d858fc035d88aacfd73f092f93c994e4/README.md) • talvez**  
[takram-design-engineering/three-geospatial](https://api.github.com/repos/takram-design-engineering/three-geospatial) • 1.888 estrelas • [2026-05-27 · b012ad06](https://github.com/takram-design-engineering/three-geospatial/commit/b012ad06d858fc035d88aacfd73f092f93c994e4)  
Bibliotecas Three.js para atmosfera e nuvens. Consultar apenas como referência de cor do horizonte no terraço. Não ajuda a iluminar rostos na sala. Minutos para observar referências. Dias para portar e ajustar. 16 GB não representam o celular. Evitar um segundo motor.  
Código [MIT](https://raw.githubusercontent.com/takram-design-engineering/three-geospatial/b012ad06d858fc035d88aacfd73f092f93c994e4/LICENSE). Sem pesos necessários. Dados geográficos, mapas e imagens de demonstração não foram liberados em conjunto nesta verificação. Não copiar exemplos visuais.

**11. [Filament](https://raw.githubusercontent.com/google/filament/4ba9a34739acd325f3fad13cbd5fde3ca8b33eac/README.md) • não**  
[google/filament](https://api.github.com/repos/google/filament) • 21.491 estrelas • [2026-12-29 · 4ba9a347](https://github.com/google/filament/commit/4ba9a34739acd325f3fad13cbd5fde3ca8b33eac)  
Motor 3D em tempo real para computador, celular e web. Útil para estudar como manter detalhe nas altas luzes. Exigiria outra cena e materiais para renderizar. Semanas de integração e testes em várias plataformas. 16 GB no desenvolvimento não resolvem memória e carga no navegador.  
Código [Apache-2.0](https://raw.githubusercontent.com/google/filament/4ba9a34739acd325f3fad13cbd5fde3ca8b33eac/LICENSE). Sem pesos necessários. Texturas e ambientes de third_party indicados como CC0. Conferir licença individual dos modelos e avisos das dependências.

**12. [MoonRay](https://raw.githubusercontent.com/OpenMoonRay/openmoonray/4d9c3df7ef165d6251f52465ca39df384828fb82/README.md) • não**  
[OpenMoonRay/openmoonray](https://api.github.com/repos/OpenMoonRay/openmoonray) • 4.823 estrelas • [2026-12-23 · 4d9c3df7](https://github.com/OpenMoonRay/openmoonray/commit/4d9c3df7ef165d6251f52465ca39df384828fb82)  
Renderizador de produção da DreamWorks por traçado de caminhos de luz. Iluminaria uma maquete para referência, mas exige construir a sala primeiro. CPU ou modo híbrido. Dias para montar a cadeia e renderizar. 16 GB não dispensam RAM e tempo de CPU.  
Código [Apache-2.0](https://raw.githubusercontent.com/OpenMoonRay/openmoonray/4d9c3df7ef165d6251f52465ca39df384828fb82/LICENSE). Sem pesos necessários. Repositório agregador com submódulos. Não presumi licença única para cenas, submódulos e materiais externos.

**13. [Humanoit](https://raw.githubusercontent.com/azakhary/humanoit/7be097b523e7ee72f44a9f1845c4f15da371e1f5/README.md) • não**  
[azakhary/humanoit](https://api.github.com/repos/azakhary/humanoit) • 8.982 estrelas • [2026-12-30 · 7be097b5](https://github.com/azakhary/humanoit/commit/7be097b523e7ee72f44a9f1845c4f15da371e1f5)  
Editor de corpo, cabelo, roupa e pose em 3D. Poderia conferir a queda de uma manga em uma pose nova. Reconstruir o elenco mudaria a silhueta e o rosto. Horas a dias por pessoa. Navegador e dados de personagem adicionais, memória varia com cabelo e roupa. 16 GB não garantem compatibilidade.  
Código [MIT para o código original](https://raw.githubusercontent.com/azakhary/humanoit/7be097b523e7ee72f44a9f1845c4f15da371e1f5/LICENSE). Três mapas Soft Porcelain v1 também MIT. Corpos, arte e pacotes têm termos próprios. SAFE-Hair com dados de referência limitado a pesquisa interna não comercial. Não presumir permissão de distribuição. [Arquivos e restrições](https://raw.githubusercontent.com/azakhary/humanoit/7be097b523e7ee72f44a9f1845c4f15da371e1f5/LICENSES.md)

**14. [MPFB2](https://raw.githubusercontent.com/makehumancommunity/mpfb2/33c2ef9af463d4e3c245026dfb5e27902584102c/README.md) • talvez**  
[makehumancommunity/mpfb2](https://api.github.com/repos/makehumancommunity/mpfb2) • 1.065 estrelas • [2026-12-29 · 33c2ef9a](https://github.com/makehumancommunity/mpfb2/commit/33c2ef9af463d4e3c245026dfb5e27902584102c)  
Cria pessoas no Blender. Apenas para conferir altura dos olhos e apoio dos pés numa maquete futura, sem substituir personagens. As posições atuais já dão essa medida. Horas de montagem. Modelo simples plausível com 16 GB. Nenhum custo por quadro se ficar fora do jogo.  
Código [GPLv3](https://raw.githubusercontent.com/makehumancommunity/mpfb2/33c2ef9af463d4e3c245026dfb5e27902584102c/LICENSE.md). Recursos incluídos CC0. A equipe não reivindica a saída. Publicação possível com os itens incluídos, observando licenças de roupas e pacotes extras.

**15. [Kimodo](https://raw.githubusercontent.com/nv-tlabs/kimodo/e1c219c99b4b94ba48be1fb6a1cbc64ecee4c954/README.md) • não**  
[nv-tlabs/kimodo](https://api.github.com/repos/nv-tlabs/kimodo) • 4.991 estrelas • [2026-10-15 · e1c219c9](https://github.com/nv-tlabs/kimodo/commit/e1c219c99b4b94ba48be1fb6a1cbc64ecee4c954)  
Gera movimento de esqueletos por texto e restrições. Só serviria para estudar a duração de um gesto. Sprites não têm o esqueleto correspondente. Cerca de 17 GB inteiramente na GPU. A documentação indica menos de 3 GB com codificação de texto na CPU, mais lenta. Dias para adaptar.  
Código [Apache-2.0](https://raw.githubusercontent.com/nv-tlabs/kimodo/e1c219c99b4b94ba48be1fb6a1cbc64ecee4c954/LICENSE). SOMA-RP v1.2 sob NVIDIA Open Model. SMPLX-RP v1 sob licença NVIDIA de pesquisa e desenvolvimento internos. Dados e corpos à parte. Não presumir que pesquisa pública permite distribuir pesos. [SOMA](https://huggingface.co/api/models/nvidia/Kimodo-SOMA-RP-v1.2) [SMPL-X](https://huggingface.co/api/models/nvidia/Kimodo-SMPLX-RP-v1)

**16. [Mesh2Motion](https://raw.githubusercontent.com/Mesh2Motion/mesh2motion-app/342da14956893dab0d2a4687588c2ce09f423e01/README.md) • não**  
[Mesh2Motion/mesh2motion-app](https://api.github.com/repos/Mesh2Motion/mesh2motion-app) • 4.038 estrelas • [2026-11-29 · 342da149](https://github.com/Mesh2Motion/mesh2motion-app/commit/342da14956893dab0d2a4687588c2ce09f423e01)  
Associa esqueleto e animações a um modelo 3D. Pode dar referência de passo, sem resolver acabamento da imagem parada. Horas para ajustar um modelo, dias para reconciliar poses com o traço. 16 GB plausíveis para modelo simples. O trabalho maior é criar a malha.  
Código [MIT](https://raw.githubusercontent.com/Mesh2Motion/mesh2motion-app/342da14956893dab0d2a4687588c2ce09f423e01/LICENSE-MIT.MD). Modelos, arquivos Blender, esqueletos e animações próprios CC0. A permissão não se estende ao modelo importado pelo usuário. [Arte CC0](https://raw.githubusercontent.com/Mesh2Motion/mesh2motion-app/342da14956893dab0d2a4687588c2ce09f423e01/LICENSE-CC0.MD)

A documentação de instalação de Infinigen indicada em `docs/Installation.md` no commit consultado e a página `main/docs/HelloRoom.md` retornaram 404 nesta leitura. Usei o README atual para a finalidade e as imagens de profundidade. Não atribuí um mínimo oficial de placa ao projeto. Para Dream Textures, o modelo não foi especificado. Nas demais fichas, uma ressalva sobre recursos de terceiros significa que não encontrei autorização única para todo o conteúdo.
