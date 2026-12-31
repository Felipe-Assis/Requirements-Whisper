default persistent.autosave_marcos = True
default autosave_pendente = None
default autosave_nome = ""
default autosave_partida = uuid4().hex

# No SDK 8.5.3, autosave_on_quit também grava antes de confirmar FileLoad.
define config.autosave_frequency = None
define config.autosave_on_choice = False
define config.autosave_on_input = False
define config.autosave_on_quit = False

init python hide:
    if renpy.emscripten:
        import emscripten
        # A gravação no IndexedDB termina depois de renpy.save. O SDK relata a falha em Module.print.
        emscripten.run_script("""
            (() => {
                const print = Module.print;
                Module.print = async function (message) {
                    if (!String(message).startsWith("Warning: write error:")) return print(message);
                    console.error(message);
                    const [texto, botao] = await window.renpy_exec("result=autosave_web_falha()");
                    if (document.getElementById("erro-gravacao")) return;
                    const aviso = document.createElement("div");
                    aviso.id = "erro-gravacao";
                    aviso.setAttribute("role", "alert");
                    aviso.style.cssText = "position:fixed;bottom:0;left:0;right:0;padding:6px;background:#661e21;color:white;text-align:center;font:16px sans-serif";
                    aviso.textContent = texto;
                    const fechar = document.createElement("button");
                    fechar.textContent = botao;
                    aviso.append(" ", fechar);
                    document.body.append(aviso);
                    const tamanho = new ResizeObserver(() => {
                        Module.canvas.style.height = "calc(100% - " + aviso.offsetHeight + "px)";
                    });
                    tamanho.observe(aviso);
                    fechar.onclick = () => {
                        tamanho.disconnect();
                        aviso.remove();
                        Module.canvas.style.height = "";
                        Module.canvas.focus();
                    };
                };
            })();
        """)

init 11 python:
    from uuid import uuid4

    def autosave_prefixo():
        return config.autosave_prefix_callback() if config.autosave_prefix_callback else "auto-"

    def autosave_slot(pagina, numero):
        # A saída fica fora da rotação, no último botão da grade de automáticos.
        if pagina != "auto":
            return pagina + "-" + numero
        prefixo = autosave_prefixo()
        if numero == str(gui.file_slot_cols * gui.file_slot_rows) and renpy.can_load(prefixo + "saida"):
            return prefixo + "saida"
        return prefixo + numero

    config.file_slotname_callback = autosave_slot

    def autosave_permitido():
        return config.save and config.has_autosave and store._autosave and not (main_menu or store._in_replay)

    def autosave_falha(operacao, erro):
        try:
            renpy.display.log.write("Autosave (%s): %r", operacao, erro)
        except OSError:
            # O log pode estar no mesmo disco cheio.
            pass

    def autosave_saida():
        if not autosave_permitido():
            return
        try:
            slot = autosave_prefixo() + "saida"
            # Sem vaga escolhida ainda não há o que perder aqui: a saída que abre e não é comprovadamente desta partida fica.
            if not chosen_job and partida_abre(slot) and partida_dados(slot).get("rw_partida") != autosave_partida:
                return
            # No menu, o SDK já capturou a cena. Na janela, pode ter guardado
            # uma imagem anterior, inclusive a tela preta de abertura.
            if not store._menu and not renpy.get_screen("confirm"):
                renpy.take_screenshot()
            renpy.save(slot, extra_info=_("Ao sair do jogo"), extra_json={"rw_partida": autosave_partida})
        except Exception as erro:
            autosave_falha("saída", erro)

    # Um segundo clique no X encerra sem passar pelo "Sim". Salvar antes da
    # pergunta também mantém a cena na miniatura e evita a segunda gravação.
    class MainMenu(MainMenu):
        def __call__(self):
            if self.confirm and self.save and self.get_sensitive():
                autosave_saida()
            return super().__call__()

    class Quit(Quit):
        def __call__(self):
            if self.confirm is not False:
                autosave_saida()
            return super().__call__()

    config.quit_action = Quit()

    def autosave_solicitar(motivo):
        if motivo and persistent.autosave_marcos and autosave_pendente is None:
            store.autosave_pendente = motivo

    def autosave_feedback_limpar():
        renpy._rw_marco_em_gravacao = None
        renpy.hide_screen("autosave_feedback", immediately=True)

    def autosave_web_falha():
        autosave_feedback_limpar()
        return [__("Não foi possível salvar neste navegador. Confira o espaço livre e tente de novo."), __("Fechar")]

    def autosave_web_confirmar(token):
        # Uma resposta atrasada não pode confirmar outro marco ou uma partida carregada.
        if token == renpy._rw_marco_em_gravacao and autosave_permitido():
            renpy._rw_marco_em_gravacao = None
            renpy.show_screen("autosave_feedback")
            renpy.restart_interaction()

    def autosave_web_aguardar():
        import emscripten
        renpy._rw_marco_em_gravacao = uuid4().hex
        # Observe só a sincronização iniciada ao sair de SyncfsLock, sem gravar duas vezes.
        emscripten.run_script("""
            (() => {
                const sync = FS.syncfs;
                FS.syncfs = function (populate, done) {
                    FS.syncfs = sync;
                    return sync.call(this, populate, error => {
                        done(error);
                        if (!error) window.renpy_exec("autosave_web_confirmar('%s')");
                    });
                };
            })();
        """ % renpy._rw_marco_em_gravacao)

    def autosave_ao_voltar():
        # O rollback restaura o pedido que precedeu a fala já gravada.
        store.autosave_pendente = None
        autosave_feedback_limpar()

    def autosave_localizar_marco(prefixo, motivo):
        # Cada semana, favor ou conquista tem um nome próprio dentro da rota.
        for i in range(1, config.autosave_slots + 1):
            slot = prefixo + str(i)
            dados = partida_dados(slot)
            retomada = dados.get("rw_retomada")
            if (dados.get("rw_partida") == autosave_partida
                    and dados.get("_save_name") == motivo
                    and isinstance(retomada, python_dict) and retomada.get("rota") == chosen_job):
                return i

    def autosave_gravar_pendente():
        if renpy.game.after_rollback:
            autosave_ao_voltar()
            return
        if autosave_pendente is None:
            return
        if main_menu or store._menu or renpy.context_nesting_level() > 0:
            return

        motivo = autosave_pendente
        store.autosave_pendente = None
        if not persistent.autosave_marcos or not autosave_permitido():
            return
        autosave_feedback_limpar()
        try:
            prefixo = autosave_prefixo()
            posicao = autosave_localizar_marco(prefixo, motivo)

            # force_autosave(block=True) gira os dez espaços antes de tentar gravar.
            # No navegador, o IndexedDB só deve ler os arquivos depois da rotação.
            with renpy.savelocation.SyncfsLock():
                temporario = "_" + prefixo + "marco"
                if renpy.can_load(temporario):
                    renpy.unlink_save(temporario)
                renpy.save(temporario, extra_info=motivo, extra_json={"rw_partida": autosave_partida})
                gravado = renpy.slot_json(temporario)
                if not gravado:
                    return
                # Com uma lacuna logo antes do marco, cycle_saves deixa a cópia antiga no lugar.
                if posicao and posicao > 1 and not renpy.can_load(prefixo + str(posicao - 1)):
                    renpy.unlink_save(prefixo + str(posicao))
                renpy.loadsave.cycle_saves(prefixo, posicao or config.autosave_slots)
                renpy.rename_save(temporario, prefixo + "1")
                confirmar = posicao is None and renpy.slot_json(prefixo + "1") == gravado
                if confirmar and renpy.emscripten:
                    autosave_web_aguardar()
            if confirmar and not renpy.emscripten:
                renpy.show_screen("autosave_feedback")
        except Exception as erro:
            autosave_falha("marco", erro)

    # Depois da detecção de conquistas, grava no máximo um slot por interação.
    config.interact_callbacks.append(autosave_gravar_pendente)
    config.after_load_callbacks.append(autosave_ao_voltar)


transform autosave_feedback_entrada:
    alpha 0.0
    linear 0.14 alpha 1.0


screen autosave_feedback():
    zorder 180
    # A partida já foi salva. Só o aviso, com o tempo dele, espera a chegada ao lugar terminar.
    if not renpy.get_screen("lugar_titulo") and not renpy.get_screen("ladeira_camera"):
        timer 1.8 action Hide("autosave_feedback")

        if not main_menu and not _menu:
            $ maior = texto_maior_ativo()
            $ tamanho = 32 if maior or renpy.variant("small") else 25
            # Acima da caixa de fala quando há diálogo, ou da barra de atalhos.
            $ margem = altura_caixa_fala(maior) + 56 if renpy.get_screen("say") else 56
            frame:
                align (1.0, 1.0)
                offset (-40, -margem)
                background Solid("#101820f2")
                padding (14, 8)
                at (autosave_feedback_entrada if hud_movimento() else Transform())
                hbox:
                    spacing 9
                    text "✓" font gui.interface_text_font size tamanho color "#a4ddc7" alt ""
                    text _("Jogo salvo") id "autosave_feedback_texto" font gui.interface_text_font size tamanho color "#f2efe6"
