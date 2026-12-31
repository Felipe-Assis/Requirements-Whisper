# O que Rafa mostra na cozinha (story/outras_vagas.rpy): o GranaGo no celular dele, a página pública do
# ByeByeFumo e a notícia do Compasso. São demonstrações: os nomes e os valores são inventados.

define RAFA_GASTOS = [
    dict(id="RF-1", nome=_("Almoço · semana passada"), valor=2000, icone="talher"),
    dict(id="RF-2", nome=_("Almoço · semana passada, igual"), valor=2000, icone="talher"),
    dict(id="RF-3", nome=_("Café · ontem"), valor=500, icone="cafe"),
    dict(id="RF-4", nome=_("Ônibus · hoje"), valor=430, icone="onibus"),
]
define VAGA_BB_CAMPOS = (("nome", _("Nome"), _("Pessoa Gama (fictícia)")), ("nascimento", _("Nascimento"), "03/03/1984"),
                         ("mae", _("Nome da mãe"), _("Mãe da Pessoa Gama (fictícia)")))
define RAFA_LINHA = {
    "saude": (_("E se a ficha ficar pela metade?"), _("Se a médica sair antes de terminar a ficha do paciente, quando voltar precisa encontrar tudo o que já tinha digitado.")),
    "corporativo": (_("Reabrir não apaga o que foi tentado"), _("No Compasso, quando alguém reabre o chamado, ainda dá para ler a solução anterior. Assim a equipe sabe o que já tentou.")),
}

init python:
    def rafa_vista():
        """O mesmo aplicativo de app_granago.rpy, com os gastos do Rafa. O que se faz aqui não toca nos produtos da rota."""
        fase = {"acoes": ("lancar", "abrir"), "reenvio_unico": True, "patch": "confirmar", "ordem": ("total", "lancamentos", "acoes")}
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
        return __("Tá vendo? Dois almoços. Eu almocei uma vez só.")

style vaga_texto is text:
    font gui.interface_text_font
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
            text _("Os dois são da semana passada. A versão nova não repete mais, mas não apaga sozinha o que já entrou.") style "app_painel_texto" size (tam - 2) color "#d9d2ee" xsize 530
    frame:
        background rw_placa(APP_CORES["startup"]["fundo"])
        pos (1306, 200)
        xsize 592
        padding (30, 28)
        vbox:
            spacing 22
            text _("Demonstração") style "app_painel_texto" size (tam + 4) bold True color APP_CORES["startup"]["realce"]
            text _("Os gastos são de exemplo. Exclua um almoço, cancele, desfaça ou lance outro gasto, e confira o total.") style "app_painel_texto" size tam xsize 530
            textbutton _("Devolver o celular"):
                style "app_chip"
                text_size tam
                id "rafa_devolver"
                action Return()

screen rafa_linha_notebook():
    modal True
    zorder 115
    $ tam = 32 if texto_maior_ativo() else 27
    $ titulo, projeto = RAFA_LINHA["corporativo" if current_route() == "corporativo" else "saude"]
    $ viu = __("O {nome} queria apagar um dos almoços, mas tinha medo de apagar o errado. Agora ele pode conferir antes de confirmar e desfazer se precisar.").format(nome=__(NOME_NPC_ROOMMATE))
    use notebook_moldura(__("Notebook"), APP_CORES[current_route()]["cor"], voltar=_("Fechar")):
        vbox:
            pos (90, 60)
            xsize 1400
            spacing 26
            text _("Dá para desfazer a exclusão?") style "vaga_texto" size (tam + 20) bold True
            text _("Semana 7, na cozinha de casa") style "vaga_texto" size tam color "#4b5160"
            hbox:
                spacing 40
                for alto, texto in ((_("O que você viu"), viu), (_("No seu projeto"), projeto)):
                    vbox:
                        xsize 660
                        spacing 10
                        text alto style "vaga_texto" size tam bold True
                        text texto style "vaga_texto" size tam
            null height 10
            text _("Guardar é escolha sua. A linha vai para Notas, no celular.") style "vaga_texto" size tam
            hbox:
                spacing 18
                textbutton _("Guardar esta linha"):
                    style "produto_principal"
                    background Solid(APP_CORES[current_route()]["cor"])
                    hover_background Solid("#10181c")
                    text_size tam
                    id "rafa_linha_guardar"
                    action [Function(rw_nota_guardar, titulo, "%s\n%s" % (viu, __(projeto))), Return()]
                textbutton _("Deixar para lá"):
                    style "produto_principal"
                    background Solid("#5d6472")
                    hover_background Solid("#10181c")
                    text_size tam
                    id "rafa_linha_deixar"
                    action Return()

screen outra_vaga_byebyefumo():
    modal True
    zorder 115
    default campos = ("nome", "nascimento")
    default fechada = False
    default aviso = ""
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
                            text_size tam
                            id "vaga_abrir"
                            action [SetScreenVariable("fechada", False), SetScreenVariable("aviso", "voltou")]
                    else:
                        for cid, rotulo, valor in VAGA_BB_CAMPOS:
                            button:
                                style "byebyefumo_linha"
                                hover_background Solid("#d6e4fb")
                                id ("vaga_campo_" + cid)
                                alt "%s, %s" % (__(rotulo), __(valor) if cid in campos else __("Tocar para preencher"))
                                action SetScreenVariable("campos", tuple(c for c in campos if c != cid) if cid in campos else campos + (cid,))
                                vbox:
                                    text rotulo style "vaga_texto" size (tam - 4) color "#46566e"
                                    text (valor if cid in campos else _("Tocar para preencher")) style "vaga_texto" size tam bold (cid in campos)
                        textbutton _("Fechar no meio"):
                            style "byebyefumo_principal"
                            text_size tam
                            id "vaga_fechar"
                            action [SetScreenVariable("fechada", True), SetScreenVariable("aviso", "fechou")]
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
    default porque = False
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
                            text_size tam
                            id "vaga_experimentar"
                            action SetScreenVariable("porque", True)
                vbox:
                    spacing 10
                    add Transform("images/bg/torre_vertice_exterior_tarde.png", xysize=(600, 400), fit="cover")
                    text _("A torre do Grupo Vértice, no Centro") style "vaga_texto" size (tam - 4) color "#4b5160"
