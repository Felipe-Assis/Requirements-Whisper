# O celular, rodada 8

29/12/2026. Proposta. Nada foi alterado em `game/`. Caminhos a partir de `game/`.
Prévias: `prototipos/celular8.js` (`celular8`, `camera8`, `joguinho8`). O levantamento está em `base-celular.md`.
Chamadas recentes é do trabalho de ligações: visual em `prototipos/ligacoes8.js`, regra em `ligacoes.md`.

## Em resumo

- **É tudo o que cabe? Quase.** Entra um ícone novo, o joguinho. Outras nove ideias entram dentro de apps que já existem. Dez ficam fora.
- **Câmera:** guarda uma imagem pequena da cena, sem o filtro gravado. Filtro, legenda e data ficam ao lado.
- **Joguinho:** Cabe Mais Um, de empilhar a louça da república. Quem joga com você é o Rafa, nas três rotas.
- **Novidades:** o quadro some quando você vê. A lista fica em Avisos.
- **Tempo:** uma tabela só, lida pelo celular, pelo mapa e pelas falas.

---

## a) Que apps cabem

O critério foi: existe uma cena que pede isso? A pessoa usaria mais de uma vez? Dá para fazer sem inventar dados que o jogo não tem?

| Ideia | Cena que justifica | Veredito | Por quê |
|---|---|---|---|
| Joguinho | `data/chat_roteiros.rpy:69` (pote e tampa), `:38` (lavar panela) | **Entra** | É o pedido, e a pia da república já é assunto do Rafa |
| Câmera | `story/act5_implementacao/scene_21_avaliacao_final.rpy:209`, `story/favores/08_campus_avesso.rpy:54` | Dentro de Fotos | Já se tira foto no celular em cena |
| Tempo de hoje | `story/joice.rpy:335`, `data/cidade_viva.rpy:97` | Dentro da tela inicial | Uma linha basta |
| Chamadas recentes | `story/joice_celular.rpy:53` | Dentro de Contatos | Sem ícone novo |
| Ler código | `story/favores/20_plaquinha.rpy:294`, `story/interiores/rede.rpy:27` | Dentro da Câmera | Usa duas vezes, uma boa e uma do golpe. O leitor mostra o endereço antes de abrir |
| Receitas | `story/encontros_semana7.rpy:122`, `story/favores/04_feira.rpy:89`, `05_jantar.rpy:164` | Dentro de Notas | Três receitas não enchem um app, mas enchem uma pasta |
| Lista de compras | `story/intermissoes/convivencia.rpy:466` | Dentro de Notas | Junto da receita |
| Despertador e lembrete | `story/act1_descoberta/scene_1_quarto.rpy:13`, `story/favores/07_varal.rpy:140`, `17_versoes_joice.rpy:96` | Dentro da Agenda | O lembrete combinado com a Joice aparece no dia |
| Próximo ônibus | `story/act2_levantamento/scene_5_preparacao_entrevista.rpy:27`, `story/favores/22_um_convite.rpy:368` | Dentro do Mapa | Só quanto demora o caminho, que o jogo já sabe |
| Cineclube e feira | `story/favores/06_cineclube.rpy:84`, `04_feira.rpy` | Dentro da Agenda | É um dia marcado |
| Áudio e gravador | `story/intermissoes/corporativo/s05.rpy:173` | Fora | Quem grava é a Ingrid. Áudio recebido já fica no Papo |
| Banco e Pix | `story/act4_arquitetura/scene_15_aniversario_surpresa.rpy:39` | Fora | Pediria saldo, e o jogo não tem dinheiro |
| Cardápio do bandejão | `story/intermissoes/startup/mentoria.rpy:85` | Fora | Uma cena só, em uma rota |
| Academia | `story/favores/12_academia.rpy:21` | Fora | O problema da cena é o mural de papel. Um app acabaria com ela |
| Biblioteca | `story/intermissoes/convivencia.rpy:130` | Fora | Quem emprestou o livro foi uma pessoa |
| Adoção de animais | `story/favores/14_animais.rpy` | Fora | O cartaz é o favor |
| Tradutor | Nenhuma | Fora | Ninguém precisa dele |
| Passos e sono | Nenhuma | Fora | Vira cobrança, e a energia já mostra o cansaço |
| Rede social | Nenhuma nova. Você já recusou | Fora | Fotos e Papo dão conta |
| Assistente de IA | Nenhuma no seu celular. Rafa usa no dele (`story/momentos_curtos.rpy:327`) | Fora | A resposta seria sempre roteirizada fingindo não ser |

**“Ou isso é tudo que podemos ter sem parecer forçado?”** Em ícones, sim, depois do joguinho. A tela inicial já chega a 14 ícones na semana 5, 15 no Corporativo por causa da Wiki. O que ainda dá para crescer é o que há dentro de cada um. Se um dia sair mais um ícone, Receitas é a primeira da fila, e só com cinco ou mais receitas na história.

**ByeByeFumo na semana 1.** Ícone da empresa desde a chegada, como nas outras rotas. Abre a página do projeto, só para ler.

| Semana | Linha de cima | O que mais mostra |
|---|---|---|
| 1 | Agora: conversar antes de programar | Quem vai usar, quem faz, próximo passo. “Pronto para usar: nada ainda” |
| 4 | Agora: desenhar como vai funcionar | O que foi decidido e o que está em dúvida |
| 6 | Agora: programar | Cópia de teste, com ficha inventada |
| 8 | Agora: entregue | O sistema fica no Instituto. Dado de paciente nunca vem para o celular |

Os textos de decidido e em dúvida, na semana 4, são exemplo. Na implementação eles vêm dos registros que a pessoa descobriu.

---

## b) A câmera

**Como abre.** Botão Câmera na barra de baixo da cena, tecla C, ou Fotos e “Abrir a câmera”. A tecla C sozinha está livre no SDK e no projeto. Só existem combinações com Ctrl, Shift e Alt.

**O que some e o que aparece.** Somem a caixa de diálogo, o menu, o relógio, a mochila e a barra. Ficam o fundo, as pessoas e a câmera 2.5D do momento. Entram as linhas de terço, seis filtros, aproximar, virar e o botão redondo.

**Filtros:** Sem filtro, Preto e branco, Foto antiga, Mais cor, Fim de tarde, Noite fria. Cada um tem miniatura e nome.

**Legenda.** Até 40 letras. Três sugestões prontas por lugar, para quem joga no controle ou não quer escrever. Em branco também vale. Data e lugar entram sozinhos.

**Álbum.** Fotos ganha duas abas: Suas fotos e Cenas. Cenas são as ilustrações que já existem lá. Cabem **24** fotos suas. Quando enche, o jogo pergunta qual sai. Nunca apaga sozinho. Dá para trocar o filtro depois, pôr de papel de parede e apagar com confirmação.

### Mostrar a alguém

Só com a pessoa por perto, uma vez por foto. O retorno olha três coisas: a pessoa aparece? O rosto está no quadro? Está em preto e branco? Quem não tem fala escrita não ganha o botão, para não virar comentário genérico.

```renpy
label foto_mostrar_joice:
    "{i}Você mostra a foto para a [NOME_JOICE].{/i}"
    if foto_atual["filtro"] == "pb" and foto_atual["rosto"]:
        joice "Em preto e branco o vestido some. Mas olha a sombra no muro, ficou bonita."
    elif foto_atual["rosto"]:
        joice "Eu tava rindo de quê? Gostei. Olha, nessa eu tô de mão livre."
    else:
        joice "Não tem ninguém. Dá pra ver que o morro é torto mesmo."
    menu (tipo="conversa"):
        "Quer que eu te mande?":
            joice "Quero. E não apaga a sua."
        "Posso pôr de papel de parede?":
            joice "Pode. Mas aí toda vez que você olhar a hora vai me ver rindo de você."
    return

label foto_mostrar_rafa:
    "{i}Você vira o celular para o [NOME_NPC_ROOMMATE].{/i}"
    if foto_atual["filtro"] == "pb" and foto_atual["rosto"]:
        npc_roommate "Em preto e branco eu pareço meu avô. E ele se vestia melhor."
    elif foto_atual["rosto"]:
        npc_roommate "De pijama? Pô. Isso vai pro grupo da casa, né?"
    else:
        npc_roommate "Foto da cozinha limpa? Guarda, que isso é prova."
    menu (tipo="conversa"):
        "Fica só aqui":
            npc_roommate "Então manda só pra mim. A caneca saiu bem."
        "Já foi pro grupo":
            npc_roommate "Já vi. O [NOME_FAVOR_GUTO] fez figurinha."
    return

label foto_mostrar_davi:
    "{i}Você mostra a foto para o [NOME_ST_MOBILE].{/i}"
    if foto_atual["filtro"] == "pb" and foto_atual["rosto"]:
        st_mobile "Preto e branco? Aí o bolo perde a graça."
    elif foto_atual["rosto"]:
        st_mobile "Pera, eu tô acenando pra quem? Ah, pra câmera. Eu aceno até pra elevador."
    else:
        st_mobile "Cadê eu? Tá, o bolo saiu bem."
    menu (tipo="conversa"):
        "Quer uma sem acenar?":
            st_mobile "Não dá. A mão vai sozinha."
        "Mandar para ele":
            st_mobile "Valeu! Vou pôr no perfil. Cortando o bolo, que ninguém pode saber."
    return
```

- A fala “tô de mão livre” lembra o favor Uma foto só minha (`09_foto_joice.rpy`). Se o favor não aconteceu, usar só “Eu tava rindo de quê? Gostei.”
- As falas de pijama, bolo e sombra no muro dependem do que está na imagem. Na implementação, cada uma só vale na cena certa. Nas outras, a pessoa usa a fala do rosto sem o detalhe.
- Para começar: Joice, Rafa, Davi, mais Joseph (Saúde) e Kauã (Corporativo), que ainda precisam de texto. São 5 pessoas, 3 falas cada.

### Onde não dá para fotografar

O botão continua no lugar, com o motivo escrito. A primeira tentativa ganha uma fala curta. Depois fica só o aviso. Ninguém dá aula.

| Lugar | Texto no botão | Primeira tentativa |
|---|---|---|
| Consultório, recepção com gente, ficha na tela | Câmera desligada. Tem ficha de paciente aqui. | Dra. Michelle: “Aqui não, por favor. A ficha está aberta na mesa.” |
| Sala de servidores, central, SGC, GranaGo com gasto de verdade | Câmera desligada. Área restrita. | No Corporativo, Edson: “Foto aqui não pode. Tem senha colada em tudo que é canto. Isso também não podia.” Na Startup, só o texto do botão |
| Alguém pediu para não aparecer | Alguém pediu para não aparecer. | Você abaixa o celular e espera. Depois a câmera abre, como em `08_campus_avesso.rpy:54-69` |
| Minijogo, menu com tempo, troca de cena | Botão ausente | Sem fala |

No lugar da foto, o botão ao lado é “Escrever em Notas”.

### Como guardar: receita ou imagem

| | Receita da cena | Imagem reduzida |
|---|---|---|
| Espaço | Quase nada | 45 a 75 KB em JPEG, ou 290 a 440 KB em PNG, a 640 por 360 |
| Fidelidade | Precisa refazer fundo, pessoas, camadas `meio`, `quarto`, `frente` e `cg`, rosto animado, zoom e desfoque da 2.5D | É o que estava na tela |
| Se a arte mudar depois | A foto antiga muda ou quebra | Não muda |
| Qualquer cena | Só as que forem preparadas | Todas |
| Texto alternativo | Fácil | Precisa guardar junto. Dá para tirar das imagens visíveis |
| Web | Igual | Provável, precisa de teste |

**Recomendo a imagem.** Você pediu foto de verdade da tela, em qualquer momento. A receita só seria segura em cenas escolhidas a dedo. O filtro não é gravado na imagem: fica o nome dele, e a tela aplica na hora. Assim dá para trocar depois.

Os tamanhos foram medidos fora do Ren'Py, com cenas do jogo montadas em Python. Na prévia, no navegador, duas fotos deram 31 e 57 KB.

### Como fazer no 8.5.3

Conferido no código do SDK (leitura, nada foi rodado no jogo):

1. **Esconder a interface.** A tecla H já faz isso: abre um contexto novo e limpa só as camadas `screens`, `top` e `bottom` (`common/00keymap.rpy:444`, `config.py:164`, `execution.py:364`). A cena e a 2.5D continuam. A câmera segue o mesmo caminho, com um label próprio.
2. **Capturar.** `renpy.screenshot_to_bytes((640, 360))` devolve o último quadro desenhado (`display/core.py:1414`). Ele inclui a interface. Por isso: um quadro limpo, captura, e só então entram os botões, por cima da imagem parada.
3. **Mostrar.** `im.Data(bytes, "foto.png")` (`display/im.py:848`). Mover e aproximar é `crop` num `Transform`. Os filtros usam `matrixcolor`: `SaturationMatrix(0)`, `SepiaMatrix`, `TintMatrix`, `BrightnessMatrix`.
4. **Guardar.** Numa lista que herda de `NoRollback` (`rollback.py:76`), para voltar uma fala não apagar a foto. Depois, `renpy.retain_after_load()` (`exports/rollbackexports.py:170`), senão a foto tirada no meio de uma fala some ao carregar. O jogo já usa os dois em `logic/friendship.rpy:45` e `music_player.rpy`.
5. **Tamanho.** A captura sai em PNG sem compressão, perto de 680 KB. O save compacta (`loadsave.py:110`), mas ainda são 300 a 440 KB por foto. Com 24 fotos, 7 a 10 MB em cada save. Em JPEG, 24 fotos dão perto de 1,5 MB.

**Precisa de teste antes, nesta ordem:**

1. Gravar JPEG em memória com `renpy.pygame.image.save` no Windows, no Linux e na web. O texto `IMG_SaveJPG` existe na biblioteca do Windows e do Linux. Na web não confirmei. Se falhar: 480 por 270 em PNG compactado, e o limite cai para **12** fotos.
2. Captura na web: funciona e em quanto tempo. O motor tem um caminho próprio para ela nas miniaturas de save (`core.py:1308`), o que é um bom sinal, não uma prova.
3. Captura no contexto novo com a 2.5D parada, com rosto animado e com ilustração na tela.
4. Tirar, salvar, fechar, carregar. Tirar, voltar três falas, avançar.
5. Tempo de salvar com o álbum cheio, no computador fraco e na web.

---

## c) O tempo de hoje

Uma linha embaixo da hora: símbolo, texto e temperatura. Sem app.

O jogo já tem chuva escrita em vários lugares, cada um por conta própria. A proposta é uma tabela só, `data/tempo.rpy`, e quem precisa lê dela.

| Semana | Dia do tempo livre | No celular | Outros dias da semana | De onde vem |
|---|---|---|---|---|
| 1 | Sexta. Na Saúde, primeiro dia | Abafado, chuva à noite, 30° | Sol até quinta | Ambulante vende guarda-chuva “antes da chuva”, `corporativo/s01.rpy:190` |
| 2 | Sexta | Sol entre nuvens, 27° | Terça: chuva o dia todo | “terça inteira com água na canela”, `corporativo/s02.rpy:146`. Sexta seca em `:163` e `:211` |
| 3 | Sexta | Sol, com vento, 28° | Igual | Aterro seco, `corporativo/s03.rpy:227` |
| 4 | Sexta | Sol, 30° | Igual | Sombra no Aterro, `corporativo/s04.rpy:222` |
| 5 | Sexta. Na Startup, segunda | Pancadas de chuva, 25° | Vai e volta a semana toda | Joice e a previsão, `joice.rpy:335`. Altinha seca no fim da tarde, `corporativo/s05.rpy:282`. Praça seca, `saude/s05.rpy:106` |
| 6 | Terça. No Corporativo, sexta | Terça: chuva à noite, 26°. Sexta: sol | Segunda: chuva. De quarta em diante: sol | Chuva na volta de quem sai tarde, `scene_18:154`. “A chuva forte já passou”, `07_varal.rpy:18` |
| 7 | Saúde: dia dos testes. Startup: quarta. Corporativo: quinta | Sol, sem nuvem, 27° | Igual | Sombra das palmeiras, `joice.rpy:460` |
| 8 | Saúde: último dia. Startup: quarta. Corporativo: sexta | Céu limpo, 24° | Igual | Sem chuva escrita. Noite seca na implantação |

A semana 5 precisa ser de pancadas, não de chuva parada: no mesmo dia chove no caminho da Joice e tem altinha seca no Aterro.

**Uso de verdade:**

- **Semana 6, Saúde.** Antes de escolher ficar ou ir embora, o celular diz “Chuva à noite”. Quem ficar pega a chuva que já existe. A escolha passa a ter aviso.
- **Semana 5.** Joice comenta a previsão, e agora a previsão está no seu celular.
- **Mapa e passagens.** `cidade_chove_no_mapa` (`data/cidade_viva.rpy:97`) deixa de olhar a roupa da Joice e passa a olhar a tabela.
- **Um café com a Joice em dia seco** (`09_foto_joice.rpy:48`) hoje fala de chuva em qualquer semana. Com a tabela, a frase só entra se chover.
- Nada tranca por causa do tempo.

---

## d) O joguinho

### Três conceitos

| | Cabe Mais Um | Quem Desceu? | Palitinho |
|---|---|---|---|
| Ideia | Empilhar a louça até a visita chegar | Lembrar quem saiu do ônibus depois do túnel | Adivinhar a soma dos palitos contra o Rafa |
| O que treina | Tempo e equilíbrio | Memória | Ler o outro |
| Aprende jogando | Na primeira peça | Na segunda rodada | Precisa explicar |
| Melhora com treino | Muito | Até um ponto, depois vira decoreba | Pouco, tem sorte |
| Uma mão, um botão | Sim | Sim | Sim |
| Sem tempo | Sim, com outro ritmo | Sim | Já é |
| Graça de errar | Alta, tudo cai | Baixa | Média |
| Liga com alguém | Pia da república | O ponto de ônibus | Rafa |
| Risco | Precisa de ajuste fino | Parecido com achar item | Fica repetido |

**Escolhido: Cabe Mais Um.** É o único em que perder já é engraçado, e o Rafa já fala de pote sem tampa e de lavar panela. Nenhum minijogo atual usa empilhar ou equilíbrio. Deixei de fora jogo de palavra, por causa da tradução, corrida infinita, por causa de reflexo puro, e juntar blocos iguais, porque já existe em todo lugar.

### Como se joga

- Uma luva amarela balança a louça em cima da pilha. **Um botão solta.**
- Centro com centro: “Encaixou!”. Em sequência, cada encaixe vale mais.
- Fora do centro, a pilha pende. **Conserta com a próxima, do outro lado.** Essa é a profundidade: ou você busca a sequência ou salva a pilha.
- **Trocar** guarda uma peça para depois. Copo é estreito e péssima base. A panela pesa para o lado do cabo. Pote e tampa juntos: “Se acharam!”.
- Acaba quando a visita chega, em **75 segundos**, ou na terceira quebra. O tempo só começa na primeira peça.
- Quanto mais peças, mais rápido o balanço.
- **Sem pressa:** a peça espera. Você arrasta ou usa as setas e solta. São 24 peças. Os cinco níveis são possíveis aqui também.

**Pontos:** 10 por peça. Encaixe: mais 10 vezes a sequência, até 5 (4 no Sem pressa). Tampa no pote: 30. Cada peça de pé no fim: 5.

**Visual.** Cor chapada, contorno grosso, coral, creme e amarelo. A louça tem carinha e faz cara de susto quando vai cair. A pilha sobe por um prédio: cozinha, vizinho de cima com um gato, telhado, nuvens, lua. Uma linha marca a sua pilha mais alta. Não parece nenhuma tela de trabalho.

**Acessibilidade.** Espaço, Enter ou seta para baixo solta. Seta para cima ou T troca. P ou Esc pausa. O aviso de queda tem cor, seta e texto: “Quase caindo para a esquerda”. No Sem pressa, a peça e o lado da pilha são falados. Com movimento reduzido não há tremor, confete nem balanço da pilha, mas a peça continua indo e vindo. Quem não quer isso usa o Sem pressa.

### Níveis

| Nível | Chega com | O que abre |
|---|---|---|
| 1. Deixa de molho | Primeira rodada | A dica do cabo da panela |
| 2. Passa uma água | 200 pontos ou 3 rodadas | A dica da sequência, o pote sem tampa |
| 3. Lava e seca | 450 pontos ou 6 rodadas | A aposta da louça. Louça azul no jogo |
| 4. Mão firme | Passar de 720 pontos | O segredo do 720. Rafa fez 720, então é preciso passar dele |
| 5. Lenda do escorredor | 1200 pontos | O áudio do Léo. Louça dourada no jogo |

O nível nunca desce. **Nada da história fica trancado:** o segredo do Léo também aparece para quem nunca jogou, ao ficar olhando o Rafa. A conversa do nível atual vem primeiro. As que ficaram para trás podem ser ouvidas na mesma visita, se a pessoa quiser.

Os cortes foram calibrados com jogadores simulados, 400 rodadas cada:

| Precisão simulada | Mediana de pontos | Nível |
|---|---|---|
| Muito ruim | 215 | 2 |
| Iniciante | 390 | 2 |
| Razoável | 605 | 3 |
| Boa | 1090 | 4 |
| Muito boa | 1470 | 5 |
| Sem pressa, com cuidado | 840 | 4 |
| Sem pressa, com muito cuidado | 1260 | 5 |

**Ninguém de carne e osso jogou ainda.** Os números de verdade saem quando você e mais umas pessoas jogarem.

### A pessoa: Rafa, nas três rotas

Confirmo o Rafa. Mora com você, é o único que aparece em todas as rotas toda semana, tem a pia, e fazia falta algo só dele e bobo. **Fato novo a aprovar:** ele gosta deste joguinho, e o recorde é do primo Léo. O Léo já existe, em `momentos_curtos.rpy:107`.

**Segunda pessoa, um comentário só, para quem já jogou:** César na Saúde, Davi na Startup, Kauã no Corporativo. O Davi sonha em fazer um jogo de ritmo sobre ônibus (`startup/s03.rpy:29`). Isso fica intocado.

| Conversa | Quando | Onde |
|---|---|---|
| Rafa manda o link | Fim da semana 3 | Papo, em casa, antes da tela de contatos (`scene_13:75`, `st_12:86`, `co_12:87`) |
| Nunca jogou, 1 e 2 | Semana 4 em diante | Cozinha da república (`favor_republica_cozinha`) |
| 3 | Semana 5 em diante | Cozinha |
| 4 e 5 | Semana 6 em diante | Cozinha |
| Segunda pessoa | Semana 5 | Pausa no trabalho |
| O escorredor | Semana 8 | Cozinha, para todo mundo |

### As conversas

As mensagens são texto escrito. O resto está pronto para voz.

```renpy
# Semana 3, em casa. Mensagens no Papo.
label louca_convite:
    npc_roommate "(mensagem) baixa esse jogo aqui q eu preciso reclamar com alguém"
    npc_roommate "(mensagem) Cabe Mais Um. É de empilhar louça. Eu moro com a nossa pia e fui baixar isso 😂"
    npc_roommate "(mensagem) meu recorde é 720, só pra constar"
    menu (tipo="conversa"):
        "Baixar":
            $ louca_instalado = True
            "{i}O ícone aparece na tela. É uma pilha de pratos, torta.{/i}"
        "Agora não":
            npc_roommate "(mensagem) blz. é pequeno, depois vc vê"
    return

# Quem nunca jogou. Semana 4 em diante, cozinha.
label louca_nunca:
    "{i}[NOME_NPC_ROOMMATE] está encostado na pia, com o celular na mão. Atrás dele, a pilha de louça de verdade.{/i}"
    npc_roommate "Nem olha pra pia. Eu tô treinando."
    menu (tipo="conversa"):
        "Por que você gosta desse jogo?":
            npc_roommate "Porque acaba. A louça daqui não acaba nunca, já reparou?"
            npc_roommate "Em semana de prova eu jogava no ônibus. Chegava em casa e até lavava um prato."
        "Ficar olhando uma rodada":
            "{i}Ele empilha onze peças e perde tudo por causa de um copo.{/i}"
            npc_roommate "O copo. É sempre o copo."
            npc_roommate "E o 720 nem é meu, tá? É do Léo, meu primo. Mas não espalha."
            $ louca_sabe_leo = True
        "Lavar a louça de verdade":
            npc_roommate "Pô, assim eu fico mal. Deixa a panela comigo."
            "{i}Vocês terminam em dez minutos. O escorredor fica cheio até a borda.{/i}"
            npc_roommate "Olha isso. Na vida real também cabe mais um."
    return

# Nível 1, Deixa de molho. Quem jogou e foi mal.
label louca_nivel_1:
    npc_roommate "E aí, jogou? Eu ouvi prato quebrando lá do quarto."
    menu (tipo="conversa"):
        "Quebrei tudo":
            npc_roommate "Todo mundo quebra. A minha primeira pilha tinha dois pratos."
            npc_roommate "Olha a panela: o cabo pesa. Põe ela um pouquinho pro outro lado."
        "Nada para em cima do copo":
            npc_roommate "Não para mesmo. Eu guardo o copo e só ponho no fim."
            npc_roommate "Tem o modo sem pressa também. Eu uso quando tô com sono."
    return

# Nível 2, Passa uma água.
label louca_nivel_2:
    npc_roommate "Duzentos pontos. Já dá pra servir o café da manhã."
    menu (tipo="conversa"):
        "Como você faz sequência?":
            npc_roommate "Eu miro no prato de baixo. Se eu olho pro que tá caindo, erro."
            npc_roommate "Ficou torto? A próxima vai pro outro lado e pronto."
        "Que peça você odeia?":
            npc_roommate "Tampa. Quando o pote chega, ela já foi."
            npc_roommate "Tem um pote assim em cima do armário, sem tampa faz meses."
    return

# Nível 3, Lava e seca. Semana 5 em diante.
label louca_nivel_3:
    npc_roommate "Vamos apostar? Quem perder lava a louça da janta."
    menu (tipo="conversa"):
        "Topar":
            "{i}Cada um joga uma rodada. A pilha do [NOME_NPC_ROOMMATE] cai na décima peça, por causa de um copo.{/i}"
            npc_roommate "Tá, eu lavo. Mas o copo tava molhado."
            "{i}Ele lava. Você seca, porque a panela é grande.{/i}"
        "Melhor cada um lavar a sua":
            npc_roommate "Sem graça, hein? Mas é justo."
            "{i}Vocês lavam lado a lado. Ele guarda o copo por último.{/i}"
    return

# Nível 4, Mão firme. Semana 6 em diante.
label louca_nivel_4:
    npc_roommate "Pera. Você passou de 720? Deixa eu ver isso."
    "{i}Ele olha a tela, olha para você e puxa uma cadeira.{/i}"
    if louca_sabe_leo:
        npc_roommate "O Léo vai passar mal. Ele fez 720 de primeira, no meu celular, no meio de um almoço."
    else:
        npc_roommate "Preciso contar uma coisa. O 720 não é meu."
        npc_roommate "É do Léo, meu primo. Ele pegou meu celular num almoço e fez de primeira."
    menu (tipo="conversa"):
        "E o seu, de verdade?":
            npc_roommate "Quinhentos e dez. Num dia muito bom."
            npc_roommate "Agora você passou o Léo. Eu vou ligar pra ele só pra ouvir o silêncio."
        "Eu não conto para ninguém":
            npc_roommate "Valeu. Eu já falei 720 pra metade do prédio."
            npc_roommate "Me ensina a não derrubar o copo? Mas de porta fechada."
    $ louca_sabe_leo = True
    return

# Nível 5, Lenda do escorredor. Semana 6 em diante, depois da conversa do nível 4.
label louca_nivel_5:
    npc_roommate "O Léo viu sua pontuação. Mandou um áudio de quarenta segundos. E trinta é ele calado."
    npc_roommate "Ele perguntou quem é você. Eu falei: mora comigo e deixa caneca na pia."
    menu (tipo="conversa"):
        "Jogar junto com ele":
            "{i}Você aponta e ele solta. Prato, prato, panela, prato. A pilha passa do teto.{/i}"
            npc_roommate "Passou! Você viu? Não respira, eu vou tirar foto."
            npc_roommate "Essa vai pro Léo. Sem legenda."
        "Mandar um áudio para o Léo":
            "{i}Você grava: ‘Guarda o copo pro fim.’{/i}"
            npc_roommate "Ele respondeu. É a foto de um copo. Só isso, um copo."
            npc_roommate "Acho que ele gostou de você."
    return

# Semana 8, para todo mundo, com ou sem jogo.
label louca_escorredor:
    "{i}No escorredor, a louça da semana chega até o armário. Tem um papel preso na torneira: ‘Não encosta. Cabe mais um.’{/i}"
    npc_roommate "Quarenta minutos. Era mais rápido secar, eu sei. Mas olha que bonito."
    menu (tipo="conversa"):
        "Pôr sua caneca em cima":
            "{i}A pilha balança e fica.{/i}"
            npc_roommate "Coube. Eu não acredito que coube."
        "Pegar um pano e secar":
            npc_roommate "Tá certo. Mas começa por cima, pelo amor de Deus."
    return

# Semana 5, um comentário por rota, só para quem já jogou.
label louca_segunda_saude:
    developer_test "Cabe Mais Um? Nem me mostra. Abri na fila da padaria e a fila andou sem mim."
    return

label louca_segunda_startup:
    st_mobile "Olha como a peça amassa um tiquinho quando cai. É isso que eu quero aprender a fazer."
    return

label louca_segunda_corporativo:
    co_dev "Baixei só pra ver como era feito. Fui dormir uma da manhã."
    return
```

Caminhos novos por conversa: 2 ou 3 respostas, todas valem. Nenhuma dá ou tira amizade pelo nível. Se quiser ponto, é o mesmo para quem jogou e para quem ficou olhando.

---

## e) O quadro de novidades que some

**Regra:**

1. O quadro aparece na tela inicial se existe aviso ainda não visto.
2. Ele some quando você toca em **Já vi**, abre o app do aviso, ou **guarda o celular** depois de o quadro ter aparecido.
3. Quem abre o celular direto num app, pelo botão de uma cena, não viu o quadro. Ele continua lá.
4. O espaço fica livre e mostra o papel de parede. **Nenhum ícone muda de lugar.**
5. A palavra “aviso” no ícone fica até você abrir o app.
6. Aviso com dia e hora, como a Copa de sábado, entra também na Agenda. Em Avisos, o que ainda não foi aberto leva a palavra “novo”.

**Histórico:** botão Avisos, no alto, ao lado da hora. Lista por semana, da mais nova para a mais velha. Só lista, sem contador.

**Se chegar outra:** o quadro volta só com a nova. As vistas não voltam. Se o celular está aberto dentro de um app, nada cobre a tela: a nova espera no início. Com três ou mais, mostra duas e “e mais 1 nos ícones”.

---

## O que as personas mudaram

Caio, Lúcia e Ravi, em simulação por IA com capturas. Não é pesquisa com gente real. O que entrou na proposta:

- **A foto volta depois.** Quem mandou a foto para o Davi vê ela no perfil dele no Papo, na semana seguinte. A da Joice volta em um comentário dela. Sem isso, a foto vira enfeite.
- **No trabalho, a capa do joguinho avisa o custo:** “Uma rodada usa a sua pausa”, em cima do botão Jogar.
- **Conversas atrasadas do Rafa** podem ser ouvidas na mesma visita.
- **Aviso com dia e hora** vai para a Agenda.
- **Teclado completo**, com as teclas escritas na tela e foco visível: na câmera, setas apontam, + e − aproximam, F troca o filtro, V vira, Enter tira, Esc volta. No celular, Tab e setas percorrem, Enter abre, Esc volta ou guarda.
- **Texto maior** vale no celular, na câmera e no joguinho: nome de ícone, “aviso”, data, filtro, ajuda e placar.
- **No Sem pressa, a posição aparece escrita**, além de falada: “Panela, um pouco à esquerda”.

---

## f) Para implementar

### Estado

| Nome | O que é | Onde fica |
|---|---|---|
| `cel_avisos_vistos` | Conjunto de `(semana, app, id)` | Partida |
| `cel_avisos_abertos` | Igual, para a palavra no ícone | Partida |
| `fotos_minhas` | Lista de até 24: `img`, `semana`, `lugar`, `tags`, `rosto`, `filtro`, `legenda`, `mostrada_a` | Partida, `NoRollback` |
| `foto_avisada` | Lugares em que a fala de “aqui não” já saiu | Partida |
| `louca_instalado`, `louca_sabe_leo`, `louca_conversas` | Joguinho na história | Partida |
| `louca_recorde`, `louca_rodadas`, `louca_altura` | Placar | Partida, `NoRollback` |

O placar fica na partida, e não no aparelho, para a conversa do Rafa combinar com o que ele viu. O tempo não precisa de estado: sai da semana e do dia. Saves antigos podem recomeçar, como já combinado.

### Arquivos

| Novo | Para quê |
|---|---|
| `data/tempo.rpy` | A tabela |
| `logic/celular_avisos.rpy` | Regra do item e |
| `logic/fotos.rpy`, `scripts/mechanics/camera.rpy` | Captura, álbum, telas |
| `scripts/mechanics/cabe_mais_um.rpy` | O jogo, um `Displayable` com tempo, como em `rede_arena.rpy` |
| `story/louca.rpy`, `story/fotos_retorno.rpy` | As conversas |
| `tests/celular_rodada8.rpy` | Testes |

Muda: tela inicial e Fotos (rodada 7), `screens.rpy` (botão na barra), `data/cidade_viva.rpy`, `story/joice.rpy`, `scene_18`, os três fins da semana 3, `data/convivencia.rpy` e a cozinha da república. A mensagem do Rafa usa `papo_enfileirar`, que é da rodada 7 e ainda não existe.

A regra do jogo já está pronta em `celular8.js`, separada do desenho, da linha “as regras” até “O desenho”. Dá para passar para Python quase linha a linha.

### Testes

- Avisos: ver, guardar, abrir direto num app, chegar outra, trocar de semana, carregar.
- Tempo: toda cena com chuva escrita bate com a tabela, nas três rotas.
- Câmera: os cinco testes da parte b, mais álbum cheio, legenda vazia, com `{` e `[`, e leitor de tela.
- Joguinho: as mesmas peças dão o mesmo resultado no JavaScript e no Python. Rodada inteira por teclado e por clique. Pausa ao sair da janela. Sem pressa sem tempo escondido.
- História: autopiloto nas três rotas sem abrir o jogo nenhuma vez, e outra vez com nível 5.

### Riscos

- **Save grande**, se o JPEG não funcionar. Já tem plano: menos fotos e menores.
- **Web:** captura e tempo real juntos no navegador. Se o jogo ficar abaixo de 40 quadros por segundo, tirar as partículas primeiro.
- **Foto de cena íntima ou triste.** A câmera precisa de uma lista de cenas em que não abre. Proposta: começar pelas que têm menu com tempo e pelas ligações difíceis.
- **Atraso do toque** deixa o jogo injusto. A peça tem que soltar ao encostar, não ao levantar o dedo.

### O que foi testado nas prévias

- As três prévias em 1500 e 390 de largura: sem erro, sem rolagem lateral e sem botão menor que 44 px.
- O conferidor acusa texto cortado na lista de Avisos, porque ela rola, e um aviso atrás da folha do ByeByeFumo. Nenhum aparece cortado para quem usa.
- Rodadas inteiras simuladas no navegador por teclado, por clique, por toque e no Sem pressa, e uma com movimento reduzido. Sem erros.
- Câmera do começo ao fim: tecla C, arrastar, roda, setas, filtro, virar, Enter, legenda, álbum, mostrar, apagar. O gesto de dois dedos não foi testado.
- Não testado: pessoas jogando, aparelho de verdade, leitor de tela de verdade e tudo o que depende do Ren'Py.

### Dúvidas para você

1. O Rafa gostar do joguinho e o recorde ser do Léo são fatos novos. Pode?
2. Fotos valem para a partida ou para sempre? Recomendo a partida, com um botão para salvar o arquivo no computador depois, se o teste da web permitir.
3. No trabalho, o joguinho abre e gasta o tempo de uma pausa. Prefere assim ou só fora do trabalho?
