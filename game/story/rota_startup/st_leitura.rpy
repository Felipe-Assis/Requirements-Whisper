# J05: acertar pede leitura. O que está em discussão fica num papel na tela, as opções têm
# tamanho parecido e a certa muda de lugar à mão. Quem erra ouve a resposta ao próprio engano e
# decide de novo olhando um caso. O caso também pode ser errado: a pessoa explica e ele volta.
# Quem repete o mesmo engano ouve que dado olhar; se insistir, é lembrado da orientação.
# A primeira tentativa é a que st_decidir guarda. Acertar o caso não registra nada de novo.
# Nas alternativas, a certa não junta pedaços das outras duas (tools/test_leitura_startup.py).
default st_caso_erros = []

init python:
    def st_caso_errar(qual):
        """Anota um engano no caso aberto; True quando é o mesmo engano de novo."""
        repetido = qual in store.st_caso_erros
        store.st_caso_erros = store.st_caso_erros + [qual]
        return repetido

    def st_caso_dica():
        """Entre os enganos repetidos, alterna o dado a olhar e a lembrança da orientação."""
        return (len(store.st_caso_erros) - len(set(store.st_caso_erros))) % 2 == 1

    def st_caso_certo():
        """Fecha o caso sem outro aviso nem mudança na primeira tentativa."""
        store.st_caso_erros = []
        aprendizagem_limpar_submissao()

label st_lembrar_orientacao:
    "{i}O botão \"Ver uma orientação\" continua ali do lado. Ele mostra um caminho e o motivo, e quem escolhe é você.{/i}"
    return

# O papel fica no alto, à direita dos avisos (que vão até x=456), e as opções logo abaixo, na mesma
# coluna. Quem pergunta vem para perto, à direita, e as outras pessoas saem do quadro até a resposta.
define ST_OPCOES = (860, 760)

screen st_regra(titulo, texto, novo=None, x=480, y=24, largura=760, rotulo=_("Entrou agora")):
    $ maior = texto_maior_ativo()
    $ tam = 36 if maior else 30
    frame:
        style "doc_folha"
        id "st_regra_papel"
        pos (x, y)
        xsize largura
        vbox:
            spacing 10
            text titulo style "doc_secao" size (tam + 2)
            text texto style "doc_texto" size tam id "st_regra_texto"
            if novo:
                frame:
                    background Fixed(Solid("#fdf0a6"), Solid("#8a6a00", xsize=6))
                    padding (20, 12, 14, 12)
                    vbox:
                        spacing 4
                        text rotulo style "doc_meta" size (tam - 5) bold True
                        text novo style "doc_texto" size tam id "st_regra_novo"

# O aparelho da Bia no caso do RF05: a pergunta aberta e o dedo em Cancelar. Só para olhar.
screen st_bia_cancelou():
    $ tam = 30 if texto_maior_ativo() else 27
    frame:
        id "st_bia_aparelho"
        background rw_placa("#0b0c12")
        padding (14, 14)
        # Em voz, o aparelho é uma cena só: os botões desenhados não são comandos.
        alt _("Celular da Bia. Ela tocou em Cancelar ao excluir Almoço, R$ 20.")
        pos (480, 205 if texto_maior_ativo() else 180)
        xsize 560
        frame:
            background Solid(APP_CORES["startup"]["papel"])
            padding (0, 0)
            xfill True
            vbox:
                # No texto maior, o nome do aplicativo sai para as opções caberem embaixo.
                if not texto_maior_ativo():
                    use produto_assinatura("startup", _("Celular da Bia"), tam - 2)
                frame:
                    background None
                    padding (22, 20)
                    vbox:
                        spacing 18
                        text (__("Excluir {nome}, {valor}?").format(nome=__("Almoço"), valor=app_st_dinheiro(2000))) style "miudo_texto" bold True size 31 language "western"
                        hbox:
                            spacing 14
                            fixed:
                                fit_first True
                                frame:
                                    background rw_placa("#ffffff", "#5b3bc4")
                                    padding (30, 14)
                                    xsize 236
                                    text _("Cancelar") style "miudo_texto" size tam bold True xalign 0.5
                                fixed:
                                    pos (186, 24)
                                    xysize (74, 74)
                                    use ta_dedo_marca
                            frame:
                                background rw_placa("#5b3bc4")
                                padding (30, 14)
                                xsize 236
                                text _("Excluir") style "miudo_texto" size tam bold True color "#ffffff" xalign 0.5
