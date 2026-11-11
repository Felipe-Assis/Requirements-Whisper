default favores_aceitos = {}

init python:
    def favor_aceitar(favor_id):
        """Chamada somente depois de uma escolha explícita, nunca ao abrir uma tela."""
        if favor_id not in FAVORES or favor_id in store.favores_aceitos:
            return False
        # Substituir o registro preserva o snapshot anterior no rollback.
        aceitos = dict(store.favores_aceitos)
        aceitos[favor_id] = {
            "semana": store.im_semana_atual,
            "rota": current_route(),
            "hora": store.game_hour,
            "minuto": store.game_minute,
        }
        store.favores_aceitos = aceitos
        renpy.show_screen("favor_aceito_aviso", favor_id=favor_id)
        renpy.sound.play("audio/effects/feedback_positive.ogg")
        return True

    def favores_lista_dados():
        """Consultar não revela convites futuros nem altera o estado da partida."""
        resultado = []
        for favor_id, memoria in store.favores_aceitos.items():
            if favor_id in FAVORES:
                item = dict(FAVORES[favor_id])
                item.update(memoria)
                item["id"] = favor_id
                resultado.append(item)
        return resultado
