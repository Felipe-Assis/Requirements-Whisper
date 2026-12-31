# O corpo da história está em favor_historia_campus_avesso_cena. Este envelope garante a limpeza da cena (sprites
# de pessoas e animais) em qualquer saída: recusa, adiamento, folha cancelada ou fim normal. Só some o que a
# história trouxe; o fundo e as imagens que o chamador já tinha na tela ficam como estavam.
label favor_historia_campus_avesso(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_campus_avesso_cena(etapa) from _favor_historia_campus_avesso_cena
    $ fh_cena_ok = _return
    $ cam25_sai(0)
    $ favor_cena_restaurar(fh_cena_antes)
    return fh_cena_ok

label favor_historia_campus_avesso_cena(etapa="preparar"):
    $ set_available("all")
    # O segundo passeio acontece ao ar livre: a praça, na luz do horário (a semana pede "outra luz").
    if etapa == "evento":
        $ g1_tira_gente()
        # Pelo nome: com "show expression ... as bg" o fundo fica sem nome e o piso da praça não vale.
        $ renpy.show(("bg", favor_bg_externo("favor_praca")))
        $ campus_folha_no_banco()
        # Primeiro só o banco e a folha, de perto. Com prof baixo o fundo amplia junto com a câmera.
        $ cam25_foco(0.1, 0.85, z=1.7, t=0, prof=1.0, desfoque=0.0)
        with corte_de_plano
    elif etapa == "preparar":
        # Ao pé do mural, com o cartaz na mão.
        $ campus_corte("quadro")
        show expression campus_joice_pose("mural") as joice at g1_pe(1130, 0.68)
        with corte_de_plano
        $ cam25_foco(0.6, 0.2, z=1.1, t=2.8)
    elif etapa == "selecionar":
        $ campus_corte("mesa")
        show expression campus_joice_mesa("neutral") as joice at campus_enquadramento()
        with corte_de_plano
    if etapa == "preparar":
        "{i}[NOME_JOICE] alinha o cartaz com a quina do mural, dá um passo para trás e desiste.{/i}"
        joice "Pronto, agora o cartaz tá reto e o prédio parece torto. É pra contar o campus em três imagens. Se vai pro concurso, pro mural ou pra um álbum, a gente escolhe depois."
        joice "É meia hora hoje, outro passeio em outra semana e mais quinze minutos pra escolher. Sem sair correndo atrás de foto, tá?"
        call favor_historia_convite("campus_avesso")
        if not _return:
            joice "Tudo bem, o campus aguenta ficar sem o nosso ensaio."
            hide joice
            return False
        call screen favor_folha(_("A primeira borda"), [(_("Prévia, ainda sem foto"), _("Banco reparado, placa de silêncio e janelas do corredor. Escolha o que fez você parar."))] + [FAVOR_CAMPUS_QUADROS[q] for q in CAMPUS_PRIMEIRA_BORDA], [("lugar", _("O banco visto entre as plantas"), _("Um remendo aparece no assento. Alguém cuidou dele antes de você reparar.")), ("engracado", _("A placa de silêncio e o carrinho"), _("Placa enorme, carrinho refletido, nenhuma pessoa identificável. Parece uma fotografia que faz barulho.")), ("linhas", _("As janelas e a persiana pela metade"), _("Uma persiana interrompe a repetição. Mantê-la conta outra coisa sobre o lugar."))], origem=_("Primeiro passeio · não fotografar antes de confirmar"))
        if _return is False:
            hide joice
            return False
        $ favor_escolher("campus_avesso", "direcao", _return)
        # Quem passa entra pela porta, do outro lado da sala.
        show expression favor_joice_imagem("neutral") as joice at g1_pe(1130, 0.68)
        with None
        show colega_optativa neutral at g1_pe(470, 0.62)
        with dissolve
        $ cam25_foco(0.24, 0.28, z=1.2, t=1.0)
        $ foto_restricao = "pedido"
        "Pessoa no corredor" "Oi! Eu não quero aparecer na foto, tá?"
        "{i}Você baixa o celular: ainda não tinha fotografado.{/i}"
        menu (tipo="conversa"):
            "Esperar a pessoa passar":
                $ favor_escolher("campus_avesso", "terceiro", "esperar")
                hide colega_optativa
                $ foto_restricao = None
                with dissolve
                $ cam25_foco(0.6, 0.25, z=1.14, t=1.2)
                joice "A sombra mudou enquanto a gente esperava! Vamos ficar com ela assim?"
            "Mudar o ângulo antes de fotografar":
                $ favor_escolher("campus_avesso", "terceiro", "angulo")
                hide colega_optativa
                $ foto_restricao = None
                with dissolve
                $ cam25_foco(0.72, 0.2, z=1.24, t=1.4)
                joice "Vem ver esse pedaço da parede! Antes nem aparecia."
        "{i}Você confirma o enquadramento livre de terceiros e tira a primeira fotografia. A outra pessoa não fica em nenhuma cópia.{/i}"
        $ favor_escolher("campus_avesso", "primeiro_passeio", True)
        $ favor_retornar("campus_avesso", "preparar")
    elif etapa == "evento":
        "{i}Outra semana, outra luz no mesmo lugar. Uma folha caiu sobre o banco.{/i}"
        $ g1_tira_gente()
        $ cam25_sai(0)
        $ g1_folhas("tufo")
        show expression campus_joice_pose("celular") as joice at g1_pe(880, 0.70)
        with corte_de_plano
        $ cam25_foco(0.46, 0.28, z=1.1, t=2.4)
        joice "Olha só, decoraram o banco!"
        "{i}Você pergunta se a folha também precisa autorizar.{/i}"
        joice "Se ela começar a falar, a gente para de fotografar e escuta."
        if favor_historia_valor("campus_avesso", "direcao") == "lugar":
            "{i}Vocês completam a série com o corrimão marcado pelo uso e a porta aberta da sala, com uma cadeira disponível.{/i}"
            $ favor_escolher("campus_avesso", "quadros", ("banco", "corrimao", "sala"))
        elif favor_historia_valor("campus_avesso", "direcao") == "engracado":
            "{i}As novas imagens são uma fileira de cadeiras viradas para a parede vazia e o cartaz torto entre linhas retas.{/i}"
            $ favor_escolher("campus_avesso", "quadros", ("silencio", "cadeiras", "cartaz"))
        else:
            "{i}Vocês fotografam a sombra da palmeira e o reflexo do corredor. Conferem que não há pessoas identificáveis no vidro.{/i}"
            $ favor_escolher("campus_avesso", "quadros", ("janelas", "sombra", "reflexo"))
        hide joice with Dissolve(0.3)
        show expression favor_joice_imagem("neutral") as joice at g1_pe(1000, 0.74)
        with corte_de_plano
        $ cam25_foco(0.52, 0.25, z=1.06, t=1.8)
        joice "Eu gosto de ver a mesma coisa em outra hora. E nem precisou de pôr do sol."
        $ favor_escolher("campus_avesso", "segundo_passeio", True)
        $ favor_retornar("campus_avesso", "evento")
    elif etapa == "selecionar":
        $ renpy.dynamic("fh_quadros", "fh_legenda")
        $ fh_quadros = favor_historia_valor("campus_avesso", "quadros", ())
        if len(fh_quadros) != 3:
            joice "Pera, ainda falta o nosso segundo passeio. Não vou completar com foto que a gente não tirou."
            hide joice
            return False
        $ g1_escurece("favor_campus_avesso")
        $ cg_mostrar("favor_campus_avesso")
        # Os três quadros feitos vão para a mesa, na ordem em que foram fotografados.
        show screen campus_mesa_quadros(fh_quadros)
        joice "‘O campus que ninguém vê’? Mas tem gente que passa aqui todo dia!"
        "{i}Você muda a legenda para ‘O campus que eu passei sem ver’. Ela sorri.{/i}"
        joice "Agora sim parece você falando."
        hide screen campus_mesa_quadros
        joice "Põe as três na mesa. Olha como a história muda se a gente trocar a ordem."
        # A CG fica durante a montagem; só a ordem confirmada é gravada.
        call screen campus_mesa_montagem(fh_quadros)
        if _return is False:
            $ g1_escurece()
            $ cg_retirar()
            hide joice
            return False
        $ favor_escolher("campus_avesso", "ordem", _return)
        $ fh_legenda = " → ".join(FAVOR_CAMPUS_QUADROS[q][0] for q in _return)
        # A pose troca antes de a CG sair, para a transição já chegar nela.
        show expression campus_joice_mesa("positive") as joice at campus_enquadramento()
        $ g1_escurece()
        $ cg_retirar()
        $ renpy.dynamic("fh_abre", "fh_fecha")
        $ fh_abre, fh_fecha = CAMPUS_REACAO[_return[0]][0], CAMPUS_REACAO[_return[-1]][1]
        $ cam25_foco(0.52, 0.32, z=1.12, t=2.0)
        joice "[fh_abre!t]"
        joice "[fh_fecha!t]"
        menu (tipo="conversa"):
            "Concurso e exposição dentro do campus":
                $ favor_escolher("campus_avesso", "destino", "concurso")
                joice "Essas podem entrar na mostra do campus. E cada um assina a parte que fez."
                "{i}Mostra do campus: [fh_legenda!q], com os créditos dos dois e sem promessa de prêmio.{/i}"
            "Mural do campus, sem concurso":
                $ favor_escolher("campus_avesso", "destino", "mural")
                joice "No mural eu topo. Lá não tem lista de classificação."
                "{i}Você vê a sequência no mural do campus: [fh_legenda!q].{/i}"
            "Álbum privado, sem exposição":
                $ favor_escolher("campus_avesso", "destino", "privado")
                joice "Guarda pra gente rever. Pro mural não vai."
                "{i}Álbum privado no seu celular: [fh_legenda!q], nessa ordem, e nada no mural.{/i}"
            "Descartar as imagens e guardar só a lembrança":
                $ favor_escolher("campus_avesso", "destino", "descartado")
                $ favor_escolher("campus_avesso", "quadros", ())
                $ favor_escolher("campus_avesso", "ordem", ())
                joice "Combinado. Eu vou lembrar das nossas voltas mesmo sem as fotos."
                "{i}Vocês apagam as fotos. Nenhuma cópia fica no celular ou no mural.{/i}"
        $ favor_retornar("campus_avesso", "selecionar")
        $ favor_concluir("campus_avesso", "dois_passeios_e_destino")
    elif etapa == "retorno":
        # Exposta, a série está no mural; privada, no celular; descartada, só na conversa.
        $ campus_avesso_lugar(favor_historia_valor("campus_avesso", "destino"))
        with corte_de_plano
        if favor_historia_valor("campus_avesso", "destino") == "concurso":
            joice "Olhei a lista duas vezes, e nas duas a gente não tava lá. Mas eu ainda gosto das fotos. Quer deixar até o fim da mostra?"
        elif favor_historia_valor("campus_avesso", "destino") == "mural" and len(favor_historia_valor("campus_avesso", "ordem", ())) == 3:
            $ renpy.dynamic("fh_ultima")
            $ fh_ultima = FAVOR_CAMPUS_QUADROS[favor_historia_valor("campus_avesso", "ordem")[-1]][0]
            joice "Vi uma pessoa voltar só pra olhar a última, “[fh_ultima!t]”. E eu reconheci a nossa ordem de longe."
        elif favor_historia_valor("campus_avesso", "destino") == "mural":
            joice "Vi uma pessoa voltar só pra olhar a última. E eu reconheci a nossa ordem de longe."
        elif favor_historia_valor("campus_avesso", "destino") == "privado":
            joice "Quer rever no celular? Essas ficaram só pra gente."
        else:
            $ cam25_foco(0.52, 0.3, z=1.18, t=2.6, desfoque=5.0)
            joice "Passei pelo banco de novo e o remendo continua lá. Nem precisei da foto pra lembrar."
        if favor_historia_valor("campus_avesso", "destino") in ("concurso", "mural"):
            # Da conversa para a série pendurada.
            $ cam25_foco(0.74, 0.28, z=1.18, t=2.0)
            menu (tipo="conversa"):
                "Manter a série exposta até o fim da mostra":
                    $ favor_escolher("campus_avesso", "exposta", True)
                    joice "Fica até o fim! Eu vou passar lá pra ver se ninguém mexeu na ordem."
                "Retirar e conservar só o álbum privado autorizado":
                    $ favor_escolher("campus_avesso", "exposta", False)
                    $ favor_escolher("campus_avesso", "destino", "privado")
                    $ renpy.hide("campus_mural")
                    with dissolve
                    joice "Combinado, sai do mural. Fica só no nosso álbum, e eu não deixo cópia solta por aí."
        $ g1_celular()
        # O suporte de papel só leva o que o destino autorizado permite mostrar.
        $ renpy.dynamic("fh_dest", "fh_titulos", "fh_suporte")
        $ fh_dest = favor_historia_valor("campus_avesso", "destino")
        $ fh_titulos = " → ".join(FAVOR_CAMPUS_QUADROS[q][0] for q in favor_historia_valor("campus_avesso", "ordem", ()))
        if fh_dest == "privado":
            $ fh_suporte = _("A organização oferece um suporte de papel para três imagens. Como a série ficou no álbum privado, ele não leva as fotos: fica vazio, para desenhos seus.")
        elif fh_dest in ("concurso", "mural") and fh_titulos:
            $ fh_suporte = _("A organização oferece um suporte de papel para três imagens. Ele traz só os títulos da série exposta ({titulos}); as fotos ficam onde foram autorizadas.").format(titulos=fh_titulos)
        elif fh_dest in ("concurso", "mural"):
            $ fh_suporte = _("A organização oferece um suporte de papel para três imagens. Ele traz só os títulos da série exposta; as fotos ficam onde foram autorizadas.")
        else:
            $ fh_suporte = _("A organização oferece um suporte de papel para três imagens. Como as fotos foram descartadas, ele fica vazio, para desenhos seus.")
        call favor_historia_presente("campus_avesso", "campus_suporte_fotos", fh_suporte)
        call favor_historia_acesso("campus_avesso", _("Há uma oficina de enquadramento na semana 8: trinta minutos, uma câmera emprestada durante o encontro e devolvida antes de sair."))
        $ favor_retornar("campus_avesso", "retorno")
    elif etapa == "continuidade":
        $ renpy.dynamic("fh_camera")
        $ campus_corte("mesa")
        show expression campus_joice_mesa("neutral") as joice at campus_enquadramento()
        with corte_de_plano
        $ fh_camera = favor_emprestar("campus_avesso", "campus_camera", _("Campus"), im_semana_atual)
        if not fh_camera:
            joice "Não liberaram a câmera pra hoje. A gente volta outro dia."
            hide joice
            return False
        $ renpy.dynamic("fh_dest")
        $ fh_dest = favor_historia_valor("campus_avesso", "destino")
        if fh_dest == "privado":
            joice "As nossas fotos ficam no álbum, hoje a gente não mexe nelas. Pra treinar, essa cadeira serve."
        elif fh_dest in ("concurso", "mural"):
            joice "As nossas fotos continuam expostas, hoje a gente não mexe nelas. Pra treinar, essa cadeira serve."
        else:
            joice "Como a gente não ficou com as fotos, hoje é começar do zero. Pra treinar, essa cadeira serve."
        # A cadeira da sala é a do exercício: a câmera faz os dois enquadramentos.
        $ campus_corte("quadro")
        show expression favor_joice_imagem("neutral") as joice at g1_pe(1080, 0.72)
        with corte_de_plano
        $ cam25_foco(0.42, 0.4, z=1.08, t=2.0)
        joice "Vamos comparar a mesma cadeira de dois jeitos? Primeiro com espaço dos dois lados, depois encostada na borda."
        call screen favor_folha(_("Uma cadeira, dois enquadramentos"), [(_("Com respiro"), _("A cadeira cabe inteira, cercada por espaço.")), (_("Na borda"), _("O encosto chega perto do limite. O lugar parece continuar fora da imagem."))], [("respiro", _("Comparar pelo espaço vazio"), _("Você aponta quanto lugar sobra ao redor da cadeira.")), ("borda", _("Comparar pelo corte"), _("Você aponta o que passa a ficar fora da imagem."))], origem=_("Câmera do campus · uso durante a oficina"))
        if _return is not False:
            $ favor_escolher("campus_avesso", "oficina", _return)
            if _return == "respiro":
                $ cam25_foco(0.36, 0.42, z=1.16, t=1.6)
                joice "Viu como o espaço vazio também conta? A cadeira parece até menor."
            else:
                $ cam25_foco(0.62, 0.42, z=1.3, t=1.6)
                joice "Cortando assim, parece que a sala continua pra fora da foto!"
        "{i}Antes de sair, você entrega a câmera à pessoa responsável pela oficina.{/i}"
        $ favor_devolver("campus_avesso", "campus_camera")
        $ favor_retornar("campus_avesso", "continuidade")
    hide joice
    return True

# Cada quadro é um cartão de lugar: a foto real quando o arquivo campus_foto_<quadro>.png existe; nos demais,
# um desenho simples do lugar com título e descrição. Basta o arquivo chegar para a foto entrar no cartão.
init python:
    CAMPUS_PRIMEIRA_BORDA = ("banco", "silencio", "janelas")
    CAMPUS_FOTO_QUADRO = dict((q, "images/favores/artefatos/campus_foto_%s.png" % q) for q in
                              ("banco", "corrimao", "sala", "silencio", "cadeiras", "cartaz", "janelas", "sombra", "reflexo"))
    # Joice comenta só a primeira e a última imagem da série confirmada. As frases não comparam ordens.
    CAMPUS_REACAO = {
        "banco": (_("Começa com alguém que já cuidou do lugar."), _("E termina sentado. Gostei!")),
        "corrimao": (_("Começa pela mão de quem passa."), _("E com esse corrimão no fim dá vontade de ver aonde esse caminho vai dar.")),
        "sala": (_("Já começa convidando!"), _("Com a porta aberta no fim, parece que ficou uma pergunta.")),
        "silencio": (_("Começar pela placa é quase uma piada!"), _("E termina pedindo silêncio. Quem olhar vai rir baixinho.")),
        "cadeiras": (_("Começa com uma plateia sem palco."), _("E termina olhando pra uma parede vazia. Corajoso!")),
        "cartaz": (_("Começa torto de propósito!"), _("Com o torto no fim, fica parecendo assinatura.")),
        "janelas": (_("Começa pela repetição."), _("Aí a persiana no fim quebra tudo, de um jeito bom.")),
        "sombra": (_("Começa pela hora do dia."), _("E termina quando a luz muda.")),
        "reflexo": (_("Começa pelo lado de dentro do vidro."), _("E olha o corredor aqui no fim, refletido no vidro! Parece que a gente tá lá de novo.")),
    }
    _CAMPUS_TINTA = "#293b43"
    _CAMPUS_LAPIS = "#8a9a9e"
    _CAMPUS_DESTAQUE = "#2f6f6a"
    # Retângulos (x, y, largura, altura, cor[, giro]) numa área de 360×120.
    CAMPUS_DESENHO = {
        "banco": [(20, 30, 14, 70, _CAMPUS_DESTAQUE), (326, 30, 14, 70, _CAMPUS_DESTAQUE), (70, 58, 220, 12, _CAMPUS_TINTA),
                  (162, 58, 36, 12, _CAMPUS_LAPIS), (86, 70, 10, 36, _CAMPUS_TINTA), (264, 70, 10, 36, _CAMPUS_TINTA)],
        "corrimao": [(30, 54, 300, 10, _CAMPUS_TINTA, -12), (150, 54, 60, 10, _CAMPUS_LAPIS, -12),
                     (60, 70, 8, 44, _CAMPUS_TINTA), (176, 46, 8, 70, _CAMPUS_TINTA), (292, 20, 8, 94, _CAMPUS_TINTA)],
        "sala": [(120, 10, 8, 104, _CAMPUS_TINTA), (232, 10, 8, 104, _CAMPUS_TINTA), (120, 10, 120, 8, _CAMPUS_TINTA),
                 (240, 14, 46, 100, _CAMPUS_LAPIS), (160, 80, 34, 8, _CAMPUS_DESTAQUE), (186, 56, 8, 54, _CAMPUS_DESTAQUE)],
        # Placa com o volume diminuindo e o carrinho ao lado.
        "silencio": [(110, 8, 110, 76, _CAMPUS_TINTA), (118, 16, 94, 60, "#f4f0e6"), (132, 28, 66, 8, _CAMPUS_TINTA),
                     (142, 42, 46, 8, _CAMPUS_TINTA), (152, 56, 26, 8, _CAMPUS_TINTA), (250, 74, 70, 30, _CAMPUS_LAPIS),
                     (256, 104, 10, 10, _CAMPUS_TINTA), (304, 104, 10, 10, _CAMPUS_TINTA)],
        "cadeiras": [(328, 6, 10, 110, _CAMPUS_TINTA)] + [(30 + 58 * i, 70, 36, 8, _CAMPUS_DESTAQUE) for i in range(5)]
                    + [(30 + 58 * i, 40, 8, 74, _CAMPUS_DESTAQUE) for i in range(5)],
        "cartaz": [(20, 20 + 24 * i, 320, 3, _CAMPUS_LAPIS) for i in range(5)] + [(140, 22, 80, 84, _CAMPUS_TINTA, 9), (148, 30, 64, 68, "#f4f0e6", 9)],
        "janelas": [(18 + 70 * i, 24, 54, 72, _CAMPUS_TINTA) for i in range(5)] + [(24 + 70 * i, 30, 42, 60, "#f4f0e6") for i in range(5)]
                   + [(164, 30, 42, 30, _CAMPUS_LAPIS)],
        "sombra": [(20, 10, 320, 104, "#e4dccb")] + [(60 + 7 * i * i, 16 + 16 * i, 70, 12, _CAMPUS_LAPIS) for i in range(6)],
        "reflexo": [(30, 10, 300, 104, _CAMPUS_LAPIS), (36, 16, 288, 92, "#f4f0e6")]
                   + [(52 + 72 * i, 30, 44, 78, _CAMPUS_DESTAQUE) for i in range(4)] + [(36, 60, 288, 3, _CAMPUS_TINTA)],
    }

    def campus_fotos_reais(quadros):
        """Só as fotos que mostram quadros realmente feitos, na ordem dada; None quando nenhum tem foto."""
        fotos = tuple(CAMPUS_FOTO_QUADRO[q] for q in quadros if q in CAMPUS_FOTO_QUADRO and renpy.loadable(CAMPUS_FOTO_QUADRO[q]))
        if not fotos:
            return None
        return fotos[0] if len(fotos) == 1 else fotos

    def campus_quadro_figura(quadro, tamanho=None):
        """Foto real do quadro ou desenho do lugar. Sem tamanho: 360×120, como na mesa de leitura."""
        foto = CAMPUS_FOTO_QUADRO.get(quadro)
        if foto and renpy.loadable(foto):
            if tamanho:
                # Cobre o espaço e corta o excesso pelo centro; "cover" sozinho transborda o cartão.
                w, h = renpy.image_size(foto)
                escala = max(tamanho[0] / float(w), tamanho[1] / float(h))
                sobra_x, sobra_y = (w * escala - tamanho[0]) / 2.0, (h * escala - tamanho[1]) / 2.0
                return Transform(Transform(foto, zoom=escala), crop=(int(sobra_x), int(sobra_y), tamanho[0], tamanho[1]))
            return Transform(foto, xysize=(360, 120), fit="contain")
        if tamanho:
            # O desenho cresce até caber e fica centrado num papel levemente mais escuro que o cartão.
            escala = min(tamanho[0] / 360.0, tamanho[1] / 120.0) * 0.92
            return Fixed(Solid("#e6dcc8"), Transform(campus_quadro_figura(quadro), zoom=escala, align=(0.5, 0.5)), xysize=tamanho)
        pecas = []
        for peca in CAMPUS_DESENHO.get(quadro, ()):
            x, y, w, h, cor = peca[:5]
            giro = peca[5] if len(peca) > 5 else 0
            forma = Solid(cor, xysize=(w, h))
            if giro:
                forma = Transform(forma, rotate=giro, rotate_pad=False, anchor=(0.5, 0.5), pos=(x + w // 2, y + h // 2))
            else:
                forma = Transform(forma, pos=(x, y))
            pecas.append(forma)
        return Fixed(*pecas, xysize=(360, 120))

    def campus_movimento():
        return bool(persistent.vida_movimento) and _preferences.transitions != 0

    def campus_trocar(ordem, a, b):
        """Troca dois cartões de vaga."""
        o = list(ordem)
        i, j = o.index(a), o.index(b)
        o[i], o[j] = o[j], o[i]
        return tuple(o)

    def campus_mover(ordem, quadro, passo):
        """Leva o cartão uma vaga para o lado; na borda da mesa, fica onde está."""
        o = list(ordem)
        i = o.index(quadro)
        j = i + passo
        if 0 <= j < len(o):
            o[i], o[j] = o[j], o[i]
        return tuple(o)

    def campus_legenda(ordem):
        return " → ".join(__(FAVOR_CAMPUS_QUADROS[q][0]) for q in ordem)

transform campus_cartao_entra(x, y, giro, atraso):
    xcenter x
    ycenter y
    rotate giro
    rotate_pad False
    alpha 0.0
    yoffset -120
    pause atraso
    easein 0.25 alpha 1.0 yoffset 0

transform campus_cartao_parado(x, y, giro):
    xcenter x
    ycenter y
    rotate giro
    rotate_pad False

# Os quadros na mesa da CG: só leitura, nada é escolhido aqui. Cartão curto (desenho e título) para caber entre
# o rosto de Joice e a caixa de fala; as descrições completas vêm na folha seguinte. Fica abaixo da fala.
screen campus_mesa_quadros(quadros):
    zorder -5
    $ maior = texto_maior_ativo()
    $ tam = 34 if maior else 30
    $ y = 555 if maior else 625
    $ mexe = campus_movimento()
    for indice, quadro in enumerate(quadros[:3]):
        $ x = (420, 960, 1500)[indice]
        $ giro = (-1.5, 0.8, -0.6)[indice]
        frame:
            id ("campus_cartao_" + quadro)
            at (campus_cartao_entra(x, y, giro, indice * 0.08) if mexe else campus_cartao_parado(x, y, giro))
            background Solid("#f4f0e6")
            xsize 400
            padding (20, 14)
            vbox:
                spacing 8
                add campus_quadro_figura(quadro) xalign 0.5
                text FAVOR_CAMPUS_QUADROS[quadro][0] color _CAMPUS_TINTA size tam bold True xalign 0.5 substitute False

transform campus_vaga_fixa(x, y, ergue):
    xcenter x
    ycenter y
    yoffset (-18 if ergue else 0)

# Usada só depois do primeiro gesto: o cartão parte de onde estava (estado herdado) até a vaga nova.
transform campus_vaga_anima(x, y, ergue):
    easein 0.25 xcenter x ycenter y yoffset (-18 if ergue else 0)

# Mesa de montagem: os três quadros feitos, sobre o tampo da CG, em três vagas. Tocar num cartão o pega;
# tocar em outro troca os dois. Com o cartão na mão, as setas o levam de vaga em vaga. Os botões Antes e
# Depois fazem o mesmo sem pegar nada. Só "Fechar a série" devolve a ordem; Esc e Voltar devolvem False.
screen campus_mesa_montagem(quadros):
    modal True
    zorder 140
    default ordem = tuple(quadros)
    default mao = None
    default mexeu = False
    $ grande = texto_maior_ativo() or renpy.variant("small")
    $ tam_t = 34 if grande else 30
    $ tam_d = 27 if grande else 24
    $ tam_b = 28 if grande else 25
    $ figura = (420, 170) if grande else (420, 210)
    $ cy = 722 if grande else 740
    $ anima = mexeu and campus_movimento()
    $ legenda = campus_legenda(ordem)

    if mao is not None:
        key "game_menu" action SetScreenVariable("mao", None)
        for tecla, passo in (("K_LEFT", -1), ("K_KP4", -1), ("K_RIGHT", 1), ("K_KP6", 1)):
            key tecla action [SetScreenVariable("ordem", campus_mover(ordem, mao, passo)), SetScreenVariable("mexeu", True)]
    else:
        key "game_menu" action Return(False)

    # Número da vaga na borda da mesa: a primeira abre e a última fecha a série.
    for vaga, rotulo in enumerate((_("1 · abre a série"), _("2"), _("3 · fecha a série"))):
        frame:
            xcenter (420, 960, 1500)[vaga]
            ycenter (cy - (250 if grande else 232))
            background Solid("#141b1ed9")
            padding (16, 5)
            text rotulo size (tam_d - 2) color "#f4f0e6"

    for quadro in quadros:
        $ vaga = ordem.index(quadro)
        $ titulo, descricao = FAVOR_CAMPUS_QUADROS[quadro]
        $ na_mao = mao == quadro
        $ x = (420, 960, 1500)[vaga]
        vbox:
            at (campus_vaga_anima(x, cy, na_mao) if anima else campus_vaga_fixa(x, cy, na_mao))
            xsize 470
            spacing 8
            button:
                id ("campus_mesa_" + quadro)
                xfill True
                padding (6, 6)
                # Moldura: âmbar no foco, tinta escura quando o cartão está na mão.
                background Solid("#2a1a0f66")
                hover_background Solid("#ffd166")
                selected_background Solid("#16232a")
                selected_hover_background Solid("#ffd166")
                selected na_mao
                alt (_("Posição {vaga} de 3: {titulo}. {descricao}").format(vaga=vaga + 1, titulo=__(titulo), descricao=__(descricao))
                     + (" " + _("Na mão; use as setas para mudar de vaga.") if na_mao else ""))
                action (SetScreenVariable("mao", None) if na_mao else
                        SetScreenVariable("mao", quadro) if mao is None else
                        [SetScreenVariable("ordem", campus_trocar(ordem, mao, quadro)), SetScreenVariable("mao", None), SetScreenVariable("mexeu", True)])
                frame:
                    background Solid("#f4f0e6")
                    xfill True
                    padding (12, 12)
                    vbox:
                        spacing 8
                        fixed:
                            xysize figura
                            add campus_quadro_figura(quadro, figura)
                            if na_mao:
                                frame:
                                    align (0.0, 0.0)
                                    background Solid("#16232a")
                                    padding (12, 4)
                                    text _("Na mão") size (tam_d - 2) color "#ffffff" bold True
                        text titulo color _CAMPUS_TINTA size tam_t bold True
                        text descricao color "#3d4b50" size tam_d
            hbox:
                xalign 0.5
                spacing 12
                textbutton _("← Antes"):
                    id ("campus_antes_" + quadro)
                    style "nb_botao"
                    padding (22, 10)
                    text_size tam_b
                    selected False
                    sensitive vaga > 0
                    alt _("Mover {titulo} para antes").format(titulo=__(titulo))
                    action [SetScreenVariable("ordem", campus_mover(ordem, quadro, -1)), SetScreenVariable("mexeu", True)]
                textbutton _("Depois →"):
                    id ("campus_depois_" + quadro)
                    style "nb_botao"
                    padding (22, 10)
                    text_size tam_b
                    selected False
                    sensitive vaga < 2
                    alt _("Mover {titulo} para depois").format(titulo=__(titulo))
                    action [SetScreenVariable("ordem", campus_mover(ordem, quadro, 1)), SetScreenVariable("mexeu", True)]

    # Faixa de baixo: a série como está agora e as duas saídas.
    frame:
        xfill True
        yalign 1.0
        ysize (124 if grande else 112)
        background Solid("#141b1ef0")
        padding (40, 12)
        hbox:
            yalign 0.5
            spacing 30
            vbox:
                xsize (980 if grande else 1080)
                yalign 0.5
                spacing 4
                text legenda id "campus_legenda" size tam_t color "#ffffff" bold True
                if mao is not None:
                    text _("{titulo} na mão: toque em outro cartão ou use ← →. Esc solta.").format(titulo=__(FAVOR_CAMPUS_QUADROS[mao][0])) size (tam_d - 2) color "#d7dee0"
                else:
                    text _("Pegue um cartão ou use Antes e Depois. Nada é gravado até fechar.") size (tam_d - 2) color "#d7dee0"
            textbutton _("Fechar a série nesta ordem"):
                id "campus_fechar_serie"
                style "pal_acao_primaria"
                yalign 0.5
                text_size tam_b
                action Return(tuple(ordem))
            textbutton _("Voltar à conversa"):
                id "campus_voltar"
                style "pal_acao_voltar"
                yalign 0.5
                text_size tam_b
                action Return(False)
