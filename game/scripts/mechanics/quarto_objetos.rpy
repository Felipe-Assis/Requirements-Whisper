# Os recortes excluem margens transparentes da geração. Fundo e objetos
# compartilham perspectiva/luz; a coleta e seus minutos ficam na cena.
init python:
    # Manhã e noite são o mesmo quarto, no mesmo ângulo: as posições valem para as duas.
    QUARTO_OBJETOS = {
        "notebook": {
            "nome": _("Notebook"),
            "arquivo": "images/evolucao/quarto/notebook_fechado_quarto.webp",
            "recorte": (80, 32, 380, 90),
            "tamanho": (190, 45), "pos": (1606, 556),
            "dica": _("Na escrivaninha. Primeiro, o currículo."),
        },
        "celular": {
            "nome": _("Celular"),
            "arquivo": "images/evolucao/quarto/celular_em_pe_manha.webp",
            "recorte": (0, 0, 180, 230),
            "tamanho": (76, 97), "pos": (226, 592),
            "dica": _("No criado-mudo. Chegaram oportunidades de estágio."),
        },
    }

    # Fim do dia: a caneca e o bilhete respondem com uma frase de quem joga, só sobre o que já aconteceu
    # na rota até aquela semana. (a partir da semana, caneca, bilhete)
    QUARTO_FRASES = {
        "startup": (
            (1, _("O primeiro gasto que eu lancei no GranaGo foi um café de R$ 5."),
                _("“Anotar a hora, o lugar e o que eu fiz.” Pedido da Tainá, no primeiro dia.")),
            (2, _("Esse café foi no dia da conta errada."),
                _("“Total errado: quinze.” Copiei da parede de vidro da Lorena.")),
            (4, _("Esse café foi no dia do quadro cheio de setas. O Otávio nem levantou a voz."),
                _("“E se a rede cair no meio?” Agora eu pergunto isso até no ônibus.")),
            (8, _("Lancei um café de R$ 5 no túnel. O sinal sumiu e, quando voltou, só tinha um café na lista."),
                _("“A Bia falou no palco.” Escrevi para não esquecer que eu estava lá.")),
        ),
        "saude": (
            (1, _("Esse café foi no dia em que a Emily me apresentou a equipe inteira de uma vez."),
                _("Oito nomes numa lista. No fim do dia eu ainda trocava dois.")),
            (2, _("Esse café foi no dia da entrevista com as doutoras."),
                _("“Peça um caso que aconteceu.” Foi assim que apareceu o histórico perdido no plantão.")),
            (5, _("Esse café foi na semana do bolo do Mateus. Ele não desconfiou de nada."),
                _("“Hoje eu não quero ouvir falar de bug.” Aí o Joseph pediu um brigadeiro.")),
            (8, _("Esse café foi no dia em que o sistema chegou na clínica."),
                _("“E com mais de mil pacientes?” Essa pergunta eu não esqueço mais.")),
        ),
        "corporativo": (
            (1, _("A caneca do Jorge está no trabalho desde 2008. A minha chegou agora."),
                _("“48213, Resolvido.” Só isso. Nem uma linha do que foi feito.")),
            (2, _("Esse café foi no dia da rotina de 2013, a que fecha chamado sozinha."),
                _("“NAO MEXER.” O Jorge escreveu em 2010, e ninguém mexeu.")),
            (4, _("Nunca contei tanto as horas de um chamado. Setenta e duas."),
                _("“Quem abriu o chamado entende o que está escrito?” Leio isso antes de fechar qualquer coisa.")),
            (8, _("Esse café foi na madrugada da virada. Tinha pizza pela metade do lado."),
                _("Os seis passos da virada, na ordem. Risquei um por um.")),
        ),
    }
    QUARTO_FIM_DO_DIA = {"caneca": _("Caneca"), "bilhete": _("Bilhete")}
    # Com a pausa da rotina no roteiro (co_ensaio), a virada tem sete passos.
    QUARTO_SETE_PASSOS = _("Risquei os seis primeiros e ainda faltava o sétimo. O Jorge religou a rotina antes das quatro.")

    def quarto_ja_aconteceu(objeto):
        """A semana 8 começa antes do túnel, do palco e da virada: até lá, vale a frase anterior."""
        rota = current_route()
        if rota == "startup" and objeto == "caneca":
            return bool(store.st_tunel) and store.st_tunel["etapa"] == "voltou"
        if rota == "startup":
            return "u5" in store.cg_vistas
        if rota == "corporativo":
            # A ilustração c3 é a chegada à torre. Estas etapas vêm depois do último passo.
            return store.telas_etapa in ("janela_ligado", "reaberto")
        return True

    def quarto_frase(objeto):
        semana = agenda_semana_visivel()
        if semana == 8 and not quarto_ja_aconteceu(objeto):
            semana = 7
        rota = current_route()
        if semana == 8 and rota == "corporativo" and objeto == "bilhete" and store.co_ensaio_reversao == "pausa":
            return __(QUARTO_SETE_PASSOS)
        frases = QUARTO_FRASES[rota]
        linha = next((f for f in reversed(frases) if f[0] <= semana), frases[0])
        return __(linha[1 if objeto == "caneca" else 2])

    def quarto_fim_do_dia_visivel():
        # Só com o quarto vazio e aceso: a camada fica por cima de quem estiver em cena.
        return (favor_quarto_visivel() and not store.cg_ativa and renpy.showing("bg quarto_noite")
                and set(renpy.get_showing_tags("master")) <= {"bg"})

    def quarto_mural_progresso():
        # Semana e reservas não comprovam aprendizagem nem entrega.
        rota = current_route()
        marcos = {
            "saude": ("saude_reg_inspecao", __("Fagerström revisado")),
            "startup": ("st_reg_metricas", __("Métricas combinadas")),
            "corporativo": ("co_reg_transicao", __("Transição registrada")),
        }
        registro, titulo = marcos.get(rota, (None, ""))
        linhas = [titulo] if registro in store.registros else []
        entrega = projeto_entrega(rota)
        if entrega:
            linhas.append(__("Demonstração · revisão {n}").format(n=entrega["revisao"]))
        return linhas

    def quarto_objeto_imagem(oid, destaque=False):
        dados = QUARTO_OBJETOS[oid]
        return Transform(dados["arquivo"], crop=dados["recorte"],
                         xysize=dados["tamanho"],
                         matrixcolor=BrightnessMatrix(0.18) if destaque else None)

label quarto_pegar(alvo):
    if alvo not in QUARTO_OBJETOS or getattr(store, "item_" + alvo, False):
        return
    # Os objetos são desenhados sobre o fundo: uma ilustração que tenha sobrado os deixaria soltos no ar.
    $ cg_retirar(animar=False, restaurar=False)
    hide screen quarto_ambiente
    window hide
    call screen quarto_objetos(alvo)
    show screen quarto_ambiente(alvo)
    window auto
    return

screen quarto_ambiente(oculto=None):
    # Abaixo da caixa de fala.
    zorder -1
    for oid, dados in QUARTO_OBJETOS.items():
        if oid != oculto and not getattr(store, "item_" + oid, False):
            add quarto_objeto_imagem(oid) pos dados["pos"]
    # Foto que o jogador deixou no mural numa partida anterior (epilogo_vivo.rpy).
    # Não dá item, ponto nem registro; sai com um toque.
    # As mais antigas ficam menores, cada uma com o próprio coração.
    $ fotos = epi_lembrancas()
    $ lembranca = fotos[0] if fotos else None
    if lembranca:
        if len(fotos) == 1:
            use curta_foto_parede(lembranca, 0, QUARTO_MURAL_FOTO, 304, 171)
        else:
            use curta_foto_parede(lembranca, 0, (134, 120), 226, 127)
            for i, foto in enumerate(fotos[1:5]):
                use curta_foto_parede(foto, i + 1, ((384, 120), (384, 190), (134, 282), (250, 282))[i], 84, 47)
        # Com mais de uma na cortiça, o botão diz qual sai.
        textbutton (_("Tirar a foto do mural") if len(fotos) == 1 else __("Tirar: {legenda}").format(legenda=epi_legenda(lembranca["cg"]))):
            style "epi_etiqueta"
            id "quarto_foto_tirar"
            anchor (0.5, 0.0)
            pos (QUARTO_MURAL_FOTO[0] + 155, QUARTO_MURAL_FOTO[1] + 252)
            text_size epi_tam(22)
            action Function(epi_tirar_lembranca)
            alt (__("Tirar a foto do mural: {legenda}").format(legenda=epi_legenda(lembranca["cg"])))

screen quarto_objetos(alvo):
    modal True
    zorder 30
    key "K_RETURN" action Return(alvo)
    key "K_KP_ENTER" action Return(alvo)
    default foco = ""
    $ objeto = QUARTO_OBJETOS[alvo]
    $ tam = 32 if texto_maior_ativo() else 26

    for oid, dados in QUARTO_OBJETOS.items():
        if not getattr(store, "item_" + oid, False):
            if oid == alvo:
                imagebutton:
                    id ("quarto_obj_" + oid)
                    pos dados["pos"]
                    idle quarto_objeto_imagem(oid)
                    hover quarto_objeto_imagem(oid, True)
                    action Return(oid)
                    hovered SetScreenVariable("foco", oid)
                    unhovered SetScreenVariable("foco", "")
                    alt (__("Pegar {nome}. {dica}").format(nome=__(dados["nome"]), dica=__(dados["dica"])))
            else:
                add quarto_objeto_imagem(oid) pos dados["pos"]

    if foco:
        $ focado = QUARTO_OBJETOS[foco]
        frame:
            pos (focado["pos"][0], focado["pos"][1] - 56)
            background Solid("#152e38df")
            padding (12, 7)
            text focado["nome"] size 24 color "#f4eee3"

    frame:
        align (0.5, 0.92)
        xsize 960
        background Solid("#f4eee3f5")
        padding (28, 20)
        vbox:
            spacing 10
            text _("Antes de sair") size 34 color "#17343e"
            text objeto["dica"] size tam color "#17343e"
            hbox:
                spacing 24
                textbutton (__("Pegar {nome}").format(nome=__(objeto["nome"]))):
                    style "nb_botao"
                    id "quarto_pegar"
                    action Return(alvo)
                    default_focus True
                text _("Clique no objeto ou pressione Enter."):
                    size 22 color "#405c62" yalign 0.5

# ---------------- no fim do dia ----------------

transform quarto_coisa_noite:
    matrixcolor TintMatrix("#ffd9ae") * BrightnessMatrix(-0.10)

# Na camada dos objetos do quarto: a câmera os leva junto com o fundo. Essa camada fica abaixo da que
# avança a fala, por isso o toque mora em outra tela, por cima.
screen quarto_fim_do_dia():
    layer "quarto"
    if quarto_fim_do_dia_visivel():
        add Transform("images/evolucao/portfolio/caneca.webp", crop=(120, 110, 570, 520), xysize=(66, 60)) at quarto_coisa_noite:
            pos (341, 621)
        add Transform(Fixed(Solid("#efdf9d"), Solid("#5b5130", xysize=(44, 3), pos=(9, 16)), Solid("#5b5130", xysize=(38, 3), pos=(9, 28)),
                            Solid("#5b5130", xysize=(24, 3), pos=(9, 40)), xysize=(62, 62)), rotate=-4, rotate_pad=False,
                      matrixcolor=TintMatrix("#c3c4ea")) pos (1491, 385)

screen quarto_fim_do_dia_toque():
    zorder -1
    if quarto_fim_do_dia_visivel() and not cam_ativo:
        for oid, lugar in (("caneca", (328, 607)), ("bilhete", (1476, 372))):
            button:
                style "empty"
                id ("quarto_noite_" + oid)
                pos lugar
                xysize (92, 88)
                hover_background Transform(rw_placa("#ffffff30", "#ffe39a", foco=True), xysize=(92, 88))
                action Show("quarto_lembra", oid=oid)
                alt __(QUARTO_FIM_DO_DIA[oid])

screen quarto_lembra(oid):
    modal True
    zorder 96
    $ fechar = Hide("quarto_lembra")
    key "game_menu" action fechar
    button:
        style "empty"
        xysize (1920, 1080)
        id "quarto_lembra_fechar"
        default_focus True
        action fechar
        alt (quarto_frase(oid) + " " + __("Fechar."))
        frame:
            background rw_placa("#fffdf6", "#5e5444")
            padding (40, 28)
            align (0.5, 0.5)
            xmaximum 1000
            text quarto_frase(oid) color "#1d2a30" size epi_tam(32) xmaximum 920 id "quarto_lembra_frase" substitute False

init python:
    config.overlay_screens.extend(["quarto_fim_do_dia", "quarto_fim_do_dia_toque"])
