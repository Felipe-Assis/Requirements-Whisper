# O que Rafa mostra na cozinha (story/outras_vagas.rpy): o GranaGo no celular dele, a página pública do
# ByeByeFumo e a notícia do Compasso. São demonstrações: os nomes e os valores são inventados.

define RAFA_GASTOS = [
    dict(id="RF-1", nome=_("Almoço · semana passada"), valor=2000, icone="talher"),
    dict(id="RF-2", nome=_("Almoço · semana passada, igual"), valor=2000, icone="talher"),
    dict(id="RF-3", nome=_("Café · ontem"), valor=500, icone="cafe"),
    dict(id="RF-4", nome=_("Ônibus · hoje"), valor=430, icone="onibus"),
]
define VAGA_VIU = {
    "pergunta": _("O {nome} queria apagar um dos almoços, mas tinha medo de apagar o errado. Agora ele pode conferir antes de confirmar e desfazer se precisar."),
    "app": _("O {nome} tinha dois almoços iguais na lista, e o total contava os dois. Na demonstração, dá para escolher um gasto e excluir."),
    "saude": _("Na página do ByeByeFumo, a ficha guarda o que já foi preenchido. Quem sai no meio volta para o mesmo ponto."),
    "corporativo": _("O Compasso vai funcionar ao lado do sistema antigo, que continua ligado. Quem abre um chamado vai saber o que foi feito."),
}
define VAGA_BB_CAMPOS = (("nome", _("Nome"), _("Pessoa Gama (fictícia)")), ("nascimento", _("Nascimento"), "03/03/1984"),
                         ("mae", _("Nome da mãe"), _("Mãe da Pessoa Gama (fictícia)")))
# O que a pessoa mexeu na página aberta: fica no store para continuar igual depois de carregar.
default vaga_tela = {}
# A comparação que a pessoa guardou: {"viu": ("pergunta",), ...}. O notebook relê daqui; Notas tem uma cópia.
default vaga_comparacao = None

define RAFA_LINHA = {
    "startup": (_("O que a pessoa fez não pode sumir"), _("No GranaGo, quem apaga um gasto precisa ver qual é, confirmar e poder desfazer. O total tem que acompanhar.")),
    "saude": (_("E se a ficha ficar pela metade?"), _("Se a médica sair antes de terminar a ficha do paciente, quando voltar precisa encontrar tudo o que já tinha digitado.")),
    "corporativo": (_("Reabrir não apaga o que foi tentado"), _("No Compasso, quando alguém reabre o chamado, ainda dá para ler a solução anterior. Assim a equipe sabe o que já tentou.")),
}

init python:
    def rafa_vista():
        """A demonstração da semana 7 (fases_startup.rpy), com os gastos do Rafa. O que se faz aqui não toca nos produtos da rota."""
        fase = rw_fase_produto("startup", 7)
        return dict(rota="startup", aparelho="celular", chave="rafa", fase=fase, lado={"icone": "frasco"},
                    uso=rw_app_uso.get("rafa") or app_st_inicio(fase, RAFA_GASTOS))

    def rafa_almocos():
        return len([l for l in rafa_vista()["uso"]["linhas"] if l["icone"] == "talher"])

    def rafa_viu_pergunta():
        return rafa_vista()["uso"]["alvo"] is not None

    def rafa_fala(uso):
        if uso["pendente"]:
            return __("Opa. Ele perguntou. Antes não perguntava.")
        if uso["aviso"] == "cancelar":
            return __("Cancelou e ficou tudo no lugar. Gostei.")
        if uso["aviso"] == "confirmar":
            return __("Agora são {valor}. Dá para voltar atrás?").format(valor=app_st_dinheiro(sum(l["valor"] for l in uso["linhas"])))
        if uso["aviso"] == "desfazer":
            return __("Voltou! Igual a Ctrl+Z da planilha.")
        if uso["novos"] and uso["tela"] == "lista":
            return __("Entrou uma vez só. Milagre.")
        almocos = len([l for l in uso["linhas"] if l["icone"] == "talher"])
        if almocos == 1:
            return __("Agora sim, um almoço só. Foi o que eu comi!")
        if not almocos:
            return __("Ô, um deles era de verdade! Agora parece que eu não almocei.")
        return __("Tá vendo? Dois almoços. Eu almocei uma vez só.")

    def vaga_mudar(**dados):
        store.vaga_tela = dict(store.vaga_tela, **dados)

    def vaga_toque(**dados):
        return Function(ui_manter_tela, vaga_mudar, **dados)

    def vaga_textos(viu):
        """(título, o que você viu, no seu projeto) da comparação."""
        titulo, projeto = RAFA_LINHA[current_route()]
        return __(titulo), "\n".join(__(VAGA_VIU[v]).format(nome=__(NOME_NPC_ROOMMATE)) for v in viu), __(projeto)

    def vaga_guardar(viu):
        """Vai para o notebook e para Notas, no celular."""
        titulo, visto, projeto = vaga_textos(viu)
        store.vaga_comparacao = {"viu": tuple(viu)}
        rw_nota_guardar(titulo, "%s\n%s" % (visto, projeto))

    def vaga_documentos(rota=None):
        if not store.vaga_comparacao or (rota or current_route()) != current_route():
            return []
        titulo, visto, projeto = vaga_textos(store.vaga_comparacao["viu"])
        return [{"id": "vaga_doc_comparacao", "titulo": titulo,
                 "origem": __("Conversa com {nome}, em casa").format(nome=__(NOME_NPC_ROOMMATE)),
                 "estado": _("Guardado na semana 7"),
                 "corpo": "%s\n%s\n\n%s\n%s" % (__("O que você viu"), visto, __("No seu projeto"), projeto)}]

style vaga_texto is text:
    font gui.aparelho_text_font
    color "#1c2733"
    line_spacing 4

screen rafa_granago():
    modal True
    zorder 115
    $ vista = rafa_vista()
    $ tam = 32 if texto_maior_ativo() else 27
    $ voltar = app_toque(vista, app_st_operar, "cancelar") if vista["uso"]["pendente"] else Return()
    use celular_moldura("GranaGo", APP_CORES["startup"]["cor"], sub=__("Celular do {nome}").format(nome=__(NOME_NPC_ROOMMATE)), fundo=APP_CORES["startup"]["papel"], voltar_acao=voltar):
        use app_granago(vista, tam)
    frame:
        background rw_placa(APP_CORES["startup"]["fundo"])
        pos (22, 200)
        xsize 592
        padding (30, 28)
        vbox:
            spacing 22
            hbox:
                spacing 18
                add contato_redondo("npc_roommate", 96)
                text im_nome("npc_roommate") style "app_painel_texto" size (tam + 6) bold True yalign 0.5 substitute False
            text "“%s”" % rafa_fala(vista["uso"]) style "app_painel_texto" size (tam + 2) xsize 530 id "rafa_fala" substitute False
            text _("Os dois são da semana passada. A demonstração não repete mais, mas não apaga sozinha o que já entrou.") style "app_painel_texto" size (tam - 2) color "#d9d2ee" xsize 530
    frame:
        background rw_placa(APP_CORES["startup"]["fundo"])
        pos (1306, 200)
        xsize 592
        padding (30, 28)
        vbox:
            spacing 22
            text vista["fase"]["selo"] style "app_painel_texto" size (tam + 4) bold True color APP_CORES["startup"]["realce"]
            text _("Os gastos são de exemplo. Exclua um almoço, cancele, desfaça ou lance outro gasto, e confira o total.") style "app_painel_texto" size tam xsize 530
            textbutton _("Devolver o celular"):
                style "app_chip"
                text_size tam
                id "rafa_devolver"
                action Return()

screen rafa_linha_notebook(viu):
    modal True
    zorder 115
    $ tam = 32 if texto_maior_ativo() else 27
    $ titulo, visto, projeto = vaga_textos(viu)
    use notebook_moldura(__("Notebook"), APP_CORES[current_route()]["cor"], voltar=_("Fechar")):
        vbox:
            pos (90, 60)
            xsize 1400
            spacing 26
            text (_("Dá para desfazer a exclusão?") if "pergunta" in viu else titulo) style "vaga_texto" size (tam + 20) bold True
            text _("Semana 7, na cozinha de casa") style "vaga_texto" size tam color "#4b5160"
            hbox:
                spacing 40
                for alto, texto in ((_("O que você viu"), visto), (_("No seu projeto"), projeto)):
                    vbox:
                        xsize 660
                        spacing 10
                        text alto style "vaga_texto" size tam bold True
                        text texto style "vaga_texto" size tam substitute False
            null height 10
            text _("Guardar é escolha sua. Fica em Documentos, aqui no notebook, e em Notas, no celular.") style "vaga_texto" size tam
            hbox:
                spacing 18
                textbutton _("Guardar esta linha"):
                    style "produto_principal"
                    text_font gui.aparelho_text_font
                    background Solid(APP_CORES[current_route()]["cor"])
                    hover_background Solid("#10181c")
                    text_size tam
                    id "rafa_linha_guardar"
                    action [Function(vaga_guardar, viu), Return()]
                textbutton _("Deixar para lá"):
                    style "produto_principal"
                    text_font gui.aparelho_text_font
                    background Solid("#5d6472")
                    hover_background Solid("#10181c")
                    text_size tam
                    id "rafa_linha_deixar"
                    action Return()

screen outra_vaga_byebyefumo():
    modal True
    zorder 115
    $ campos = vaga_tela.get("campos", ("nome", "nascimento"))
    $ fechada, aviso = vaga_tela.get("fechada", False), vaga_tela.get("aviso", "")
    $ tam = 32 if texto_maior_ativo() else 26
    $ cor = APP_CORES["saude"]["cor"]
    use notebook_moldura(__("Página pública do ByeByeFumo"), cor, voltar=_("Voltar à cozinha"), icone=HUD_ROTA_MARCA["saude"][0]):
        vbox:
            pos (60, 34)
            xsize 1500
            spacing 20
            text "ByeByeFumo" style "vaga_texto" size (tam + 18) bold True color cor
            text _("Sistema para acompanhar quem quer parar de fumar, feito com o Instituto de Saúde Respiratória.") style "vaga_texto" size tam
            hbox:
                spacing 50
                vbox:
                    xsize 780
                    spacing 14
                    text _("Demonstração: esta ficha é inventada") style "vaga_texto" size tam bold True id "vaga_demonstracao"
                    if fechada:
                        text __("Ficha em andamento, {n} de 3 campos preenchidos").format(n=len(campos)) style "vaga_texto" size tam id "vaga_andamento" substitute False
                        textbutton _("Abrir de novo"):
                            style "byebyefumo_principal"
                            text_font gui.aparelho_text_font
                            text_size tam
                            id "vaga_abrir"
                            action vaga_toque(fechada=False, aviso="voltou")
                    else:
                        for cid, rotulo, valor in VAGA_BB_CAMPOS:
                            button:
                                style "byebyefumo_linha"
                                hover_background Solid("#d6e4fb")
                                id ("vaga_campo_" + cid)
                                alt "%s, %s" % (__(rotulo), __(valor) if cid in campos else __("Tocar para preencher"))
                                action vaga_toque(campos=tuple(c for c in campos if c != cid) if cid in campos else tuple(campos) + (cid,))
                                vbox:
                                    text rotulo style "vaga_texto" size (tam - 4) color "#46566e"
                                    text (valor if cid in campos else _("Tocar para preencher")) style "vaga_texto" size tam bold (cid in campos)
                        textbutton _("Fechar no meio"):
                            style "byebyefumo_principal"
                            text_font gui.aparelho_text_font
                            text_size tam
                            id "vaga_fechar"
                            action vaga_toque(fechada=True, aviso="fechou")
                    if aviso:
                        text (_("Você fechou sem salvar.") if aviso == "fechou" else _("A ficha voltou como estava.")) style "vaga_texto" size tam id "vaga_aviso"
                vbox:
                    xsize 620
                    spacing 12
                    text _("O que você vê aqui") style "vaga_texto" size tam bold True
                    text _("A ficha guarda o que já foi preenchido. Se alguém sai no meio, volta para o mesmo ponto.") style "vaga_texto" size tam
                    null height 12
                    text _("O que não aparece") style "vaga_texto" size tam bold True
                    text _("Nome, consulta ou número de paciente. O sistema de verdade só abre para a equipe de saúde.") style "vaga_texto" size tam

screen outra_vaga_compasso():
    modal True
    zorder 115
    $ porque = vaga_tela.get("porque", False)
    $ tam = 32 if texto_maior_ativo() else 27
    use notebook_moldura(__("Notícias da cidade"), APP_CORES["corporativo"]["cor"], voltar=_("Voltar à cozinha")):
        vbox:
            pos (70, 44)
            xsize 1480
            spacing 28
            text _("Grupo Vértice troca aos poucos um sistema de 2008") style "vaga_texto" size (tam + 20) bold True
            hbox:
                spacing 50
                vbox:
                    xsize 800
                    spacing 22
                    text _("A central de atendimento interno do Grupo Vértice prepara um módulo novo para acompanhar chamados de funcionários.") style "vaga_texto" size tam
                    text _("Ele se chama Compasso e vai funcionar ao lado do sistema antigo, que continua ligado. A ideia é que quem abre um chamado saiba o que foi feito.") style "vaga_texto" size tam
                    if porque:
                        text _("É de uso dos funcionários. Quem é de fora não tem acesso.") style "vaga_texto" size tam bold True id "vaga_porque"
                    else:
                        textbutton _("Dá para experimentar?"):
                            style "compasso_principal"
                            text_font gui.aparelho_text_font
                            text_size tam
                            id "vaga_experimentar"
                            action vaga_toque(porque=True)
                vbox:
                    spacing 10
                    add Transform("images/bg/torre_vertice_exterior_tarde.png", xysize=(600, 400), fit="cover")
                    text _("A torre do Grupo Vértice, no Centro") style "vaga_texto" size (tam - 4) color "#4b5160"
