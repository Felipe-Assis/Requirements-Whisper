# rede.rpy
# -------------------------------
# "FECHE A SAÍDA": convite do fim da semana 7, conversa e retorno pelo laboratório
# -------------------------------
# Convite comum às três rotas, chamado por im_ponto_parada(7). Jogar é opcional:
# quem prefere só ouvir recebe as três ideias e o mesmo registro no notebook.

transform rede_lugar(x, topo, z):
    # Em pé no piso livre: os pés ficam fora do quadro.
    xanchor .5
    xpos x
    yanchor 0.0
    ypos topo
    zoom z

image npc_roommate preocupado = "images/characters/npc_roommate/preocupado.png"

label rede_convite_semana7:
    $ rede_convite = "depois"
    $ time_at_least(21, 20)
    scene bg quarto_noite
    show npc_roommate preocupado at rede_lugar(1130, 214, 0.72)
    with fade
    $ cam25_foco(0.58, 0.32, 1.10, t=2.4)
    if "aviso" in momentos_vistos:
        # Na semana 5, quem joga já viu a secretaria tirar o primeiro cartaz.
        npc_roommate "Ainda bem que você tá de pé, eu preciso de ajuda. Lembra do cartaz falso da matrícula? Colaram outro, lá no bandejão, com um código pra ler no celular."
        npc_roommate "E eu entrei nele e digitei minha senha."
    else:
        npc_roommate "Ainda bem que você tá de pé, eu preciso de ajuda. Sabe o cartaz da matrícula, com um código pra ler no celular?"
        npc_roommate "Era falso! E eu entrei nele e digitei minha senha."
    npc_roommate "A professora [NOME_FAVOR_HELENA] tá no laboratório, com a equipe da rede no telefone. Ela pediu gente pra ajudar."
    menu:
        "Vou agora":
            $ rede_convite = "aceito"
            npc_roommate "Valeu. Vou assim mesmo, de chinelo."
            $ cam25_sai(0)
            hide npc_roommate
            scene black
            with fade
            call rede_abertura from _rede_abertura_convite
            call rede_jogar from _rede_jogar_convite
            call rede_despedida from _rede_despedida_convite
        "Mais tarde":
            npc_roommate "Tranquilo, eu vou lá. Hoje a equipe da rede segura. O painel fica no laboratório didático, se você quiser ver depois."
            $ cam25_sai()
        "Só me conta como foi":
            $ rede_convite = "contado"
            npc_roommate "Beleza. Na volta eu conto."
            $ cam25_sai(0)
            hide npc_roommate
            with dissolve
            scene black
            with fade
            $ set_time(23, 50)
            scene bg quarto_noite
            with fade
            "{i}[NOME_NPC_ROOMMATE] volta perto da meia-noite, com o celular na mão.{/i}"
            show npc_roommate preocupado at rede_lugar(960, 214, 0.72)
            with dissolve
            npc_roommate "Conseguiram fechar! Mas nada segurou sozinho: a senha barrou um, o código barrou outros, e a página falsa só parou na chave de acesso."
            npc_roommate "E já tinha gente lá dentro, acredita? Sorte que cada conta só abria um pedacinho. Aí veio o alerta e derrubaram as sessões."
            npc_roommate "Só que o que saiu, saiu. Amanhã a universidade avisa todo mundo. A minha senha eu já troquei, antes que você pergunte!"
            $ im_registrar_extra(rede_registro_id())
            npc_roommate "O painel ficou lá no laboratório didático, se der vontade de bancar o detetive."
    hide npc_roommate
    scene black
    with fade
    return

label rede_abertura:
    $ time_at_least(22, 0)
    scene bg laboratorio_noite_ativo
    $ favor_historia_pessoa("helena", "thinking", rede_lugar(690, 196, 0.76))
    show npc_roommate preocupado at rede_lugar(1190, 190, 0.76)
    with fade
    if current_route() == "corporativo":
        "{i}Laboratório didático, quinta, dez da noite.{/i}"
    else:
        "{i}Laboratório didático, sexta, dez da noite.{/i}"
    $ cam25_foco(0.62, 0.32, 1.10, t=2.0)
    npc_roommate "Cheguei com reforço! Sabe aquele cartaz da matrícula, o do código? Então... eu digitei a minha senha."
    $ cam25_foco(0.36, 0.32, 1.12, t=2.0)
    favor_helena "Você e mais 41 pessoas, [NOME_NPC_ROOMMATE]. Agora tem alguém de fora usando essas senhas no Portal do Aluno e levando fichas de matrícula: {b}nome, telefone, CPF e foto{/b}."
    $ cam25_foco(0.62, 0.32, 1.12, t=1.6)
    npc_roommate "Agora? Tipo, agora agora?"
    $ cam25_sai(0)
    $ favor_historia_pessoa("helena", "neutral", rede_lugar(690, 196, 0.76))
    $ cam25_foco(0.40, 0.32, 1.08, t=2.0)
    favor_helena "Agora. E que bom que veio mais gente. Senta aqui."
    favor_helena "A equipe da rede tá no telefone comigo, e esse painel desenha o que acontece lá dentro. {b}Você é a seta.{/b} As camadas que ficarem ligadas no fim passam a valer no portal."
    favor_helena "Seu tiro de luz afasta o invasor por um momento, mas quem segura são as camadas. {b}Feche a saída.{/b}"
    $ cam25_sai(0)
    return

label rede_despedida:
    # A tela do jogo acabou de sair de cima do laboratório.
    if rede_concluida:
        $ favor_historia_pessoa("helena", "positive", rede_lugar(690, 196, 0.76))
        favor_helena "O portal fica com as camadas que vocês ligaram. Agora vão dormir."
    else:
        favor_helena "Sem problema, a equipe da rede segura o resto por hoje. O painel fica aqui no laboratório, pra quando você quiser voltar."
    $ renpy.hide("favor_pessoa")
    hide npc_roommate
    with dissolve
    "{i}Você e [NOME_NPC_ROOMMATE] voltam a pé para casa. Ele troca a senha no caminho.{/i}"
    return

# Laboratório didático, no mapa do campus, depois do convite.
label cenario_laboratorio_rede:
    $ cenario_exibir("laboratorio")
    $ favor_historia_pessoa("helena", "neutral", rede_lugar(690, 196, 0.76))
    with dissolve
    if rede_convite is None:
        $ rede_convite = "aceito"
    if rede_concluida:
        favor_helena "O painel continua ligado, com o que aconteceu naquela noite. Pode refazer do seu jeito."
    else:
        $ cam25_foco(0.36, 0.32, 1.08, t=2.0)
        favor_helena "Tá tudo no painel. O [NOME_NPC_ROOMMATE] e mais 41 pessoas digitaram a senha numa página falsa, e alguém usou essas senhas pra levar fichas do Portal do Aluno."
        favor_helena "{b}Você é a seta.{/b} Seu tiro de luz afasta o invasor por um momento, mas quem segura são as camadas. {b}Feche a saída.{/b}"
        $ cam25_sai(0)
    call rede_jogar from _rede_jogar_laboratorio
    $ renpy.dynamic("rede_saida")
    $ rede_saida = _return
    $ renpy.hide("favor_pessoa")
    $ cenario_voltar_campus()
    return rede_saida

# Laço do jogo: cada volta é um ponto de save e de rollback.
# Devolve "nao" (recusou), "parou" (saiu no meio) ou "fim".
label rede_jogar:
    $ renpy.dynamic("rw_audio_activity")
    window hide
    call screen rede_escolha
    if _return == "sair":
        return "nao"
    if _return == "continuar":
        $ rede_entra_sala()
        $ rede_confere()
    else:
        $ rede_comeca(_return)

label rede_laco:
    $ rw_audio_activity = "rede_calma" if rede["fim"] else ("rede_agitada" if rede["sala"] >= 3 else "rede_media")
    call screen rede_tela
    if isinstance(_return, tuple) and _return[0] == "sair":
        jump rede_sair
    $ rede_responde(_return)
    if rede["fim"] and not rede_concluida:
        $ rede_concluida = True
        $ im_registrar_extra(rede_registro_id())
    jump rede_laco

label rede_sair:
    $ RedeTeclas.solta()
    if rede["fase"] == "fim":
        $ rede = None
        return "fim"
    return "parou"
