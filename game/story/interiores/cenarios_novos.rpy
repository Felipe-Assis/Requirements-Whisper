label cenario_chegada(lugar, forcar=False):
    $ renpy.dynamic("cn_fachada", "cn_chave", "cn_nome")
    $ cn_fachada = cenario_fachada(lugar)
    $ cn_chave = (lugar, "entrada" if lugar == "pontes" else time_period())
    if (cn_fachada or lugar == "pontes") and (forcar or cn_chave not in cenarios_fachadas_vistas):
        if cn_fachada and not renpy.loadable(cn_fachada):
            $ renpy.error("Fachada ainda não entregue: " + cn_fachada)
        $ renpy.scene()
        if lugar == "pontes":
            $ renpy.show("bg " + favor_sala_bg("favor_pontes_entrada", im_semana_atual))
        else:
            $ renpy.show("bg " + cn_fachada.rsplit("/", 1)[-1][:-4], what=cenario_cobrir(cn_fachada))
        $ cn_nome = __(MAPA_LUGARES[lugar]["nome"])
        window hide
        call screen cenario_endereco(lugar, cn_nome)
        window auto
        if cn_chave not in cenarios_fachadas_vistas:
            $ cenarios_fachadas_vistas.append(cn_chave)
    return

screen cenario_endereco(lugar, nome):
    modal True
    zorder 80
    frame:
        style "nb_painel"
        xpos 40 ypos 40 xsize 790
        padding (28, 22)
        vbox:
            spacing 12
            text nome style "nb_secao" size 32
            if lugar == "predio_projeto":
                text _("Térreo: estudo e biblioteca. Equipe Saúde: 3º piso; o térreo conta como piso 1.") style "nb_texto" size 26
            elif lugar == "instituto":
                text _("Entrada pública pela marquise à direita. Consultórios somente com encontro autorizado.") style "nb_texto" size 26
            elif lugar == "torre_vertice":
                text _("Café público no térreo. Elevadores e áreas de trabalho exigem autorização.") style "nb_texto" size 26
            elif lugar == "casarao":
                text _("Café público no térreo. GranaGo no segundo andar, pela escada.") style "nb_texto" size 26
            elif lugar == "republica":
                text _("Sua casa em Laranjeiras. A cozinha é compartilhada; o quarto guarda suas coisas.") style "nb_texto" size 26
            elif lugar == "aceleradora":
                text _("Aceleradora Maré. Oficina e auditório recebem as atividades combinadas na agenda.") style "nb_texto" size 26
            elif lugar == "bandejao":
                text _("Bandejão da universidade. A entrada dá acesso ao refeitório.") style "nb_texto" size 26
            elif lugar == "cafe_esquina":
                text _("Café da esquina. O balcão e as mesas ficam no térreo.") style "nb_texto" size 26
            elif lugar == "mercado":
                text _("Mercado das Oficinas. Ateliê e salão compartilham esta entrada.") style "nb_texto" size 26
            elif lugar == "cineclube":
                text _("Cineclube do Centro. O foyer recebe quem chega; a sessão depende da programação.") style "nb_texto" size 26
            elif lugar == "galeria":
                text _("Galeria Estação. O corredor reúne a vitrine e o balcão de consulta.") style "nb_texto" size 26
            elif lugar == "academia":
                text _("Academia Passo Livre. A recepção orienta o acesso ao estúdio.") style "nb_texto" size 26
            elif lugar == "pontes":
                text _("A rampa ao lado da escada leva à sala comunitária.") style "nb_texto" size tamanho_texto_maior(26, 32)
            textbutton _("Continuar · Enter") style "nb_botao" action Return()
    key "dismiss" action Return()
    key "K_ESCAPE" action Return()

label cenario_biblioteca_ler:
    if im_semana_atual == 3 and not livro_inexistente_visto:
        call biblioteca_livro_que_nao_existe from _biblioteca_livro_que_nao_existe
    "{i}Você escolhe um livro e lê sem precisar entregar nada. Quinze minutos só para acompanhar uma história.{/i}"
    "{i}Ao fechar o livro, você volta ao corredor da sala de estudo. Pode continuar no campus ou escolher a saída.{/i}"
    $ cenario_voltar_campus()
    return

label cenario_biblioteca_consultar:
    "{i}Na mesa de consulta, um roteiro da professora [NOME_FAVOR_HELENA] separa uma frase da fonte de uma conclusão de quem leu.{/i}"
    "{i}Fonte: três pessoas pediram ajuda para encontrar a sala. Interpretação: talvez a sinalização esteja confusa. Pergunta: em qual ponto elas pararam?{/i}"
    menu:
        "Guardar a nota no notebook" if not biblioteca_nota:
            $ biblioteca_nota = _("Fonte: três pessoas pediram ajuda para encontrar a sala.\nInterpretação: talvez a sinalização esteja confusa.\nPergunta: em qual ponto elas pararam?\nA hipótese ainda precisa ser conferida.")
        "Comparar e conservar minha primeira nota" if biblioteca_nota:
            "{i}Você relê a primeira versão. Ela continua separando o que foi observado do que precisa ser perguntado.{/i}"
        "Só ler, sem guardar":
            pass
    "{i}Você devolve a folha e volta à sala do campus.{/i}"
    $ cenario_voltar_campus()
    return

label cenario_biblioteca_revisitar:
    "{i}Você abre a nota que já guardou. A fonte ainda descreve três pedidos de ajuda; a causa continua sendo uma hipótese.{/i}"
    menu:
        "Acrescentar uma pergunta para a próxima leitura":
            $ biblioteca_nota = _("Fonte: três pessoas pediram ajuda para encontrar a sala.\nInterpretação: talvez a sinalização esteja confusa.\nPergunta: em qual ponto elas pararam?\nReleitura: perguntar também o que elas esperavam encontrar naquele ponto.\nA hipótese ainda precisa ser conferida.")
        "Conservar a primeira versão":
            pass
    "{i}Você fecha a nota e volta à sala de estudo.{/i}"
    $ cenario_voltar_campus()
    return

label cenario_biblioteca_companhia:
    $ renpy.dynamic("cn_colega")
    $ cn_colega = im_nome(campus_colega())
    "{i}[cn_colega] chegou no horário combinado. Vocês escolhem lugares na mesma mesa e passam meia hora lendo, sem precisar transformar o silêncio em exercício.{/i}"
    $ biblioteca_convite = None
    $ biblioteca_companhia_vista = True
    if campus_colega() == "developer_test":
        developer_test "Valeu pela companhia! Se eu viesse sozinho, parava na terceira página."
    elif campus_colega() == "st_estudante":
        st_estudante "Obrigada pela companhia. Sem você eu já tava no celular."
    elif campus_colega() == "co_dev":
        co_dev "Valeu! Fazia tempo que eu não lia nada sem abrir outra aba."
    "{i}No corredor do campus, vocês se despedem e cada um segue para o seu lado.{/i}"
    $ cenario_voltar_campus()
    return

label cenario_praia_curta:
    $ renpy.show(("bg", "praia_areia_" + time_period()), what=mar_vivo(time_period()))
    $ cam25_foco(0.58, 0.44, 1.08, t=5.0)
    "{i}Você desce pelo acesso do calçadão e fica perto da areia seca. Por quinze minutos, não precisa registrar nada.{/i}"
    $ cam25_sai(2.0)
    "{i}Antes de voltar, confere o relógio. A mesma passagem leva de volta à orla; o restante do bloco continua à sua escolha.{/i}"
    $ cam25_corta()
    return

label cenario_praia_descanso:
    $ renpy.show(("bg", "praia_areia_" + time_period()), what=mar_vivo(time_period()))
    $ cam25_foco(0.36, 0.50, 1.12, t=7.0)
    "{i}Você deixa passar meia hora junto à água. A sombra avança pela areia e o ruído da rua fica mais distante.{/i}"
    $ cam25_sai(2.0)
    "{i}Você volta pelo mesmo acesso. Essa pausa já conta como o descanso deste bloco.{/i}"
    $ cam25_corta()
    return

label cenario_laboratorio_rever:
    $ cenario_exibir("laboratorio")
    call cenario_laboratorio_amostra from _cenario_lab_rever
    $ cenario_voltar_campus()
    return

label cenario_laboratorio_amostra:
    "{i}Na amostra fictícia da bancada, há três lembretes. Depois de cancelar, a mensagem diz ‘Cancelado’, mas a lista só mostra dois.{/i}"
    $ laboratorio_defeito_visto = True
    menu:
        "Comparar a lista antes e depois":
            "{i}Você aponta o terceiro item: o cancelamento não preservou o estado inicial. A mensagem sozinha não basta.{/i}"
        "Ouvir outra explicação":
            "{i}Cancelar deveria deixar a lista como estava. Aqui o texto promete isso, mas a operação perdeu um item.{/i}"
        "Encerrar a observação":
            return
    $ laboratorio_observado = True
    "{i}A comparação fica no notebook como exemplo da aula, sem aprovar nenhum sistema do estágio.{/i}"
    return
