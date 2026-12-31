# H15: a recepção liga na primeira tarde. Aqui só se descobre onde a ficha some;
# o conserto fica para a bancada da semana 6.
default saude_telefone_ponto = ""

# Quem liga ainda não se apresentou. O nome dela só aparece na semana 2.
define saude_voz_recepcao = Character(_("Recepção do Instituto"), color="#8FA3B8")

label saude_telefone:
    scene bg escritorio_chegada_perto
    show developer_requirements recepcao at chegada_recepcao
    $ cam25_foco(0.35, 0.5, z=1.06, t=0)
    with corte_com_gente
    call chamada_recebida_entrada(_("Recepção do Instituto")) from _sa_telefone_toca
    developer_requirements "É da recepção do Instituto. Atende pra mim? Eu tô procurando uma coisa aqui."
    show screen chamada_recebida_aviso(_("Recepção do Instituto"), atendida=True)
    saude_voz_recepcao "Alô, é do pessoal que vai fazer o sistema? Perdi tudo de novo!"
    hide screen chamada_recebida_aviso
    menu (tipo="conversa"):
        "O que você pergunta?"
        "O que você estava fazendo na hora?":
            saude_voz_recepcao "Cadastrando um paciente. Aí chegou uma senhora no balcão, eu levantei pra atender. Voltei, cadê?"
        "O que apareceu na tela?":
            saude_voz_recepcao "Que a minha sessão expirou. Entrei de novo, e a ficha tava em branco. Eu só levantei pra atender uma senhora!"
        "Já tinha acontecido antes?":
            saude_voz_recepcao "Hoje é a segunda vez! Eu levanto pra atender alguém, volto, e a ficha tá em branco."
    developer_requirements "Achei. É uma foto da tela que eles usam. Aponta pra mim: onde foi que o cadastro sumiu?"
    $ cam25_foco(0.0, 0.5, z=1.12, t=1.0)
    window hide
    call screen sa_apontar(_("Onde o cadastro sumiu? Toque na foto da tela."), ("ficha", "salvar", "aviso"), aviso=_("Sua sessão expirou. Entre de novo."), direita=False)
    window auto
    $ saude_telefone_ponto = _return if _return in ("ficha", "salvar", "aviso") else "ficha"
    show screen chamada_recebida_aviso(_("Recepção do Instituto"), atendida=True)
    if saude_telefone_ponto == "ficha":
        saude_voz_recepcao "Isso, aí mesmo. Nome, nascimento, nome da mãe. Eu já tinha digitado tudo."
        developer_requirements "E ainda não tinha apertado Salvar?"
        saude_voz_recepcao "Não deu tempo."
    elif saude_telefone_ponto == "salvar":
        saude_voz_recepcao "No Salvar? Nele eu nem cheguei. Sumiu antes, com tudo digitado."
        developer_requirements "Antes do Salvar, então. Vou anotar assim."
    else:
        saude_voz_recepcao "É, esse aviso! Ele aparece, e o que eu digitei some."
        developer_requirements "E você ainda não tinha salvado."
        saude_voz_recepcao "Não deu tempo."
    saude_voz_recepcao "Bom, vou digitar tudo de novo, que tem gente esperando. Tchau, tchau!"
    hide screen chamada_recebida_aviso
    $ cam25_foco(0.35, 0.5, z=1.06, t=1.2)
    developer_requirements "Coitada. Guarda essa ligação, que eu vou falar dela na reunião."
    $ cam25_sai(0)
    hide developer_requirements
    scene bg escritorio_interior_tarde
    with corte_de_plano
    return
