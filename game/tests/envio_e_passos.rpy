# O envio da 1.0 atrasa um dia em todos os caminhos, e o post-it do Davi só aparece para quem o viu ser colado.
# O pitch do Vinícius lembra o ensaio da semana 6 só para quem ajudou nele.
# A cópia do roteiro da janela não conta os passos: são seis ou sete, conforme o ensaio.
init python:
    rw_ep_falas = []

    def _rw_ep_ouvir(event, interact=True, what="", **kw):
        if event == "begin":
            rw_ep_falas.append(what or "")

    config.all_character_callbacks.append(_rw_ep_ouvir)

testsuite envio_e_passos:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ player_name = "Alex"

    testcase envio:
        parameter visto = [True, False]
        parameter adiado = [True, False]
        $ chosen_job = "startup"
        $ rw_ep_visto = visto
        $ st_bug_adiado = adiado
        run Jump("rw_ep_envio")
        advance until "Depois do envio."
        $ rw_ep_tudo = " ".join(rw_ep_falas)
        assert eval rw_ep_tudo.count("Na quinta") == 1 and rw_ep_tudo.count("envia a 1.0 para as lojas") == 1
        assert eval ("post-it" in rw_ep_tudo) == visto
        assert eval ("o dia acabou" in rw_ep_tudo) == (not adiado) and ("um dia" in rw_ep_tudo) == adiado

    testcase copias:
        parameter reversao = ["pausa", "marca"]
        $ chosen_job = "corporativo"
        $ co_ensaio_reversao = reversao
        run Jump("rw_ep_copias")
        advance until screen "choice"
        click "E se não der zero?"
        advance until "Depois das cópias."
        $ rw_ep_tudo = " ".join(rw_ep_falas)
        assert eval "Separei uma cópia do roteiro" in rw_ep_tudo and "seis passos" not in rw_ep_tudo

    # Quem ajudou no ensaio da semana 6 já viu saírem mercado e concorrentes.
    testcase pitch:
        parameter ensaiou = [True, False]
        $ chosen_job = "startup"
        $ rw_ep_visto = ensaiou
        run Jump("rw_ep_pitch")
        advance until screen "choice"
        click "O problema, quem volta a usar e a Bia com o app na mão"
        advance until "Depois do caderno."
        $ rw_ep_tudo = " ".join(rw_ep_falas)
        assert eval ("ensaio da Maré" in rw_ep_tudo) == ensaiou
        assert eval ("slide dos concorrentes" in rw_ep_tudo) == (not ensaiou)

label rw_ep_pitch:
    scene bg demo_day_coxia
    $ rw_ep_falas.clear()
    if rw_ep_visto:
        $ im_iniciar(6)
        $ im_registro_bloco()["acoes"].append(("aceleradora", "ajudar", "st_ceo"))
    $ im_iniciar(8)
    call evolucao_vinicius_caderno
    "Depois do caderno."
    return

label rw_ep_envio:
    scene bg startup_coworking_tarde
    $ rw_ep_falas.clear()
    $ im_iniciar(7)
    if rw_ep_visto:
        $ im_registro_bloco()["acoes"].append(("sala_vidro", "ajudar", "st_mobile"))
    call st_17_envio_atrasa
    call st_17_envio_quinta
    "Depois do envio."
    return

label rw_ep_copias:
    scene bg compasso_escritorio_noite
    $ rw_ep_falas.clear()
    $ im_iniciar(8)
    $ im_local = "baia"
    call im_corporativo_s8_conversar_co_qualidade
    "Depois das cópias."
    return
