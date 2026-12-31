# joice.rpy
# Joice e os joguinhos. Ela joga no seu celular e para quando a pilha fica bonita: não tem número em
# tabela nenhuma, e a rodada dela não mexe no seu recorde.

# Semana 4, à mesa, só em conversa leve e com o jogo no celular.
label jogos_joice_pilha:
    if "louca" not in jogos_tem or joice_escolha not in ("ouvir", "compartilhar") or jogos_ja_falou("joice_pilha"):
        return
    "{i}Seu celular está em cima da mesa, com o jogo da louça aberto.{/i}"
    menu (tipo="conversa"):
        "Virar a tela para ela ver":
            pass
        "Guardar o celular":
            return
    joice "Pera. É um jogo de louça? E você joga por vontade própria?"
    menu (tipo="conversa"):
        "É só empilhar. A louça já vem limpa.":
            joice "Ah, então é arquitetura! Me empresta."
        "Jogo. E ainda sobra louça na pia de casa.":
            joice "Não vou falar nada. No meu tempo livre eu desmancho costura. Me empresta."
    "{i}Ela empilha algumas peças bem devagar. Aí afasta o celular e inclina a cabeça.{/i}"
    joice "Pronto."
    "{i}Lá em cima, um copo ainda espera a vez dele.{/i}"
    joice "Eu vi o copo. Mas olha isso! A panela e o prato ficaram tortos pro mesmo lado. Se eu puser mais um, estraga."
    menu (tipo="conversa"):
        "Soltar o copo mesmo assim":
            "{i}Cai tudo. Ela tapa a boca com a mão e ri.{/i}"
            joice "Eu avisei! Mas foi uma queda linda."
        "Deixar do jeito que está":
            joice "Obrigada! Quando eu digo que já tá bom, todo mundo quer pôr mais um."
        "Contar que o jogo guarda recorde":
            joice "Guarda? Então deixa ele guardar o dos outros. Eu já fiz a minha."
    $ jogos_conversas.add("joice_pilha")
    return

# Semana 5, na chuva. O pombo fica do lado de fora do quadro.
label jogos_joice_pombo:
    if jogos_ja_falou("joice_pombo"):
        return
    $ jogos_conversas.add("joice_pombo")
    "{i}Um pombo encharcado pousa do lado de fora da janela e sacode as asas.{/i}"
    if im_local == "joice_casa":
        joice "Se ele sentar no meu tecido, eu me mudo e deixo a casa pra ele."
    else:
        joice "Olha a cara dele. Tá escolhendo mesa."
    menu (tipo="conversa"):
        "Deixar que ele espere a chuva ali":
            joice "Tá bom. Mas é visita, viu, moço? Passou a chuva, tchau."
            "{i}O pombo fecha os olhos. A visita vai ser longa.{/i}"
        "Abanar a mão para ele ir embora":
            "{i}Ele olha a sua mão, dá meio passo para o lado e fica.{/i}"
            joice "Eu entendo ele. Também não saía nessa chuva."
        "Contar que você molha pombo no celular" if "pombo" in jogos_tem:
            joice "De propósito? Com essa chuva toda, hoje você nem precisa se dar ao trabalho."
            "{i}O pombo vira de costas para os dois.{/i}"
    return

# Fim da semana 7. O convite fica no Papo: dá para ler na hora ou depois.
label jogos_joice_frescobol:
    $ jogos_conversas.add("joice_frescobol")
    # Ela está em casa com a cola, mesmo que a última cena a tenha deixado ocupada. Volta ao que era no fim do label.
    $ renpy.dynamic("disponivel_joice")
    $ disponivel_joice = True
    $ cena_dia("domingo")
    $ cena_hora(21, 0)
    scene bg quarto_noite
    with dissolve
    if papo_entregue("joice", "chega:namoro_apoio"):
        # Na noite do apoio, no sábado, ela já mandou a pessoa dormir.
        "{i}Na noite seguinte, já em casa.{/i}"
    else:
        "{i}Domingo à noite, já em casa.{/i}"
    call recado_chegando("jogos_joice") from _jogos_joice_chegando
    return

# Ao fechar a conversa em que a pessoa aceitou. Dá para sair no meio da rodada; a conversa segue igual.
label jogos_papo_partida(cid):
    $ renpy.dynamic("jogos_aceite")
    $ jogos_aceite = jogos_joice_resposta() if cid == "joice" else None
    if not jogos_aceite:
        return
    call jogos_partida("frescobol", "joice") from _jogos_joice_partida
    python:
        if jogos_aceite != "depois":
            conversa_entregar("joice", "jogos_joice:3", "joice", __("a cola secou e eu nem vi. Funcionou msm!"))
        conversa_entregar("joice", "jogos_joice:4", "joice", __("a próxima é na areia. Eu levo a canga e vc me ensina a acertar a bola 💛") if namorando()
            else __("um dia a gente joga um de vrdd, na areia. Eu levo a canga"))
    call chat_no_aparelho("joice") from _jogos_joice_volta
    return

# No próximo encontro com quem jogou com ela.
label jogos_joice_depois:
    if not jogos_comenta_partida("joice"):
        return
    $ jogos_conversas.add("depois_joice")
    joice "Eu corri pra bola errada umas cinco vezes. E me diverti nas cinco!"
    return
