# Contrato aprovado em docs/arte/campeonato-2026-11-13/integracao/contrato-cenas.md.
define NOME_COPA_TOMAS = _("Tomás Azevedo")
define NOME_COPA_DANILO = _("Danilo Moura")
define NOME_COPA_RENATO = _("Renato Nakamura")
define copa_tomas = Character(NOME_COPA_TOMAS, color="#A8C6DE", image="copa_tomas")
define copa_danilo = Character(NOME_COPA_DANILO, color="#E4AD91", image="copa_danilo")
define copa_renato = Character(NOME_COPA_RENATO, color="#C6D5A1", image="copa_renato")

init -1 python:
    COPA_TIMES = {"A": _("Amendoeiras"), "B": _("Maré Alta"), "C": _("Trilhos"), "D": _("Palmeiras"), "E": _("Time de demonstração")}
    COPA_REGULAMENTO = _("Quatro times. Cinco pessoas em campo; elenco de cinco a oito adultos. Uma pessoa em um único elenco ativo. Participação comunitária, sem matrícula. Pedido recebido não garante vaga. Danilo confere os pedidos; Tomás confirma o campo; Renato cuida dos avisos. Vitória: 3 pontos; empate: 1; derrota: 0. Desempate por saldo, depois gols marcados; igualdade completa exige sorteio registrado pela organização.")
    COPA_CASOS = {
        "cinco": _("5 adultos · pedido comunitário sem matrícula"),
        "oito": _("8 adultos · limite superior"),
        "quatro": _("4 adultos · elenco incompleto"),
        "nove": _("9 adultos · elenco excedido"),
        "repetido": _("Uma pessoa em dois elencos ativos"),
        "quinto": _("Quinto time validado · lista de espera"),
        "dupla": _("Confirmar duas vezes o mesmo time"),
        "canais": _("Pedido presencial e digital · dois comprovantes"),
        "saldo": _("Mesmos pontos · saldo +2 e +1"),
        "igualdade": _("Igualdade completa · desempate pendente"),
    }
    COPA_POSES = {
        "copa_tomas": ("a_prancheta", "a_comparando", "a_aberto", "b_reserva", "b_banco", "b_cartao"),
        "copa_danilo": ("a_papel", "a_pendencia", "a_escuta", "b_diferencas", "b_escuta", "b_copia"),
        "copa_renato": ("a_notebook", "a_anotando", "a_narrando", "b_celular", "b_conversa", "b_seta"),
    }

# Imagens ausentes não são substituídas por outra identidade. A QA verifica os arquivos.
init python:
    for _copa_tag, _copa_poses in COPA_POSES.items():
        for _copa_pose in _copa_poses:
            renpy.image(_copa_tag + " " + _copa_pose, "images/characters/%s/%s.png" % (_copa_tag, _copa_pose))

transform copa_posicao(x):
    xysize (470, 940)
    fit "contain"
    xalign x
    yalign 1.0
