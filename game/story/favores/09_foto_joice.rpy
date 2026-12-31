# O corpo da história está em favor_historia_foto_joice_cena. Este envelope garante a limpeza da cena (sprites
# de pessoas e animais) em qualquer saída: recusa, adiamento, folha cancelada ou fim normal. Só some o que a
# história trouxe; o fundo e as imagens que o chamador já tinha na tela ficam como estavam.
label favor_historia_foto_joice(etapa="preparar"):
    # A restrição da sessão volta ao que era em qualquer saída.
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes", foto_restricao=foto_restricao)
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_foto_joice_cena(etapa) from _favor_historia_foto_joice_cena
    $ fh_cena_ok = _return
    $ cam25_sai(0)
    $ favor_cena_restaurar(fh_cena_antes)
    return fh_cena_ok

label favor_historia_foto_joice_cena(etapa="preparar"):
    $ renpy.dynamic("fj_copia")
    $ set_available("all")
    $ g1_tira_gente()
    # O passeio e as CGs J2 usam o vestido de passeio em qualquer semana da etapa preparar;
    # retorno e continuidade seguem a roupa da rotina.
    if etapa == "preparar" and favor_historia_valor("foto_joice", "local") == "cafe":
        if im_semana_atual and rw_tempo(current_route(), im_semana_atual, cel_dia_atual(), lugar="cafe_esquina")["chove"]:
            $ renpy.show(("bg", "cafe_esquina_chuva_noite" if time_period() == "noite" else "cafe_esquina_chuva"))
        else:
            $ renpy.show(("bg", cenario_cafe_luz("cafe_esquina_manha")))
        show expression "joice passeio_neutral" as joice at g1_pe(800, 0.72)
        with corte_de_plano
        $ cam25_foco(0.5, 0.3, z=1.08, t=2.6)
    elif etapa == "preparar":
        # Ela vem de longe pelo calçadão.
        show expression "joice passeio_neutral" as joice at g1_vem(1230, 0.36, 930, 0.74)
        with corte_de_plano
    elif etapa == "retorno":
        $ campus_corte("mesa")
        show expression favor_joice_imagem("neutral") as joice at campus_enquadramento()
        with corte_de_plano
        $ cam25_foco(0.5, 0.35, z=1.06, t=2.4)
    else:
        $ campus_corte("quadro")
        show expression favor_joice_imagem("neutral") as joice at g1_pe(980, 0.70)
        with corte_de_plano
        $ cam25_foco(0.5, 0.2, z=1.12, t=2.8)
    if etapa == "preparar":
        joice "Eu tenho um monte de foto dos trabalhos e quase nenhuma minha que eu goste. Topa passear e tirar umas, sem transformar isso numa produção?"
        $ cam25_foco(0.5, 0.25, z=1.12, t=2.4)
        joice "Eu queria uma foto minha sem segurar nada pra provar que fiz alguma coisa."
        call favor_historia_convite("foto_joice")
        if not _return:
            joice "Outra hora a gente passeia sem câmera. A foto pode esperar."
            hide joice
            return False
        # Daqui até a entrega, só vale a câmera que a história abre: um retrato tirado por fora circularia sem o acordo.
        $ foto_restricao = "retrato"
        if favor_historia_valor("foto_joice", "local") == "cafe":
            if plano_nome() in ("cafe_esquina_chuva", "cafe_esquina_chuva_noite"):
                $ favor_escolher("foto_joice", "cg_cafe", "j2_cafe_noite" if time_period() == "noite" else "j2_cafe")
                joice "Que bom que você combinou o café quando a chuva apertou. Essa janela já é metade do cenário!"
            else:
                $ favor_escolher("foto_joice", "cg_cafe", "j2_cafe_seco_noite" if time_period() == "noite" else "j2_cafe_seco")
                joice "Olha essa janela! A gente veio pra cá com medo da chuva, nem choveu, e eu já quero a foto aqui!"
            $ g1_escurece(favor_historia_valor("foto_joice", "cg_cafe"))
            $ cg_mostrar(favor_historia_valor("foto_joice", "cg_cafe", "j2_cafe_noite" if time_period() == "noite" else "j2_cafe"))
            "{i}Vocês escolhem cadeira e reflexo no vidro, sem clientes identificáveis ao fundo.{/i}"
        else:
            show expression "joice passeio_thinking" as joice
            joice "Achei que ia ser fácil sem o desenho, e agora eu não sei o que fazer com as mãos!"
            $ g1_escurece("j2_orla")
            $ cg_mostrar("j2_orla")
            "{i}Vocês escolhem um banco. Ela apoia o cotovelo no encosto e então recolhe o braço.{/i}"
            joice "Credo, esse braço parecia emprestado. Prefiro assim."
        if favor_historia_valor("foto_joice", "duracao", 45) == 30:
            "{i}A saída curta fica neste mesmo lugar. A segunda composição muda só o ângulo.{/i}"
        joice "Pode começar. Depois a gente olha junto."
        # A troca vem antes da saída da CG: o dissolve já termina no gesto que o jogador vê.
        $ foto_joice_lugar("positive")
        $ g1_escurece()
        $ cg_retirar()
        $ cam25_foco(0.56, 0.3, z=1.16, t=2.2)
        menu (tipo="conversa"):
            "Pedir que conte uma coisa pequena do dia":
                joice "Eu vi um homem brigando com um saco de pão que não abria. E eu torcendo pelo pão!"
                $ favor_escolher("foto_joice", "momento", "pao")
            "Oferecer um instante sem falar":
                joice "Assim tá bom."
                $ favor_escolher("foto_joice", "momento", "silencio")
            "Mostrar a prévia antes de continuar":
                $ foto_joice_lugar("thinking")
                # Plano inteiro: o celular é da sua mão e não segue o zoom.
                $ cam25_sai(0.8)
                if favor_historia_valor("foto_joice", "local") == "cafe":
                    $ g1_celular(CGS[favor_historia_valor("foto_joice", "cg_cafe", "j2_cafe_noite" if time_period() == "noite" else "j2_cafe")]["arquivo"], 0.72)
                else:
                    $ g1_celular(CGS["j2_orla"]["arquivo"], 0.26)
                joice "Gostei de onde eu tô, mas não dessa cara. Vamos tentar mais uma e parar?"
                $ g1_celular()
                with dissolve
                $ foto_joice_lugar("neutral")
                $ favor_escolher("foto_joice", "momento", "previa")
        call foto_joice_camera from _foto_joice_camera
        if _return is None:
            # O fundo entra e sai de foco enquanto alguém passa lá atrás.
            $ cam25_foco(0.5, 0.32, z=1.06, t=2.0, desfoque=6.0)
            "{i}Vocês fazem duas composições. Quando alguém entra ao fundo, você espera passar antes de fotografar.{/i}"
            call screen favor_folha(_("Duas fotografias, ainda sem destino"), [(_("Riso"), _("Ombros soltos, rosto voltado para a conversa.")), (_("Tranquila"), _("O olhar sai do quadro. Uma mecha de cabelo fica sobre a testa."))], [("tranquila", _("Ouvir qual Joice quer guardar"), _("Ela escolhe a tranquila: um momento em que estava bem sem precisar mostrar.")), ("rever", _("Pedir uma última revisão em conjunto"), _("Joice revê as duas. A escolha continua sendo dela.")), ("descartar", _("Perguntar se prefere ficar só com o passeio"), _("Joice pode recusar as duas. Confirmar descarte apaga as cópias e deixa apenas a lembrança textual."))], origem=_("Prévia privada · nada enviado ou publicado"), imagem=favor_historia_asset("foto_joice_versoes", "artefatos"))
        if _return is False:
            joice "Vamos deixar pra escolher depois. Por enquanto eu não aprovei nenhuma."
            hide joice
            return False
        if _return == "descartar":
            joice "Hoje eu não me achei em nenhuma. A gente pode apagar e ficar só com o passeio?"
            menu (tipo="conversa"):
                "Confirmar o descarte das duas":
                    $ favor_escolher("foto_joice", "versao", "descartada")
                    $ favor_escolher("foto_joice", "copia", False)
                    joice "Valeu mesmo assim. Gostei de ter pedido."
                "Deixar a decisão para outro momento":
                    hide joice
                    return False
        else:
            if _return == "rever":
                if favor_historia_valor("foto_joice", "momento") == "pao":
                    joice "Olhando de novo, eu quero a do riso. É lembrar do pão que eu já começo a rir! Essa pode ficar."
                else:
                    joice "Olhando de novo, eu quero a do riso. Eu ri sem ninguém pedir. Essa pode ficar."
                $ favor_escolher("foto_joice", "versao", "riso")
            elif _return == "tranquila":
                joice "Quero a tranquila. Parece que eu tava bem, sem ter que provar nada."
                $ favor_escolher("foto_joice", "versao", "tranquila")
            $ fj_copia = None
            while fj_copia is None:
                menu (tipo="conversa"):
                    joice "Pode guardar uma cópia dessa só pra você. Só não põe em perfil nem manda em grupo, tá?"
                    "Vou guardar uma só pra mim":
                        $ fj_copia = foto_joice_guardar()
                        if fj_copia is None:
                            joice "O álbum tá cheio? Não apaga nada por minha causa. Eu guardo a minha."
                    "Entregar sem guardar cópia":
                        $ fj_copia = False
            # foto_joice_conferir lê esta escolha: nenhuma fala pode vir entre guardar a foto e registrar.
            $ favor_escolher("foto_joice", "copia", fj_copia)
            if fj_copia:
                joice "Tá. Só entre a gente, hein?"
            else:
                joice "Combinado, fica comigo. O passeio é nosso do mesmo jeito."
        # A câmera comum só volta quando o favor termina: na areia Joice ainda está com a mesma pose do retrato.
        if favor_historia_valor("foto_joice", "local") != "cafe" and mar_passeio("orla", im_semana_atual, "livre"):
            "{i}[NOME_JOICE] tira as sandálias e desce para a areia. Você vai atrás.{/i}"
            call mar_joice from _foto_mar_joice
        $ favor_escolher("foto_joice", "entrega_confirmada", True)
        $ favor_retornar("foto_joice", "preparar")
        $ favor_concluir("foto_joice", "passeio_e_destino_confirmado")
    elif etapa == "retorno":
        if favor_historia_valor("foto_joice", "versao") == "descartada":
            joice "Por enquanto eu deixei a moldura vazia. Das fotos eu não gostei muito, não. Mas do passeio eu gostei, viu? Esse valeu!"
        else:
            $ cam25_foco(0.62, 0.36, z=1.12, t=2.2)
            if foto_joice_tirada:
                show screen foto_na_mao(foto_joice_tirada, voltar=False)
            joice "Botei perto do copo de lápis. Ele escondia metade da foto, aí eu mudei o copo de lugar!"
            if favor_historia_valor("foto_joice", "versao") == "riso" and favor_historia_valor("foto_joice", "momento") == "pao":
                joice "Eu ainda me preocupo com aquele pão."
            elif favor_historia_valor("foto_joice", "versao") == "riso":
                joice "E eu ainda gosto desse riso, mesmo sem saber de onde ele veio."
            else:
                joice "Gosto dela ali, quietinha. Nem precisou combinar com os desenhos."
            hide screen foto_na_mao
            # Último uso: daqui em diante só a cópia do álbum, se houver, continua no save.
            $ foto_joice_tirada = None
        if favor_historia_valor("foto_joice", "copia"):
            joice "Quer uma moldurinha com essa foto? Mas é pra ficar só com você. Se preferir, eu te dou um bilhete."
            menu (tipo="conversa"):
                "Aceitar a moldura com impressão privada autorizada":
                    $ favor_escolher("foto_joice", "impressao_autorizada", True)
                    $ favor_entregar("foto_joice", "foto_joice_moldura")
                    $ favor_escolher("foto_joice", "presente", "moldura")
                    joice "É só pra você, como a gente combinou. Nada de perfil nem de grupo!"
                "Preferir o bilhete":
                    $ favor_entregar("foto_joice", "foto_joice_bilhete")
                    $ favor_escolher("foto_joice", "presente", "bilhete")
                    joice "Então vai o bilhete. A moldura fica comigo."
                "Agradecer e recusar o presente":
                    $ favor_escolher("foto_joice", "presente", None)
                    joice "Tudo bem, a impressão fica comigo."
        else:
            call favor_historia_presente("foto_joice", "foto_joice_bilhete", _("Joice oferece um bilhete: ‘Obrigada pela tarde. Gostei de não precisar mostrar trabalho.’ Não há retrato anexado."))
            $ favor_escolher("foto_joice", "presente", "bilhete" if favor_historia_valor("foto_joice", "presente_foto_joice_bilhete") else None)
        $ favor_retornar("foto_joice", "retorno")
    elif etapa == "continuidade":
        # Semanas depois da escolha, já não dá para voltar até ela.
        $ fotos_minhas.saiu = None
        # Sem retrato guardado, o convite seguinte é para sair sem câmera.
        if favor_historia_valor("foto_joice", "versao") == "descartada":
            joice "Eu fazia aquele passeio de novo. Só que da próxima vez a câmera pode ficar em casa."
        $ cam25_foco(0.52, 0.2, z=1.14, t=2.0, desfoque=4.0)
        if favor_historia_valor("foto_joice", "presente"):
            if favor_historia_valor("foto_joice", "presente") == "moldura":
                joice "E a moldura, achou um canto ou tá disputando espaço com os cabos?"
            else:
                joice "E o bilhete, achou um canto ou tá disputando espaço com os cabos?"
            menu (tipo="conversa"):
                "Quero deixar na mesa do quarto":
                    if not favor_escolher("foto_joice", "destino_presente", "quarto"):
                        $ favor_escolher("foto_joice", "destino_presente", "mochila")
                        "{i}A mesa está cheia. Você conserva o presente na mochila por enquanto.{/i}"
                "Vou conservar na mochila por enquanto":
                    $ favor_escolher("foto_joice", "destino_presente", "mochila")
        elif favor_historia_valor("foto_joice", "versao") != "descartada":
            joice "Foi tão bom sair sem a pasta de desenhos. Quero repetir isso, mesmo sem foto."
        $ favor_retornar("foto_joice", "continuidade")
    hide joice
    return True


# Você enquadra e tira. Devolve a versão que Joice aprovou, já gravada, ou None: aí valem as duas composições de sempre.
label foto_joice_camera:
    $ foto_joice_tirada = None
    if not item_celular:
        return None
    menu (tipo="conversa"):
        joice "E aí, vai no susto ou vai enquadrar com calma?"
        "No susto. Tiro duas e a gente vê":
            joice "No susto é bom. Não dá tempo de eu fazer pose."
            return None
        "Com calma. Deixa eu enquadrar":
            # A câmera abre com o plano parado e inteiro: quem aproxima é você.
            $ cam25_sai(0.8)
            joice "Tá. Só não me avisa a hora, senão eu lembro das mãos."
    if favor_historia_valor("foto_joice", "momento") == "pao":
        if favor_historia_valor("foto_joice", "local") == "cafe":
            $ foto_joice_lugar("positive")
        else:
            # renpy.show, como em foto_joice_lugar: o show do roteiro herdaria o zoom do banco.
            $ renpy.show("joice passeio_positive", at_list=[g1_pe(930, 0.74)])
        with dissolve
        joice "E o homem ainda pediu desculpa pro pão! Baixinho, mas pediu."
    else:
        $ foto_joice_lugar("thinking")
        with dissolve
        "{i}Ela olha para longe e esquece do celular por um instante.{/i}"
label foto_joice_camera_tirar:
    $ foto_joice_tirada = foto_da_cena()
    if not foto_joice_tirada:
        joice "Desistiu? Então vai no susto mesmo, que é como eu saio melhor."
        return None
    # Carregar um save feito nas respostas volta para cá, e não para a câmera: a foto já foi tirada.
    $ renpy.checkpoint()
    show screen foto_na_mao(foto_joice_tirada, voltar=False)
    if "joice" not in foto_joice_tirada["rosto"]:
        menu (tipo="conversa", coluna=FOTO_COLUNA):
            joice "Ué, cadê a minha cara? Ficou bonito, mas o retrato era meu."
            "Vou tirar outra":
                hide screen foto_na_mao
                joice "Vai. Eu continuo aqui, inteira."
                jump foto_joice_camera_tirar
            "Melhor ir no susto":
                hide screen foto_na_mao
                $ foto_joice_tirada = None
                joice "Vai no susto. É como eu saio melhor."
                return None
    if foto_joice_tirada["filtro"] == "pb":
        joice "Pera, em preto e branco eu olho logo pra minha cara. Gostei." (interact=False)
    elif favor_historia_valor("foto_joice", "momento") == "pao":
        joice "Olha a minha cara! Eu ainda tava torcendo pelo pão." (interact=False)
    else:
        joice "Eu nem percebi que era agora. Olha como eu tava bem." (interact=False)
    # Sem isto, o motor esconde a caixa antes do menu, e a fala some.
    $ _window_auto = False
    menu (tipo="conversa", coluna=FOTO_COLUNA):
        "Essa fica?":
            window auto
            joice "Fica. Dessa vez eu até esqueci das mãos."
        "Quero tentar mais uma":
            window auto
            hide screen foto_na_mao
            joice "Mais uma. Só mais uma, hein? Depois eu começo a fazer pose."
            jump foto_joice_camera_tirar
    hide screen foto_na_mao
    $ favor_escolher("foto_joice", "versao", "riso" if favor_historia_valor("foto_joice", "momento") == "pao" else "tranquila")
    return "minha"


# O núcleo exige convite para a área comum, presença de Joice e 15 min livres.
# Não aceita automaticamente foto_joice: o jardim é independente do retrato.
# O corpo da história está em favor_jardim_joice_cena. Este envelope garante a limpeza da cena (sprites
# de pessoas e animais) em qualquer saída: recusa, adiamento, folha cancelada ou fim normal. Só some o que a
# história trouxe; o fundo e as imagens que o chamador já tinha na tela ficam como estavam.
label favor_jardim_joice(etapa="conhecer"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_jardim_joice_cena(etapa) from _favor_jardim_joice_cena
    $ fh_cena_ok = _return
    $ cam25_sai(0)
    $ favor_cena_restaurar(fh_cena_antes)
    return fh_cena_ok

label favor_jardim_joice_cena(etapa="conhecer"):
    $ set_available("all")
    $ renpy.dynamic("fh_nome", "fh_tigela")
    # Jardim do prédio (nublado na semana de chuva, escuro à noite), Joice com a roupa da rotina
    # e o gato pequeno no piso, ao lado do banco. A entrega da tigela não mostra o gato.
    $ g1_tira_gente()
    $ renpy.show(("bg", favor_bg_jardim()))
    show expression favor_joice_imagem("neutral") as joice at g1_pe(1330, 0.70)
    $ g1_folhas("tufo")
    if etapa != "tigela":
        show favor_animal gato at favor_chao(840, 692, 0.13)
    with corte_de_plano
    if etapa == "conhecer":
        joice "Vem comigo aqui na área comum. Olha quem tá na sombra do vaso! O pessoal do prédio cuida dele."
        # A CG só tem o jardim e o gato: entra depois da fala, para não esconder quem fala.
        $ g1_escurece("j1_chuva" if favor_bg_jardim() == "favor_jardim_joice_chuva" else "j1_seco")
        $ cg_mostrar("j1_chuva" if favor_bg_jardim() == "favor_jardim_joice_chuva" else "j1_seco")
        "{i}Um gato preto gira uma orelha, ainda deitado. Vocês reduzem o passo.{/i}"
        $ g1_escurece()
        $ cg_retirar()
        $ cam25_foco(0.55, 0.42, z=1.12, t=2.4)
        if favor_historia_valor("foto_joice", "versao") == "descartada":
            joice "Hoje é sem câmera, nem a do celular. Só a gente e o gato."
        menu (tipo="conversa"):
            "Observar do banco":
                "{i}Vocês sentam a uma distância confortável. O gato continua com seu próprio horário.{/i}"
            "Perguntar se ele costuma se aproximar":
                joice "Às vezes ele vem. Vamos deixar ele decidir."
            "Seguir o caminho sem se aproximar":
                joice "Tudo bem, a gente deixa ele quietinho aí."
                $ favor_escolher("foto_joice", "jardim_encontro", True)
                hide joice
                return True
        $ cam25_foco(0.64, 0.3, z=1.16, t=2.0)
        joice "Já ouvi três nomes pra ele. Quer pensar num apelido só nosso? Ele não é obrigado a atender."
        call favor_jardim_escolher_nome
        $ favor_escolher("foto_joice", "jardim_encontro", True)
        $ cam25_foco(0.5, 0.45, z=1.1, t=2.0)
        joice "Acho que ele não aprovou nem rejeitou. Tá esperando uma proposta de trabalho melhor."
    elif etapa == "tigela":
        $ cam25_foco(0.62, 0.3, z=1.1, t=2.6)
        joice "Quem cuida dele pediu essa tigela vazia lá no ponto de água. Quer ajudar a entregar?"
        menu (tipo="conversa"):
            "Levar a tigela até a pessoa responsável":
                $ fh_tigela = favor_emprestar("foto_joice", "jardim_tigela", _("Responsável pelo jardim"), im_semana_atual)
                if fh_tigela:
                    "{i}Vocês entregam a tigela vazia à pessoa responsável. Ela confirma o lugar e a põe junto do ponto de água.{/i}"
                    $ favor_devolver("foto_joice", "jardim_tigela")
                    $ favor_escolher("foto_joice", "jardim_tigela_entregue", True)
                else:
                    joice "Ih, não deu pra confirmar a entrega. Por enquanto eu guardo a tigela comigo."
            "Preferir só acompanhar Joice":
                joice "Pode. A tigela eu entrego."
    else:
        $ fh_nome = favor_historia_valor("foto_joice", "gato_nome", "")
        $ cam25_foco(0.54, 0.42, z=1.12, t=2.6)
        if fh_nome:
            joice "O [fh_nome!q] apareceu de novo. E no mesmo canto do vaso!"
        else:
            joice "O gato do jardim apareceu de novo! E a gente ainda não escolheu um apelido."
        if favor_historia_valor("foto_joice", "jardim_tigela_entregue"):
            joice "A tigela ficou onde combinaram, mas ele continua preferindo a sombra."
        menu (tipo="conversa"):
            "Pensar num nome ou rever o apelido":
                call favor_jardim_escolher_nome
            "Só ficar um pouco aqui":
                "{i}O banco, a sombra e a companhia bastam por enquanto.{/i}"
    hide joice
    return True

label favor_jardim_escolher_nome:
    $ renpy.dynamic("fh_nome", "fh_anterior")
    $ fh_anterior = favor_historia_valor("foto_joice", "gato_nome", "")
    menu (tipo="conversa"):
        "Nori":
            $ fh_nome = "Nori"
        "Café":
            $ fh_nome = "Café"
        "Eclipse":
            $ fh_nome = "Eclipse"
        "Propor outro apelido":
            $ fh_nome = favor_nome_gato_validar(renpy.input(_("Um apelido para combinar com Joice (até 24 caracteres):"), default=fh_anterior, length=24))
        "Deixar como está por enquanto":
            return
    if not fh_nome:
        joice "A gente deixa pra outro dia. Fica como tava."
        return
    joice "Vamos chamar de [fh_nome!q] entre a gente?"
    menu (tipo="conversa"):
        "Confirmar este apelido":
            $ favor_escolher("foto_joice", "gato_nome_anterior", fh_anterior)
            $ favor_escolher("foto_joice", "gato_nome", fh_nome)
            joice "[fh_nome!q], prazer! Não precisa responder."
        "Cancelar e manter o nome anterior":
            pass
    return
