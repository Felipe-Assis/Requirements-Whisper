# Mentoria 3 da Saúde: a troca de contato com Sônia só é oferecida com ela presente
# (de volta ao balcão), nunca depois de a doutora puxar o jogador para o corredor.
# Roda a cena real, sem rede.
label rw_sonia_cena:
    $ chosen_job = "saude"
    $ im_semana_atual = 3
    $ renpy.dynamic("rw_poi")
    $ rw_poi = next((p["id"] for p in im_pois(3)), im_local)
    $ im_local = rw_poi
    call im_saude_mentoria_3
    "Fim da cena."
    return

init python:
    def rw_sonia_presente():
        return "saude_npc_recepcao" in renpy.get_showing_tags("master")

    def rw_sonia_estado():
        return (store.contato_saude_npc_recepcao, store.amizade_saude_npc_recepcao,
                sorted(store.contacts), store.game_hour, store.game_minute)

testsuite mentoria_saude_sonia:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ contato_saude_npc_recepcao = False
        $ renpy._rw_sonia_antes = rw_sonia_estado()

    testcase oferta_com_a_sonia_presente_e_recusa_nao_salva_contato:
        run Jump("rw_sonia_cena")
        advance until screen "choice"
        assert eval rw_sonia_presente()
        assert eval "chat_conhecidos" and "saude_npc_recepcao" in chat_conhecidos
        click "Deixar a troca de contato"
        advance until "Fim da cena."
        assert eval not contato_saude_npc_recepcao
        assert eval rw_sonia_estado()[:3] == renpy._rw_sonia_antes[:3]

    testcase aceite_salva_o_contato_uma_vez_com_a_sonia_presente:
        run Jump("rw_sonia_cena")
        advance until screen "choice"
        assert eval rw_sonia_presente()
        click "Trocar contato com"
        advance until "Fim da cena."
        assert eval contato_saude_npc_recepcao
        assert eval sorted(contacts).count("saude_npc_recepcao") <= 1

    testcase repetir_a_cena_depois_do_aceite_nao_oferece_de_novo:
        run Jump("rw_sonia_cena")
        advance until screen "choice"
        click "Trocar contato com"
        advance until "Fim da cena."
        $ rw_depois = rw_sonia_estado()
        run Jump("rw_sonia_cena")
        advance until "Fim da cena."
        assert eval rw_sonia_estado()[:3] == rw_depois[:3]

    testcase repetir_depois_da_recusa_oferece_de_novo_com_ela_presente:
        run Jump("rw_sonia_cena")
        advance until screen "choice"
        click "Deixar a troca de contato"
        advance until "Fim da cena."
        run Jump("rw_sonia_cena")
        advance until screen "choice"
        assert eval rw_sonia_presente()
        click "Deixar a troca de contato"
        advance until "Fim da cena."

    testcase carregar_no_menu_da_oferta_mantem_a_sonia_presente:
        run Jump("rw_sonia_cena")
        advance until screen "choice"
        run FileSave("sonia-oferta-teste", confirm=False)
        run FileLoad("sonia-oferta-teste", confirm=False)
        pause until screen "choice"
        assert eval rw_sonia_presente()
        click "Trocar contato com"
        advance until "Fim da cena."
        assert eval contato_saude_npc_recepcao
