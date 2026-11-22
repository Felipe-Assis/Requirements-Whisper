# O corpo da história está em favor_historia_campus_avesso_cena. Este envelope garante a limpeza da cena (sprites
# de pessoas e animais) em qualquer saída: recusa, adiamento, folha cancelada ou fim normal. Só some o que a
# história trouxe; o fundo e as imagens que o chamador já tinha na tela ficam como estavam.
label favor_historia_campus_avesso(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_campus_avesso_cena(etapa) from _favor_historia_campus_avesso_cena
    $ fh_cena_ok = _return
    $ favor_cena_restaurar(fh_cena_antes)
    return fh_cena_ok

label favor_historia_campus_avesso_cena(etapa="preparar"):
    $ set_available("all")
    # O segundo passeio acontece ao ar livre: a praça, na luz do horário (a semana pede "outra luz").
    if etapa == "evento":
        show expression ("bg " + favor_bg_externo("favor_praca")) as bg
    show expression favor_joice_imagem("neutral") as joice at campus_enquadramento()
    if etapa == "preparar":
        "{i}[NOME_JOICE] alinha o cartaz com a quina do mural, dá um passo para trás e desiste.{/i}"
        joice "Agora o cartaz está reto e o prédio parece torto. O convite é contar o campus em três imagens. Concurso, mural ou álbum: a gente escolhe depois."
        joice "Meia hora hoje, outro passeio em outra semana e quinze minutos para escolher. Sem sair correndo atrás de foto."
        call favor_historia_convite("campus_avesso")
        if not _return:
            joice "O campus aguenta ficar sem nosso ensaio."
            hide joice
            return False
        call screen favor_folha(_("A primeira borda"), [(_("Prévia, ainda sem foto"), _("Banco reparado, placa de silêncio e janelas do corredor. Escolha o que fez você parar."))] + [FAVOR_CAMPUS_QUADROS[q] for q in CAMPUS_PRIMEIRA_BORDA], [("lugar", _("O banco visto entre as plantas"), _("Um remendo aparece no assento. Alguém cuidou dele antes de você reparar.")), ("engracado", _("A placa de silêncio e o carrinho"), _("Placa enorme, carrinho refletido, nenhuma pessoa identificável. Parece uma fotografia que faz barulho.")), ("linhas", _("As janelas e a persiana pela metade"), _("Uma persiana interrompe a repetição. Mantê-la conta outra coisa sobre o lugar."))], origem=_("Primeiro passeio · não fotografar antes de confirmar"))
        if _return is False:
            hide joice
            return False
        $ favor_escolher("campus_avesso", "direcao", _return)
        "Pessoa no corredor" "Oi. Não quero aparecer na foto."
        "{i}Você baixa o celular: ainda não tinha fotografado.{/i}"
        menu (tipo="conversa"):
            "Esperar a pessoa passar":
                $ favor_escolher("campus_avesso", "terceiro", "esperar")
                joice "A sombra mudou enquanto esperava. Podemos ficar com ela assim."
            "Mudar o ângulo antes de fotografar":
                $ favor_escolher("campus_avesso", "terceiro", "angulo")
                joice "Olha esse pedaço da parede. Não aparecia antes."
        "{i}Você confirma o enquadramento livre de terceiros e tira a primeira fotografia. A outra pessoa não fica em nenhuma cópia.{/i}"
        $ favor_escolher("campus_avesso", "primeiro_passeio", True)
        $ favor_retornar("campus_avesso", "preparar")
    elif etapa == "evento":
        "{i}Outra semana, outra luz no mesmo lugar. Uma folha caiu sobre o banco.{/i}"
        joice "Ele recebeu decoração."
        "{i}Você pergunta se a folha também precisa autorizar.{/i}"
        joice "Se começar a falar, a gente para de fotografar e escuta."
        if favor_historia_valor("campus_avesso", "direcao") == "lugar":
            "{i}Vocês completam a série com o corrimão marcado pelo uso e a porta aberta da sala, com uma cadeira disponível.{/i}"
            $ favor_escolher("campus_avesso", "quadros", ("banco", "corrimao", "sala"))
        elif favor_historia_valor("campus_avesso", "direcao") == "engracado":
            "{i}As novas imagens são uma fileira de cadeiras viradas para a parede vazia e o cartaz torto entre linhas retas.{/i}"
            $ favor_escolher("campus_avesso", "quadros", ("silencio", "cadeiras", "cartaz"))
        else:
            "{i}Vocês fotografam a sombra da palmeira e o reflexo do corredor. Conferem que não há pessoas identificáveis no vidro.{/i}"
            $ favor_escolher("campus_avesso", "quadros", ("janelas", "sombra", "reflexo"))
        joice "Gosto de ver a mesma coisa em outra hora. Não precisa virar pôr do sol para valer."
        $ favor_escolher("campus_avesso", "segundo_passeio", True)
        $ favor_retornar("campus_avesso", "evento")
    elif etapa == "selecionar":
        $ renpy.dynamic("fh_quadros", "fh_opcoes_ordem", "fh_legenda")
        $ fh_quadros = favor_historia_valor("campus_avesso", "quadros", ())
        if len(fh_quadros) != 3:
            joice "Ainda falta nosso segundo passeio. Não vou preencher os espaços com fotos que a gente não tirou."
            hide joice
            return False
        $ cg_mostrar("favor_campus_avesso")
        # Os três quadros feitos vão para a mesa, na ordem em que foram fotografados.
        show screen campus_mesa_quadros(fh_quadros)
        joice "‘O campus que ninguém vê’? Tem alguém que consertou esse banco."
        "{i}Você muda a legenda para ‘O campus que eu passei sem ver’. Ela sorri.{/i}"
        joice "Agora parece você falando."
        hide screen campus_mesa_quadros
        $ cg_retirar()
        $ fh_opcoes_ordem = [(ordem, " → ".join(FAVOR_CAMPUS_QUADROS[q][0] for q in ordem), "\n\n".join(FAVOR_CAMPUS_QUADROS[q][1] for q in ordem)) for ordem in (fh_quadros, (fh_quadros[1], fh_quadros[0], fh_quadros[2]), (fh_quadros[2], fh_quadros[1], fh_quadros[0]))]
        call screen favor_folha(_("Três lugares na série"), [(FAVOR_CAMPUS_QUADROS[q][0], FAVOR_CAMPUS_QUADROS[q][1]) for q in fh_quadros], fh_opcoes_ordem, origem=_("Escolha a ordem das fotografias realmente feitas"), imagem=campus_fotos_reais(fh_quadros))
        if _return is False:
            hide joice
            return False
        $ favor_escolher("campus_avesso", "ordem", _return)
        $ fh_legenda = " → ".join(FAVOR_CAMPUS_QUADROS[q][0] for q in _return)
        menu (tipo="conversa"):
            "Concurso e exposição dentro do campus":
                $ favor_escolher("campus_avesso", "destino", "concurso")
                joice "Essas podem entrar na mostra do campus. Assinamos as partes que fizemos."
                "{i}Mostra do campus: [fh_legenda!q], com os créditos dos dois e sem promessa de prêmio.{/i}"
            "Mural do campus, sem concurso":
                $ favor_escolher("campus_avesso", "destino", "mural")
                joice "Topo mostrar a série assim. Sem lista de classificação."
                "{i}Mural do campus: [fh_legenda!q]. Sem concurso e sem lista de classificação.{/i}"
            "Álbum privado, sem exposição":
                $ favor_escolher("campus_avesso", "destino", "privado")
                joice "Pode guardar para a gente rever. Não vai para o mural."
                "{i}Álbum privado no seu celular: [fh_legenda!q], nessa ordem, e nada no mural.{/i}"
            "Descartar as imagens e guardar só a lembrança":
                $ favor_escolher("campus_avesso", "destino", "descartado")
                $ favor_escolher("campus_avesso", "quadros", ())
                $ favor_escolher("campus_avesso", "ordem", ())
                joice "Combinado. O passeio continua tendo acontecido."
                "{i}Nenhuma cópia fica no celular nem no mural. Sobra a lembrança dos dois passeios.{/i}"
        $ favor_retornar("campus_avesso", "selecionar")
        $ favor_concluir("campus_avesso", "dois_passeios_e_destino")
    elif etapa == "retorno":
        if favor_historia_valor("campus_avesso", "destino") == "concurso":
            joice "Olhei a lista duas vezes. Nossos nomes continuaram sem aparecer. Eu ainda gosto das fotos. Quer deixar até o fim da mostra?"
        elif favor_historia_valor("campus_avesso", "destino") == "mural":
            joice "Vi alguém voltar para olhar a última. Reconheci nossa ordem de longe."
        elif favor_historia_valor("campus_avesso", "destino") == "privado":
            joice "Quer rever no celular? A série ficou só para nós."
        else:
            joice "Passei pelo banco de novo. O remendo continua lá. Não precisamos de uma cópia para lembrar."
        if favor_historia_valor("campus_avesso", "destino") in ("concurso", "mural"):
            menu (tipo="conversa"):
                "Manter a série exposta até o fim da mostra":
                    $ favor_escolher("campus_avesso", "exposta", True)
                    joice "Fica até o fim, então. Eu passo por lá para ver se a ordem aguenta."
                "Retirar e conservar só o álbum privado autorizado":
                    $ favor_escolher("campus_avesso", "exposta", False)
                    $ favor_escolher("campus_avesso", "destino", "privado")
                    joice "Combinado: sai do mural. A série ficou no álbum privado, só nossa, e eu não deixo cópia solta."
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
        $ fh_camera = favor_emprestar("campus_avesso", "campus_camera", _("Campus"), im_semana_atual)
        if not fh_camera:
            joice "A câmera não foi liberada para esta janela. Vamos manter a visita pendente."
            hide joice
            return False
        $ renpy.dynamic("fh_dest")
        $ fh_dest = favor_historia_valor("campus_avesso", "destino")
        if fh_dest == "privado":
            joice "A série fica no álbum e hoje ela fica de fora. A cadeira serve."
        elif fh_dest in ("concurso", "mural"):
            joice "A série segue exposta e hoje ela fica de fora. A cadeira serve."
        else:
            joice "Sem série para consultar, a gente começa do zero. A cadeira serve."
        joice "Vamos comparar a mesma cadeira com espaço dos dois lados e depois encostada na borda?"
        call screen favor_folha(_("Uma cadeira, dois enquadramentos"), [(_("Com respiro"), _("A cadeira cabe inteira, cercada por espaço.")), (_("Na borda"), _("O encosto chega perto do limite. O lugar parece continuar fora da imagem."))], [("respiro", _("Comparar pelo espaço vazio"), _("Você aponta quanto lugar sobra ao redor da cadeira.")), ("borda", _("Comparar pelo corte"), _("Você aponta o que passa a ficar fora da imagem."))], origem=_("Câmera do campus · uso durante a oficina"))
        if _return is not False:
            $ favor_escolher("campus_avesso", "oficina", _return)
            if _return == "respiro":
                joice "O espaço vazio também faz parte da imagem."
            else:
                joice "O corte também fala."
        "{i}Antes de sair, você entrega a câmera à pessoa responsável pela oficina.{/i}"
        $ favor_devolver("campus_avesso", "campus_camera")
        $ favor_retornar("campus_avesso", "continuidade")
    hide joice
    return True

# Cada quadro é um cartão de lugar: a foto real só quando ela mostra aquele quadro; nos demais, um desenho
# simples do lugar com título e descrição. Fotos novas entram em CAMPUS_FOTO_QUADRO quando existirem.
init python:
    CAMPUS_PRIMEIRA_BORDA = ("banco", "silencio", "janelas")
    CAMPUS_FOTO_QUADRO = {"banco": "images/favores/artefatos/campus_foto_banco.png"}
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

    def campus_quadro_figura(quadro):
        """Foto real do quadro ou desenho do lugar, sempre em 360×120."""
        foto = CAMPUS_FOTO_QUADRO.get(quadro)
        if foto and renpy.loadable(foto):
            return Transform(foto, xysize=(360, 120), fit="contain")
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
