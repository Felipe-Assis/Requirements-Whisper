label scene_1_quarto:
    $ player_gender = ""
    $ player_name = ""
    $ player_age = ""

    # Sem marca de gênero até o currículo: quem joga ainda não disse como quer ser tratado.
    $ renpy.dynamic("abertura_direto")
    $ abertura_direto = False
    $ set_time(6, 55)
    # Só o mar e a rua até o despertador; a música da casa entra com ele.
    $ rw_pausa_musica = True
    call abertura_mar from _abertura_mar
    if persistent.abertura_vista:
        menu:
            "Rio de Janeiro, uma segunda-feira de janeiro. São quase sete da manhã."
            "Ver a manhã":
                pass
            "Ir direto ao currículo":
                $ abertura_direto = True
    if abertura_direto:
        call abertura_atalho from _abertura_atalho
    else:
        call abertura_manha from _abertura_manha
    $ persistent.abertura_vista = True
    show screen inventory_button
    $ show_clock = True

    # Preenchendo o currículo
    "Você liga o notebook e abre o currículo. Antes das vagas, ele precisa de uma atualização."
    # Na camada dos objetos do quarto: a câmera move o notebook junto com a mesa.
    show item notebook_aberto as notebook at notebook_na_mesa onlayer quarto
    pause 0.6
    $ advance_minutes(3)

    # Formulário do currículo na janela do notebook (nome opcional: vazio vira Alex).
    call curriculo_preencher from _scene_1_curriculo
    $ advance_minutes(2)

    # A idade não é mais pedida (player_age segue com o default "").
    $ advance_minutes(2)

    play sound "audio/effects/computer_typing.ogg"
    $ advance_minutes(4)
    # A foto do mural (partida anterior) é uma tela presa ao fundo: com ela, a câmera fica parada.
    if not epi_lembranca():
        $ cam25_foco(0.75, 0.38, z=1.16, t=3.0, desfoque=0.0)
    "Você puxa a cadeira para mais perto da escrivaninha e começa a procurar as melhores vagas." id scene_1_quarto_89391fc9
    $ cam25_sai()
    $ advance_minutes(1)

#     # --- CHAT INTEGRADO ---
#     $ chat_history = []
#     "Talvez seja uma boa hora para tirar uma dúvida com o assistente virtual da universidade sobre os requisitos das vagas na área de TI."
#     call chat_amigo
#     "Conversa finalizada."
#     $ advance_minutes(3)
#     # ----------------------

    call joice_apresentacao from _joice_antes_vagas
    "Três vagas de estágio entraram no portal hoje."
    $ advance_minutes(4)

    # Portal: comparar e abrir detalhes não escolhem nada; só a candidatura confirmada.
    call portal_vagas_candidatura from _scene_1_portal_vagas
    if _return == "saude":
        "{i}Projeto: Desenvolvimento do ByeByeFumo – sistema web para acompanhamento clínico de pacientes do [NOME_INSTITUTO_SAUDE].{/i}" id scene_1_quarto_391c4e45
    elif _return == "startup":
        "{i}Vaga: estágio em desenvolvimento mobile na GranaGo, que faz o app de mesmo nome para universitários controlarem os gastos do mês.{/i}"
    elif _return == "corporativo":
        "{i}Vaga: estágio no Grupo Vértice, distribuidora de energia, na equipe que mantém o SGC, o sistema de chamados internos usado desde 2008.{/i}"
    else:
        call scene_1_quarto_vaga_legado from _scene_1_vaga_legado
    $ advance_minutes(4)

    $ rw_audio_sfx("candidatura_enviada", 1.0)
    $ advance_minutes(1)
    "Você clica em Enviar. Pouco depois, uma resposta chega à sua caixa de entrada."
    call convite_candidatura from _scene_1_convite
    "Você termina de ler o convite e começa a separar o que vai levar." id scene_1_quarto_a31140ae
    hide notebook onlayer quarto
    with dissolve
    # Adicionando a mochila agora, como gesto simbólico de se preparar para sair
    show item mochila as mochila at objeto_detalhe
    $ add_to_inventory("mochila")
    # Guia pulável pelas telas reais; pode ser revisto nas Preferências.
    call tutorial_guiado from _scene_1_guia
    "Você pode rever esse guia de uso nas Preferências, quando quiser."
    pause 0.6
    hide mochila with dissolve

    show item garrafinha as garrafinha at objeto_detalhe
    with dissolve
    "Ah, quase esqueci da minha garrafinha!"
    $ add_to_inventory("garrafinha")
    pause 0.6
    hide garrafinha with dissolve

    "Você troca de roupa, arruma o cabelo e confere no espelho se está apresentável. Chegou a hora." id scene_1_quarto_dfd7546f
    $ advance_minutes(2)

    stop music fadeout 1.5
    "Tudo pronto. Agora é só sair no horário combinado." id scene_1_quarto_1cfa7337
    pause 0.8
    hide screen quarto_ambiente
    scene black with fade

    jump scene_2_escritorio


# O mar do primeiro quadro. A água entra com o nome do fundo, porque o som do lugar depende dele.
label abertura_mar:
    scene bg praia_areia_manha
    $ renpy.show(("bg", "praia_areia_manha"), what=mar_vivo("manha"))
    with fade
    return


# Quem já viu a manhã pula para a escrivaninha, com os mesmos objetos e no mesmo horário.
init python:
    def abertura_guardar_vo():
        store.contato_vo = True
        conversa_entregar("vo", "vo_gaveta", "vo", __("E não vai pegar qualquer serviço por causa de dinheiro, hein? Tem mais na gaveta."), audio="audio/voz/vo/abertura_manha_ba2ccc03.ogg", lida=True)

label abertura_atalho:
    $ rw_pausa_musica = False
    scene bg quarto_manha
    $ add_to_inventory("notebook")
    $ add_to_inventory("celular")
    $ add_to_inventory("bloco_de_notas")
    $ add_to_inventory("caneta")
    show screen quarto_ambiente
    with fade
    # A manhã aconteceu do mesmo jeito: o áudio da Vó também está no celular.
    $ set_time(7, 3)
    $ abertura_guardar_vo()
    $ set_time(7, 20)
    return


label abertura_manha:
    window hide
    $ cam25_foco(0.60, 0.42, z=1.10, t=9.0, prof=0.0, desfoque=0.0)
    show screen abertura_letreiro(_("Rio de Janeiro"), _("Brasil. Uma segunda-feira de janeiro, quase sete da manhã."))
    # Só a água por alguns segundos. Um toque adianta, e sem movimento não há o que esperar.
    $ renpy.pause(5.2 if im_animacoes_ligadas() else 0.8)
    window auto
    "O calor já chegou. Os turistas, ainda não."

    window hide
    hide screen abertura_letreiro
    $ cidade_mostrar_plano("republica_manha_gente")
    with corte_de_plano
    $ cam25_foco(0.70, 0.50, z=1.12, t=7.0, prof=0.0, desfoque=0.0)
    show screen abertura_letreiro(_("Laranjeiras"), _("República das Amendoeiras, a quinze minutos de ônibus da praia."))
    $ renpy.pause(2.6 if im_animacoes_ligadas() else 0.8)
    window auto
    "A padaria já entregou o pão da rua. Aqui dentro, o despertador é o seu."

    # Corte seco: o despertador interrompe a rua.
    $ rw_pausa_musica = False
    $ set_time(7, 0)
    hide screen abertura_letreiro
    $ cam25_corta()
    scene bg quarto_manha_cabeceira
    $ cam25_foco(0.10, 0.50, z=1.70, t=0.0, prof=0.0, desfoque=0.0)
    play sound "audio/local/sfx/alarm_clock.ogg" volume .20
    menu:
        "BIP BIP BIP."
        "Desligar o despertador":
            stop sound
    $ cam25_foco(0.60, 0.50, z=1.12, t=3.0, prof=0.0, desfoque=0.0)
    menu:
        abertura_porta "Você pediu pra eu te acordar, hein! Só saio daqui quando ouvir os dois pés no chão."
        "Pôr um pé no chão":
            $ rw_audio_sfx("walk_wood", 0.8)
    menu:
        npc_roommate "Um."
        "Bater o mesmo pé de novo":
            $ rw_audio_sfx("walk_wood", 0.8)
            menu:
                npc_roommate "Um de novo."
                "Levantar":
                    pass
        "Levantar":
            pass
    $ rw_audio_sfx("walk_wood", 0.8)
    $ cam25_sai(2.0)
    npc_roommate "Aí! Tem café."
    $ advance_minutes(3)

    # O celular vai junto para a cozinha.
    $ cam25_corta()
    scene bg quarto_manha
    show screen quarto_ambiente
    with corte_de_plano
    "Seu celular vibra com uma notificação sobre oportunidades de estágio." id scene_1_quarto_7ca58c27
    call quarto_pegar("celular") from _quarto_pegar_celular
    $ add_to_inventory("celular")
    # O aviso da mochila espera os menus da cozinha: sem isto, voltava por cima do Rafa.
    $ renpy.pause(2.0 if im_animacoes_ligadas() else 1.2)
    $ hud_avisos_limpar()
    hide screen quarto_ambiente

    scene bg favor_republica_cozinha
    $ geladeira_prende("manha")
    with fade
    $ cam25_foco(0.72, 0.42, z=1.70, t=4.0, prof=0.0, desfoque=0.0)
    menu (coluna=(430, 700)):
        "A lista de compras está presa na geladeira, por cima de outro papel."
        "Levantar a lista":
            $ rw_audio_gesto("paper_slide", 1.)
    show screen geladeira_papeis(("lista", "escala"), 1310)
    with dissolve
    menu (coluna=(430, 700)):
        "Embaixo está a escala da louça, com um QR code. Foi você que fez e prendeu ali, em novembro."
        "Apontar o celular":
            $ rw_audio_sfx("phone_pick")
    show screen geladeira_papeis(("escala", "celular"))
    with dissolve
    "Funciona. Só que, em casa, ninguém usa."
    hide screen geladeira_papeis
    with dissolve
    $ cam25_sai(1.2)
    pause 1.0
    show npc_roommate base_positive at planos_pessoa(700, 1500, 0.92)
    with dissolve
    npc_roommate "Usei o restinho do pó. Bota café na lista aí?"
    hide npc_roommate
    show screen geladeira_papeis(("contas",))
    with dissolve
    "Do lado fica a planilha dele, com as contas da casa. Em março, ele pôs um ponto de interrogação, a lápis."
    hide screen geladeira_papeis
    with dissolve
    $ rw_audio_sfx("cell_vibration_message")
    abertura_vo "(mensagem de voz) E não vai pegar qualquer serviço por causa de dinheiro, hein? Tem mais na gaveta."
    # O áudio fica na conversa com ela, para ouvir de novo.
    $ abertura_guardar_vo()
    "{i}Não tem. Eu vi a gaveta no Natal.{/i}"
    $ advance_minutes(12)

    $ cam25_corta()
    $ geladeira_solta()
    scene bg quarto_manha
    show screen quarto_ambiente
    $ cg_mostrar("t1")
    "{i}Hoje entram três vagas no portal. Oito semanas, com bolsa. Se eu pegar uma, dá pra pagar março?{/i}"
    "{i}E se me perguntarem o que eu já fiz? Uma escala de louça que virou suporte de lista de compras.{/i}"
    $ cg_retirar()
    call quarto_pegar("notebook") from _quarto_pegar_notebook
    $ add_to_inventory("notebook")
    $ add_to_inventory("bloco_de_notas")
    $ add_to_inventory("caneta")
    "O bloco de notas e a caneta azul vão junto, para o que aparecer."
    $ advance_minutes(5)
    return


# Formulário original (input + menu). Fica como alternativa se a tela do
# currículo devolver algo inválido, e preserva o caminho de saves antigos.
label scene_1_quarto_curriculo_legado:
    # Nome opcional (vazio vira Alex). O nome aparece nas falas, então { e [
    # não podem entrar: viram tags ou interpolação do Ren'Py.
    $ player_name = renpy.input(_("Nome do personagem (opcional; tecle Enter para usar Alex):"), length=24, exclude="{}[]\\")
    $ player_name = player_name.replace("{", "").replace("[", "").strip() or "Alex"

    menu:
        "Qual seu gênero?"
        "Feminino":
            $ player_gender = "Feminino"
        "Masculino":
            $ player_gender = "Masculino"
        "Outro":
            $ player_gender = "Outro"
    $ advance_minutes(2)
    return


# Menu original das três vagas. Só roda se o portal não devolver uma rota.
label scene_1_quarto_vaga_legado:
    menu:
        "Para qual vaga deseja se candidatar?"
        "1. Participar do desenvolvimento de um sistema web para a área da saúde, em parceria com uma universidade":
            $ chosen_job = "saude"
            "Você sente um frio na barriga, mas a ideia de contribuir em um projeto que pode impactar a vida das pessoas te anima."
            "{i}Projeto: Desenvolvimento do ByeByeFumo – sistema web para acompanhamento clínico de pacientes do [NOME_INSTITUTO_SAUDE].{/i}"
            "O desafio é grande: envolverá desde a coleta de requisitos com profissionais de saúde até o desenvolvimento de dashboards e integração com um app de celular."
            "Você aprenderia a fazer tudo isso enquanto ajuda quem atende os pacientes do Instituto."
        "2. Desenvolvimento mobile em uma startup de tecnologia voltada para educação financeira":
            $ chosen_job = "startup"
            "{i}Vaga: estágio em desenvolvimento mobile na GranaGo, que faz o app de mesmo nome para universitários controlarem os gastos do mês.{/i}"
            "Numa startup, o que você está fazendo hoje pode mudar de uma hora para outra."
            "Com pouca gente na equipe e tanta ideia para testar, será que dá para aprender e crescer mais rápido?"
        "3. Estágio em manutenção de sistemas legados em uma grande corporação nacional":
            $ chosen_job = "corporativo"
            "{i}Vaga: estágio no Grupo Vértice, distribuidora de energia, na equipe que mantém o SGC, o sistema de chamados internos usado desde 2008.{/i}"
            "É uma empresa tradicional. Você pensa nos benefícios, na estabilidade e em como seria trabalhar lá." id scene_1_quarto_824b7f29
            "Talvez seja uma boa forma de entender a rotina e os processos de equipes grandes."
    return
