# Abertura B: vida concreta

## O que já se sabe de quem joga
Caminhos a partir de `game/`.

- **Casa:** República das Amendoeiras, em Laranjeiras (`scripts/mechanics/lugar_titulo.rpy:15`). Quarto próprio, cozinha compartilhada (`story/interiores/cenarios_novos.rpy:40`).
- **Rafa:** mora na casa, entende de ônibus e comida barata (`story/act1_descoberta/scene_4_retorno_casa.rpy:79`). Divide aluguel e contas numa planilha (`story/rota_startup/st_03_casa_sem1.rpy:93-95`, `story/momentos_curtos.rpy:340`).
- **Curso:** o nome nunca aparece. Já fez Engenharia de Software (`story/act2_levantamento/scene_9_retorno_casa_sem2.rpy:54`, `st_08_casa_sem2.rpy:75`) e cursa a optativa Projeto e Sociedade (`story/favores/01_mostra.rpy:21`). O período nunca é dito.
- **Dinheiro:** só uma menção à bolsa do estágio (`story/rota_startup/st_16b_duas_noites.rpy:49`).
- **Joice:** amiga do campus; sabe que hoje é dia de candidatura (`story/joice.rpy:8-13`).
- **Avó:** aprovada (H04), mas ainda fora do jogo.
- **Época:** janeiro e fevereiro, no Rio (`logic/state_time.rpy:28`).

**Contradições**
1. O semestre só começa na semana 8 (`st_01_chegada.rpy:138`, `st_18_lancamento.rpy:30`), mas há optativa com prova (`02_prova.rpy:19`) e gente indo à aula (`momentos_curtos.rpy:233`, `data/cidade_viva.rpy:159`). Conserto: chamar de "optativa de verão" em `01_mostra.rpy:21` e `02_prova.rpy:19`.
2. Quem joga só troca contato com Rafa na semana 1, morando com ele (`scene_4:80`, `st_03:88`, `co_03:38`). Conserto: já ter o número dele.
3. A narração fala em "sites de recrutamento" (`scene_1_quarto.rpy:109`), e a tela é um portal só (`portal_vagas.rpy:196`).
4. A única avó do jogo hoje é a do Rafa (`momentos_curtos.rpy:186`, epílogo, linha 84). As duas precisam ficar bem separadas.

## As duas ideias
**1. O papel na geladeira (escolhida).** No semestre passado, quem joga fez um site com a escala da louça da república. Tirou 9,5 e prendeu o código na geladeira. Ninguém usou, e o papel virou lista de compras. Ali cabem o curso, a casa, o medo e a vontade.

**2. O caderno da barraca.** Quem joga passou o verão alugando cadeira de praia. O caderno do dono diz "3 C g", e só ele entende. Tem mais mar e dinheiro na mão. Perde porque pede um personagem novo e um emprego que o resto do jogo desconhece.

## Roteiro
Entra em `scene_1_quarto.rpy` depois da linha 4 e substitui as linhas 6 a 28. São cerca de 265 palavras lidas, já com o menu: uns 90 segundos a 200 palavras por minuto, com as pausas. É estimativa, falta cronometrar no jogo.

```renpy
    if persistent.abertura_vista:
        menu:
            "Ver a manhã desde o começo":
                pass
            "Ir direto para o currículo":
                scene bg quarto_manha
                show screen quarto_ambiente
                play music music_home_dreamy fadein 1.5
                jump .arrumar
    # Praia vazia, água em movimento, som de onda. Três segundos antes da fala.
    scene bg praia_areia_manha with fade
    pause 3.0
    "Janeiro no Rio de Janeiro. São sete da manhã, faz vinte e oito graus e a praia ainda está vazia."

    # O alarme corta o som do mar.
    play sound "audio/local/sfx/alarm_clock.ogg" volume .20
    scene bg quarto_manha
    show screen quarto_ambiente
    $ cg_mostrar("t1")
    "BIP BIP BIP... Em Laranjeiras, a meia hora dali a pé, o despertador é o seu."
    stop sound fadeout .2
    play music music_home_dreamy fadein 1.5
    "O semestre só começa em março. Mesmo assim, você levanta."
    $ advance_minutes(3)

    # Cozinha de dia, som de geladeira. A câmera vai até a porta dela.
    hide screen quarto_ambiente
    $ cg_retirar(animar=False, restaurar=False)
    scene bg favor_republica_cozinha with dissolve
    "Na geladeira da república tem um papel com um código para apontar o celular. Foi você que prendeu, em novembro."
    show screen papel_geladeira        # close; som de papel
    "Ele abre a escala da louça. Foi seu trabalho de Engenharia de Software, no quinto período de Computação, na Universidade da Guanabara. Tirou 9,5."
    "Por cima do código, alguém anotou: detergente, esponja, pão."
    "Pessoas cadastradas até hoje: uma. Você."
    hide screen papel_geladeira
    "Do lado fica a planilha do [NOME_NPC_ROOMMATE], que mora aqui e faz as contas da casa. A sua parte é de R$ 780 por mês."
    "Janeiro está pago. Fevereiro dá, com o que sobrou da bolsa de monitoria, que acabou em dezembro. Março está em branco."
    "Sua avó se ofereceu para completar. Você disse que não precisava, e ela fingiu que acreditou."

    # De volta ao quarto. A cortina mexe; pausa de um segundo.
    scene bg quarto_manha_cabeceira with dissolve
    pause 1.0
    "Por isso o despertador. Segunda é dia de vaga nova no portal, e estágio tem bolsa."
    "O medo é alguém perguntar o que você já fez. Você fez uma escala de louça que virou lista de compras."
    "E funcionava! Você testou umas vinte vezes. Por que ninguém usou, você não sabe. Também não perguntou."
    menu:
        "Se alguém quiser saber por que um estágio, a resposta sincera é:"
        "Pagar março sem pedir a ninguém.":
            $ motivo_estagio = "marco"
            "R$ 780. Pelo menos é uma resposta exata."
        "Fazer uma coisa que sirva para alguém.":
            $ motivo_estagio = "servir"
            "Nem precisa ser muita gente. Com duas pessoas, o recorde já dobra."
        "Ver se é isso mesmo que você quer.":
            $ motivo_estagio = "ver"
            "Cinco períodos de prova, e você nunca viu uma segunda-feira inteira de quem vive disso."
        "Conhecer gente nova.":
            $ motivo_estagio = "gente"
            "A última mensagem no grupo da turma é do Natal. É um sino."
    $ persistent.abertura_vista = True
    scene bg quarto_manha
    show screen quarto_ambiente
    with dissolve

label .arrumar:
    # segue na linha 31 de hoje
```

**Peças novas:** `default motivo_estagio = ""` e a tela `papel_geladeira`, com porta creme, papel, letra à mão e um código falso, que nenhum celular lê. O papel e a planilha entram também como detalhe na cozinha aberta. Nenhum fundo novo; a água da praia precisa ser animada. A tradução em inglês da cena e os testes que passam por ela também mudam.

**Linhas de hoje**
- **Saem:** 13 e 17 (trocadas acima), 37, 47, 62, 119, 122, 123 e 127. As sete últimas explicam demais ou soam como anúncio.
- **34:** "Seu notebook está em cima da escrivaninha."
- **54:** "O bloco de notas e a caneta azul estão na mochila desde a última prova."
- **71:** "Agora falta o currículo."
- **90:** "Currículo salvo, [player_name]. Em projetos, entrou a escala da louça. Agora, as vagas."
- **109:** "Três vagas abriram hoje no portal:"

## Onde volta
**Semana 1, uma frase em cada rota, depois da fala do Rafa.** "Na geladeira, o seu papel continua segurando a lista de compras."
- Saúde: `scene_4_retorno_casa.rpy:79`.
- Startup: `st_03_casa_sem1.rpy:93`. Ele diz "App nenhum acerta!", e agora a frase dói um pouco.
- Corporativo: `co_03_casa_sem1.rpy:47`.

**Semana 2, o retorno principal.** As três rotas já terminam a semana aprendendo a perguntar o que aconteceu: `scene_9_retorno_casa_sem2.rpy:67`, `st_08_casa_sem2.rpy:87` e `co_08_casa_sem2.rpy:93`. Logo depois dessas linhas, quem joga finalmente pergunta:

```renpy
    "{i}Você escreve para o [NOME_NPC_ROOMMATE], que está na cozinha: \"Qual foi a última vez q vc abriu a escala da louça?\"{/i}"
    npc_roommate "(mensagem) novembro. Pediu cadastro, foto e senha com símbolo. Eu só queria saber se era meu dia 😂"
```

**Epílogo:** `scene_epilogo_conquistas_final.rpy`, entre as linhas 84 e 86, na cozinha.

```renpy
    scene bg cozinha_noite with dissolve
    "{i}O papel da geladeira é novo. Você trocou no domingo: agora é só apontar o celular, sem cadastro.{/i}"
    npc_roommate "Eu abri, viu? Hoje a louça é sua."
    "{i}Na planilha dele, a sua linha de março está paga.{/i}"
```

Uma última frase muda com a escolha. Quem pulou a abertura não vê nenhuma.
- **marco:** "Você confere duas vezes. Não precisou pedir a ninguém."
- **servir:** "Pessoas que abriram hoje: quatro. Uma delas só para reclamar."
- **ver:** "Você já viu oito segundas-feiras inteiras. Nenhuma foi igual à outra."
- **gente:** "O grupo da turma continua no sino. O celular vibra por causa de outras pessoas."

## Fatos novos para o dono aprovar
Computação, quinto período concluído, monitoria até dezembro, R$ 780 por mês e a oferta da avó.

## Ponto mais fraco
A escala da louça é mais um aplicativo pequeno numa história que já tem o GranaGo e o Rachaí (`momentos_curtos.rpy:233`). A graça também depende de a pessoa ler o papel. Se a tela ficar confusa ou carregada, sobra só a explicação. Vale testar o close antes do resto.
