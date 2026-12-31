# Perguntas que pedem leitura, nas três rotas. O que está em discussão fica num papel na tela, as
# opções têm tamanho parecido e a certa muda de lugar à mão. Quem erra ouve a resposta ao próprio engano e
# decide de novo olhando um caso. O caso também pode ser errado: a pessoa explica e ele volta.
# Quem repete o mesmo engano ouve que dado olhar; se insistir, é lembrado da orientação.
# A primeira tentativa é a que o registro da rota guarda. Acertar o caso não registra nada de novo.
default leitura_enganos = []

init python:
    def leitura_errar(qual):
        """Anota um engano no caso aberto; True quando é o mesmo engano de novo."""
        repetido = qual in store.leitura_enganos
        store.leitura_enganos = store.leitura_enganos + [qual]
        return repetido

    def leitura_dica():
        """Entre os enganos repetidos, alterna o dado a olhar e a lembrança da orientação."""
        return (len(store.leitura_enganos) - len(set(store.leitura_enganos))) % 2 == 1

    def leitura_certo():
        """Fecha o caso sem outro aviso nem mudança na primeira tentativa."""
        store.leitura_enganos = []
        aprendizagem_limpar_submissao()

label leitura_lembrar:
    "{i}O botão \"Ver uma orientação\" continua ali do lado. Ele mostra um caminho e o motivo, e quem escolhe é você.{/i}"
    return

# O papel fica no alto, à direita dos avisos (que vão até x=456), e as opções logo abaixo, na mesma
# coluna. Quem pergunta vem para perto, à direita, e as outras pessoas saem do quadro até a resposta.
define LEITURA_OPCOES = (860, 760)

screen leitura_papel(titulo, texto, novo=None, x=480, y=24, largura=760, rotulo=_("Entrou agora")):
    $ maior = texto_maior_ativo()
    $ tam = 36 if maior else 30
    frame:
        style "doc_folha"
        id "leitura_folha"
        pos (x, y)
        xsize largura
        vbox:
            spacing 10
            text titulo style "doc_secao" size (tam + 2)
            text texto style "doc_texto" size tam id "leitura_texto"
            if novo:
                frame:
                    background Fixed(Solid("#fdf0a6"), Solid("#8a6a00", xsize=6))
                    padding (20, 12, 14, 12)
                    vbox:
                        spacing 4
                        if rotulo:
                            text rotulo style "doc_meta" size (tam - 5) bold True
                        text novo style "doc_texto" size tam id "leitura_novo"
