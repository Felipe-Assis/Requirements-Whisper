# state_time.rpy
#
# In-game clock state and helpers.
# The `default`s stay at init -1 (same priority as before the split); the
# helper functions are de-nested to plain `init python` (prio 0).

init -1:
    default game_hour = 7      # Horas (inteiro, 0-23)
    default game_minute = 0    # Minutos (inteiro, 0-59)
    default show_clock = True  # A cena 1 também liga; False esconde o relógio do canto

# Função para atualizar o horário, se preferir
init python:
    def set_time(hour, minute):
        if (hour, minute) < (store.game_hour, store.game_minute) and "rw_player_new_day" in globals():
            rw_player_new_day()
        store.game_hour = hour
        store.game_minute = minute
        if "rw_tempo_hora" in globals():
            rw_tempo_hora(hour, minute)

    def advance_minutes(minutes):
        total = store.game_hour * 60 + store.game_minute + minutes
        if total >= 24 * 60 and "rw_player_new_day" in globals():
            rw_player_new_day()
        store.game_hour = (total // 60) % 24
        store.game_minute = total % 60

    # A história se passa em janeiro e fevereiro, no Rio: escurece perto das 19h.
    # Nas cenas com hora marcada, o fundo de noite entra a partir das 19h05.
    def time_period(hour=None):
        h = store.game_hour if hour is None else hour
        if h < 6 or h >= 19:
            return "noite"
        return "manha" if h < 12 else "tarde"

    def sol_baixo(minutos=None):
        """Fim de tarde com o sol perto do horizonte (minutos do dia; None é agora)."""
        m = store.game_hour * 60 + store.game_minute if minutos is None else minutos % (24 * 60)
        return 17 * 60 + 30 <= m < 19 * 60

    def time_at_least(hour, minute=0):
        # Uma retomada narrativa pode pular o resto do expediente, sem
        # cobrar esse intervalo do bloco de escolhas nem atrasar o relógio.
        if (store.game_hour, store.game_minute) < (hour, minute):
            set_time(hour, minute)
