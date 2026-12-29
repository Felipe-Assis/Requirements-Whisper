Pesquisa na web feita por agente (Claude Sonnet) em 28/12/2026. Nada foi instalado.

# Referências: fundos vivos, celular, voz parcial e final personalizado

**Marcas:** [aberto] = página lida (por um leitor automático que resume; confira antes de citar ao pé da letra). [busca] = só o resumo da busca, a página não foi aberta. Em [busca], o link é um dos resultados e a frase pode ter vindo de outro resultado da mesma busca. **Fato** = o que a fonte diz. **Opinião** = leitura minha. Nenhum jogo, projeto ou shader foi testado.

## O que o jogo já tem (fato, no código)

- Planos da cidade com cena, chuva e gente que cruza perto da câmera: `game/ui/styles/cidade_viva.rpy:6-8`.
- Câmera 2.5D que respeita a opção de movimento: `game/ui/styles/camera25d.rpy` (`cam25_foco`).
- Preferências de transições e movimento: `game/screens.rpy:1076-1087`.
- Aviso de mensagem com celular vibrando: `game/scripts/mechanics/mensagens_recebidas.rpy:71-99`.
- Retrospectiva em quadros (`finais_tela.rpy:446`) e quarto do epílogo (`epilogo_vivo.rpy:243`).
- Voz ligada no motor (`game/options.rpy:57`).

**Opinião:** não falta tecnologia de base. Falta decidir onde o movimento vale a pena.

## 1. Fundos vivos

### Jogos

- **Coffee Talk** [aberto](https://www.gamedeveloper.com/design/deep-dive-making-a-cozy-therapeutic-experience-in-i-coffee-talk-i-). Fato: chuva na janela (o primeiro elemento de ambiente), gente passando, carros, luz de neon refletida na rua molhada. A equipe ajustou a força da chuva para não ficar fraca nem forte, e ela muda ao longo do dia. Aproveitar: um lugar fixo, visto muitas vezes, com poucos elementos bons. Evitar: copiar a chuva constante em todo cenário.
- **VA-11 HALL-A** [busca](https://www.rpgfan.com/review/va-11-hall-a-cyberpunk-bartender-action/). Fato: uma crítica diz que a animação é limitada, mas expressiva. Não achei fala sobre os fundos.
- Não achei fonte sobre fundos de Night in the Woods, Eliza ou Necrobarista. Não os uso como exemplo.

### Exagero e enjoo

- Fato [busca](https://itch.io/t/4668641/motion-sickness-options): jogadores do itch.io relatam enjoo com fundo que rola de lado, pior ao ler. Alguns autores responderam reduzindo a velocidade ou criando opção para desligar. São relatos soltos, não uma pesquisa.
- Fato [aberto](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-117-visual-distractions-motion) (li a versão antiga, no learn.microsoft.com, que aponta para este endereço): fundo animado atrás de texto deve poder ser parado; evitar balanço repetido que não faz parte do jogo.
- **Opinião:** o balanço do ônibus (`cidade_balanco`) é o tipo de movimento repetido citado. Já desliga com a opção. Vale conferir que todo efeito novo também desligue.

### Técnicas no Ren'Py

| Técnica | Fonte | Fato | Aqui (opinião) |
|---|---|---|---|
| Shader GL2 próprio | [doc](https://www.renpy.org/doc/html/model.html) [aberto] | `renpy.register_shader`, `u_time`; o motor não roda a quadro fixo, então pode engasgar sem redesenho forçado; na web exige OpenGL ES 3.0; testar em várias placas | Bom para vento em planta e cortina, com máscara. Testar também com `--safe-mode` |
| 3D Stage | [doc](https://www.renpy.org/doc/html/3dstage.html) [aberto] | `perspective`, `zpos`, `gl_depth`; mover a câmera pede fundo maior que a tela | Já usado. Não ampliar sem necessidade |
| SnowBlossom / SpriteManager | [doc](https://www.renpy.org/doc/html/sprites.html) [aberto] | Partículas prontas; sprites são mais leves que transforms, mas só mudam de posição | Primeira opção para poeira, folha, papel picado |
| Movie com alfa | [doc](https://www.renpy.org/doc/html/movie.html) [aberto] | Não lê canal alfa; usa `side_mask` (cor à esquerda, máscara à direita); na web depende do navegador | Só para multidão ou reflexo difícil. Pesa no download |
| Onda | [wattson](https://wattson.itch.io/renpy-wave-shader) [aberto] | Licença MIT, preço livre; a página não fala de web | Candidato para água e reflexo |
| Onda (outro) | [SoDaRa](https://github.com/SoDaRa/RenpyWaveShader) [aberto] | Há arquivo LICENSE, mas não vi o tipo | Não usar sem ler a licença |

- Não achei pacote pronto de vento para Ren'Py com licença clara.

### Mapa de profundidade a partir da ilustração

- Fato [aberto](https://github.com/DepthAnything/Depth-Anything-V2): no Depth Anything V2, o modelo **Small** é Apache-2.0. **Base, Large e Giant** são CC-BY-NC-4.0 (sem uso comercial). Usar só o Small.
- Não achei teste dele em desenho de cor chapada. Trabalhos sobre anime [busca](https://arxiv.org/html/2602.03749) relatam silhueta quebrada quando a separação erra, e preferem camadas separadas.
- **Opinião:** serve como rascunho para recortar camadas, fora do jogo. Limites esperados: borda esticada, vidro e reflexo errados, e buraco atrás de quem está na frente (precisa ser repintado). Testar em 3 fundos antes de prometer.

## 2. Celular e mensagens

### Exemplos

- **A Normal Lost Phone** [busca](https://www.148apps.com/replica/a-normal-lost-phone-review): mensagens, calendário e música parecem um celular de verdade e contam a história; a crítica fraca vai para os quebra-cabeças. Aproveitar: cada app guarda um pedaço da história. Evitar: senha e caça ao detalhe.
- **Emily is Away** [busca](https://medium.com/mammon-machine-zeal/emily-is-away-a-review-4e609247ca91): o chat imita mensageiro antigo e cria nostalgia; crítica de que os coadjuvantes viram enfeite. Aproveitar: digitar e esperar como parte da cena.
- **Mystic Messenger**: só uma menção na busca (mensagens e notificações). Não analisei.

### Familiar sem copiar

- Fato [aberto](https://www.meta.com/brand/resources/whatsapp/whatsapp-brand/): a Meta proíbe imagem que se confunda com o logotipo ou outro material da marca WhatsApp, e nomes ou conteúdo que causem confusão. A página não fala de telas de interface nem de jogos.
- **Opinião (não é parecer jurídico):** pode usar o que é comum a todo mensageiro: lista com foto, nome, última frase e hora; balões dos dois lados; "digitando…"; marca de enviado; resposta citada; separador de dia; grupo; áudio. Evitar: nome e variações ("Zap"), telefone dentro do balão, o conjunto verde + papel de parede de rabiscos + os dois tiques azuis. Dar nome próprio, ícone próprio e outra cor.

### Projetos para Ren'Py

| Projeto | Licença declarada | Observação |
|---|---|---|
| [Yet Another Phone](https://nighten.itch.io/yet-another-phone-renpy) [aberto] | Código MIT, arte CC0 (o fundo é de outro autor) | Baseado em NVL; balões, avatar, escolhas |
| [kleineluka](https://kleineluka.itch.io/phone) [aberto] | "me dê crédito" (texto em `phone.rpy`, não li) | Contatos, grupos, foto, temas |
| [Better EMR Phone](https://elckarow.itch.io/better-emr-phone) [aberto] | Uso comercial com crédito; sem revenda | Última versão de jan/2024; comentários relatam erro em 8.3.7 e 8.5.2 |

**Opinião:** não trocar o celular atual por um pacote. Usar como referência de comportamento (grupo, foto, histórico).

## 3. Voz parcial

- Fato [busca](https://forums.giantitp.com/archive/index.php/t-327926.html): a queixa mais comum é a mistura parecer arbitrária (uma cena com voz, a seguinte "importante" sem). Em Trails, jogadores chamam de estranha a cena [dublada pela metade](https://steamcommunity.com/app/2138610/discussions/1/4418676609610048407) [busca].
- Fato [busca](https://kotaku.com.au/?p=1366445): Metaphor e Persona 5 dublam o começo e o fim de histórias de vínculo. **Opinião:** regra clara ajuda: "cena inteira ou nada".
- Fato [busca](https://itch.io/post/7138611): sobre voz sintética, a queixa é a atuação, com entonação que não passa o sentimento. Há quem chame os personagens de robôs. Também há [suspeita de IA em voz humana ruim](https://www.dexerto.com/gaming/indie-dev-accused-of-using-ai-voice-acting-in-steam-game-reveals-it-was-actually-his-wife-3410085/) [busca].
- Fato [aberto](https://www.renpy.org/doc/html/voice.html): a voz para na fala seguinte (há `voice sustain`); `config.auto_voice` liga arquivo ao id da fala; `voice_tag` permite calar um personagem; há volume por personagem e `VoiceReplay()`.
- Fato [busca](https://naninovel.com/guide/voicing): outros motores oferecem volume por personagem. O Ren'Py tem a preferência de esperar a voz no avanço automático.

**Opções esperadas (opinião):** ligar/desligar, volume separado do efeito, repetir a fala, cortar ao avançar, esperar no automático, sinal na tela de que a cena tem voz.

**Atenção ao `auto_voice` (opinião):** o id muda se o texto mudar. A voz pode sumir sem aviso. Um teste deve listar fala sem arquivo.

### Aviso nas lojas

- **Steam** [aberto](https://partner.steamgames.com/doc/gettingstarted/contentsurvey): conteúdo feito com IA que vai no jogo (arte, som, narrativa, tradução) é declarado como "pré-gerado". Conteúdo criado durante o jogo é "ao vivo" e pede descrição das proteções. (Correção da coordenação: o chat do jogo hoje é roteirizado e local; não há IA durante o jogo.)
- **itch.io** [aberto](https://itch.io/docs/creators/quality-guidelines): pede marcar o projeto com material de IA generativa, inclusive jogos. A página não cita voz. **Opinião:** declarar "som" e também voz sintética nos créditos.
- Não conferi a licença do gerador de voz usado no projeto.

## 4. Finais e retrospectivas

- **Unpacking** [busca](https://www.tvtropes.org/pmwiki/pmwiki.php/VideoGame/Unpacking): os créditos mostram fotos das casas que você arrumou. Aproveitar: mostrar o que a pessoa fez, sem narrar.
- **Final Fantasy XV** [busca](https://kotaku.com/uncharted-4-has-the-perfect-video-game-ending-1778806080) (menção indireta): o grupo revê fotos da viagem e escolhe uma. Aproveitar: deixar escolher a foto final. Não conferi em fonte própria.
- **Epílogo em módulos** (Heavy Rain, Fallout: New Vegas) [busca](https://tvtropes.org/pmwiki/pmwiki.php/Main/ModularEpilogue): o final é montado com cenas curtas conforme as escolhas. Evitar: lista longa de cartões só de texto.
- Aqui, expandir o "curta" (opinião): 3 lembranças escolhidas pela pessoa, camadas com movimento leve e créditos com cenas realmente vistas. Nunca mostrar o que a partida não registrou.

## Oito ideias

1. **Uma coisa viva por cenário.** Só um elemento se mexe perto do olhar. *Cena:* República à noite, sobe o vapor da panela do Guto enquanto a Lia fala; o resto fica parado.
2. **O dia passa no mesmo lugar.** Três luzes e poeira (SnowBlossom) no mesmo fundo. *Cena:* a sala da GranaGo às 9h, com o Davi chegando; às 18h, luz baixa e a Tainá fechando o notebook.
3. **Movimento que informa.** Algo muda no fundo quando a história muda. *Cena:* na clínica, a fila atrás da Sônia cresce enquanto a ficha do Seu Ivo não salva. Parado, o número da senha diz o mesmo.
4. **Grupo no mensageiro próprio.** Grupo com nome e cor por rota. *Cena:* no Compasso, Kauã manda foto do erro, Edson pergunta "já fecha em 72 h?", e você responde citando a mensagem dele.
5. **Áudio no celular como porta da voz.** Voz curta, com botão de tocar e texto sempre embaixo. *Cena:* Bia manda um áudio da fila do almoço: "lancei e sumiu". Sem voz ligada, aparece só o texto. É coerente por ser um formato, não meia cena dublada.
6. **Cena com voz é cena inteira, e avisa.** Um ícone no começo; as falas variáveis ficam fora dessas cenas ou são todas geradas. *Cena:* a entrevista com a Bia abre com o ícone, e o botão Repetir fica ao lado da fala.
7. **A foto que fica.** No fim de cada semana marcante, guarda-se o plano visto; no epílogo a pessoa escolhe uma. *Cena:* no quarto, três fotos sobre a mesa; você pega a do ensaio com a Emily e o curta começa por ela.
8. **"Onde a gente estava?" como conversa.** Depois de dias fora, a lista de mensagens resume o pendente. *Cena:* ao carregar, Tainá: "Ficou a revisão da regra com a Lorena. Quer ver o que você escreveu?"

## Antes de decidir

- Medir o custo de cada efeito em PC fraco, na web e com `--safe-mode` (ver `docs/APRENDIZADOS.md`, desenho por software).
- Testar mapa de profundidade em 3 fundos e olhar as bordas.
- Ler `phone.rpy`, o LICENSE do SoDaRa e a licença do gerador de voz antes de reaproveitar.
