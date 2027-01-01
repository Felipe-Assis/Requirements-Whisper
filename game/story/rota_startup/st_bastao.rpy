# J14: dois avisos num papel, para quem ficar com a mesa. A ordem conta: o epílogo mostra o efeito do
# primeiro (rw_bastao_ler, frente 3D). Os textos ficam aqui, com os ids que a rota guarda.
init 1 python:
    ST_BASTAO = {
        "tunel": _("Teste sem internet. O almoço duplicava quando o sinal caía."),
        "pico": _("Aplique a correção antes do pico do meio-dia."),
        "coorte": _("Espere trinta dias para dizer se os calouros voltaram."),
        "bia": _("Peça para a Bia contar um dia. Opinião ela dá por educação."),
    }
    # O que a Tainá conta dias depois: com o aviso no papel e sem ele. Quem ficou com a mesa sempre resolve.
    ST_BASTAO_DEPOIS = {
        "tunel": (_("Passou pelo túnel com o teste aberto. Deu um lançamento só."),
                  _("Ficou a tarde toda atrás de um gasto repetido. Só repetia sem internet.")),
        "pico": (_("Aplicou o ajuste às dez. Meio-dia passou e ninguém reparou."),
                 _("Deixou o ajuste para depois do almoço. A lista ficou lenta uns vinte minutos.")),
        "coorte": (_("Perguntaram se os calouros voltaram. Respondeu “em trinta dias”, sem tremer."),
                   _("Comemorou os calouros na primeira semana. O Otávio pediu para esperar trinta dias.")),
        "bia": (_("Pediu para a Bia contar o último dia ruim. Saiu com duas folhas anotadas."),
                _("Perguntou à Bia se ela gostava da tela. Ela disse que sim, né. Vão conversar de novo.")),
    }

default st_bastao_marcas = ()

init python:
    def st_bastao_marcar(aviso):
        marcas = [a for a in st_bastao_marcas if a != aviso]
        if aviso not in st_bastao_marcas and len(marcas) < 2:
            marcas.append(aviso)
        store.st_bastao_marcas = tuple(marcas)

# Quinta, depois do demo day: vocês passam no casarão para guardar as coisas.
label st_bastao_papel:
    $ renpy.dynamic("rw_audio_activity")
    $ time_at_least(18, 20)
    $ cam25_sai(0)
    $ localidades_conteudo_limpar()
    scene bg startup_coworking_tarde
    show st_mentora neutral at planos_posicao(right_zoom)
    with fade
    "{i}Vocês passam no casarão para guardar o celular da demo. A sua mesa já está quase vazia.{/i}"
    st_mentora "Segunda tem gente nova nessa cadeira. Quer deixar um papel no monitor? Cabem dois avisos."
    menu (tipo="conversa"):
        "Deixar dois avisos.":
            $ rw_audio_activity = True
            window hide
            call screen st_bastao_escolha
            window auto
            $ rw_audio_activity = False
            if _return:
                $ rw_bastao_guardar(*st_bastao_marcas)
                "{i}Você cola o papel no canto do monitor. A fita segura de primeira.{/i}"
                st_mentora "Ficou bom. Quem chega lê o de cima antes."
            else:
                st_mentora "Então fica sem papel. Eu conto de boca o que eu lembrar."
        "Prefiro que a pessoa descubra do jeito dela.":
            st_mentora "Também funciona. Foi assim que você aprendeu metade."
    hide st_mentora
    with dissolve
    return

screen st_bastao_escolha():
    modal True
    zorder 100
    on "show" action Function(renpy.retain_after_load)
    use bilhete_da_mesa("st_bastao_", ST_BASTAO.items(), st_bastao_marcas, st_bastao_marcar, sem_papel=True)
