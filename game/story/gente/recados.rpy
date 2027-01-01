# Recados que o jogador leva de uma pessoa a outra. Cada um aparece uma vez e só para quem viveu o favor.

# ---------------- a receita: Guto, depois Nair ----------------

label gente_recado_receita_guto:
    "{i}Você mostra a cópia da receita da feira, com ‘conferir’ no lugar do tempo do forno.{/i}"
    show favor_guto alternativo_explicando
    with dissolve
    favor_guto "Ih, essa minha avó também fazia! E lá em casa também ninguém escreveu o tempo do forno."
    favor_guto "Testei três vezes. No trinta ficou cru, no cinquenta virou tijolo. Põe quarenta."
    menu (tipo="conversa"):
        "E o que você fez com o tijolo?":
            show favor_guto alternativo_reacao
            favor_guto "Comi, ué. Com café vai."
        "Posso contar para a Nair que foi você?":
            show favor_guto alternativo_reacao
            favor_guto "Conta! Se der errado no forno dela, aí você diz que foi outro Guto."
    "{i}Você risca o ‘conferir’ e escreve ‘quarenta minutos’.{/i}"
    $ gente_marcar("receita_guto")
    return


label gente_recado_receita_nair:
    "{i}Você conta que um amigo descobriu o tempo do forno. São quarenta minutos, e custou dois bolos.{/i}"
    show favor_nair alternativo_reacao
    with dissolve
    favor_nair "Quarenta! E ele estragou dois só pra me contar? Traz esse menino aqui."
    menu (tipo="conversa"):
        "Ele disse que um virou tijolo":
            favor_nair "Então traz logo, que eu faço um direito pra ele."
        "Eu trago na próxima feira":
            favor_nair "Traz, mas avisa pra ele vir com fome, viu? E sem pressa, que de gente apressada a feira já tá cheia."
    $ gente_marcar("receita_nair")
    return


# ---------------- a loja de Sérgio: quem lê a página, depois Sérgio ----------------

label gente_recado_catalogo_duvida:
    if current_route() == "startup":
        show expression npc_sprite("st_npc_joana", "thinking") as st_npc_joana
        st_npc_joana "Ouvi a página daquela loja da galeria. “Luminária verde.” Verde eu sei. Mas é de mesa? De teto? É do tamanho de quê?"
        menu (tipo="conversa"):
            "Vou perguntar ao Sérgio":
                st_npc_joana "Pergunta. E pede a medida em centímetros, porque o que ele acha pequeno pode ser enorme pra mim."
            "Eu chutaria de mesa":
                if gente_viveu("catalogo", "retorno"):
                    st_npc_joana "Também acho. Se aparecer outra dessas, eu quero saber se cabe antes de pegar o ônibus."
                else:
                    st_npc_joana "Eu também. Só que eu não pego ônibus por causa de um chute."
    else:
        show favor_dora alternativo_explicando
        with dissolve
        if gente_viveu("catalogo", "retorno"):
            favor_dora "Vi que a luminária da Galeria já foi. Cabia numa estante? Se aparecer outra, eu não quero perder a viagem."
        else:
            favor_dora "Tô saindo pra Galeria. Essa luminária aí cabe numa estante ou vou perder a viagem?"
        menu (tipo="conversa"):
            "Vou perguntar ao Sérgio":
                favor_dora "Pergunta, por favor. Se couber na minha estante, eu tô perdida."
            "Eu chutaria de mesa":
                favor_dora "Eu também chutei. Da última vez que eu chutei tamanho, dormi três dias com uma poltrona no corredor."
    $ gente_marcar("catalogo_duvida")
    return


label gente_recado_catalogo_medidas:
    "{i}Você conta que leram a página inteira e não descobriram o tamanho da luminária.{/i}"
    favor_sergio "Do tamanho de um gato sentado!"
    menu (tipo="conversa"):
        "Gato de que tamanho?":
            favor_sergio "O meu! Bom, o meu é gordo. ... Tá bom, tá bom. Eu escrevo em centímetros."
        "Tem uma trena aí?":
            favor_sergio "Tenho quatro. ... Tá bom, tá bom. Eu escrevo em centímetros."
    if gente_viveu("catalogo", "retorno"):
        "{i}A luminária já foi embora. Ele acha a medida nas notas do conserto e te mostra a página no celular. Agora diz ‘de mesa, 42 centímetros’.{/i}"
    else:
        "{i}Ele mede a luminária e te mostra a página no celular. Agora diz ‘de mesa, 42 centímetros’.{/i}"
    $ gente_marcar("catalogo_medidas")
    return


# ---------------- a janela do zine: Sérgio, depois Nara ----------------

label gente_recado_zine_sergio:
    "{i}Você mostra o zine de [NOME_FAVOR_NARA]. Ele para numa página e chega mais perto da luz.{/i}"
    favor_sergio "Ué, essa janela é a minha! A cortina torta é minha. Se ela avisa, eu endireitava."
    menu (tipo="conversa"):
        "É a página de que eu mais gosto":
            favor_sergio "Torta desse jeito? ... Vou deixar, então. Mas só até alguém reclamar."
        "Quer que eu fale com a Nara?":
            favor_sergio "Fala. Mas diz que não é reclamação, é uma observação."
            $ gente_marcar("zine_observacao")
    $ gente_marcar("zine_sergio")
    return


label gente_recado_zine_nara:
    "{i}Você conta que Sérgio reconheceu a própria janela no zine.{/i}"
    favor_nara "Ele não endireitou, né? Por favor, me diz que ele não endireitou."
    menu (tipo="conversa"):
        "Continua torta":
            favor_nara "Ufa! Passei uma tarde inteira naquela cortina."
        "Ele mandou uma observação" if gente_visto("zine_observacao"):
            favor_nara "Observação? Vou levar um exemplar pra ele, com dedicatória pra cortina."
        "Ele reconheceu pela cortina" if not gente_visto("zine_observacao"):
            favor_nara "Então eu acertei! Vou levar um exemplar pra ele."
    $ gente_marcar("zine_nara")
    return


# ---------------- a ficha que lembra: Heitor ----------------

label gente_recado_ficha:
    show developer_project thinking at gente_lugar()
    with dissolve
    menu (tipo="conversa"):
        "Contar a ideia da ficha que lembra, sem dizer de quem é":
            "{i}Você conta que uma pessoa atendida lá não quer repetir a mesma perda a cada troca de balcão. Ele ouve até o fim.{/i}"
            "{i}Ele desenha uma caixa no canto da folha e puxa uma linha até ‘Histórico’.{/i}"
            show developer_project confident
            developer_project "Isso dá pra guardar uma vez só. Eu mexo na modelagem hoje."
            "{i}Ele escreve o item na lista do projeto. No lugar da origem, põe só ‘conversa fora do ambulatório’.{/i}"
            $ gente_marcar("ficha_projeto")
        "Deixar para outra hora":
            "{i}Você deixa [NOME_DEVELOPER_PROJECT] terminar o que estava escrevendo. A história da ficha fica pra outra hora.{/i}"
    hide developer_project
    return


# ---------------- recebido e confirmado: Danilo ----------------

label gente_recado_recebido:
    "{i}Você conta que a academia do [NOME_FAVOR_MALU] também separou pedido recebido de vaga confirmada.{/i}"
    copa_danilo "Peraí, ele também escreveu “recebi não é confirmado”? Manda um abraço pra esse cara!"
    menu (tipo="conversa"):
        "Eu mando":
            copa_danilo "E pergunta se ele aceita mais um. Pô, agora quem tá esperando vaga sou eu."
        "Ele também aprendeu no susto":
            copa_danilo "Quantos apareceram lá? Aqui já tinha gente até com camisa feita."
    $ gente_marcar("recebido_danilo")
    return
