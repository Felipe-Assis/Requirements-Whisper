# Direção de movimento · O que muda quando a gente olha de novo

**Parecer.** Começaria pelo varal, pela reunião do incidente e pela janela do ônibus. Os três ensaiam coisas diferentes com uma pergunta simples para quem joga. O que ficou exposto? Quem assumiu a responsabilidade? O ônibus está andando? Se a resposta ficar mais clara, o movimento ganhou seu lugar.

## O que vi

**Fatos do código.** Caminhos de código relativos a `game/`. Em `ui/styles/vida_transforms.rpy:23–32,47–54`, a respiração varia por personagem, com expansão vertical de 0,6% e balanço de ±1,5 px. Em `ui/styles/rostos_vivos.rpy:37–41,49–70,105–127,148–155`, há piscadas duplas e a boca segue uma duração estimada pelas letras e pela velocidade do texto, limitada a 8 s.
A câmera limita o deslocamento para evitar bordas, reaproveita o fundo e projeta as camadas em distâncias diferentes (`ui/styles/camera25d.rpy:59–91,105–133` e `ui/styles/cenario_frente.rpy:66–85,95–128`). A cidade já combina percurso, balanço interno e duas velocidades de chuva externa (`data/cidade_viva.rpy:205–224`).

**Leitura das imagens.** Comparei geral, esquerda e direita de A a E em [câmera](../../../camera25d/comparacao.html) e [camadas](../../../camadas/comparacao.html). Em câmera D, isolar uma pessoa tira a reação da outra. Em E ainda consigo ler a dupla. Em camadas B, tirar a caixa revela o laptop que quase desaparece no diálogo. Em D, a folha alta à esquerda dá profundidade mesmo com texto, mas disputa o gesto de Emily. Guardaria D para uma entrada e a dupla para uma discordância.
A respiração desencontrada ajuda a sustentar conversas. O risco de automatismo está em trocar de lado a cada réplica e em dar o mesmo ritmo de boca a uma hesitação e a uma frase corrida. Nas falas com voz, testaria pausas de boca marcadas nas pausas da gravação. Na rua, a imagem inteira balançar pode fazer o poste parecer preso ao banco.

**Conta.** Em uma figura de 900 px, 900 × 0,006 = 5,4 px no alto. Somar outro balanço de 5 px no cabelo já pode quase dobrar o percurso aparente se as fases coincidirem.

## Gramática proposta para 1920 × 1080

- **Sempre.** Respiração e piscadas onde já há recortes. Boca só na fala. Deixar o cenário repousar enquanto se lê.
- **Tempo e lugar.** Um sinal local por plano. Vento de 2–6 px na ponta solta, luz de 4–12% de opacidade, deriva até 12 px/s. Gotas pequenas podem atingir 30 px/s. Se for cíclico, intervalo mínimo de 6 s. A hora muda com o roteiro, nunca com a demora de quem lê.
- **História.** Um gesto ou uma câmera de cada vez, além da atuação básica. Até duas faixas do mesmo efeito. Câmera nova de até 4% em 1,5–3 s, deslocamento do centro até 24 px/s. Objeto curto até 24 px em 0,4–1 s. Depois, repouso. Avançar resolve a imagem na hora, sem esperar animação.
- **Imóveis.** Letras, alvos de toque, relógio, horizonte em cena parada, mãos em contato com objetos, rostos das ilustrações e qualquer prova que se precise comparar. Nunca deformar o quadro inteiro para simular vento.
- **Montagem.** Mostrar, concluir a transição, mover. Sair da perspectiva antes de um artefato. Com movimento desligado ou transições zeradas, cortar direto ao estado legível nas propostas abaixo. Em retorno ou carregamento, recompor o estado da história sem repetir o gesto. Ver `docs/APRENDIZADOS.md:47–55,65–67,85–99` e [demonstrações em cena](../../../design/2026-11-22-demonstracoes-visuais-em-cena.md#como-encaixar-durante-a-conversa).

## Doze intervenções, em ordem de valor

Tempos a partir da fala, do corte ou da ação indicada. Valores de partida para protótipo. Cada gesto acontece uma vez, salvo indicação de ciclo. As opacidades são da camada acrescentada. Os desenhos originais ficam a 100%.

### 1. O vento conta quantas fotos ficaram · Varal de chuva
`story/favores/07_varal.rpy:68–91,108–114` · `game/images/planos_g2/varal_corda_fundo.webp` e `game/images/planos_g2/varal_corda_fundo_noite.webp`.
No fechamento, 0–0,5 s de corda quieta. Até 1 s, a ponta da foto da tarde levanta 5 px. Até 2 s, volta 2 px além do repouso e assenta. No retorno com troca confirmada, a rajada chega às três com atraso de 0,12 s entre vizinhas. Sem fotos de Iara, nada balança.
Manter presos os cantos superiores e variar só os inferiores do quadrilátero projetado, a 100%. Usar a seleção de `scripts/mechanics/materiais_cenas.rpy:57–63` e a montagem de `data/planos_g2.rpy:204–222`. Substituir o movimento de câmera nesse instante. **Desligado**, a mesma seleção fixa. A promessa de rodízio só vira imagem quando Dora a cumpre.

### 2. A pergunta fica na sala · Compasso
`story/rota_corporativo/co_16b_incidente.rpy:157–178` · `game/images/planos/torre_ilha_fundo.webp` + `game/images/planos/torre_ilha_meio.webp`.
Ao terminar “Quem atendeu”, 0–1 s de silêncio em plano conjunto. Tudo para, inclusive respiração, piscada, boca, câmera e som ambiente. A partir de 1 s, manter o quadro até o avanço. Na resposta da supervisora, voltar primeiro à voz e à boca dela. O grupo respira de novo ao terminar a frase.
Substituir a aproximação por poses base de olhos abertos, boca fechada, mesa fixa, 0 px, 100%, sem ciclo. Suspender localmente as animações e baixar o ambiente a zero em 0,15 s, sem alterar preferências. **Desligado**, o mesmo corte e silêncio, sem espera obrigatória. Ver todos juntos permite perceber para quem a cobrança se volta.

### 3. O ônibus parado anda só no vidro · Trajeto noturno
`data/cidade_viva.rpy:76–79,205–224` · `game/images/cidade/onibus_janela_chuva.webp`.
0–1 s, luzes de freio paradas. 1–2 s, duas gotas se juntam sobre o vermelho. 2–3 s, uma desce 26 px e leva consigo um fio da luz. Para ali.
Trocar passeio e balanço por duas texturas de gota a 12% na máscara do vidro. Distorcer o reflexo no interior da gota em 1 px, ou usar um traço vermelho curto na versão leve. Excluir passageiro, banco e caixilho. **Desligado**, arte original. A velocidade da água dá a medida do engarrafamento.

### 4. A última mesa acesa · ByeByeFumo
`story/act5_implementacao/scene_19_testes_seguranca.rpy:210–214,259–270` · `game/images/bg/escritorio_interior_tarde_ocupado.png` e `game/images/bg/escritorio_interior_noite_ocupado.png`.
Na saída da revisão, 0–1 s, a faixa de sol recua 10 px no piso. Preservar a intermissão inteira. Na volta após as 18 h, repetir o eixo da janela já escura. Entre 0 e 1 s da volta, o reflexo do monitor direito aparece no tampo e fica.
Duas máscaras em momentos separados, sombra a 9% e luz fria a 7%. Corte entre as artes, pois há gente diferente nas mesas. **Desligado**, tarde e noite nos mesmos pontos do roteiro. A sala esvazia, o checklist continua aberto. O fim do expediente e o fim dos testes são coisas distintas.

### 5. Quem está filmando · GranaGo
`story/rota_startup/evolucao_vinicius.rpy:69–74` · `game/images/cgs/st_vinicius_palco.png`.
0–1 s, palco inteiro. Na menção à mãe, abrir um recorte fixo do celular vertical na plateia, acima da caixa de fala. No segundo seguinte, um reflexo corre 6 px no vidro e some. Voltar ao palco no avanço.
Recorte da própria imagem, sem redesenhar dedos, com máscara branca a 9% por 0,8 s. **Desligado**, o mesmo detalhe por corte seco. O enquadramento passa de quem apresenta para quem tornou a apresentação possível.

### 6. A enseada fica · Paralaxe no ônibus da tarde
`data/cidade_viva.rpy:71–75,205–212` · `game/images/cidade/onibus_janela_tarde.webp`.
0–1 s, o tronco desfocado à esquerda começa a sair. 1–2 s, o calçadão acompanha mais devagar. 2–3 s, a montanha quase não saiu do lugar. O passageiro e a moldura ficam fixos.
Substituir o passeio do quadro. Separar tronco e faixa externa, reconstruir só a faixa revelada e deslocar 30 e 9 px em 3 s na mesma direção, a 100%. Fixar o horizonte. **Desligado**, original inteiro. A distância até o Pão de Açúcar fica perceptível do assento de quem conseguiu sentar.

### 7. A festa fica atrás · GranaGo
`story/rota_startup/st_14_comemoracao.rpy:71–83` · `game/images/planos/terraco_mureta_fundo.webp`.
0–1 s, manter o grupo junto ao guarda-corpo. 1–3 s, ao baixar a voz de Lorena, retirar 8% de luz da festa à direita. Sustentar o mesmo plano na resposta de Otávio. Em “pizza”, devolver a luz em 1 s.
Substituir as duas mudanças de foco por máscara quente de borda suave sobre o deck, 0 px, 0–8% de sombra. **Desligado**, manter a dupla em plano fixo. A conversa sobre retenção ganha privacidade sem apagar a comemoração pelos cadastros.

### 8. O que saiu do mural · Semana 6
`story/momentos_curtos.rpy:345–364,380–388,419–424` · `game/images/evolucao/campus/planos/sala_dia_fundo.webp` + `game/images/momentos/aviso.webp`.
Só depois de escolher a tirinha, 0–0,4 s, uma segunda tira desce 18 px. Até 0,8 s, ela sai por corte e fica o vão. Se a pessoa apontou o endereço, preservar a borda como estava.
Recortar uma tira ainda presente, desenhar cortiça por baixo, 100%, fora do botão já resolvido. **Desligado**, mostrar o vão ou o aviso intacto conforme a ação. A pequena ausência liga a escolha à prova levada à secretaria.

### 9. A visita diminui o passo · Jardim de Joice
`story/favores/09_foto_joice.rpy:203–218` · `game/images/cgs/j1_chuva.png`.
0–1 s, uma gota abre um círculo no piso junto ao vaso. 1–2 s, o círculo desaparece. O gato continua deitado e a próxima decisão fica com quem joga.
Elipse em perspectiva, raio de 2 a 12 px em 1,2 s, opacidade de 10% a zero, recortada fora das patas. **Desligado**, jardim original. O movimento mínimo orienta o olhar até o gato preto junto ao vaso escuro e evita forçar uma aproximação.

### 10. O corredor termina numa etiqueta · Compasso
`story/rota_corporativo/co_02_ciclo_legado.rpy:141–155` · `game/images/bg/sala_servidores.png` e `game/images/planos/servidores_neide_fundo.webp` + `game/images/planos/servidores_neide_meio.webp` (`data/cenarios_corp.rpy:20,98`).
0–1 s, um pequeno conjunto de LEDs azuis acende à esquerda. 1–2 s, outro mais distante responde. No corte para o rack bege, cessam os pulsos e a câmera existente encontra a etiqueta.
Máscaras nos pontos pintados, 0 px de deslocamento, raio de 2 px, opacidade máxima de 12% por 0,6 s cada. **Desligado**, manter o corte e a etiqueta legível. A exceção de papel ganha peso no corredor de máquinas iguais. As luzes não representam estado de segurança.

### 11. Do corredor à recepção · ByeByeFumo
`story/act1_descoberta/scene_2_escritorio.rpy:11–25` e `data/backgrounds.rpy:60` · `game/images/bg/planos/escritorio_chegada_fundo.webp`.
0–1 s, as janelas repetidas conduzem o olho pelo escritório. 1–2,5 s, a câmera desacelera até a pessoa que espera. Na saudação, já está parada.
Encurtar a travessia existente. Testar `cam25_foco` de x=0,51 a 0,49, y=0,5, zoom 1,04, cerca de 38 px de percurso do centro em 2,5 s, fundo a 100%, sem desfoque. **Desligado**, plano geral com a recepção visível. Quem entra ganha uma referência humana antes de precisar ler um nome.

### 12. A terceira manga · Mensagem de Joice
`story/momentos_curtos.rpy:49–63,70–88` · `game/images/momentos/blusa.webp`.
0–1 s ou até o toque, foto inteira. Ao pedir o detalhe, cortar para o recorte existente. Em 0,6 s, uma sombra curta acompanha 5 px do punho central e repousa. Novo toque volta ao conjunto.
Máscara sobre a costura, sombra de 8% a zero, botão imóvel. **Desligado**, manter os dois recortes por toque. O jogador descobre o erro do molde antes da piada. Tiraria o efeito se ele entregasse a resposta antes do toque.

## O curta do estágio · cinco expansões

Preservar o [acordo da rodada 3](../../propostas-rodada-3.md#o-curta-do-seu-estágio-sem-vídeo-gerado). No quarto final das três rotas, três lembranças automáticas, arte original, rostos fixos, sem vídeo gerado. Parar movimento retira as camadas imediatamente. Com movimento desligado, usar as imagens estáticas desde a abertura.

1. **Escolha principal · Da porta à plateia.** Montar chegada, trabalho e consequência pelo olhar de quem viveu a partida. Um motivo visual passa de uma imagem para a seguinte. Roteiro abaixo.
2. **A mesma semana por dois lados.** Ao rever, trocar o plano do meio por um favor visto naquela semana. A entrega continua no fim. Só oferecer quando houver o par.
3. **Quem estava lá.** Na segunda exibição, permitir escolher alguém presente em três imagens vistas. Compor a sequência por essa presença, sem inventar encontros ou atribuir falas.
4. **Uma sessão comentada.** Oferecer uma legenda opcional por plano, com semana e título já conhecidos. Deixar a frase visível ao pausar, sem animar letras.
5. **Último fotograma.** Depois do curta, deixar escolher qual das três imagens fica aberta no quarto até fechar a sessão. Repetir volta à primeira, sem gerar arquivo nem compartilhar fotos.

**Seleção.** O quarto entra em `story/epilogue/scene_epilogo_conquistas_final.rpy:86–87`. A retrospectiva filtra `cg_vistas`, acrescenta uma foto condicional e tem alternativa de quarto (`logic/finais.rpy:256–275`). Para o curta, cruzar as candidatas com as ilustrações efetivamente vistas e disponíveis desta partida, respeitando descarte e privacidade. Escolher início, meio e fim distintos em ordem de semana. Se houver menos de três, encurtar. Com zero, ocultar a reprodução. Não completar com outra rota.

**Roteiro de 12 s · exemplo do GranaGo.** Usar só se as três estiverem elegíveis. Semanas e títulos em `data/finais.rpy:179–192`. A luz das janelas conduz até o telão. Cortes secos preservam pessoas e mobiliário.

| Tempo | Plano e ação | Sentido |
| --- | --- | --- |
| 0–4 s | `game/images/cgs/u1.png`. Um segundo na escada. Em 2 s, uma faixa de luz avança 12 px no degrau, a 7%. Segurar 1 s. | A equipe ainda é um lugar aonde chegar. |
| 4–8 s | `game/images/cgs/u2.png`. Cortar da faixa para o reflexo no tampo de vidro. Em 2 s, o reflexo perde 6% de luz. Manter 2 s para ler os olhares em torno do celular. | O centro do estágio passa para quem usa o aplicativo. |
| 8–12 s | `game/images/cgs/u5.png`. Abrir na plateia. A luz do telão alcança o encosto das primeiras cadeiras em 1,5 s, com 8% de opacidade. Segurar até 12 s e voltar ao quarto. | Agora é a equipe que precisa ser ouvida. |

Na Saúde, experimentar chegada, aniversário e avaliação (`s1/s4/s6`). No Compasso, primeiro chamado, incidente e implantação (`c1/c4/c3`). Em C1, exibir a composição com o monitor preenchido (`data/cgs.rpy:157–164,211`). São candidatos sujeitos ao mesmo filtro. Separar “Parar movimento” de “Pausar” e “Sair”. O primeiro preserva a duração e o segundo congela também a troca automática.

## Três recusas

1. **Paralaxe pelo ponteiro em toda conversa.** O trajeto até o botão deslocaria o cenário. Na tela de toque, o mesmo gesto já serve para avançar.
2. **Vento aplicado a toda a pintura.** Entorta caixilhos, linha do mar e mãos com a mesma força da folha. Recortar só o que tem ponta livre.
3. **Dissolver uma pose na seguinte enquanto a câmera volta.** A duplicação de mãos já foi observada no projeto (`docs/APRENDIZADOS.md:85–95`). Separar o corte de pose da mudança de ponto de vista.

**Limite da análise.** Examinei artes, comparações estáticas, código e documentação. Não abri o jogo nem consultei saves. Tempos, máscaras, visibilidade com texto maior e custo na web ainda precisam de teste. No primeiro ensaio, comparar cada cena ligada e desligada, avançar no meio do gesto e voltar uma fala. A evidência da escolha deve ser idêntica nas duas versões.
