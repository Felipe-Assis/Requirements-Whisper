# Ligações ao longo da história

Rodada 8. Tudo aqui é proposta: nada foi mexido em `game/`. A prévia está em `prototipos/ligacoes8.js`.

Uma pessoa recebe **cinco ligações novas** por partida: a Vó, o Rafa e três da rota dela. Somadas às que o jogo já tem, dá mais ou menos uma por semana a partir da terceira. Cada uma existe porque naquela hora uma mensagem não serviria.

## 1. O catálogo

| Semana | Quem | Quando | Que tipo de ligação é | Rota |
| --- | --- | --- | --- | --- |
| 3 | Vó | domingo, 10h05 | já aprovada, com texto novo (seção 5) | todas |
| 4 | Lorena | sexta, 17h50 | curtíssima, com música alta | Startup |
| 4 | Heitor | sexta à noite | a mais curta do jogo | Saúde |
| 4 | Jorge | sexta, 21h | discou sem querer, do bolso | Corporativo |
| 5 | Rafa | domingo, 19h | pede um favor, de um número desconhecido | todas |
| 6 | Davi | sábado, 7h20 | hora ruim, cai no meio, e **você liga de volta** | Startup |
| 6 | César | domingo, 19h | trote de trabalho | Saúde |
| 7 | Vinícius | domingo, 20h30 | ligou errado, achando que era a mãe | Startup |
| 7 | Sônia | no jantar do risoto | **você liga**, no viva-voz | Saúde |
| 7 | Edson | quinta, 11h50 | lugar ruim, no saguão em silêncio | Corporativo |
| 8 | Ingrid | quinta, 22h40 | o certo é não atender | Corporativo |

Nenhuma dá ponto, amizade, registro ou conquista. Nenhuma muda o final. Nenhuma ensina matéria.

As que o jogo já tem continuam como estão: Joice na Saúde e na Startup (`story/joice_celular.rpy`), o convite da Joice (`favores/22_um_convite.rpy`), a Dra. Michelle na semana 8, Jorge e Edson em `co_16b`, a linha aberta da Rosângela em `co_18` e a mãe do Vinícius em `intermissoes/startup/s05.rpy`.

### As comuns

**Rafa, semana 5.** Fim de semana, depois de "O aviso". Entra em `story/momentos_curtos.rpy:30-31`, depois de `call momento_o_aviso`.
- *Por que ligação:* ele saiu sem chave e sem celular. Está com o telefone da padaria e não tem como escrever.
- *O que ele sabe:* que o golpe da semana 2 começou com "troquei de número". Por isso ele mesmo se enrola ao se apresentar.
- *O que você responde:* pede uma prova, olha pela janela ou desce logo. As três resolvem. Quem olha pela janela confere por outro caminho, que foi o que o Rafa fez com o Léo.
- *Se não atender:* ele sobe com a vizinha vinte minutos depois.
- *O que volta:* o número da padaria fica em Chamadas recentes com o nome "Padaria (Rafa)".

**Vó, semana 3.** Seção 5.

### Startup

**Lorena, semana 4.** Antes de `call st_14_comemoracao` (`rota_startup.rpy:38`).
- *Por que ligação:* ela está no terraço com as mãos ocupadas e a pizza chega logo.
- *O que ela sabe:* que você ainda está lá embaixo. Não ouve quase nada do que você diz.
- *Se não atender:* ela reclama do guaraná quente quando você sobe. Uma fala só.
- *O que volta:* o balde de gelo aparece na opção do guaraná, em `st_14_comemoracao.rpy:56`.

**Davi, semana 6.** Depois de `call im_ponto_parada(6)` (`rota_startup.rpy:45`), antes do domingo.
- *Por que ligação:* ele quer contar ao vivo o que acontece com o gasto no túnel. O túnel derruba a ligação na melhor parte.
- *O que ele sabe:* que a duplicação foi corrigida. Não sabe do erro no total, que a Lorena só acha na semana 7.
- *O que você faz:* liga de volta ou vira para o lado e dorme.
- *Se não atender:* mensagem às 7h26, "era nada não".
- *O que volta:* o defeito do total em `st_17_testes_seguranca.rpy:212`. Davi manda mensagem admitindo que viu no sábado e culpou o túnel.

**Vinícius, semana 7.** Depois de `call im_ponto_parada(7)` (`rota_startup.rpy:48`), antes da segunda de `st_18`.
- *Por que ligação:* é engano. Ele ia ligar para a mãe.
- *O que ele sabe:* que o demo day é na quinta. Não sabe com quem está falando.
- *O que você responde:* avisa logo ou deixa ele falar. Depois, conta ou não quanto ouviu.
- *Se não atender:* "Áudio apagado" e "ignora, era pra minha mãe".
- *O que volta:* o demo day. A mãe foi, sentou na frente e levou comida.

### Saúde

**Heitor, semana 4.** Em `scene_15_aniversario_surpresa.rpy:182`, logo depois de "Fecha o notebook ainda lembrando das risadas".
- *Por que ligação:* ele está ligando para todo mundo da festa, em ordem. Para ele é o caminho mais rápido.
- *Se não atender:* seu nome aparece na etiqueta do guarda-chuva com "não atendeu".
- *O que volta:* o guarda-chuva pendurado no escritório na semana 5, com a etiqueta.

**César, semana 6.** Depois de `im_ponto_parada` da semana 6 na rota da Saúde, no domingo.
- *Por que ligação:* ele quer ensaiar o paciente que vai usar para testar a ficha, e escolheu ensaiar em você.
- *O que ele sabe:* tudo, menos que o nome dele aparece na sua tela.
- *Se não atender:* duas mensagens, "era trote" e "um trote de trabalho".
- *O que volta:* a cena da ficha aprovada na rodada 7, em que ele diz "Fumo desde os quinze."

**Sônia, semana 7.** Troca a mensagem com foto em `encontros_semana7.rpy:123`.
- *Por que ligação:* o risoto está no fogo. A receita diz "Se der errado, me chama".
- *Quem sabe o quê:* Sônia não sabe quem é até a Joice falar.
- *Se não ligar:* a foto da panela continua como opção, com a resposta de hoje. As duas chegam na mesma cena.
- *Condição:* a mesma do encontro atual. Quem não aceitou o convite da Joice não vê.

### Corporativo

**Jorge, semana 4.** Em `co_14_comemoracao.rpy:161`, antes de `call screen contacts_screen`.
- *Por que ligação:* ninguém quis ligar. O telefone estava no bolso enquanto ele dava boa noite para a Tia Neide.
- *O que ele sabe:* que contou para a equipe que se aposenta em março. Não sabe que você está ouvindo.
- *O que você faz:* desliga, escuta mais um pouco ou chama "Jorge?". Nenhuma é a certa.
- *Se não atender:* fica uma chamada perdida, e na segunda ele jura que não ligou.
- *O que volta:* `co_15_gestao.rpy:169`, antes de `hide co_legado`.

**Edson, semana 7.** Em `co_17_testes_seguranca.rpy:320`, depois de `cam25_sai` e antes de `im_intermissao(7)`.
- *Por que ligação:* ele está na estrada e a mudança acabou de ser aprovada.
- *O que ele sabe:* que o CAB era hoje. Ainda não recebeu o aviso oficial.
- *Se não atender:* ele liga para a central, e a Neusa conta.
- *O que volta:* em `intermissoes/corporativo/s07.rpy`, à tarde, ele avisa a equipe dele: "Nada de me ligar."

**Ingrid, semana 8.** Antes de `call im_intermissao(8)` (`rota_corporativo.rpy:51`), na véspera da janela.
- *Por que ligação:* ela quer saber quem ainda está de pé. Uma mensagem não acusaria ninguém.
- *Se não atender:* é o que ela queria.
- *O que volta:* a primeira conversa com ela em `co_18`.

### O que ficou de fora

- **Joseph no fogão.** A Saúde já tem três cenas de risoto.
- **Guto, Tomás e o futebol.** Só fariam sentido para quem fez favores opcionais.
- **Pacientes ligando.** Eles não teriam o seu número.
- **Mais ligações da Joice.** Ela já tem duas por partida.

## 2. Os roteiros

Peças usadas por todos. Ficam num arquivo novo, `game/story/ligacoes.rpy`.

```renpy
default ligacoes = {}            # id da ligação: "atendida", "perdida" ou "devolvida"
default chamadas_recentes = []   # dicionários simples, a mais nova primeiro

init python:
    def ligacao_anotar(lid, cid, como, semana, hora):
        """Guarda o que aconteceu e atualiza Chamadas recentes. Repetir a chamada só troca a linha."""
        store.ligacoes[lid] = como
        resto = [c for c in store.chamadas_recentes if c["id"] != lid]
        store.chamadas_recentes = [{"id": lid, "quem": cid, "como": como, "semana": semana, "hora": hora}] + resto

label ligacao_toca(lid, cid, chamada, semana, hora):
    call chamada_recebida_entrada(cid) from _lig_toca
    $ renpy.pause(0.8)
    # O aviso sai antes do menu, como nas ligações atuais, para não cobrir as opções com texto maior.
    hide screen chamada_recebida_aviso
    $ renpy.dynamic("lig_texto")
    $ lig_texto = chamada
    menu (tipo="conversa"):
        "[lig_texto!t]"
        "Atender":
            $ ligacao_anotar(lid, cid, "atendida", semana, hora)
            show screen chamada_recebida_aviso(cid, atendida=True, particular=True)
            return True
        "Agora não":
            $ ligacao_anotar(lid, cid, "perdida", semana, hora)
            return False
```

`chamada_recebida_aviso` já mostra o próprio texto quando o contato não existe. "Número desconhecido" e "Ambulatório" usam isso, sem criar contato.

### 2.1 Rafa, semana 5 (todas as rotas)

```renpy
label ligacao_rafa_s5:
    scene bg quarto_noite
    with dissolve
    "{i}Domingo, sete da noite. Você está de fone, com o notebook no colo. O celular acende.{/i}"
    call ligacao_toca("rafa_s5", _("Número desconhecido"), _("Número desconhecido. É daqui do bairro."), 5, "19:00") from _lig_rafa
    if not _return:
        jump ligacao_rafa_s5_subiu

    show npc_roommate portrait at retrato_remoto
    with dissolve
    npc_roommate "(telefone) Sou eu, o Rafa. Troquei... não, não troquei de número! Esquece, comecei mal."
    hide screen chamada_recebida_aviso
    menu (tipo="conversa"):
        "Ele espera. Dá para ouvir alguém pedindo pão francês."
        "\"Prova que é você. Que primo seu dirige?\"":
            npc_roommate "(telefone) Nenhum! O Léo nem dirige! Tá, essa foi boa. Agora desce, que eu tô na padaria sem chave e sem celular."
        "Ir até a janela":
            hide npc_roommate
            "{i}Do outro lado da rua, Rafa está encostado no balcão da padaria, com um telefone de fio no ouvido. Ele levanta o saco de pão.{/i}"
            npc_roommate "(telefone) Tá me vendo? Sou eu, o do pão. Saí sem a chave e sem o celular, os dois."
        "\"Já tô descendo.\"":
            npc_roommate "(telefone) Já? Você nem perguntou nada! E se fosse golpe? Não, desce, desce, que o pão tá esfriando."
    npc_roommate "(telefone) E anda, que o moço quer o telefone dele de volta."
    hide npc_roommate
    with dissolve

    "{i}Você desce, abre o portão, e os dois sobem com o pão ainda quente.{/i}"
    show npc_roommate neutral at planos_pessoa(1180, 1180, 0.76)
    with dissolve
    npc_roommate "Toquei o interfone umas cinco vezes, você tava de fone, né? Aí eu liguei pra mim mesmo, pra ver se você ouvia."
    "{i}Em cima da mesa, o celular dele mostra oito chamadas perdidas, todas da padaria.{/i}"
    npc_roommate "O seu número eu só sei de cor por causa do pix do mercado."
    jump ligacao_rafa_s5_fim

label ligacao_rafa_s5_subiu:
    "{i}O número chama mais duas vezes e desiste. Vinte minutos depois, batem na porta.{/i}"
    show npc_roommate neutral at planos_pessoa(1180, 1180, 0.76)
    with dissolve
    npc_roommate "Era eu! Saí sem chave e sem celular. Fiquei vinte minutos acenando pra essa janela, e quem acenou de volta foi a vizinha."
    npc_roommate "Foi ela que abriu o portão. O pão esfriou, mas eu guardei o seu."

label ligacao_rafa_s5_fim:
    hide npc_roommate
    with dissolve
    return
```

### 2.2 Davi, semana 6 (Startup)

O áudio corta no meio da palavra. É para gravar "Apareceu um" e cortar depois do "u".

```renpy
label ligacao_davi_s6:
    scene bg quarto_manha
    with fade
    "{i}Sábado, sete e vinte da manhã. O celular está tocando em algum lugar do cobertor.{/i}"
    call ligacao_toca("davi_s6", "st_mobile", _("Davi está ligando. É sábado."), 6, "07:20") from _lig_davi
    if not _return:
        call mensagem_recebida_entrada("st_mobile") from _lig_davi_msg0
        st_mobile "(mensagem) era nada nao, tava testando um negocio no onibus. dorme ai"
        return

    show st_mobile portrait at retrato_remoto
    with dissolve
    st_mobile "(telefone) Fala! Te acordei? Pô, te acordei. É rápido, eu tô no ônibus com o beta aberto."
    hide screen chamada_recebida_aviso
    menu (tipo="conversa"):
        "Dá para ouvir o motor e uma campainha de parada."
        "\"São sete da manhã, Davi.\"":
            st_mobile "(telefone) Sete e vinte! É que depois enche, e em pé eu não consigo nem digitar."
        "\"Tá. O que você tá testando?\"":
            st_mobile "(telefone) O túnel! Vou lançar a passagem lá dentro, sem sinal nenhum."
    st_mobile "(telefone) Quatro e trinta, ida. Lancei. Agora é só sair do túnel e ver se ele aparece uma vez ou duas."
    st_mobile "(telefone) Ó, tá clareando ali na frente. Voltou o sinal. Apareceu u..."
    $ rw_audio_sfx("phone_ring_soft")
    "{i}A ligação cai.{/i}"
    hide st_mobile

    menu (tipo="conversa"):
        "Um ou dois?"
        "Ligar de volta":
            jump ligacao_davi_s6_volta
        "Virar para o lado e dormir":
            "{i}Você acorda às nove e meia. Tem uma mensagem.{/i}"
            st_mobile "(mensagem) UM!! apareceu um só. e vc dormiu ne kkk"
            return

label ligacao_davi_s6_volta:
    call chamada_feita_entrada("st_mobile") from _lig_davi_volta
    $ renpy.pause(1.0)
    $ ligacao_anotar("davi_s6", "st_mobile", "devolvida", 6, "07:23")
    hide screen chamada_recebida_aviso
    show st_mobile portrait at retrato_remoto
    st_mobile "(telefone) Um! Apareceu um só! Quatro e trinta, uma vez, bonitinho."
    menu (tipo="conversa"):
        "Ele está tão feliz que o ônibus inteiro deve estar sabendo."
        "\"E o total, mudou?\"":
            $ ligacoes["davi_s6"] = "total"
            st_mobile "(telefone) O total... tá igual. Deve ser o sinal ainda. Pera, fechei e abri. Foi, agora foi!"
        "\"Boa! Agora posso dormir?\"":
            st_mobile "(telefone) Pode, pode. Foi mal, viu? Segunda eu te pago um café."
    hide st_mobile
    with dissolve
    return
```

**Na semana 7**, depois que a Lorena mostra o defeito (`st_17_testes_seguranca.rpy:214`, antes do menu). Davi está fora da sala, então é mensagem:

```renpy
    if ligacoes.get("davi_s6") == "total":
        call mensagem_recebida_entrada("st_mobile") from _lig_davi_total
        st_mobile "(mensagem) pô, eu vi isso no sábado. vc até perguntou. eu botei a culpa no túnel"
        st_qualidade "Ele viu? Primeiro eu brigo com o túnel, segundo eu brigo com ele."
```

### 2.3 Vinícius, semana 7 (Startup)

```renpy
label ligacao_vinicius_s7:
    scene bg quarto_noite
    with dissolve
    "{i}Domingo, oito e meia da noite.{/i}"
    call ligacao_toca("vinicius_s7", "st_ceo", _("Vinícius está ligando. Num domingo."), 7, "20:30") from _lig_vini
    if not _return:
        call mensagem_recebida_entrada("st_ceo") from _lig_vini_msg
        "{i}Na conversa aparece \"Áudio apagado\". Depois, outra linha.{/i}"
        st_ceo "(mensagem) ignora, era pra minha mãe"
        return

    show st_ceo portrait at retrato_remoto
    with dissolve
    st_ceo "(telefone) Oi, mãe, sou eu. Escuta, na quinta não precisa levar nada, tá? Vai ter comida lá."
    hide screen chamada_recebida_aviso
    menu (tipo="conversa"):
        "Ele nem respirou para você falar."
        "\"Vinícius, você ligou errado.\"":
            st_ceo "(telefone) Como assim, errado? Mãe, sua voz tá... ai. Ai, meu. Não é a minha mãe."
        "Deixar ele falar":
            st_ceo "(telefone) Não é piquenique, mãe, é uma apresentação. Eu guardei lugar na frente pra você, no corredor."
            st_ceo "(telefone) E se for filmar, vira o celular de lado. De lado, mãe. Na formatura eu fiquei parecendo uma porta."
            st_ceo "(telefone) Mãe? Você tá quieta. Você nunca fica quieta."
            menu (tipo="conversa"):
                "Agora ele parou."
                "\"Não é a sua mãe.\"":
                    st_ceo "(telefone) Ai, não. Quanto você ouviu?"
                "\"De lado. Anotado.\"":
                    st_ceo "(telefone) Ai, não. Você ouviu tudo, né?"
            menu (tipo="conversa"):
                "Ele espera a resposta com medo."
                "\"Desde a comida.\"":
                    st_ceo "(telefone) Tudo, então. Ela vai levar do mesmo jeito, eu só falo pra depois poder dizer que falei."
                "\"Quase nada.\"":
                    st_ceo "(telefone) Mentira, mas obrigado."
                "\"Ela vai gostar do lugar na frente.\"":
                    st_ceo "(telefone) Vai. Na formatura ela pegou dois ônibus e chegou antes de mim."
    st_ceo "(telefone) Deixa eu ligar pra ela, agora olhando o nome. Boa noite, e desculpa o domingo!"
    hide st_ceo
    with dissolve
    return
```

**No demo day**, na despedida de `st_18`, para quem ouviu a ligação:

```renpy
    "{i}Na primeira fila, no corredor, uma senhora filma tudo com um pote de bolo no colo.{/i}"
    st_ceo "Olha lá. Levou comida e tá filmando em pé. Eu falei pra ela as duas coisas."
```

Isso combina com `s07.rpy:258` e `s08.rpy:240`, onde ele já aceitou que ela vai filmar na vertical. No domingo ele só tenta mais uma vez.

### 2.4 Heitor, semana 4 (Saúde)

```renpy
label ligacao_heitor_s4:
    call ligacao_toca("heitor_s4", "developer_project", _("Heitor está ligando."), 4, "21:40") from _lig_heitor
    if not _return:
        return
    show developer_project portrait at retrato_remoto
    with dissolve
    developer_project "(telefone) Ficou um guarda-chuva aqui. Preto, cabo torto. É seu?"
    hide screen chamada_recebida_aviso
    menu (tipo="conversa"):
        "Ele espera."
        "\"Não é meu.\"":
            developer_project "(telefone) Certo. Vou ligar para o próximo."
        "\"Boa noite, Heitor.\"":
            developer_project "(telefone) Boa noite. É seu?"
            "{i}Você diz que não.{/i}"
            developer_project "(telefone) Certo."
        "\"Você tá ligando pra todo mundo?\"":
            developer_project "(telefone) Em ordem alfabética. Já foram três."
    "{i}Ele desliga. A ligação durou catorze segundos.{/i}"
    hide developer_project
    return
```

**Na semana 5**, no escritório: *"{i}O guarda-chuva está pendurado perto da porta, com uma etiqueta: 'Dono localizado na quinta ligação.'{/i}"* Para quem não atendeu, a etiqueta tem a lista de nomes, e ao lado do seu está escrito "não atendeu".

### 2.5 César, semana 6 (Saúde)

```renpy
label ligacao_cesar_s6:
    scene bg quarto_noite
    with dissolve
    "{i}Domingo à noite. O nome do César aparece na tela, com foto e tudo.{/i}"
    call ligacao_toca("cesar_s6", "developer_test", _("César está ligando."), 6, "19:00") from _lig_cesar
    if not _return:
        call mensagem_recebida_entrada("developer_test") from _lig_cesar_msg
        developer_test "(mensagem) era trote"
        developer_test "(mensagem) um trote de trabalho"
        return

    show developer_test portrait at retrato_remoto
    with dissolve
    developer_test "(telefone) Boa noite. Eu sou um paciente. Tenho sessenta anos."
    hide screen chamada_recebida_aviso
    menu (tipo="conversa"):
        "Ele fez uma voz grossa. Mais ou menos."
        "\"César, tá aparecendo o seu nome.\"":
            developer_test "(telefone) Não tá. ... Tá? Droga. Tá, finge que não tá, que eu preciso ensaiar."
        "\"Pois não. Desde quando o senhor fuma?\"":
            developer_test "(telefone) Ótima pergunta. Desde... os quinze! Quinze. Anota isso."
        "\"Sessenta anos e já tá ligando a essa hora?\"":
            developer_test "(telefone) O paciente não é bravo, tá? É só confuso. Me pergunta desde quando eu fumo."
    menu (tipo="conversa"):
        "Ele está esperando a próxima pergunta."
        "\"E quantos por dia?\"":
            developer_test "(telefone) Vinte. Não, dez. E se ele falar vinte e depois mudar pra dez? Ah, essa eu vou usar."
        "\"E o senhor já tentou parar?\"":
            developer_test "(telefone) Três vezes. Duas foram na segunda-feira. Olha, tô ficando bom nisso."
    developer_test "(telefone) Valeu, viu? E não conta pro Joseph que eu tô ensaiando."
    hide developer_test
    with dissolve
    return
```

A graça é o César atuando mal. Ele não imita um idoso: a idade é o único dado que ele decorou.

### 2.6 Sônia, semana 7, com Joice (Saúde)

Entra no lugar de `encontros_semana7.rpy:123`. As falas seguintes da cena não mudam.

```renpy
    menu (tipo="conversa"):
        "O número está no verso da receita."
        "Ligar e deixar no viva-voz":
            call chamada_feita_entrada(_("Ambulatório")) from _lig_sonia
            $ renpy.pause(1.0)
            $ ligacao_anotar("sonia_s7", "saude_npc_recepcao", "devolvida", 7, "19:20")
            show screen chamada_recebida_aviso(_("Ambulatório"), atendida=True)
            saude_npc_recepcao "(no viva-voz) Ambulatório, boa noite. Nome completo, por favor."
            joice "Sônia? É a Joice, do arroz."
            saude_npc_recepcao "(no viva-voz) Ih, atendi no automático. O que foi que aconteceu com o arroz?"
            joice "A colher tá em pé."
            hide screen chamada_recebida_aviso
            menu (tipo="conversa"):
                "As duas esperam você falar alguma coisa."
                "\"Em pé sozinha, Sônia.\"":
                    saude_npc_recepcao "(no viva-voz) Sozinha? Faz assim: desliga o fogo e não encosta mais."
                "\"Dá pra salvar?\"":
                    saude_npc_recepcao "(no viva-voz) Se a colher cair, dá. Desliga esse fogo."
            saude_npc_recepcao "(no viva-voz) Eu tô saindo do balcão agora. Passo aí."
        "Mandar uma foto da panela":
            "{i}Você manda uma foto da panela. A resposta vem logo: 'Estou saindo do balcão. Passo aí.'{/i}"
```

O jogador nunca fala com voz: é a Joice que se apresenta, e a resposta escolhida aparece só como texto.

### 2.7 Jorge, semana 4 (Corporativo)

```renpy
label ligacao_jorge_s4:
    "{i}Antes de você escolher para quem, o celular toca.{/i}"
    call ligacao_toca("jorge_s4", "co_legado", _("Jorge está ligando."), 4, "21:05") from _lig_jorge
    if not _return:
        return
    hide screen chamada_recebida_aviso
    "{i}Ninguém diz alô. Tem um zumbido de ar-condicionado e uma cadeira de rodinha indo e voltando.{/i}"
    co_legado "(telefone, de longe) Contei para eles, Neide. Março."
    menu (tipo="conversa"):
        "Ele não sabe que ligou."
        "Desligar":
            $ ligacoes["jorge_s4"] = "desligou"
            "{i}Você desliga devagar, como se fizesse barulho.{/i}"
            return
        "\"Jorge?\"":
            jump ligacao_jorge_s4_chamou
        "Continuar ouvindo":
            $ ligacoes["jorge_s4"] = "ouviu"
            co_legado "(telefone, de longe) Ficou todo mundo quieto. Depois teve bolo."
            co_legado "(telefone, de longe) A senhora fica com quem, hein? O Kauã tem mão boa. Aperta tudo, mas tem mão boa."
            "{i}Um bipe. Depois outro.{/i}"
            co_legado "(telefone, de longe) Não apita para mim, que eu ainda não fui."
            menu (tipo="conversa"):
                "A cadeira parou."
                "Desligar":
                    return
                "\"Jorge?\"":
                    jump ligacao_jorge_s4_chamou

label ligacao_jorge_s4_chamou:
    $ ligacoes["jorge_s4"] = "chamou"
    "{i}Barulho de pano. A voz fica perto de repente.{/i}"
    show co_legado portrait at retrato_remoto
    co_legado "(telefone) Quem está aí? ... É você. Eu não liguei, o telefone estava no bolso."
    co_legado "(telefone) Bom. Já que ligou, boa noite. Meu e da Neide."
    hide co_legado
    with dissolve
    return
```

**Na segunda**, em `co_15_gestao.rpy:169`:

```renpy
    if ligacoes.get("jorge_s4") == "perdida":
        co_legado "O telefone diz que eu te liguei na sexta. Eu não liguei. Então foi a Neide."
    elif ligacoes.get("jorge_s4") == "desligou":
        co_legado "O telefone diz que eu te liguei na sexta, por um minuto. Desculpe o minuto."
    elif ligacoes.get("jorge_s4") in ("ouviu", "chamou"):
        co_legado "O telefone diz que eu falei nove minutos com você na sexta. Eu não falo nove minutos com ninguém."
        menu (tipo="conversa"):
            "Ele olha para a tela do celular, desconfiado."
            "\"Foi a Neide que ligou.\"":
                co_legado "Ela faz isso."
            "\"Ouvi um pedaço. Não contei para ninguém.\"":
                if ligacoes["jorge_s4"] == "ouviu":
                    co_legado "Então não conte ao Kauã que ele tem mão boa. Estraga."
                else:
                    co_legado "Obrigado. A Neide também é discreta."
```

### 2.8 Edson, semana 7 (Corporativo)

O jogo não tem o interior do elevador. A cena usa `transicao_elevador`, que é o saguão, e o eco do saguão resolve.

```renpy
label ligacao_edson_s7:
    scene expression bg_cobrir("images/bg/transicao_elevador.png")
    with dissolve
    show co_qualidade neutral at corp_pos(620, 0.58)
    show co_dev neutral at corp_pos(1300, 0.58)
    with dissolve
    "{i}Dez para o meio-dia. Vocês três descem para almoçar. No saguão ninguém fala, todo mundo olha para o próprio crachá.{/i}"
    call ligacao_toca("edson_s7", "co_solicitante", _("Edson está ligando. O toque ecoa no saguão."), 7, "11:50") from _lig_edson
    if not _return:
        co_dev "Era o Edson? Ele vai ligar para a central em três, dois..."
        co_qualidade "A Neusa já sabe o que dizer. Vamos almoçar."
        return
    hide screen chamada_recebida_aviso
    co_solicitante "(telefone) Fala! Tá me ouvindo? Eu tô na estrada! Passou? A mudança do Compasso, passou?"
    "{i}Você afasta o telefone da orelha. A recepcionista levanta a cabeça.{/i}"
    menu (tipo="conversa"):
        "O saguão inteiro está esperando a resposta."
        "\"Passou.\"":
            co_solicitante "(telefone) O quê? Cortou! Passou ou não passou?"
            co_qualidade "Passou, Edson."
            co_solicitante "(telefone) Quem falou?"
        "\"O aviso sai às duas.\"":
            co_solicitante "(telefone) Às duas eu tô sem sinal! Fala agora, que eu não conto pra ninguém!"
            co_qualidade "Passou, Edson. E você acabou de contar para o prédio."
        "\"Te ligo já.\"":
            $ ligacoes["edson_s7"] = "te_ligo"
            "{i}Você desliga. O saguão volta a olhar para os crachás.{/i}"
    if ligacoes.get("edson_s7") == "te_ligo":
        jump ligacao_edson_s7_volta
    co_dev "Isso tava no viva-voz?"
    co_qualidade "Não."
    return

label ligacao_edson_s7_volta:
    "{i}Na calçada, você liga de volta.{/i}"
    call chamada_feita_entrada("co_solicitante") from _lig_edson_volta
    $ renpy.pause(1.0)
    hide screen chamada_recebida_aviso
    $ ligacao_anotar("edson_s7", "co_solicitante", "devolvida", 7, "11:54")
    co_solicitante "(telefone) Agora sim, parei o carro. E aí, passou?"
    menu (tipo="conversa"):
        "Dá para ouvir o pisca-alerta."
        "\"Passou. O aviso sai às duas.\"":
            co_solicitante "(telefone) Aí sim! Então às duas eu finjo que não sabia. Valeu, viu?"
        "\"Passou. Sem nenhuma pergunta.\"":
            co_solicitante "(telefone) Nenhuma? Eu fazia umas três. Mas tá bom, valeu!"
    return
```

### 2.9 Lorena, semana 4 (Startup), em duas partes

```renpy
label ligacao_lorena_s4:
    "{i}Faltam dez minutos para as seis. O casarão já está vazio aqui embaixo, e a música vem do terraço.{/i}"
    call ligacao_toca("lorena_s4", "st_qualidade", _("Lorena está ligando do andar de cima."), 4, "17:50") from _lig_lorena
    if not _return:
        return
    hide screen chamada_recebida_aviso
    st_qualidade "(telefone) Traz gelo!"
    menu (tipo="conversa"):
        "A música está mais alta do que ela."
        "\"O quê?\"":
            st_qualidade "(telefone) Gelo! Ge-lo! O da cozinha!"
        "\"Quanto gelo?\"":
            st_qualidade "(telefone) Não tô ouvindo nada! Se você ouviu, traz!"
        "\"Já tô subindo.\"":
            st_qualidade "(telefone) Subindo com o quê?"
    "{i}Ela desliga. No congelador tem duas fôrmas cheias e um saco de pão de queijo com o nome do Davi.{/i}"
    return
```

Ao chegar ao terraço: com gelo, "Primeiro, obrigada. Segundo, você ouviu ou adivinhou?" Sem atender, "Oxe, liguei e ninguém atendeu. Agora é guaraná quente pra todo mundo."

### 2.10 Ingrid, semana 8 (Corporativo)

```renpy
label ligacao_ingrid_s8:
    scene bg quarto_noite
    with dissolve
    "{i}Quinta, dez e quarenta da noite. Amanhã é a noite da implantação.{/i}"
    call ligacao_toca("ingrid_s8", "co_qualidade", _("Ingrid está ligando. A luz já está apagada."), 8, "22:40") from _lig_ingrid
    if not _return:
        "{i}O telefone para. Não chega mensagem nenhuma.{/i}"
        return
    show co_qualidade portrait at retrato_remoto
    co_qualidade "(telefone) Você atendeu."
    hide screen chamada_recebida_aviso
    menu (tipo="conversa"):
        "Ela parece decepcionada."
        "\"Aconteceu alguma coisa?\"":
            co_qualidade "(telefone) Aconteceu. São vinte para as onze e você está com o telefone na mão."
        "\"Você também tá acordada.\"":
            co_qualidade "(telefone) Eu estou trabalhando. Falta só você na lista, depois eu durmo."
        "\"Eu tava quase dormindo.\"":
            co_qualidade "(telefone) Quase não entra no checklist."
    co_qualidade "(telefone) Deixe o telefone na cozinha e vá dormir. Boa noite."
    hide co_qualidade
    return
```

**Em `co_18`:** não atendeu, "Liguei para você ontem e ninguém atendeu. Ótimo." Atendeu, "Você atendeu ontem. O Kauã atendeu no primeiro toque, então você não ficou em último."

## 3. As regras

**Quantas.** Nenhuma nas semanas 1 e 2, só o áudio da Vó. Depois, uma nova por semana no máximo, e duas contando as da Joice. Nunca duas no mesmo dia.

**Quando duas caem juntas.** Vale esta ordem: a que a história exige, a da rota, a comum, a da Joice. A que perde vai para o dia seguinte. Se não houver dia livre, vira mensagem. Não vira chamada perdida, porque a pessoa não teve a chance de atender.

**Quando não toca.** Durante escolha avaliada, atividade, exercício de escrita, encontro ou conversa de luto e saúde. O telefone espera a cena acabar.

**Atender ou não.** Aparecem sempre "Atender" e "Agora não", sem contagem de tempo. Ninguém fica chateado de verdade. Não atender mostra outra versão da história, com alguma graça própria.

**Ligar de volta.** O botão só aparece quando há o que ouvir.

| Ligação | Até quando dá para ligar de volta |
| --- | --- |
| Vó | fim da semana 4 |
| Davi | logo que a ligação cai no túnel |
| Edson | antes do almoço, se você disse "Te ligo já" |
| As outras | não dá: a pessoa já resolveu, e a linha mostra o que aconteceu |

**Chamadas recentes.** Fica dentro de Contatos, numa aba ao lado das pessoas. No Corporativo, o app já se chama Ligações. Cada linha tem foto, nome, dia, hora, uma seta (recebida, feita ou perdida) e a palavra escrita, para não depender de cor. Tocar na linha abre o resumo da ligação em uma frase e a transcrição do que foi ouvido. "Número desconhecido" troca de nome depois que se sabe quem era. Guarda só as ligações da partida, no máximo doze. **A do Jorge é exceção:** a linha diz só “Ligou sem querer. O telefone estava no bolso.”, sem transcrição, porque ele não sabia que alguém ouvia. Foi o que a persona Ravi apontou, em simulação.

**Na mesa do trabalho.** A ligação é particular, e ninguém comenta. O viva-voz só entra quando alguém da sala participa da conversa, como a Joice com a Sônia.

**Legenda.** Toda fala aparece escrita, inteira, com ou sem voz. Ruído que importa também é escrito: "Um bipe. Depois outro." Palavra cortada aparece cortada.

**Som.** O toque segue o volume de efeitos e a voz segue o volume de voz. Com o som desligado, a tela mostra a chamada do mesmo jeito. Com menos movimento, o aparelho não treme. Pular e voltar não tocam de novo. Proposta: uma opção "Telefone tocando: vibrar, tocar ou só mostrar", em Preferências, com **vibrar** como padrão, que é o que o jogo faz hoje.

**O que salvar.** Dois nomes novos, `ligacoes` e `chamadas_recentes`, só com textos e números. Os da Vó (`vo_audio_s2`, `vo_ligacao`, `vo_recado`, `vo_resposta_s8`) podem entrar no mesmo dicionário antes de serem implementados. Nada em `persistent`.

## 4. O áudio da Vó na semana 2

O dono pediu um texto mais natural. Nas três versões ela fala enquanto olha alguma coisa, se corrige porque viu melhor e desliga por um motivo de casa. Os segundos são conta de palavras, a cerca de 2,5 por segundo, e só a gravação confirma.

**Versão A, no quintal (recomendada).** 33 palavras, cerca de 13 segundos.

> Oi, é a vó. Tô aqui no quintal. Sabe o mamoeiro que o vento quebrou? Soltou folha. Uma só. Não, duas, tem outra aqui atrás. Bom, vou entrar que tá ventando. Um beijo.

**Versão B, a do serrote.** 35 palavras, cerca de 14 segundos.

> Oi, sou eu. Sabe o mamoeiro? Eu ia cortar hoje, já tava até com o serrote na mão, e tem uma folha nova nele. Então não corto mais. Ih, tem gente no portão. Beijo, tchau.

**Versão C, a da blusa.** 34 palavras, cerca de 14 segundos.

> Oi, é a vó. Olha, o mamoeiro soltou folha. Aquele que o vento... que o vento quebrou. Eu achei que tinha morrido. Ah, e a sua blusa ficou aqui, eu lavei. Um beijo, tchau.

**Por que a A.** A correção acontece de verdade: ela está olhando a planta e acha a segunda folha enquanto grava. Isso dá à voz uma pausa e uma surpresa para fazer, em vez de uma idosa genérica. A B é a mais engraçada. A C tem mais carinho, mas cria uma blusa que o jogo não mostra.

**Para gravar.** Sem voz trêmula e sem lentidão de propósito. Ela está de pé, no quintal, com pressa nenhuma até lembrar do vento. A pausa grande vem depois de "Uma só".

**As respostas.** "E os mamões?" recebe "Os que ficaram tão verdes ainda. Mês que vem, se o passarinho deixar." A outra é "Que bom, vó!", e ela visualiza.

## 5. A ligação da Vó, revista

A situação, as três respostas e o fim são os aprovados. Mudou o jeito de falar. "Vó, tenho que ir" continua disponível o tempo todo.

### Startup

**Vó:** Alô? Oi, sou eu. Deixa eu te perguntar uma coisa, você que entende disso. A farmácia me cobrou o remédio duas vezes. Eu voltei lá e o moço falou que foi o sistema. É nesse que você mexe?

**1. "Não, vó. O meu é de anotar gasto. Mas ele também anotava o almoço duas vezes."**
- Vó: Ah, igual ao homem da venda! Eu virava as costas e ele anotava o pão outra vez. Só que era caderneta, eu pegava o lápis e riscava. Nesse dá pra riscar?
  - "Ainda não. É isso que a gente tá fazendo." Vó: Então faz ele perguntar antes, que uma vez eu risquei o pão certo e fiquei devendo.
  - "Vai dar. O difícil é a conta bater depois." Vó: É, isso é. Eu riscava e esquecia de tirar da soma, aí no fim do mês ninguém se entendia.

**2. "Eu nem mexo nele, vó. Eu pergunto pra quem usa o que deu errado e escrevo pro pessoal consertar."**
- Vó: E quando a pessoa explica mal? Porque eu explico mal.
  - "Aí eu peço pra contar do começo. Conta a senhora." Vó: Do começo? Eu passei o cartão, a maquininha ficou rodando, rodando, e ele falou pra passar de novo. Eu passei. Ah... foi aí, né?
  - "Todo mundo explica mal. Eu vou perguntando." Vó: Pois o moço não perguntou nada. Falou que foi o sistema e chamou o próximo.

**3. "É coisa de computador, vó. Depois eu te explico."**
- Vó: Mas é difícil ou é chato?
  - "É chato de contar por telefone." Vó: Então você me conta quando vier. E traz o computador, que eu quero ver.
  - "Tá bom. É um app de gasto que anotava o almoço duas vezes." Vó: Ué, igual à farmácia! E você ia me deixar sem saber?

**Fim:** Então amanhã eu volto lá com as duas notinhas. Olha, vou desligar que tem passarinho no mamoeiro. Tchau, meu bem. Um beijo.

### Saúde

**Vó:** Alô? Oi, sou eu. Deixa eu te perguntar uma coisa. Eu fui no posto, a moça escreveu tudo que eu contei, e a tela apagou. Aí eu contei de novo, desde a operação de 82. Será que ela apertou alguma coisa?

**1. "Acho que não foi ela, vó. No consultório daqui acontece igual."**
- Vó: Ah, então não é só lá. E esse que vocês tão fazendo guarda? Se parar no meio?
  - "Guarda o que já foi escrito e mostra o que falta." Vó: Então fala pra eles porem no posto também, que eu já não lembro nem de metade daquela operação.
  - "A médica pediu isso. Ainda falta fazer." Vó: Então capricha, viu? Porque eu não conto aquilo uma terceira vez.

**2. "Eu pergunto pra médica o que atrapalha e escrevo pro pessoal fazer."**
- Vó: E ela conta? Médico não conta nada pra gente.
  - "Eu pergunto da última consulta. O que a moça fez depois que apagou?" Vó: Ligou de novo e perguntou meu nome. Meu nome ela sabe, eu tô lá toda terça! Então... ela também não tava vendo mais nada, né?
  - "Conta. Ela perdeu uma consulta inteira e contou tudo." Vó: Coitada. Igual à moça do posto, então.

**3.** Igual à da Startup. A segunda resposta é "Tá bom. É pra médica não perder o que escreveu na consulta." Vó: Ué, igual ao posto! E você ia me deixar sem saber?

**Fim:** Então na terça eu levo tudo escrito num papel. Olha, vou desligar que tem passarinho no mamoeiro. Tchau, meu bem. Um beijo.

### Corporativo

**Vó:** Alô? Oi, sou eu, do celular. O telefone de casa tá mudo desde quinta, e me mandaram uma mensagem que já tá resolvido. Eu tiro do gancho e não faz nada! É aí que você trabalha?

**1. "Não é aqui, vó. Mas aqui também tem chamado que aparece resolvido e não diz o que fizeram."**
- Vó: Ah, então é assim mesmo? Porque eu liguei de novo e me deram outro número. Já tô no terceiro.
  - "Hoje é assim. A gente quer que dê pra reabrir o mesmo." Vó: Com tudo que eu já falei lá dentro? Porque eu falei bastante.
  - "É. Quem atende depois nem sabe do primeiro." Vó: Pois é! Eu já contei do poste três vezes.

**2. "Eu pergunto pra quem abriu o chamado e pra quem atendeu, e escrevo o que tem que mudar."**
- Vó: Pros dois? E não dá briga?
  - "Às vezes. O que a senhora falou quando ligou?" Vó: Que tava mudo desde quinta, por causa do poste. Ele falou "vamos verificar". E... é, ele não perguntou mais nada.
  - "Dá. Por isso eu pergunto separado." Vó: Faz bem. Eu fazia assim com os meninos quando quebravam alguma coisa.

**3.** Igual à da Startup. A segunda resposta é "Tá bom. É pra pessoa saber o que fizeram no chamado dela." Vó: Ué, é isso que eu tô perguntando! E você ia me deixar sem saber?

**Fim:** Então eu vou ligar pra lá com o primeiro número na mão. Olha, vou desligar que tem passarinho no mamoeiro. Tchau, meu bem. Um beijo.

Se a ligação cair ou você desligar no meio, ela retoma com "Onde é que a gente tava? Ah, a farmácia." (o posto, o telefone).

### O recado que pergunta se te pagam

**Vó (semana 8, Startup, resposta 2):** Devolveram! Eu contei do começo, como você falou, e o moço achou na hora. Aí a vizinha perguntou se te pagam. Eu falei que pagam. Pagam, né?

- "Pagam, vó. Tem bolsa todo mês." → Vó: Viu? Eu falei pra ela.
- "Pagam. Já anotei até o café." → Vó: Então anota o mamão também, que esse é de graça.

"Essa eu conto aí, vó" e "Então é pouco" saem, porque davam a entender que o estágio não era pago. Os outros recados ficam como na rodada 7.

**Uma fala do jogo contradiz a bolsa.** Em `st_16b_duas_noites.rpy:49`, Vinícius pergunta: "Se recebesse bolsa, ia usar?" Proposta: **"E você, com a sua bolsa do estágio, ia usar?"** As duas respostas atuais continuam servindo. Nenhuma cena diz hoje que o estágio é pago, então vale uma linha na vaga, "Estágio com bolsa", nas três rotas.

## 6. Dúvidas para o dono

1. **São até cinco ligações por partida, contando a da Vó. É a medida certa?** Se for muito, eu tiraria a do Heitor, a da Lorena e a da Ingrid, que são as mais curtas e fazem menos falta.
2. **Jorge falando sozinho com a Tia Neide.** Tudo bem você poder escutar? Ele nunca fica magoado, e a opção de desligar vem primeiro.
3. **Qual áudio da Vó?** Recomendo a versão A.
4. **O telefone vibra ou toca por padrão?** Recomendo vibrar.

## 7. Limites

- A sintaxe dos roteiros passou no lint do Ren'Py 8.5.3, num projeto vazio e separado. Eles não rodaram dentro do jogo. Poses, posições e nomes de fundo foram conferidos por leitura, não por captura.
- Nenhuma voz foi gerada. A duração dos áudios é estimativa.
- Faltam na arte o corte do Rafa na padaria e o guarda-chuva com etiqueta. Os dois funcionam só com texto. O resto usa imagem que já existe.
- `ligacao_toca` mostra quem liga no título do menu. A prévia mostra o celular inteiro tocando, que é a tela nova do Papo e depende da rodada do celular.
- Falta conferir na implementação se o domingo da semana 6 e o da 7 não coincidem com encontro da Joice ou com o convite do Rafa às 21h20.
- As traduções para inglês não foram escritas.
