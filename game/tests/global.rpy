# Testes no motor Ren'Py (telas, ações e estado reais). Pasta fora do build
# (build.classify em options.rpy). Use uma cópia sem game/saves nem cache.
# Aponte RENPY_PATH_TO_SAVES para o temporário antes de iniciar o SDK.
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<cópia>" test --savedir "<temporário>/saves" --report-detailed
# As janelas de teste ignoram o que acontece fora delas. O motor escuta o controle ligado ao PC mesmo
# em segundo plano, e quem jogava outra coisa ao lado abria o menu no meio de uma suíte; e, a cada
# aviso de foco perdido, solta o botão que o teste está clicando. Só vale em teste e no autopiloto.
# O mouse de quem usa o PC, passando por cima da janela, também tirava o foco posto pelo teste.
init python:
    import os

    def rw_teste_sem_foco():
        import renpy.pygame as pygame
        pygame.event.set_blocked(pygame.ACTIVEEVENT)
        import renpy.test.testmouse as mouse
        # Sem lugar definido, a primeira tecla do teste sorteia um e move o mouse, o que também tira o foco.
        mouse.mouse_pos = (0, 0)
        foco = renpy.display.focus
        original = foco.mouse_handler

        def so_do_teste(ev, x, y, default=False):
            origem = ev or renpy.display.interface.last_event
            if origem is not None and origem.type == pygame.MOUSEMOTION and getattr(origem, "pos", None) != mouse.mouse_pos:
                return
            return original(ev, x, y, default)

        foco.mouse_handler = so_do_teste

    if renpy.game.args.command == "test" or os.environ.get("RW_AUTOPILOTO"):
        config.controller_blocklist = [""]
        config.display_start_callbacks.append(rw_teste_sem_foco)
        # O motor acusa "Possible infinite loop" quando passa 10 segundos sem desenhar. Com o computador cheio,
        # a troca de um caso para outro já chega lá. Um laço de verdade continua sendo pego, em um minuto.
        rw_prazo_do_motor = renpy.execution.not_infinite_loop
        renpy.execution.not_infinite_loop = lambda delay: rw_prazo_do_motor(max(delay, 60))

testsuite global:
    before testcase:
        # O limite do motor é de 5 segundos sem mudar de passo. Com várias suítes ao mesmo tempo, abrir uma cena já
        # passa disso. Quem pediu mais tempo continua com o seu.
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = max(ts._test.timeout, 45)
        # Numa instalação nova as transições vêm ligadas, e a tela da fala aparece antes de a primeira
        # fala da abertura valer: o Jump das suítes saía sem ponto de retorno, e carregar ou voltar caía
        # no começo da história. Quem testa transição liga a sua.
        $ _preferences.transitions = 0
        # "Onde eu parei" abre ao carregar e taparia a cena das suítes que carregam. Quem testa a tela liga a sua.
        $ persistent.rw_retomada_ativa = False
    teardown:
        exit


# Labels auxiliares (só existem com a pasta de testes).
label rw_teste_escrita:
    call exercicio_escrita("rw_teste", "Pedido de teste: a pessoa responsável cancela uma reserva e o horário volta a ficar livre.")
    "Fim do teste de escrita."
    return

label rw_teste_planejamento:
    call atividade_planejamento("rw_plano", ["Item A necessário", "Item B necessário", "Item C extra", "Item D extra"], [0, 1])
    "Fim do teste de planejamento."
    return
