# As cenas opcionais da Startup: toda uma tem ao menos uma escolha, e cada opção leva a uma reação e volta.
init 1000 python:
    def rw_livre_labels():
        nomes = [n for n in renpy.get_all_labels() if n.startswith("im_startup_") and "." not in n]
        fora = ("im_startup_abertura", "im_startup_s5_fatura", "im_startup_s7_conselho")
        return sorted(n for n in nomes if not n.startswith(fora))

    def rw_livre_idas():
        """(cena, semana, energia). O descanso é o mesmo em toda semana e muda com o cansaço."""
        idas = [(n, None, 8) for n in rw_livre_labels()]
        for n in rw_livre_labels():
            if n.startswith("im_startup_descansar_"):
                idas += [(n, 1, 2), (n, 4, 8), (n, 6, 8)]
        return idas

    def rw_livre_local(nome):
        """Semana e local da cena, como o mapa os daria."""
        p = nome.split("_")
        if p[2] == "descansar":
            return 1, p[3]
        if p[2] in ("mentoria", "retorno"):
            return {"1": 3, "2": 4, "3": 5, "4": 6, "5": 7}.get(p[-1], 6), "cafe"
        semana, acao, alvo = int(p[2][1:]), p[3], "_".join(p[4:])
        if acao in ("observar", "estudar"):
            return semana, alvo
        agenda = ROUTES["startup"]["intermissoes"][semana]["agenda"]
        return semana, next((poi for poi, gente in agenda.items() if alvo in gente), "cafe")

    def rw_livre_prepara(nome, semana=None, energia=8):
        a_semana, poi = rw_livre_local(nome)
        store.im_semana_atual = semana or a_semana
        store.energia_semana = energia
        # O Ítalo só volta para quem já o conheceu.
        if nome == "im_startup_retorno_italo":
            store.npc_encontros = dict(store.npc_encontros, st_npc_italo={"retorno_a_partir": 1})
        op = {"poi": poi, "acao": "conversar", "alvo": ""}
        im_mostrar_local(op)
        return op

    def rw_livre_vezes():
        return {c: sum(t.values()) for c, t in autopiloto.ap.tentadas.items()}

    def rw_livre_falta(antes):
        """Menus desta cena que ainda têm opção sem experimentar."""
        return [c[1] for c, n in rw_livre_vezes().items() if n != antes.get(c, 0) and len(autopiloto.ap.tentadas[c]) < len(c[1])]

default rw_livre_fila = []
default rw_livre_voltas = {}
default rw_livre_faltou = []
default rw_livre_sem_escolha = []
default rw_livre_fim = False

label rw_livre_tudo:
    $ renpy.dynamic("im_op")
    $ chosen_job = "startup"
    $ set_time(15, 0)
    $ rw_livre_fila = rw_livre_idas()
label rw_livre_tudo.volta:
    if rw_livre_fila:
        $ rw_livre_nome = rw_livre_fila[0]
        $ rw_livre_fila = rw_livre_fila[1:]
        $ rw_livre_antes = rw_livre_vezes()
        $ im_op = rw_livre_prepara(*rw_livre_nome)
        call expression rw_livre_nome[0]
        if rw_livre_vezes() == rw_livre_antes:
            $ rw_livre_sem_escolha = rw_livre_sem_escolha + [rw_livre_nome]
        if rw_livre_falta(rw_livre_antes):
            $ rw_livre_voltas = {**rw_livre_voltas, rw_livre_nome: rw_livre_voltas.get(rw_livre_nome, 1) + 1}
            if rw_livre_voltas[rw_livre_nome] <= 8:
                $ rw_livre_fila = [rw_livre_nome] + rw_livre_fila
            else:
                $ rw_livre_faltou = rw_livre_faltou + [(rw_livre_nome, rw_livre_falta(rw_livre_antes))]
        jump rw_livre_tudo.volta
    $ autopiloto.desligar()
    $ print("tempo livre, sem escolha:", rw_livre_sem_escolha, "| opção não vista:", rw_livre_faltou)
    $ rw_livre_fim = True
    "Fim do passeio pelo tempo livre."
    return

label rw_livre_uma:
    $ renpy.dynamic("im_op")
    $ chosen_job = "startup"
    $ im_op = rw_livre_prepara(rw_livre_nome)
    call expression rw_livre_nome
    "Fim desta cena."
    return

testsuite evo_tempo_livre:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        # No menu principal o piloto não anda.
        run Start()
        pause until screen "say"
    after testcase:
        $ autopiloto.desligar()

    # A cena se repete até toda opção dos menus dela ter sido escolhida.
    testcase toda_cena_tem_escolha_e_toda_opcao_volta:
        $ autopiloto.ligar("startup", "primeira")
        run Jump("rw_livre_tudo")
        pause until eval rw_livre_fim timeout 900
        assert eval len(rw_livre_labels()) == 80
        assert eval sorted(set(rw_livre_sem_escolha)) == []
        assert eval rw_livre_faltou == []
        assert eval autopiloto.ap.erros == []
        assert eval autopiloto.ap.imagens_ausentes == [] and autopiloto.ap.imagens_nao_encontradas == []
        assert eval autopiloto.ap.audios_ausentes == []

testsuite evo_tempo_livre_capturas:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        # No menu principal o piloto não anda.
        run Start()
        pause until screen "say"

    testcase escolha:
        parameter indice = list(range(80))
        $ rw_startup.limpar(maior=(indice % 5 == 4), movimento=False)
        $ rw_livre_nome = rw_livre_labels()[indice]
        run Jump("rw_livre_uma")
        advance until screen "choice"
        pause 0.5
        screenshot rw_startup.cap("livre_%02d" % indice)
