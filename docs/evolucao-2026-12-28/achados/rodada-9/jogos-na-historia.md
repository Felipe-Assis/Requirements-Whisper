# Os joguinhos na história, rodada 9

29/12/2026. Proposta. Nada foi alterado em `game/`. Caminhos a partir de `game/`.
Parte da seção d de `rodada-8/celular.md`. Onde os dois discordam, vale este: a lista está em “O que muda na rodada 8”, no fim da seção 6.

## Em resumo

- **Um ícone só, Joguinhos**, com os três dentro. Cabe Mais Um chega na semana 3, Frescobol na 4 e Xô, Pombo! na 5.
- **Quem traz:** Rafa traz o primeiro. Os outros dois chegam por seis pessoas diferentes, duas por rota.
- **Os recordes** usam cinco ideias: o 720 que troca de dono, as duplas do Frescobol, um apelido no topo que ninguém assume, quem para numa semana ruim e um cachorro com 10 pontos.
- **As conversas:** seis convites e dez assuntos opcionais, com 15 pessoas ao todo.
- **No fim**, o Rafa faz 730 de verdade.

---

## 1. Onde ficam e quem apresenta

**Um ícone.** A tela inicial já tem 14 ou 15. Ele aparece quando você baixa o primeiro jogo. Dentro, cada jogo tem capa, seu recorde e a tabela. O que ainda não foi baixado aparece com o nome de quem mandou.

**Os convites esperam no Papo.** Entram na fila na virada da semana, depois do resumo, e não abrem tela. Quem recusa continua com o link na conversa e pode baixar outro dia. É uma mensagem de jogo por semana, dentro do limite de três pessoais.

**Depende do Papo da rodada 7.** Essa fila ainda não existe no jogo. Até ela existir, nada disto entra: chamar os convites na virada abriria conversa por cima da transição, e usar o campo de resposta pendente do chat atual apagaria a resposta de alguém. A fila guarda só o nome do convite, uma vez por rota e semana, e o texto roda quando a mensagem é aberta.

| Jogo | Quando | Quem | Por que essa pessoa | Onde entra |
|---|---|---|---|---|
| Cabe Mais Um | Fim da semana 3 | Rafa, nas três rotas | Mora com você e com a pia | Como na rodada 8: `scene_13_retorno_casa_sem3.rpy:75`, `st_12_casa_sem3.rpy:86`, `co_12_casa_sem3.rpy:87` |
| Frescobol | Início da semana 4 | Lucas (Saúde) | Vive chamando alguém para testar alguma coisa | `script.rpy:32` |
| | | Vinícius (Startup) | É de Campinas e joga frescobol no ônibus | `story/rota_startup/rota_startup.rpy:33` |
| | | Kauã (Corporativo) | Jogou com o Jorge e não esqueceu | `story/rota_corporativo/rota_corporativo.rpy:34` |
| Xô, Pombo! | Início da semana 5 | Joseph (Saúde) | Cozinha, e não larga pão no fogo | `script.rpy:38` |
| | | Bia (Startup) | A república dela virou guerra | `story/rota_startup/rota_startup.rpy:40` |
| | | Edson (Corporativo) | Roda sem sinal | `story/rota_corporativo/rota_corporativo.rpy:41` |

As seis linhas são as de `agenda_entrar_semana(4)` e `agenda_entrar_semana(5)`. O convite entra logo depois.

**Davi não apresenta o do pombo.** Na semana 5 ele está de luto pelas medalhas (`story/intermissoes/startup/s05.rpy:129`).

### Os convites

São texto escrito. Escolher baixar liga o jogo; as outras respostas só mudam a conversa.

```renpy
# Frescobol. Semana 4, Saúde.
label frescobol_convite_saude:
    developer_ai "(mensagem) e aí, bora de frescobol? no celular, calma 😅"
    developer_ai "(mensagem) é de dupla, a bola não pode cair. chamei o [NOME_DEVELOPER_MANAGEMENT] e ele perguntou q horas"
    menu (tipo="conversa"):
        "Bora":
            $ jogos_tem.add("frescobol")
            developer_ai "(mensagem) aí sim! se eu mandar longe, foi sem querer"
        "Hoje não":
            developer_ai "(mensagem) blz! o link fica aí. vou insistir com ele"
    return

# Frescobol. Semana 4, Startup.
label frescobol_convite_startup:
    st_ceo "(mensagem) Meu, preciso de uma dupla. É frescobol, no celular"
    st_ceo "(mensagem) Sou de Campinas, meu, não tem praia. Jogo no ônibus mesmo. Já tentei com a [NOME_ST_MENTORA] e a gente fez três trocas. Três!"
    menu (tipo="conversa"):
        "Eu jogo com você":
            $ jogos_tem.add("frescobol")
            st_ceo "(mensagem) Boa! Vou bater fraquinho. Se for forte, já peço desculpa"
        "Hoje não":
            st_ceo "(mensagem) Tranquilo! O link fica aí. Eu treino contra a parede"
    return

# Frescobol. Semana 4, Corporativo.
label frescobol_convite_corporativo:
    co_dev "(mensagem) fala. preciso de alguém pra testar uma parada"
    co_dev "(mensagem) é frescobol. joguei com o [NOME_CO_LEGADO], ele segura o celular com as duas mãos e conta em voz alta"
    co_dev "(mensagem) fizemos 14. perdi pq fiquei ouvindo ele contar"
    menu (tipo="conversa"):
        "Manda":
            $ jogos_tem.add("frescobol")
            co_dev "(mensagem) boa. eu bato rápido. se ficar ruim me fala kkk"
        "Depois eu vejo":
            co_dev "(mensagem) de boa, o link tá aí"
    return

# Xô, Pombo!. Semana 5, Saúde.
label pombo_convite_saude:
    developer_coding "(mensagem) Fiz uma besteira. Baixei um jogo de pombo."
    developer_coding "(mensagem) Tem um pão na chapa, eles descem para pegar e você espanta com água. Eu não consigo largar pão no fogo. Nem de mentira."
    menu (tipo="conversa"):
        "Manda o link":
            $ jogos_tem.add("pombo")
            developer_coding "(mensagem) Tá aí. Molha primeiro o que abrir a asa."
        "Eu ia torcer para o pombo":
            developer_coding "(mensagem) Blz, vou fingir que não li. O link tá aí mesmo assim."
    return

# Xô, Pombo!. Semana 5, Startup.
label pombo_convite_startup:
    st_estudante "(mensagem) Égua, olha esse jogo. É pombo querendo roubar pão na chapa 😂"
    st_estudante "(mensagem) Lá em casa virou guerra. E tem um apelido no topo que ninguém assume"
    menu (tipo="conversa"):
        "Quero ver isso":
            $ jogos_tem.add("pombo")
            st_estudante "(mensagem) Vai! E se descobrir quem é, me conta"
        "Estou sem tempo":
            st_estudante "(mensagem) Eu também! Tenho sessenta calouros na monitoria e tô aqui molhando pombo"
    return

# Xô, Pombo!. Semana 5, Corporativo.
label pombo_convite_corporativo:
    co_solicitante "(mensagem) Fala! Achei um jogo que roda sem sinal. Isso é raro"
    co_solicitante "(mensagem) É pombo atrás de pão na chapa. Meu número só sobe quando eu chego na cidade. Se aparecer do nada, fui eu"
    menu (tipo="conversa"):
        "Baixar":
            $ jogos_tem.add("pombo")
            co_solicitante "(mensagem) Boa. Só não molha o pão"
        "E você joga dirigindo?":
            co_solicitante "(mensagem) Eu paro, né? Sombra, café e pombo. O link tá aí"
    return
```

De onde vem cada coisa: o papel de pão da Bia está em `data/chat_roteiros.rpy:30`, os sessenta calouros em `story/intermissoes/startup/s05.rpy:218`, e a estrada sem sinal do Edson em `data/friends_data.rpy:232`.

---

## 2. Os recordes dos outros

**Como a tabela funciona.** Mostra quem está nos seus contatos e tem o jogo. Cada um escolheu o nome que aparece. Quase todos usam o próprio, e alguém em cada rota usa um apelido. Quem você ainda não conhece não aparece, e ninguém comenta a falta. Use o filtro da grade de contatos (`scripts/mechanics/contacts_screen.rpy:113`), porque `chat_contatos_ordem()` devolve a rota inteira, até quem você ainda não adicionou. Quatro linhas seguem outra regra: Rafa aparece com o convite, Léo com o segredo revelado, a dupla do Otávio com o contato dele, e o Pingo com o do Bento.

Cada linha tem nome, número e a última vez que a pessoa jogou. **Não há posição escrita, seta de subiu ou desceu, nem aviso de que passaram você.**

### As cinco que ficaram

**1. O 720 troca de dono.** A tabela começa com “Rafa, 720”. Quando você descobre o segredo, jogando ou só olhando, ela muda sozinha para “Léo, 720” e “Rafa, 510”. Se você passar de 720, o Léo volta uma única vez, na semana 7, com o seu recorde mais 10. O teto é 1500. O número é fixado uma vez só. Se você passar de novo, acabou, ele não volta. Com 1275, o Léo faz 1285.

**2. As duplas do Frescobol.** Lá o recorde é de um par. A tabela mostra quem anda jogando com quem:

- *Michelle e Nathalia* discordam sobre os avisos do sistema (`story/act2_levantamento/scene_6_entrevista_stakeholders.rpy:83`). Combinaram jogar sem tocar no assunto. Começam em 6 trocas sem cair e acabam em 50.
- *Rosângela e Edson* passam o projeto cobrando chamado um do outro. Ficam em 9 por duas semanas e chegam a 42.
- *Otávio e a filha* só mudam de número na sexta, que é quando ela liga (`story/intermissoes/startup/s04.rpy:124`).
- *Vinícius e Tainá* começam em 3. Ele bate forte e pede desculpa.
- *Kauã e Jorge* começam em 14.
- *Lucas e Robert* só entram na semana 5, porque o Robert marcou horário.

**3. O apelido que ninguém assume.** No topo do Xô, Pombo!, um por rota. A pista está numa conversa que o jogo já tem.

| Rota | Apelido | Quem é | Pista que já existe |
|---|---|---|---|
| Saúde | SOMBRA BOA | Seu Ivo | Ele chama a árvore da praça de “a da sombra boa” (`story/intermissoes/convivencia.rpy:488`) |
| Startup | NO DOBRO | Joana | “Nem o leitor no dobro salva” (`data/chat_roteiros.rpy:42`) |
| Corporativo | TIA NEIDE | Ingrid | Todo mundo acha que é o Jorge. A hora do recorde é sempre tarde da noite, e quem cuida do backup das dez no subsolo é ela (`story/intermissoes/corporativo/s07.rpy:238`) |

Descobrir não dá nada além da conversa. Depois dela, a linha passa a mostrar “Seu Ivo (SOMBRA BOA)”.

**4. Quem para numa semana ruim.** O número fica igual e a data envelhece. A tabela não explica.

- *Davi, semana 5.* As medalhas foram cortadas. Ele volta na 6.
- *Nathalia, semana 6.* Está escrevendo resumos à mão até tarde (`story/act5_implementacao/scene_17b_resumos_ia.rpy:90`), e o par com a Michelle para em 21.
- *Kauã, semana 7.* Véspera da janela. Ele roda o teste de noite porque dorme melhor (`story/intermissoes/corporativo/s07.rpy:57`).

**5. O Pingo.** Para quem conhece o Bento, a tabela do pombo tem “Pingo, 10”. O Bento deixou o celular no banco e o cachorro abriu uma rodada com a pata. Molhou um pombo sem querer, que vale 10, e não sobrou pão nenhum. Ele não confia em pombo (`story/favores/20_plaquinha.rpy:223`). Fica em 10 até o fim.

**No topo do Cabe Mais Um** também está alguém inesperado, que em algum momento passa os 1275 do dono: Sônia, que passa o dia empilhando ficha, na semana 7; Rayane, que arruma bolsa de entrega, na 7; e Edson, que joga sem sinal e pula de 430 para 1310 na 6, quando volta para a cidade. O Robert fica em 0 até a semana 8, quando faz 30.

### As que caíram

| Ideia | Por que caiu |
|---|---|
| Recorde antigo do irmão do Seu Ivo | Usa um luto como enfeite de placar |
| Vó Lúcia com 10 pontos | A piada seria a idade dela |
| Liga da semana, com quem sobe e quem cai | Vira cobrança para voltar todo dia |
| Troféu desenhado pela Joice | É prêmio, e põe a Joice no centro |
| Recorde somado da república | Ninguém aparece ali, só um número |
| Kauã muda o placar para 9999 e a Ingrid investiga | Repete a lição de auditoria que a rota já dá |
| Recorde mundial falso que o Mateus desmonta | Vira aula de segurança |
| Todos param de jogar na semana do lançamento | Tira a graça de cada um parar por um motivo seu |
| Desafio com prazo mandado por um colega | Contraria a regra de que nada vence |
| Um recorde só, igual nas três rotas | Quem joga outra rota já saberia o segredo |
| O horário do recorde como mistério próprio | Funcionou melhor como pista da Ingrid |

---

## 3. Os assuntos nas conversas

São dez, um por pessoa. Todos entram dentro de uma conversa que você já escolheu ter, menos o do Davi, que é mensagem. Nenhum mexe em amizade.

| # | Rota | Quem | Quando | Antes de qual linha | Condição |
|---|---|---|---|---|---|
| 1 | Saúde | Mateus | Semana 5 | `story/intermissoes/saude/comum.rpy:64` | Semana 5 e ainda não ouviu |
| 2 | Saúde | Seu Ivo | Semanas 5 a 8 | `story/intermissoes/convivencia.rpy:497` | Semana 5 em diante |
| 3 | Saúde | Michelle | Semana 7 | `story/intermissoes/saude/s07.rpy:165` | Nenhuma |
| 4 | Startup | Davi | Virada para a semana 6 | `story/rota_startup/rota_startup.rpy:44` | Nenhuma |
| 5 | Startup | Joana | Semanas 5 a 8 | `story/intermissoes/convivencia.rpy:525` | Semana 5 em diante |
| 6 | Startup | Otávio | Semana 7 | `story/intermissoes/startup/s07.rpy:39` | Nenhuma |
| 7 | Corporativo | Jorge | Semana 6 | `story/intermissoes/corporativo/s06.rpy:227` | Nenhuma |
| 8 | Corporativo | Ingrid | Semana 7 | `story/intermissoes/corporativo/s07.rpy:251` | Nenhuma |
| 9 | Corporativo | Edson | Semana 7 | `story/intermissoes/corporativo/s07.rpy:179` | Nenhuma |
| 10 | Todas | Rafa | Semana 7 | Cozinha (`favor_republica_cozinha`, `data/favores_mundo.rpy:114`) | Uma vez |

Todos entram fora de qualquer `if` da cena. “Nenhuma” quer dizer que vale também para quem nunca baixou o jogo.

Os encontros com Seu Ivo e Joana podem acontecer já na semana 4 (`data/convivencia.rpy:57`), antes de o jogo existir. Nesse caso, o assunto chega como mensagem, da semana 5 em diante e só para quem já teve o encontro. A versão escrita é outra, porque ali você não vê o banco nem o telefone da pessoa. Ela não dá amizade e usa a mesma marca da conversa presencial, então só uma das duas acontece. `_CHAT_OPCIONAIS` do jeito que está hoje não serve: não olha a semana e dá ponto ao concluir.

| Quem | Mensagem | Você | Resposta |
|---|---|---|---|
| Seu Ivo | "Bom dia. Baixei um jogo de pombo. Pus o nome da árvore, SOMBRA BOA." | "Então era o senhor no primeiro lugar!" | "Era. Ninguém perguntou, eu também não falei." |
| Joana | "me contaram que tem gente procurando truque no jogo do pombo" | "NO DOBRO é você?" | "quem mais ia ouvir pombo no dobro da velocidade?" |

```renpy
# 1. Mateus, semana 5, na praça.
label jogos_papo_mateus:
    developer_security "Baixei aquele jogo da louça. A primeira coisa que ele pede é a sua agenda. Pra empilhar prato!"
    menu (tipo="conversa"):
        "Acho que eu aceitei sem ler":
            developer_security "Quase todo mundo aceita. Por isso a lista vem cheia."
        "E você jogou mesmo assim?":
            developer_security "Joguei. Ele funciona sem a agenda. Só não gosta."
    "{i}Ele tira um papel dobrado da carteira. Está escrito 810, com a data e a hora.{/i}"
    developer_security "Meu recorde. Não aparece em lista nenhuma, então eu anotei."
    return

# 2. Seu Ivo, no banco da praça.
label jogos_papo_ivo:
    "{i}O celular dele acende no banco. Na tela tem um pão, uma fila de pombos e um nome: SOMBRA BOA.{/i}"
    menu (tipo="conversa"):
        "SOMBRA BOA é o senhor?":
            saude_npc_ivo "Sou eu. Não contei pra ninguém porque ninguém perguntou."
        "O senhor não gosta de pombo?":
            saude_npc_ivo "Gosto. Com esses daqui eu me dou bem. É só no telefone que a gente briga."
    if jogos_recorde.get("pombo", 0) > jogos_ponto_de("saude_npc_ivo", "pombo"):
        saude_npc_ivo "Ih, você passou de mim. Vi ontem, sentado aqui."
    else:
        saude_npc_ivo "Pus esse nome por causa da árvore. Achei que ninguém ia juntar uma coisa com a outra."
    $ jogos_segredo = True
    "{i}Um pombo de verdade pousa perto do sapato dele. Seu Ivo encolhe o pé para dar passagem.{/i}"
    return

# 3. Dra. Michelle, semana 7, no ambulatório.
label jogos_papo_michelle:
    doutora_1 "Ah, e trinta e quatro trocas sem cair. É o nosso recorde no frescobol do celular, meu e da [NOME_DOUTORA_2]."
    doutora_1 "Semana passada ela não jogou. Estava escrevendo resumo à mão até tarde, e eu não chamei."
    menu (tipo="conversa"):
        "Quem das duas erra primeiro?":
            doutora_1 "Eu. Ela corre atrás até da bola que eu mandei errado."
        "Vocês conversam enquanto jogam?":
            doutora_1 "Conversamos. Só não vale falar dos avisos do sistema. Foi o que a gente combinou."
    doutora_1 "Ela quer chegar a cinquenta. Eu disse que cinquenta é muito, e ela já marcou para quinta."
    return

# 4. Davi, mensagem na virada para a semana 6.
label jogos_papo_davi:
    st_mobile "(mensagem) fala! abri o joguinho da louça agora, primeira vez na semana"
    st_mobile "(mensagem) sabia q brilha quando a tampa acha o pote? fiquei olhando o brilho e caiu tudo"
    menu (tipo="conversa"):
        "Brilho, é?":
            st_mobile "(mensagem) é q eu desenhei um pão de queijo dourado pra gente. com brilho. ficou pra depois da 1.0"
            st_mobile "(mensagem) tá guardado. ninguém mexe naquela pasta"
        "Quanto você fez?":
            st_mobile "(mensagem) nessa? 140. até o Tijolo joga melhor, e ele é o celular mais velho da mesa"
    st_mobile "(mensagem) vou jogar mais uma, só pra não dormir com 140"
    return

# 5. Joana, no café da esquina.
label jogos_papo_joana:
    "{i}Do celular dela sai uma voz muito rápida: ‘Pombo, coluna três. Pombo, coluna quatro. Pão inteiro.’{/i}"
    st_npc_joana "É jogo. O capítulo pode esperar, que eu tô quase no meu recorde."
    menu (tipo="conversa"):
        "Pera. NO DOBRO é você?" if "pombo" in jogos_tem:
            st_npc_joana "Ué. Quem mais ia ouvir pombo no dobro da velocidade?"
        "Você entende o que ele fala?":
            st_npc_joana "Entendo. No começo eu ouvia devagar, igual vocês."
        "Dá para jogar só de ouvido?":
            st_npc_joana "No modo sem pressa dá. Ele fala a coluna, eu molho. Nem tiro o celular da bolsa."
    $ jogos_segredo = True
    st_npc_joana "A Rayane jura que tem truque. Deixa ela procurar."
    return

# 6. Otávio, almoço da semana 7.
label jogos_papo_otavio:
    st_techlead "Minha filha me pôs num jogo de frescobol. Sexta a gente ficou quarenta minutos no telefone, e metade foi ela rindo de mim."
    menu (tipo="conversa"):
        "Quem erra mais?":
            st_techlead "Eu. Ela diz que eu olho pra bola como quem lê log."
        "Ela joga bem?":
            st_techlead "Muito melhor do que eu. Aí ela me espera e finge que não tá esperando."
    st_techlead "Antes era só o manjericão e tchau. Agora ela fica, a gente joga."
    return

# 7. Jorge, semana 6, na sala do arquivo.
label jogos_papo_jorge:
    co_legado "Me explica uma coisa. O [NOME_CO_DEV] veio me dar parabéns por um jogo de pombo. Diz que a TIA NEIDE está em primeiro."
    co_legado "Eu jogo com o meu nome. Estou com quinhentos e vinte, e não tenho vergonha."
    menu (tipo="conversa"):
        "Todo mundo acha que é você":
            co_legado "Eu sei. Alguém pegou o nome da minha máquina. E está usando bem, o que é pior."
        "Será que não é a própria?":
            co_legado "A máquina? Ligada a noite toda ela fica. Só não tem dedo, né?"
    co_legado "O último recorde foi às onze e dez da noite. Às onze e dez eu já dormi e já acordei uma vez."
    return

# 8. Ingrid, semana 7, na sala de servidores.
label jogos_papo_ingrid:
    "{i}O celular dela acende ao lado do teclado. Um pão na chapa, nenhum pombo e um nome no alto: TIA NEIDE.{/i}"
    co_qualidade "Você não viu isso."
    menu (tipo="conversa"):
        "Vi, e o Jorge está levando a fama":
            co_qualidade "Eu sei. Ele veio me perguntar quem era. Eu disse que ia apurar."
        "Por que esse apelido?":
            co_qualidade "Porque eu só jogo aqui embaixo, ao lado dela, enquanto a cópia termina."
    $ jogos_segredo = True
    co_qualidade "Mas pode conferir o pão. Nenhum pombo encostou nele. Nenhum."
    return

# 9. Edson, semana 7, no refeitório.
label jogos_papo_edson:
    co_solicitante "Ah, e eu e a [NOME_CO_SUPERVISORA] fizemos trinta e uma trocas no frescobol do celular. Sem deixar cair!"
    menu (tipo="conversa"):
        "Vocês dois? Jogando?":
            co_solicitante "Pois é. Eu só ligava pra cobrar chamado. Agora ela atende e pergunta se eu tô com sinal."
        "Quem chamou quem?":
            co_solicitante "Ela. Mandou o convite no meio de uma cobrança minha. Achei que era pra eu calar a boca."
    co_solicitante "A gente passou duas semanas parado em nove. Eu mandava a bola e o sinal sumia."
    return

# 10. Rafa, semana 7, na cozinha.
label jogos_papo_rafa:
    $ jogos_fixar_revanche()
    if not louca_sabe_leo:
        npc_roommate "Vou te contar, mas não espalha. O 720 é do Léo, meu primo. O meu é 510."
        $ louca_sabe_leo = True
    if jogos_recorde.get("louca", 0) >= 1500 or (leo_revanche and jogos_recorde["louca"] > leo_revanche):
        npc_roommate "O Léo viu seu número e foi lavar louça de verdade. Minha tia mandou foto."
        menu (tipo="conversa"):
            "Ele desistiu?":
                npc_roommate "Ele falou que se aposentou. Ele tem duas panelas pra lavar ainda."
            "Manda um abraço para ele":
                npc_roommate "Mando. Vai doer mais."
    elif leo_revanche:
        npc_roommate "O Léo voltou. Fez [leo_revanche]. Passou você por pouquinho."
        npc_roommate "Ele não escreveu nada. Só mandou a foto, com o dedão em cima do seu nome."
        menu (tipo="conversa"):
            "Eu passo ele hoje":
                npc_roommate "Ele tá esperando isso. Tá com o celular na tomada desde o almoço."
            "Deixa ele ganhar essa":
                npc_roommate "Posso contar que você deixou? Não, né? Aí ele não dorme."
            "E você, quanto fez?":
                npc_roommate "Hoje, quatrocentos e trinta. Caiu um copo de verdade no meio. Não valeu."
    else:
        npc_roommate "Ele ligou pra saber se alguém já tinha passado dele. Eu falei que tá quase."
        menu (tipo="conversa"):
            "Quase quem?":
                npc_roommate "Eu, pô. Faltam duzentos e dez pontos. É quase."
            "Podia ter falado que ninguém chegou perto":
                npc_roommate "Aí ele para de ligar."
    return
```

**O que cada pessoa sabe.** Michelle sabe dos resumos porque a Nathalia trabalha com ela e já falou com a encarregada (`story/act5_implementacao/scene_17b_resumos_ia.rpy:89`). Jorge não sabe que é a Ingrid, e ninguém conta. A Bia continua sem saber que é a Joana. O Rafa conhece o seu número porque está na mesma tabela.

`jogos_fixar_revanche()` roda na virada para a semana 7 e de novo no começo deste assunto. Só age se o recorde estiver entre 721 e 1499 e `leo_revanche` ainda for `None`: grava `min(recorde + 10, 1500)` e nunca mais muda. A linha do Léo só aparece na tabela depois do segredo, então o número novo nunca surge no nome do Rafa.

---

## 4. O que o jogo dá e o que não dá

| Dá | Não dá |
|---|---|
| Assunto: ver quem joga e com quem | Amizade, registro, conquista ou nota |
| Seu número na tabela, em qualquer modo | Cena que só abre com pontuação alta |
| Louça azul e dourada, da rodada 8 | Aviso de que alguém passou você |

**Quem não joga** recebe os mesmos convites, tem as dez conversas e vê o mesmo fim. Muda uma ou outra resposta. O segredo do 720 aparece olhando o Rafa ou no assunto 10. O apelido aparece na tela da própria pessoa.

**Sem pressa** entra na mesma tabela, sem marca. A melhor jogadora de pombo da Startup joga assim. Para isso, o Sem pressa do Xô, Pombo! precisa falar a coluna e dizer se o pão está inteiro. **Isso precisa chegar a quem está fazendo o protótipo:** a regra `preve` já sabe onde a água vai cair, falta dizer em voz. Se não couber, a Joana passa para o Cabe Mais Um, que já fala a peça e o lado.

**No trabalho, gasta a pausa.** A capa avisa: “Uma rodada usa a sua pausa”. Jogar substitui o descanso escolhido e cobra o mesmo tempo. Valem os descansos que já existem:

- Saúde: `story/intermissoes/saude/comum.rpy:704` e `:714`
- Startup: `story/intermissoes/startup/s01.rpy:35`, `:51` e `:69`
- Corporativo, da semana 4 em diante: `s04.rpy:201`, `s05.rpy:263`, `s06.rpy:317`, `s07.rpy:146` e `s08.rpy:131`, mais o refeitório e o Aterro nos mesmos arquivos

Fora do trabalho, à noite e em casa, não gasta nada. Se der para jogar de novo na mesma pausa, a regra perde o sentido: é uma rodada por pausa.

### Quem jogou com você comenta depois

Uma fala curta, uma vez, no encontro ou na mensagem seguinte com quem foi sua dupla no Frescobol. Sem número e sem ponto. Nasceu da leitura do Ravi (persona).

| Quem | Fala |
|---|---|
| Rafa | "Você viu que eu parei no meio pra atender a porta, né? Foi mal, a bola era minha." |
| Robert | "Ontem foi bom. Deixei marcado de novo, se você puder." |
| Lucas | "eu juro que aquela última eu ia pegar kkk" |
| Bia | "Ontem eu corri tanto atrás daquela bola que passei do ponto do ônibus!" |
| Vinícius | "Meu, desculpa aquela bolada de ontem. Eu me empolgo." |
| Ingrid | "Você manda sempre para o mesmo lado. Não estou reclamando." |
| Kauã | "foi mal, acelerei né? a Ingrid já tinha me falado" |

### No fim

No epílogo, o Rafa finalmente faz o número que passou o jogo dizendo que fazia. Entra em `story/epilogue/scene_epilogo_conquistas_final.rpy`, logo antes da chamada de `epilogo_quarto` e fora do `if` da ligação para a avó, que nem todo mundo vê. Vale para todo mundo.

```renpy
label jogos_fim_rafa:
    scene bg favor_republica_cozinha_noite
    show npc_roommate celular at planos_pessoa(1180, 1180, 0.76)
    with dissolve
    "{i}O escorredor está cheio. [NOME_NPC_ROOMMATE] vira a tela do celular para você.{/i}"
    npc_roommate "Setecentos e trinta. Olha a hora. Foi agora, e fui eu."
    if louca_sabe_leo:
        npc_roommate "Eu passei o seu estágio inteiro falando que fazia isso. Hoje eu fiz."
    else:
        npc_roommate "O outro era do meu primo, tá? Esse é meu."
    menu (tipo="conversa"):
        "Já contou para o Léo?":
            npc_roommate "Contei. Ele falou parabéns e perguntou se foi no modo sem pressa."
            npc_roommate "Foi. E daí?"
        "Faz de novo, que eu quero ver":
            "{i}Ele faz. Cai tudo na sexta peça, por causa de um copo.{/i}"
            npc_roommate "Tudo bem. A foto eu já tirei."
    hide npc_roommate
    with dissolve
    return
```

No quarto do epílogo o celular só abre o painel de recados (`scripts/mechanics/epilogo_vivo.rpy:377`). Falta pôr ali um atalho para os Joguinhos, e a tabela mostra “Rafa, 730”.

---

## 5. A tabela

Cada lista tem seis posições, das semanas 3 a 8. `null` é quem ainda não aparece. O número já vale desde o começo da semana.

**De onde vem a escala.** As regras dos dois jogos novos já estão em `prototipos/jogos9.js`. Rodei o simulador de `ferramentas/simula-jogos.js`, 300 partidas por linha, e usei as medianas. São robôs, não gente. Se a regra mudar, multiplique os números pela diferença da `boa`. As falas que dizem um número mudam junto: 3, 14, 9, 31, 34 e 50 no Frescobol, 520 no pombo, 810, 510 e 730 na louça.

**No Frescobol são dois números.** O protótipo soma pontos e também guarda a maior sequência sem cair. A tabela mostra os pontos e, embaixo, a sequência. As pessoas falam da sequência. No Sem pressa são 36 trocas e acabou, então ninguém passa de 36 ali, mas os pontos valem igual.

**Para o protótipo:** troque a constante provisória `RECORDES` pelas linhas da rota e da semana, em ordem de pontos.

```json
{
  "versao": 1,
  "semanas": [3, 4, 5, 6, 7, 8],
  "escala": {
    "louca": {"unidade": "pontos", "iniciante": 390, "razoavel": 605, "boa": 1090, "muito_boa": 1470, "sem_pressa_razoavel": 840, "simulada": true},
    "frescobol": {"unidade": "pontos", "iniciante": 443, "razoavel": 928, "boa": 1811, "sem_pressa_razoavel": 1362, "sequencia": {"iniciante": 12, "razoavel": 25, "boa": 57}, "simulada": true},
    "pombo": {"unidade": "pontos", "so_apertando": 585, "iniciante": 901, "razoavel": 1125, "boa": 1825, "sem_pressa_razoavel": 1535, "simulada": true}
  },
  "jogos": {
    "louca": {
      "todas": [
        {"quem": ["npc_roommate"], "mostra": "Rafa", "pontos": [720, 720, 720, 720, 720, 720], "sabendo_do_leo": [510, 510, 510, 510, 510, 510], "epilogo": 730},
        {"quem": ["leo"], "mostra": "Léo", "exige": "louca_sabe_leo", "pontos": [720, 720, 720, 720, 720, 720], "revanche": {"semana": 7, "soma": 10, "teto": 1500}}
      ],
      "saude": [
        {"quem": ["developer_test"], "mostra": "César", "pontos": [null, 640, 980, 980, 1010, 1050]},
        {"quem": ["saude_npc_recepcao"], "mostra": "Sônia", "pontos": [null, 760, 1120, 1240, 1310, 1340]},
        {"quem": ["developer_management"], "mostra": "Robert", "pontos": [null, 0, 0, 0, 0, 30]}
      ],
      "startup": [
        {"quem": ["st_mobile"], "mostra": "Davi", "pontos": [null, 890, 890, 1010, 1010, 1160], "parou": [5]},
        {"quem": ["st_npc_rayane"], "mostra": "Rayane", "pontos": [null, 820, 1090, 1180, 1290, 1340]},
        {"quem": ["st_qualidade"], "mostra": "Lorena", "pontos": [null, 310, 420, 480, 520, 560]}
      ],
      "corporativo": [
        {"quem": ["co_dev"], "mostra": "Kauã", "pontos": [null, null, 870, 1040, 1040, 1100], "parou": [7]},
        {"quem": ["co_solicitante"], "mostra": "Edson", "pontos": [null, 430, 430, 1310, 1310, 1340]},
        {"quem": ["co_supervisora"], "mostra": "Rosângela", "pontos": [null, null, 350, 350, 350, 610]}
      ]
    },
    "frescobol": {
      "todas": [],
      "saude": [
        {"quem": ["doutora_1", "doutora_2"], "mostra": "Michelle e Nathalia", "pontos": [null, 260, 720, 720, 1080, 1620], "seguidas": [null, 6, 21, 21, 34, 50], "parou": [6]},
        {"quem": ["developer_ai", "developer_management"], "mostra": "Lucas e Robert", "pontos": [null, null, 230, 410, 410, 520], "seguidas": [null, null, 5, 11, 11, 15]}
      ],
      "startup": [
        {"quem": ["st_techlead", "filha_do_otavio"], "mostra": "Otávio e filha", "pontos": [null, 540, 760, 900, 960, 1240], "seguidas": [null, 16, 22, 27, 29, 38], "ultima_vez": "sexta"},
        {"quem": ["st_ceo", "st_mentora"], "mostra": "Vinícius e Tainá", "pontos": [null, 150, 300, 300, 690, 690], "seguidas": [null, 3, 7, 7, 20, 20]}
      ],
      "corporativo": [
        {"quem": ["co_supervisora", "co_solicitante"], "mostra": "Rosângela e Edson", "pontos": [null, 230, 360, 360, 1010, 1390], "seguidas": [null, 5, 9, 9, 31, 42]},
        {"quem": ["co_dev", "co_legado"], "mostra": "Kauã e Jorge", "pontos": [null, 480, 700, 880, 880, 1330], "seguidas": [null, 14, 20, 25, 25, 40], "parou": [7]}
      ]
    },
    "pombo": {
      "todas": [
        {"quem": ["pingo"], "mostra": "Pingo", "exige": "contato_favor_bento", "pontos": [null, null, 10, 10, 10, 10]}
      ],
      "saude": [
        {"quem": ["saude_npc_ivo"], "mostra": "SOMBRA BOA", "segredo": true, "pontos": [null, null, 1120, 1310, 1480, 1560], "ultima_vez": "de manhã"},
        {"quem": ["developer_coding"], "mostra": "Joseph", "pontos": [null, null, 1010, 1010, 1100, 1100]},
        {"quem": ["developer_ai"], "mostra": "Lucas", "pontos": [null, null, 760, 830, 830, 900]}
      ],
      "startup": [
        {"quem": ["st_npc_joana"], "mostra": "NO DOBRO", "segredo": true, "pontos": [null, null, 1390, 1535, 1680, 1800]},
        {"quem": ["st_estudante"], "mostra": "Bia", "pontos": [null, null, 880, 880, 960, 1190]},
        {"quem": ["st_techlead"], "mostra": "Otávio", "pontos": [null, null, 790, 790, 870, 870], "ultima_vez": "20h58"}
      ],
      "corporativo": [
        {"quem": ["co_qualidade"], "mostra": "TIA NEIDE", "segredo": true, "pontos": [null, null, 1480, 1760, 1760, 1760], "ultima_vez": "23h10"},
        {"quem": ["co_solicitante"], "mostra": "Edson", "pontos": [null, null, 920, 1130, 1130, 1180]},
        {"quem": ["co_legado"], "mostra": "Jorge", "pontos": [null, null, 430, 520, 520, 560]}
      ]
    }
  },
  "parceiros": {
    "todas": [{"quem": "npc_roommate", "jeito": "lia", "como": "conversa no meio da rodada"}],
    "saude": [
      {"quem": "developer_management", "jeito": "lia", "como": "bate sempre igual"},
      {"quem": "developer_ai", "jeito": "guto", "como": "inventa efeito e ri"}
    ],
    "startup": [
      {"quem": "st_estudante", "jeito": "guto", "como": "corre atrás de tudo"},
      {"quem": "st_ceo", "jeito": "danilo", "como": "bate forte e pede desculpa"}
    ],
    "corporativo": [
      {"quem": "co_qualidade", "jeito": "lia", "como": "devolve no mesmo lugar"},
      {"quem": "co_dev", "jeito": "danilo", "como": "acelera sem perceber"}
    ],
    "quando_conhecer": [
      {"quem": "favor_lia", "jeito": "lia"},
      {"quem": "favor_guto", "jeito": "guto"},
      {"quem": "copa_danilo", "jeito": "danilo"}
    ]
  }
}
```

- **`parou`** só afeta a última vez que a pessoa jogou. O número já está repetido na lista.
- **`segredo`** mostra o apelido até `jogos_segredo` virar verdadeiro. Depois mostra os dois nomes.
- **Você** entra na mesma lista. No Frescobol, a linha é “Você e Lucas”, com o melhor número de cada dupla sua.
- **Parceiros:** o protótipo tem três jeitos de jogar, com os nomes de Lia, Guto e Danilo. Os três só são conhecidos por quem fez certos favores. Por isso `jeito` reaproveita as regras e muda quem está do outro lado: Rafa e mais dois por rota. Lia, Guto e Danilo entram na lista quando você já conhece.

---

## 6. Para implementar

### O que fica salvo

| Nome | O que é |
|---|---|
| `jogos_tem` | Conjunto: `louca`, `frescobol`, `pombo` |
| `jogos_recorde` | Seu melhor número por jogo. No Frescobol, a chave é a pessoa, `frescobol:developer_ai`, e guarda pontos e sequência |
| `jogos_conversas` | Quais das dez já aconteceram |
| `jogos_segredo` | Se você já sabe de quem é o apelido |
| `leo_revanche` | O número do Léo na semana 7, ou `None` |

Cinco nomes. Continuam `louca_sabe_leo`, `louca_rodadas` e `louca_altura`, da rodada 8. Os números dos outros não são salvos: saem da tabela, da semana e da rota. `jogos_ponto_de(quem, jogo)` lê a tabela e devolve 0 para quem não está nela.

### O que muda na rodada 8

- `louca_instalado`, `louca_recorde` e `louca_conversas` passam a ser `jogos_tem`, `jogos_recorde` e `jogos_conversas`.
- O comentário do Davi sobre a peça que amassa sai da semana 5, por causa do luto, e vai para a 6. Os de César e Kauã ficam.
- O ícone deixa de ter o nome do jogo e passa a ser Joguinhos.
- O áudio do Léo, no nível 5, continua na semana 6. A revanche vem depois, na 7.

### Riscos

- **Números falados.** Se a escala mudar e a fala não, a pessoa diz uma coisa e a tabela mostra outra. Um teste pode comparar os dois.
- **Tabela vazia.** Na semana 4 da Startup, quem não conheceu a Rayane vê só Davi e Lorena, além do Rafa. Continua funcionando, mas é o mínimo.
- **Dona Neide e Tia Neide.** Há também a dona Neide da limpeza, que deu nome ao servidor (`story/intermissoes/corporativo/mentoria.rpy:25`). As falas daqui sempre dizem “máquina” ou mostram o rack por perto.
- **A cozinha na semana 7** pode ter várias conversas do Rafa acumuladas. A nova vem primeiro.
- **Acréscimo no fim de cena boa.** Seu Ivo e Joana ganham quatro ou cinco linhas depois de um fecho que já funciona. Vale ler em voz alta antes de juntar.

### Fatos novos para você aprovar

1. Seu Ivo joga Xô, Pombo! como SOMBRA BOA, e gosta dos pombos de verdade.
2. Joana joga de ouvido, com a voz acelerada, como NO DOBRO.
3. Ingrid fica até tarde no subsolo em alguns dias, joga enquanto espera a cópia, como TIA NEIDE, e não conta ao Jorge.
4. Michelle e Nathalia jogam Frescobol pelo celular e combinaram não falar dos avisos enquanto jogam.
5. Rosângela e Edson jogam juntos, e o convite partiu dela.
6. A filha do Otávio joga com ele na ligação de sexta.
7. O Mateus joga sem dar acesso à agenda e guarda o recorde num papel.
8. O Léo volta uma vez para passar você. A tia do Rafa manda foto dele lavando louça.
9. O Rafa faz 730 no epílogo, no modo sem pressa.
10. Quem apresenta e quem aparece na tabela: Lucas, Vinícius, Kauã, Joseph, Bia, Edson, Sônia, Rayane, César, Lorena, Robert, Tainá e o Pingo.

### O que não foi testado

Nada foi jogado. Só rodei o simulador das regras, sem abrir tela nem o Ren'Py. As falas não foram ouvidas em voz.

### Dúvidas para você

1. **O Léo sempre volta 10 pontos acima de você, até 1500.** É provocação de primo, mas quem percebe a conta vê que é combinado. Pode ser assim, ou prefere um número fixo?
2. **No Corporativo, o Jorge nunca descobre que é a Ingrid.** Fica só entre você e ela. Deixo assim, ou ele descobre na semana 8?
3. **A tabela mostra quem está nos seus contatos.** É isso que permite a fala do Mateus sobre a agenda. Tudo bem o joguinho ter esse defeito de propósito?
